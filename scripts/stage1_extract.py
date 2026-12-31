#!/usr/bin/env python3
"""
Stage 1 Offline Corpus Extractor for YouTube Style Analysis.

Strictly read-only on the source video directory. Writes all outputs
(generated Whisper SRTs, cleaned transcripts, SQLite FTS5 corpus DB,
JSON summary, and Markdown channel report) under yt-style-analyzer/data/.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import sqlite3
import statistics
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

SOURCE_ROOT = Path(r"C:\Users\MyNameisJack2261\proj\2-ai-workplace\10-antigravity\yt-downloader")
PROJECT_ROOT = Path(r"C:\Users\MyNameisJack2261\proj\2-ai-workplace\10-antigravity\yt-style-analyzer")
DATA_DIR = PROJECT_ROOT / "data"
GENERATED_SRT_DIR = DATA_DIR / "generated_srt"
TRANSCRIPTS_DIR = DATA_DIR / "transcripts"
DB_PATH = DATA_DIR / "corpus.db"
SUMMARY_JSON_PATH = DATA_DIR / "corpus_summary.json"
STATS_MD_PATH = DATA_DIR / "channel_stats.md"

CHANNELS = ["Benjamin", "Dani", "Michael-Reeves"]

ID_PATTERN = re.compile(r"\[([A-Za-z0-9_-]{11})\]$")
SRT_TIME_RE = re.compile(
    r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})"
)
HTML_TAG_RE = re.compile(r"<[^>]+>")
PTS_TIME_RE = re.compile(r"pts_time:([0-9]+(?:\.[0-9]+)?)")
WORD_RE = re.compile(r"[A-Za-z0-9']+")


def register_nvidia_dlls() -> None:
    """Register pip-installed NVIDIA CUDA/cuDNN bin directories on Windows."""
    if sys.platform != "win32":
        return
    venv_site = PROJECT_ROOT / ".venv" / "Lib" / "site-packages" / "nvidia"
    if not venv_site.exists():
        return
    added = []
    for bin_dir in venv_site.glob("*/bin"):
        if bin_dir.is_dir():
            try:
                os.add_dll_directory(str(bin_dir))
                added.append(str(bin_dir))
            except OSError:
                pass
    if added:
        os.environ["PATH"] = os.pathsep.join(added) + os.pathsep + os.environ.get("PATH", "")


def parse_video_identity(mp4_path: Path) -> tuple[str, str]:
    """Return (video_id, clean_title) from filename stem."""
    stem = mp4_path.stem
    m = ID_PATTERN.search(stem)
    if m:
        video_id = m.group(1)
        title = stem[: m.start()].strip()
        return video_id, title
    sanitized = re.sub(r"[^A-Za-z0-9_-]+", "_", stem).strip("_")[:32]
    return sanitized, stem


def find_existing_srt(mp4_path: Path) -> Path | None:
    """Locate a matching .srt file in the same directory as mp4_path."""
    stem = mp4_path.stem
    direct = mp4_path.with_suffix(".srt")
    if direct.exists():
        return direct
    for candidate in sorted(mp4_path.parent.glob("*.srt")):
        if candidate.stem == stem or candidate.stem.startswith(stem + "."):
            return candidate
    return None


def discover_videos(source_root: Path) -> list[dict[str, Any]]:
    """Discover all MP4 files across target channels."""
    records: list[dict[str, Any]] = []
    for channel in CHANNELS:
        ch_dir = source_root / channel
        if not ch_dir.is_dir():
            continue
        for mp4_path in sorted(ch_dir.glob("*.mp4"), key=lambda p: p.name.lower()):
            video_id, title = parse_video_identity(mp4_path)
            existing_srt = find_existing_srt(mp4_path)
            records.append(
                {
                    "channel": channel,
                    "video_id": video_id,
                    "title": title,
                    "mp4_path": mp4_path,
                    "existing_srt_path": existing_srt,
                }
            )
    return records


def format_srt_timestamp(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hrs = ms_total // 3_600_000
    mins = (ms_total % 3_600_000) // 60_000
    secs = (ms_total % 60_000) // 1000
    ms = ms_total % 1000
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def decode_audio_16k_f32(mp4_path: Path) -> np.ndarray:
    """Decode audio track to 16 kHz mono float32 numpy array via ffmpeg."""
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-loglevel",
        "error",
        "-i",
        str(mp4_path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-f",
        "f32le",
        "pipe:1",
    ]
    proc = subprocess.run(cmd, capture_output=True, check=True)
    return np.frombuffer(proc.stdout, dtype=np.float32)


def transcribe_missing_srts(records: list[dict[str, Any]]) -> None:
    """Transcribe any MP4 missing an SRT into data/generated_srt/<channel>/."""
    missing: list[tuple[dict[str, Any], Path]] = []
    for rec in records:
        if rec["existing_srt_path"] is not None:
            rec["srt_path"] = rec["existing_srt_path"]
            rec["srt_source"] = "youtube"
            continue
        out_srt = GENERATED_SRT_DIR / rec["channel"] / f"{rec['mp4_path'].stem}.whisper.srt"
        out_srt.parent.mkdir(parents=True, exist_ok=True)
        rec["srt_path"] = out_srt
        rec["srt_source"] = "whisper"
        if not out_srt.exists() or out_srt.stat().st_size < 10:
            missing.append((rec, out_srt))

    if not missing:
        print(f"[Whisper] All {len(records)} videos already have .srt files.")
        return

    print(f"[Whisper] Transcribing {len(missing)} videos missing .srt files...")
    register_nvidia_dlls()
    from faster_whisper import WhisperModel

    model = None
    backend = "cuda"
    try:
        model = WhisperModel("small.en", device="cuda", compute_type="float16")
        print("[Whisper] Loaded small.en on CUDA (float16).")
    except Exception as exc:
        print(f"[Whisper] CUDA init failed ({exc}); falling back to CPU base.en (int8).")
        backend = "cpu"
        model = WhisperModel("base.en", device="cpu", compute_type="int8")

    for idx, (rec, out_srt) in enumerate(missing, start=1):
        t0 = time.perf_counter()
        mp4 = rec["mp4_path"]
        print(f"  [{idx}/{len(missing)}] {rec['channel']} / {mp4.name} ...", flush=True)
        audio_arr = decode_audio_16k_f32(mp4)
        try:
            segments_iter, _info = model.transcribe(
                audio_arr,
                beam_size=5,
                vad_filter=True,
                vad_parameters={"min_silence_duration_ms": 400},
            )
            seg_list = list(segments_iter)
        except Exception as exc:
            if backend == "cuda":
                print(f"    CUDA transcribe error ({exc}); switching to CPU base.en (int8)...")
                backend = "cpu"
                model = WhisperModel("base.en", device="cpu", compute_type="int8")
                segments_iter, _info = model.transcribe(
                    audio_arr,
                    beam_size=5,
                    vad_filter=True,
                    vad_parameters={"min_silence_duration_ms": 400},
                )
                seg_list = list(segments_iter)
            else:
                raise

        lines: list[str] = []
        for s_idx, seg in enumerate(seg_list, start=1):
            text = " ".join(seg.text.strip().split())
            if not text:
                continue
            start_ts = format_srt_timestamp(seg.start)
            end_ts = format_srt_timestamp(seg.end)
            lines.append(f"{len(lines) + 1}\n{start_ts} --> {end_ts}\n{text}\n")
        out_srt.write_text("\n".join(lines), encoding="utf-8")
        elapsed = time.perf_counter() - t0
        print(f"    -> {len(lines)} cues written in {elapsed:.1f}s")


def read_text_with_fallback(path: Path) -> str:
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return path.read_text(encoding=enc)
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="utf-8", errors="replace")


def _ts_to_seconds(h: str, m: str, s: str, ms: str) -> float:
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def _norm_line(text: str) -> str:
    return " ".join(text.strip().lower().split())


def parse_and_clean_srt(srt_path: Path) -> list[dict[str, Any]]:
    """Parse an SRT file and deduplicate rolling YouTube auto-captions."""
    raw = read_text_with_fallback(srt_path).replace("\r\n", "\n").replace("\r", "\n")
    blocks = re.split(r"\n\s*\n", raw.strip())

    cleaned: list[dict[str, Any]] = []
    last_emitted_norm = ""
    last_emitted_end = -999.0

    for block in blocks:
        lines = [ln for ln in block.split("\n") if ln.strip() != ""]
        if not lines:
            continue

        time_idx = -1
        time_match = None
        for i, ln in enumerate(lines[:3]):
            m = SRT_TIME_RE.search(ln)
            if m:
                time_idx = i
                time_match = m
                break
        if time_match is None:
            continue

        start_s = _ts_to_seconds(*time_match.groups()[:4])
        end_s = _ts_to_seconds(*time_match.groups()[4:])
        cue_dur = end_s - start_s

        raw_text_lines = lines[time_idx + 1 :]
        clean_lines: list[str] = []
        for raw_ln in raw_text_lines:
            txt = HTML_TAG_RE.sub("", raw_ln)
            txt = " ".join(txt.strip().split())
            if txt:
                clean_lines.append(txt)

        if not clean_lines:
            continue

        joined_norm = _norm_line(" ".join(clean_lines))
        if cue_dur <= 0.05 and (joined_norm == last_emitted_norm or all(_norm_line(l) == last_emitted_norm for l in clean_lines)):
            continue

        emitted_for_cue: list[str] = []
        for ln in clean_lines:
            norm = _norm_line(ln)
            if not norm:
                continue
            if norm == last_emitted_norm:
                continue
            if (
                last_emitted_norm
                and (start_s - last_emitted_end) <= 2.0
                and len(norm) >= 4
                and (last_emitted_norm.endswith(norm) or last_emitted_norm.startswith(norm))
            ):
                continue
            emitted_for_cue.append(ln)
            last_emitted_norm = norm

        if emitted_for_cue:
            text_out = " ".join(emitted_for_cue)
            cleaned.append(
                {
                    "idx": len(cleaned),
                    "start_s": round(start_s, 3),
                    "end_s": round(end_s, 3),
                    "text": text_out,
                }
            )
            last_emitted_end = end_s

    return cleaned


def run_ffprobe(mp4_path: Path) -> dict[str, Any]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate",
        "-of",
        "json",
        str(mp4_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)
    data = json.loads(proc.stdout)
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), {})
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), {})

    fps_raw = v_stream.get("r_frame_rate", "0/1")
    fps = 0.0
    if "/" in fps_raw:
        num, den = fps_raw.split("/", 1)
        if float(den) > 0:
            fps = float(num) / float(den)
    else:
        fps = float(fps_raw or 0.0)

    size_bytes = int(fmt.get("size") or mp4_path.stat().st_size)
    return {
        "duration_s": round(float(fmt.get("duration") or 0.0), 3),
        "width": int(v_stream.get("width") or 0),
        "height": int(v_stream.get("height") or 0),
        "fps": round(fps, 3),
        "video_codec": str(v_stream.get("codec_name") or ""),
        "audio_codec": str(a_stream.get("codec_name") or ""),
        "file_size_mb": round(size_bytes / (1024 * 1024), 2),
    }


def analyze_audio(mp4_path: Path, duration_s: float) -> dict[str, Any]:
    """Decode audio to 8 kHz mono PCM and extract silence & spike cues."""
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-loglevel",
        "error",
        "-i",
        str(mp4_path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        "8000",
        "-f",
        "s16le",
        "pipe:1",
    ]
    proc = subprocess.run(cmd, capture_output=True, check=False)
    raw_bytes = proc.stdout
    if proc.returncode != 0 or len(raw_bytes) < 4000:
        return {
            "silence_pct": 0.0,
            "pause_count": 0,
            "pauses_per_min": 0.0,
            "audio_spike_count": 0,
            "spikes_per_min": 0.0,
            "dynamic_range_db": 0.0,
            "active_median_db": -90.0,
            "silence_events": [],
            "spike_events": [],
        }

    samples = np.frombuffer(raw_bytes, dtype=np.int16).astype(np.float32) / 32768.0
    sr = 8000
    win = int(0.25 * sr)  # 2000 samples (0.25s window)
    hop = int(0.05 * sr)  # 400 samples (0.05s step)
    if len(samples) < win:
        win = len(samples)
        hop = max(1, win)

    # Vectorized sliding-window RMS using cumulative sum of squares
    sq = samples * samples
    csum = np.concatenate(([0.0], np.cumsum(sq, dtype=np.float64)))
    starts = np.arange(0, len(samples) - win + 1, hop)
    win_energy = (csum[starts + win] - csum[starts]) / float(win)
    rms = np.sqrt(np.maximum(win_energy, 1e-12))
    rms_db = np.maximum(20.0 * np.log10(rms), -90.0)
    win_times = (starts + win * 0.5) / float(sr)

    active = rms_db[rms_db > -55.0]
    if len(active) > 0:
        active_median_db = float(np.median(active))
        dynamic_range_db = float(np.percentile(active, 95) - np.percentile(active, 20))
    else:
        active_median_db = -55.0
        dynamic_range_db = 0.0

    silence_thresh = min(-34.0, active_median_db - 22.0)
    is_silent = rms_db < silence_thresh
    silence_pct = float(np.mean(is_silent) * 100.0)

    # Contiguous silent runs >= 0.35s
    silence_events: list[tuple[float, float, float]] = []
    in_run = False
    run_start_idx = 0
    for i, flag in enumerate(is_silent):
        if flag and not in_run:
            in_run = True
            run_start_idx = i
        elif not flag and in_run:
            in_run = False
            t_start = float(starts[run_start_idx]) / sr
            t_end = float(starts[i - 1] + win) / sr
            if (t_end - t_start) >= 0.35:
                silence_events.append((round(t_start, 3), round(t_end, 3), round(float(np.min(rms_db[run_start_idx:i])), 2)))
    if in_run:
        t_start = float(starts[run_start_idx]) / sr
        t_end = float(starts[-1] + win) / sr
        if (t_end - t_start) >= 0.35:
            silence_events.append((round(t_start, 3), round(t_end, 3), round(float(np.min(rms_db[run_start_idx:])), 2)))

    # Audio spikes: local maxima above spike_thresh with >= 1.5s spacing
    spike_thresh = max(-14.0, active_median_db + 9.0)
    candidate_idxs = np.where(rms_db > spike_thresh)[0]
    # Sort candidate indices by amplitude descending (greedy peak picking with 1.5s suppression)
    min_sep_steps = int(round(1.5 / (hop / sr)))
    suppressed = np.zeros(len(rms_db), dtype=bool)
    spike_events: list[tuple[float, float, float]] = []
    for idx in candidate_idxs[np.argsort(-rms_db[candidate_idxs])]:
        if suppressed[idx]:
            continue
        t_peak = float(win_times[idx])
        db_val = float(rms_db[idx])
        spike_events.append((round(t_peak, 3), round(t_peak, 3), round(db_val, 2)))
        lo = max(0, idx - min_sep_steps)
        hi = min(len(rms_db), idx + min_sep_steps + 1)
        suppressed[lo:hi] = True
    spike_events.sort(key=lambda e: e[0])

    dur_min = max(duration_s / 60.0, 1e-6)
    return {
        "silence_pct": round(silence_pct, 2),
        "pause_count": len(silence_events),
        "pauses_per_min": round(len(silence_events) / dur_min, 2),
        "audio_spike_count": len(spike_events),
        "spikes_per_min": round(len(spike_events) / dur_min, 2),
        "dynamic_range_db": round(dynamic_range_db, 2),
        "active_median_db": round(active_median_db, 2),
        "silence_events": silence_events,
        "spike_events": spike_events,
    }


def analyze_scene_cuts(mp4_path: Path, duration_s: float) -> dict[str, Any]:
    """Run CPU ffmpeg scene detection at 4fps 320px width and compute shot pacing."""
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-i",
        str(mp4_path),
        "-an",
        "-vf",
        "fps=4,scale=320:-2,select='gt(scene,0.28)',showinfo",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)
    raw_times = [float(m.group(1)) for m in PTS_TIME_RE.finditer(proc.stderr)]

    # Debounce cuts closer than 0.30s
    cut_times: list[float] = []
    for t in sorted(raw_times):
        if t <= 0.1 or t >= max(0.0, duration_s - 0.1):
            continue
        if not cut_times or (t - cut_times[-1]) >= 0.30:
            cut_times.append(round(t, 3))

    boundaries = [0.0] + cut_times + [max(duration_s, 0.1)]
    shot_lengths = [boundaries[i + 1] - boundaries[i] for i in range(len(boundaries) - 1)]
    if not shot_lengths:
        shot_lengths = [max(duration_s, 0.1)]

    dur_min = max(duration_s / 60.0, 1e-6)
    intro_window = min(30.0, duration_s)
    intro_cuts = [t for t in cut_times if t <= intro_window]
    half_t = duration_s / 2.0
    first_half_cuts = [t for t in cut_times if t < half_t]
    second_half_cuts = [t for t in cut_times if t >= half_t]

    return {
        "cut_times": cut_times,
        "cut_count": len(cut_times),
        "cuts_per_min": round(len(cut_times) / dur_min, 2),
        "median_shot_s": round(float(np.median(shot_lengths)), 2),
        "p10_shot_s": round(float(np.percentile(shot_lengths, 10)), 2),
        "p90_shot_s": round(float(np.percentile(shot_lengths, 90)), 2),
        "intro_30s_cuts_per_min": round(len(intro_cuts) / max(intro_window / 60.0, 1e-6), 2),
        "first_half_cuts_per_min": round(len(first_half_cuts) / max(half_t / 60.0, 1e-6), 2),
        "second_half_cuts_per_min": round(len(second_half_cuts) / max(half_t / 60.0, 1e-6), 2),
    }


def process_single_video(rec: dict[str, Any]) -> dict[str, Any]:
    """Extract all metrics and cleaned transcript for one video."""
    mp4_path: Path = rec["mp4_path"]
    srt_path: Path = rec["srt_path"]

    probe = run_ffprobe(mp4_path)
    duration_s = probe["duration_s"]
    segments = parse_and_clean_srt(srt_path)
    audio = analyze_audio(mp4_path, duration_s)
    cuts = analyze_scene_cuts(mp4_path, duration_s)

    full_text = " ".join(seg["text"] for seg in segments)
    words = WORD_RE.findall(full_text)
    word_count = len(words)
    dur_min = max(duration_s / 60.0, 1e-6)
    wpm = round(word_count / dur_min, 1)

    intro_segs = [seg for seg in segments if seg["start_s"] < 30.0]
    intro_30s_text = " ".join(seg["text"] for seg in intro_segs)
    intro_words = len(WORD_RE.findall(intro_30s_text))
    intro_dur_min = max(min(duration_s, 30.0) / 60.0, 1e-6)
    intro_30s_wpm = round(intro_words / intro_dur_min, 1)

    transcript_out = TRANSCRIPTS_DIR / rec["channel"] / f"{rec['video_id']}.json"
    transcript_out.parent.mkdir(parents=True, exist_ok=True)
    transcript_payload = {
        "video_id": rec["video_id"],
        "channel": rec["channel"],
        "title": rec["title"],
        "duration_s": duration_s,
        "srt_source": rec["srt_source"],
        "word_count": word_count,
        "wpm": wpm,
        "intro_30s_wpm": intro_30s_wpm,
        "intro_30s_text": intro_30s_text,
        "full_text": full_text,
        "segments": segments,
    }
    transcript_out.write_text(json.dumps(transcript_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "video_id": rec["video_id"],
        "channel": rec["channel"],
        "title": rec["title"],
        "mp4_path": str(mp4_path),
        "srt_path": str(srt_path),
        "transcript_json_path": str(transcript_out),
        "srt_source": rec["srt_source"],
        **probe,
        "word_count": word_count,
        "wpm": wpm,
        "intro_30s_wpm": intro_30s_wpm,
        "intro_30s_text": intro_30s_text,
        "full_text": full_text,
        "segments": segments,
        **{k: v for k, v in audio.items() if k not in ("silence_events", "spike_events")},
        "silence_events": audio["silence_events"],
        "spike_events": audio["spike_events"],
        **{k: v for k, v in cuts.items() if k != "cut_times"},
        "cut_times": cuts["cut_times"],
    }


def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS videos (
            video_id TEXT PRIMARY KEY,
            channel TEXT NOT NULL,
            title TEXT NOT NULL,
            mp4_path TEXT NOT NULL,
            srt_path TEXT NOT NULL,
            transcript_json_path TEXT NOT NULL,
            srt_source TEXT NOT NULL,
            duration_s REAL NOT NULL,
            width INTEGER NOT NULL,
            height INTEGER NOT NULL,
            fps REAL NOT NULL,
            video_codec TEXT NOT NULL,
            audio_codec TEXT NOT NULL,
            file_size_mb REAL NOT NULL,
            word_count INTEGER NOT NULL,
            wpm REAL NOT NULL,
            intro_30s_wpm REAL NOT NULL,
            intro_30s_text TEXT NOT NULL,
            full_text TEXT NOT NULL,
            silence_pct REAL NOT NULL,
            pause_count INTEGER NOT NULL,
            pauses_per_min REAL NOT NULL,
            audio_spike_count INTEGER NOT NULL,
            spikes_per_min REAL NOT NULL,
            dynamic_range_db REAL NOT NULL,
            active_median_db REAL NOT NULL,
            cut_count INTEGER NOT NULL,
            cuts_per_min REAL NOT NULL,
            median_shot_s REAL NOT NULL,
            p10_shot_s REAL NOT NULL,
            p90_shot_s REAL NOT NULL,
            intro_30s_cuts_per_min REAL NOT NULL,
            first_half_cuts_per_min REAL NOT NULL,
            second_half_cuts_per_min REAL NOT NULL
        );

        CREATE TABLE IF NOT EXISTS segments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id TEXT NOT NULL,
            idx INTEGER NOT NULL,
            start_s REAL NOT NULL,
            end_s REAL NOT NULL,
            text TEXT NOT NULL,
            FOREIGN KEY (video_id) REFERENCES videos(video_id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id TEXT NOT NULL,
            event_type TEXT NOT NULL,
            start_s REAL NOT NULL,
            end_s REAL NOT NULL,
            value REAL NOT NULL,
            FOREIGN KEY (video_id) REFERENCES videos(video_id) ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_segments_video ON segments(video_id, start_s);
        CREATE INDEX IF NOT EXISTS idx_events_video ON events(video_id, event_type, start_s);

        CREATE VIRTUAL TABLE IF NOT EXISTS videos_fts USING fts5(
            video_id UNINDEXED,
            channel,
            title,
            full_text
        );
        """
    )
    conn.commit()


def upsert_video(conn: sqlite3.Connection, row: dict[str, Any]) -> None:
    vid = row["video_id"]
    conn.execute("DELETE FROM segments WHERE video_id = ?", (vid,))
    conn.execute("DELETE FROM events WHERE video_id = ?", (vid,))
    conn.execute("DELETE FROM videos_fts WHERE video_id = ?", (vid,))
    conn.execute("DELETE FROM videos WHERE video_id = ?", (vid,))

    cols = [
        "video_id", "channel", "title", "mp4_path", "srt_path", "transcript_json_path",
        "srt_source", "duration_s", "width", "height", "fps", "video_codec", "audio_codec",
        "file_size_mb", "word_count", "wpm", "intro_30s_wpm", "intro_30s_text", "full_text",
        "silence_pct", "pause_count", "pauses_per_min", "audio_spike_count", "spikes_per_min",
        "dynamic_range_db", "active_median_db", "cut_count", "cuts_per_min", "median_shot_s",
        "p10_shot_s", "p90_shot_s", "intro_30s_cuts_per_min", "first_half_cuts_per_min",
        "second_half_cuts_per_min",
    ]
    placeholders = ",".join("?" for _ in cols)
    conn.execute(
        f"INSERT INTO videos ({','.join(cols)}) VALUES ({placeholders})",
        tuple(row[c] for c in cols),
    )
    conn.executemany(
        "INSERT INTO segments (video_id, idx, start_s, end_s, text) VALUES (?, ?, ?, ?, ?)",
        [(vid, seg["idx"], seg["start_s"], seg["end_s"], seg["text"]) for seg in row["segments"]],
    )

    event_rows: list[tuple[str, str, float, float, float]] = []
    for t in row["cut_times"]:
        event_rows.append((vid, "cut", t, t, 1.0))
    for st, en, val in row["silence_events"]:
        event_rows.append((vid, "silence", st, en, val))
    for st, en, val in row["spike_events"]:
        event_rows.append((vid, "audio_spike", st, en, val))
    conn.executemany(
        "INSERT INTO events (video_id, event_type, start_s, end_s, value) VALUES (?, ?, ?, ?, ?)",
        event_rows,
    )
    conn.execute(
        "INSERT INTO videos_fts (video_id, channel, title, full_text) VALUES (?, ?, ?, ?)",
        (vid, row["channel"], row["title"], row["full_text"]),
    )
    conn.commit()


def export_summaries(conn: sqlite3.Connection) -> None:
    conn.row_factory = sqlite3.Row
    rows = [
        dict(r)
        for r in conn.execute(
            """
            SELECT video_id, channel, title, srt_source, duration_s, width, height, fps,
                   file_size_mb, word_count, wpm, intro_30s_wpm, intro_30s_text,
                   silence_pct, pause_count, pauses_per_min, audio_spike_count, spikes_per_min,
                   dynamic_range_db, active_median_db, cut_count, cuts_per_min, median_shot_s,
                   p10_shot_s, p90_shot_s, intro_30s_cuts_per_min, first_half_cuts_per_min,
                   second_half_cuts_per_min
            FROM videos
            ORDER BY channel, title
            """
        ).fetchall()
    ]

    channel_aggs: dict[str, dict[str, Any]] = {}
    shortlist: dict[str, list[dict[str, Any]]] = {}

    for ch in CHANNELS:
        ch_rows = [r for r in rows if r["channel"] == ch]
        if not ch_rows:
            continue

        def stats_for(key: str) -> dict[str, float]:
            vals = [float(r[key]) for r in ch_rows]
            return {
                "mean": round(statistics.mean(vals), 2),
                "median": round(statistics.median(vals), 2),
                "min": round(min(vals), 2),
                "max": round(max(vals), 2),
            }

        channel_aggs[ch] = {
            "video_count": len(ch_rows),
            "whisper_transcribed_count": sum(1 for r in ch_rows if r["srt_source"] == "whisper"),
            "duration_min": {k: round(v / 60.0, 2) for k, v in stats_for("duration_s").items()},
            "wpm": stats_for("wpm"),
            "intro_30s_wpm": stats_for("intro_30s_wpm"),
            "cuts_per_min": stats_for("cuts_per_min"),
            "intro_30s_cuts_per_min": stats_for("intro_30s_cuts_per_min"),
            "median_shot_s": stats_for("median_shot_s"),
            "silence_pct": stats_for("silence_pct"),
            "pauses_per_min": stats_for("pauses_per_min"),
            "spikes_per_min": stats_for("spikes_per_min"),
            "dynamic_range_db": stats_for("dynamic_range_db"),
        }

        # Score candidate signature videos: prefer 6-16 min duration, high editing/pacing signal, high word density
        med_cuts = channel_aggs[ch]["cuts_per_min"]["median"]
        med_wpm = channel_aggs[ch]["wpm"]["median"]
        scored = []
        for r in ch_rows:
            dur_m = r["duration_s"] / 60.0
            dur_score = 1.0 if 6.0 <= dur_m <= 16.5 else (0.5 if 3.5 <= dur_m <= 22.0 else 0.1)
            edit_score = (r["cuts_per_min"] / max(med_cuts, 1.0)) + 0.5 * (r["intro_30s_cuts_per_min"] / max(med_cuts, 1.0))
            speech_score = r["wpm"] / max(med_wpm, 1.0)
            audio_score = 0.2 * r["spikes_per_min"] + 0.1 * r["pauses_per_min"]
            total_score = dur_score * (edit_score + speech_score + audio_score)
            scored.append((total_score, r))
        scored.sort(key=lambda x: x[0], reverse=True)
        shortlist[ch] = [
            {
                "video_id": r["video_id"],
                "title": r["title"],
                "duration_min": round(r["duration_s"] / 60.0, 1),
                "cuts_per_min": r["cuts_per_min"],
                "intro_30s_cuts_per_min": r["intro_30s_cuts_per_min"],
                "wpm": r["wpm"],
                "spikes_per_min": r["spikes_per_min"],
                "score": round(sc, 2),
            }
            for sc, r in scored[:5]
        ]

    summary_payload = {
        "total_videos": len(rows),
        "channel_aggregates": channel_aggs,
        "candidate_shortlist": shortlist,
        "videos": rows,
    }
    SUMMARY_JSON_PATH.write_text(json.dumps(summary_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # Write Markdown report
    md: list[str] = [
        "# Stage 1 Offline Corpus Analysis",
        "",
        f"Total videos analyzed: **{len(rows)}** (100% offline from local `.mp4` + `.srt`).",
        "",
        "## Channel Comparison (Medians & Ranges)",
        "",
        "| Metric | Benjamin | Dani | Michael-Reeves |",
        "|---|---:|---:|---:|",
    ]
    metric_rows = [
        ("Video count", lambda a: f"{a['video_count']} ({a['whisper_transcribed_count']} Whisper)"),
        ("Duration (min)", lambda a: f"{a['duration_min']['median']} (min {a['duration_min']['min']}–{a['duration_min']['max']})"),
        ("Speech pace (WPM)", lambda a: f"{a['wpm']['median']} (mean {a['wpm']['mean']})"),
        ("Intro 30s WPM", lambda a: f"{a['intro_30s_wpm']['median']} (mean {a['intro_30s_wpm']['mean']})"),
        ("Cuts / min", lambda a: f"{a['cuts_per_min']['median']} (range {a['cuts_per_min']['min']}–{a['cuts_per_min']['max']})"),
        ("Intro 30s cuts / min", lambda a: f"{a['intro_30s_cuts_per_min']['median']} (mean {a['intro_30s_cuts_per_min']['mean']})"),
        ("Median shot length (s)", lambda a: f"{a['median_shot_s']['median']}s"),
        ("Silence %", lambda a: f"{a['silence_pct']['median']}%"),
        ("Pauses / min (>=0.35s)", lambda a: f"{a['pauses_per_min']['median']}"),
        ("Audio spikes / min", lambda a: f"{a['spikes_per_min']['median']}"),
        ("Dynamic range (dB)", lambda a: f"{a['dynamic_range_db']['median']} dB"),
    ]
    for label, fn in metric_rows:
        vals = [fn(channel_aggs[ch]) if ch in channel_aggs else "-" for ch in CHANNELS]
        md.append(f"| {label} | {vals[0]} | {vals[1]} | {vals[2]} |")

    md.extend(["", "## Data-Driven Signature Candidates (Top 5 per Channel)", ""])
    for ch in CHANNELS:
        md.append(f"### {ch}")
        md.append("")
        md.append("| Video ID | Title | Min | Cuts/min | Intro Cuts/min | WPM | Spikes/min | Signal Score |")
        md.append("|---|---|---:|---:|---:|---:|---:|---:|")
        for c in shortlist.get(ch, []):
            md.append(
                f"| `{c['video_id']}` | {c['title']} | {c['duration_min']} | {c['cuts_per_min']} | "
                f"{c['intro_30s_cuts_per_min']} | {c['wpm']} | {c['spikes_per_min']} | {c['score']} |"
            )
        md.append("")

    md.append("## All 107 Videos")
    md.append("")
    md.append("| Channel | Video ID | Title | Min | SRT | WPM | Cuts/min | Med Shot (s) | Silence % | Spikes/min |")
    md.append("|---|---|---|---:|---|---:|---:|---:|---:|---:|")
    for r in rows:
        dur_m = round(r["duration_s"] / 60.0, 1)
        md.append(
            f"| {r['channel']} | `{r['video_id']}` | {r['title']} | {dur_m} | {r['srt_source']} | "
            f"{r['wpm']} | {r['cuts_per_min']} | {r['median_shot_s']} | {r['silence_pct']} | {r['spikes_per_min']} |"
        )
    md.append("")
    STATS_MD_PATH.write_text("\n".join(md), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Stage 1 offline video + transcript extraction.")
    parser.add_argument("--workers", type=int, default=5, help="Parallel workers for ffmpeg/ffprobe analysis.")
    parser.add_argument("--force", action="store_true", help="Re-process videos already present in corpus.db.")
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    records = discover_videos(SOURCE_ROOT)
    print(f"[Discovery] Found {len(records)} videos across {CHANNELS}.")

    transcribe_missing_srts(records)

    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    if args.force:
        todo = records
    else:
        existing_ids = {r[0] for r in conn.execute("SELECT video_id FROM videos").fetchall()}
        todo = [r for r in records if r["video_id"] not in existing_ids]

    print(f"[Extract] Processing {len(todo)} videos (skipping {len(records) - len(todo)} already in DB) with {args.workers} workers...")
    t0 = time.perf_counter()
    failures: list[tuple[str, str]] = []
    done_count = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        future_map = {pool.submit(process_single_video, rec): rec for rec in todo}
        for fut in concurrent.futures.as_completed(future_map):
            rec = future_map[fut]
            done_count += 1
            try:
                result = fut.result()
                upsert_video(conn, result)
                print(
                    f"  [{done_count}/{len(todo)}] {result['channel']}/{result['video_id']} "
                    f"({result['duration_s']:.0f}s, {result['cuts_per_min']} cuts/m, {result['wpm']} wpm)",
                    flush=True,
                )
            except Exception as exc:
                failures.append((f"{rec['channel']}/{rec['mp4_path'].name}", str(exc)))
                print(f"  [ERROR] {rec['channel']}/{rec['mp4_path'].name}: {exc}", flush=True)

    export_summaries(conn)
    conn.close()
    elapsed = time.perf_counter() - t0
    print(f"[Done] Finished in {elapsed:.1f}s. Failures: {len(failures)}")
    if failures:
        for name, err in failures:
            print(f"  FAIL: {name} -> {err}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
