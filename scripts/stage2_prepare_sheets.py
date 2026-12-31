#!/usr/bin/env python3
"""
Stage 2 Contact Sheet Builder.

Reads cut events, audio cues, and cleaned transcript segments from data/corpus.db
for selected video IDs, extracts smart scene-change + fallback keyframes in a single
ffmpeg pass, burns MM:SS badges onto 480x270 tiles, stitches 4x3 (1920x810) contact
sheets, and writes aligned manifest.json files for VLM analysis.
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import subprocess
import time
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

PROJECT_ROOT = Path(r"C:\Users\MyNameisJack2261\proj\2-ai-workplace\10-antigravity\yt-style-analyzer")
DB_PATH = PROJECT_ROOT / "data" / "corpus.db"
SHEETS_DIR = PROJECT_ROOT / "data" / "sheets"

TILE_W = 480
TILE_H = 270
COLS = 4
ROWS = 3
TILES_PER_SHEET = COLS * ROWS
SAMPLE_FPS = 4


def fmt_mmss(seconds: float) -> str:
    sec = max(0, int(round(seconds)))
    m, s = divmod(sec, 60)
    return f"{m:02d}:{s:02d}"


def build_keyframe_timestamps(
    cut_times: list[float],
    duration_s: float,
    max_gap: float = 8.0,
    min_gap: float = 0.5,
) -> list[float]:
    """Build smart keyframe timestamps from scene cuts + max-gap fallback."""
    candidates: list[float] = [min(0.25, max(0.0, duration_s - 0.1))]
    for t in cut_times:
        shifted = min(t + 0.15, max(0.0, duration_s - 0.15))
        candidates.append(shifted)
    candidates.sort()

    # Deduplicate closer than min_gap
    deduped: list[float] = []
    for t in candidates:
        if not deduped or (t - deduped[-1]) >= min_gap:
            deduped.append(round(t, 3))

    # Fill gaps > max_gap
    filled: list[float] = []
    points = deduped + [duration_s]
    for i, t in enumerate(deduped):
        filled.append(t)
        next_t = points[i + 1]
        cur = t + max_gap
        while cur < next_t - 1.0:
            filled.append(round(cur, 3))
            cur += max_gap

    # Final dedupe & sort
    final_ts: list[float] = []
    for t in sorted(filled):
        if not final_ts or (t - final_ts[-1]) >= min_gap:
            final_ts.append(round(t, 3))
    return final_ts


def draw_timestamp_badge(tile: Image.Image, ts_label: str, font: ImageFont.ImageFont) -> Image.Image:
    draw = ImageDraw.Draw(tile, "RGBA")
    bbox = draw.textbbox((0, 0), ts_label, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    pad_x, pad_y = 6, 4
    draw.rectangle([4, 4, 4 + tw + pad_x * 2, 4 + th + pad_y * 2], fill=(0, 0, 0, 195))
    draw.text((4 + pad_x, 4 + pad_y - bbox[1]), ts_label, fill=(255, 255, 255, 255), font=font)
    return tile


def extract_tiles_single_pass(mp4_path: Path, target_times: list[float]) -> list[tuple[float, Image.Image]]:
    """Decode video once at SAMPLE_FPS and capture tiles nearest to target_times."""
    frame_bytes = TILE_W * TILE_H * 3
    target_indices: dict[int, list[float]] = {}
    for t in target_times:
        f_idx = max(0, int(round(t * SAMPLE_FPS)))
        target_indices.setdefault(f_idx, []).append(t)

    max_needed_idx = max(target_indices) if target_indices else 0
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(mp4_path),
        "-an",
        "-vf",
        f"fps={SAMPLE_FPS},scale={TILE_W}:{TILE_H}:force_original_aspect_ratio=decrease,pad={TILE_W}:{TILE_H}:(ow-iw)/2:(oh-ih)/2",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "pipe:1",
    ]

    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        font = ImageFont.load_default()

    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdout is not None

    captured: list[tuple[float, Image.Image]] = []
    idx = 0
    last_img: Image.Image | None = None
    try:
        while True:
            buf = proc.stdout.read(frame_bytes)
            if len(buf) < frame_bytes:
                break
            if idx in target_indices:
                img = Image.frombytes("RGB", (TILE_W, TILE_H), buf)
                last_img = img
                for orig_t in target_indices[idx]:
                    stamped = draw_timestamp_badge(img.copy(), fmt_mmss(orig_t), font)
                    captured.append((orig_t, stamped))
            elif idx <= max_needed_idx:
                # Keep reference only if needed near end-of-stream clamp
                pass
            idx += 1
            if idx > max_needed_idx:
                break
    finally:
        proc.stdout.close()
        if proc.poll() is None:
            proc.terminate()
        proc.wait()

    # Clamp any target timestamp slightly past EOF to last decoded frame
    captured_ts = {t for t, _ in captured}
    if last_img is not None:
        for t in target_times:
            if t not in captured_ts:
                stamped = draw_timestamp_badge(last_img.copy(), fmt_mmss(t), font)
                captured.append((t, stamped))
    captured.sort(key=lambda x: x[0])
    return captured


def build_video_sheets(
    conn: sqlite3.Connection,
    video_id: str,
    max_gap: float,
    min_gap: float,
    quality: int,
) -> dict[str, Any]:
    conn.row_factory = sqlite3.Row
    vid_row = conn.execute("SELECT * FROM videos WHERE video_id = ?", (video_id,)).fetchone()
    if vid_row is None:
        raise ValueError(f"Video ID '{video_id}' not found in {DB_PATH}")

    cut_times = [
        float(r["start_s"])
        for r in conn.execute(
            "SELECT start_s FROM events WHERE video_id = ? AND event_type = 'cut' ORDER BY start_s",
            (video_id,),
        ).fetchall()
    ]
    segments = [
        dict(r)
        for r in conn.execute(
            "SELECT idx, start_s, end_s, text FROM segments WHERE video_id = ? ORDER BY idx",
            (video_id,),
        ).fetchall()
    ]
    spikes = [
        {"t": float(r["start_s"]), "db": float(r["value"])}
        for r in conn.execute(
            "SELECT start_s, value FROM events WHERE video_id = ? AND event_type = 'audio_spike' ORDER BY start_s",
            (video_id,),
        ).fetchall()
    ]
    pauses = [
        {"start_s": float(r["start_s"]), "end_s": float(r["end_s"]), "dur_s": round(float(r["end_s"] - r["start_s"]), 2)}
        for r in conn.execute(
            "SELECT start_s, end_s FROM events WHERE video_id = ? AND event_type = 'silence' ORDER BY start_s",
            (video_id,),
        ).fetchall()
    ]

    duration_s = float(vid_row["duration_s"])
    mp4_path = Path(vid_row["mp4_path"])
    channel = str(vid_row["channel"])

    timestamps = build_keyframe_timestamps(cut_times, duration_s, max_gap=max_gap, min_gap=min_gap)
    tiles = extract_tiles_single_pass(mp4_path, timestamps)

    out_dir = SHEETS_DIR / channel / video_id
    out_dir.mkdir(parents=True, exist_ok=True)
    for old_jpg in out_dir.glob("sheet_*.jpg"):
        old_jpg.unlink()

    sheets_meta: list[dict[str, Any]] = []
    for s_idx in range(0, len(tiles), TILES_PER_SHEET):
        batch = tiles[s_idx : s_idx + TILES_PER_SHEET]
        sheet_num = (s_idx // TILES_PER_SHEET) + 1
        canvas = Image.new("RGB", (TILE_W * COLS, TILE_H * ROWS), color=(18, 18, 18))
        for pos, (_t, tile_img) in enumerate(batch):
            r_idx = pos // COLS
            c_idx = pos % COLS
            canvas.paste(tile_img, (c_idx * TILE_W, r_idx * TILE_H))

        sheet_name = f"sheet_{sheet_num:03d}.jpg"
        canvas.save(out_dir / sheet_name, format="JPEG", quality=quality, optimize=True)

        w_start = batch[0][0]
        # Window ends at next batch start or video end
        if s_idx + TILES_PER_SHEET < len(tiles):
            w_end = tiles[s_idx + TILES_PER_SHEET][0]
        else:
            w_end = duration_s

        win_segs = [
            f"[{fmt_mmss(seg['start_s'])}] {seg['text']}"
            for seg in segments
            if seg["end_s"] >= (w_start - 2.0) and seg["start_s"] <= (w_end + 2.0)
        ]
        win_spikes = [sp for sp in spikes if (w_start - 1.0) <= sp["t"] <= (w_end + 1.0)]
        win_pauses = [pa for pa in pauses if pa["end_s"] >= (w_start - 1.0) and pa["start_s"] <= (w_end + 1.0)]

        sheets_meta.append(
            {
                "sheet_index": sheet_num,
                "sheet_file": sheet_name,
                "start_s": round(w_start, 2),
                "end_s": round(w_end, 2),
                "start_mmss": fmt_mmss(w_start),
                "end_mmss": fmt_mmss(w_end),
                "frame_timestamps": [round(t, 2) for t, _ in batch],
                "frame_labels": [fmt_mmss(t) for t, _ in batch],
                "transcript_lines": win_segs,
                "audio_spikes": win_spikes,
                "pauses": win_pauses,
            }
        )

    manifest = {
        "video_id": video_id,
        "channel": channel,
        "title": str(vid_row["title"]),
        "duration_s": duration_s,
        "wpm": float(vid_row["wpm"]),
        "cuts_per_min": float(vid_row["cuts_per_min"]),
        "median_shot_s": float(vid_row["median_shot_s"]),
        "silence_pct": float(vid_row["silence_pct"]),
        "spikes_per_min": float(vid_row["spikes_per_min"]),
        "total_frames": len(tiles),
        "total_sheets": len(sheets_meta),
        "sheets": sheets_meta,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def load_video_ids(args: argparse.Namespace) -> list[str]:
    ids: list[str] = []
    if args.video_ids:
        ids.extend([x.strip() for x in args.video_ids.split(",") if x.strip()])
    if args.manifest:
        payload = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        if isinstance(payload, list):
            ids.extend([str(x) for x in payload])
        elif isinstance(payload, dict) and "video_ids" in payload:
            ids.extend([str(x) for x in payload["video_ids"]])
        else:
            raise ValueError("--manifest JSON must be a list of video IDs or {'video_ids': [...]}")
    # Preserve order, dedupe
    seen: set[str] = set()
    unique: list[str] = []
    for vid in ids:
        if vid not in seen:
            seen.add(vid)
            unique.append(vid)
    if not unique:
        raise ValueError("Provide at least one ID via --video-ids or --manifest.")
    return unique


def main() -> int:
    parser = argparse.ArgumentParser(description="Build 4x3 timestamped contact sheets + aligned manifests for Stage 2 VLM.")
    parser.add_argument("--video-ids", type=str, default="", help="Comma-separated YouTube video IDs from corpus.db.")
    parser.add_argument("--manifest", type=str, default="", help="Path to JSON file listing video IDs.")
    parser.add_argument("--max-gap", type=float, default=8.0, help="Fallback frame interval when shot exceeds N seconds.")
    parser.add_argument("--min-gap", type=float, default=0.5, help="Minimum gap in seconds between keyframes.")
    parser.add_argument("--quality", type=int, default=85, help="JPEG quality (1-95) for 4x3 contact sheets.")
    args = parser.parse_args()

    video_ids = load_video_ids(args)
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found at {DB_PATH}. Run stage1_extract.py first.")

    conn = sqlite3.connect(DB_PATH)
    SHEETS_DIR.mkdir(parents=True, exist_ok=True)
    index_entries: list[dict[str, Any]] = []

    for i, vid in enumerate(video_ids, start=1):
        t0 = time.perf_counter()
        manifest = build_video_sheets(conn, vid, max_gap=args.max_gap, min_gap=args.min_gap, quality=args.quality)
        elapsed = time.perf_counter() - t0
        print(
            f"[{i}/{len(video_ids)}] {manifest['channel']}/{vid} ({manifest['title']}): "
            f"{manifest['total_frames']} frames -> {manifest['total_sheets']} sheets in {elapsed:.1f}s"
        )
        index_entries.append(
            {
                "video_id": vid,
                "channel": manifest["channel"],
                "title": manifest["title"],
                "relative_dir": f"{manifest['channel']}/{vid}",
                "total_sheets": manifest["total_sheets"],
                "total_frames": manifest["total_frames"],
            }
        )

    conn.close()
    (SHEETS_DIR / "index.json").write_text(
        json.dumps({"videos": index_entries}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Saved sheets index to {SHEETS_DIR / 'index.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
