#!/usr/bin/env python3
"""
Stage 3 Aggregator: Combine 107-video Stage 1 SQLite corpus with 9 Colab VLM JSONs
into compact, information-dense Markdown evidence digests for final synthesis.
"""

from __future__ import annotations

import json
import re
import sqlite3
import statistics
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(r"C:\Users\MyNameisJack2261\proj\2-ai-workplace\10-antigravity\yt-style-analyzer")
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = DATA_DIR / "corpus.db"
VLM_DIR = DATA_DIR / "vlm_outputs"

CHANNELS = ["Benjamin", "Dani", "Michael-Reeves"]
VLM_VIDEOS = {
    "Benjamin": ["1UY0uS6Z6oE", "AyJdUFeYHYs", "lUv27513cfU"],
    "Dani": ["K0X5A6aURms", "qPly1M-JEqc", "iP_F_k2rtpg"],
    "Michael-Reeves": ["mvz3LRK263E", "B1dWbiXnz_s", "USKD3vPD6ZA"],
}

SPONSOR_KEYWORDS = [
    "word from the sponsor",
    "sponsored by",
    "sponsor of this video",
    "today's sponsor",
    "surfshark",
    "nordvpn",
    "expressvpn",
    "squarespace",
    "brilliant",
    "skillshare",
    "raid shadow",
    "audible",
    "curiositystream",
    "nebula",
    "ridge wallet",
    "manscaped",
    "raycon",
    "hellofresh",
    "use code ",
    "use my code",
    "promo code",
    "link in the description",
]


def fmt_mmss(seconds: float) -> str:
    sec = max(0, int(round(seconds)))
    m, s = divmod(sec, 60)
    return f"{m:02d}:{s:02d}"


def get_transcript_window(
    conn: sqlite3.Connection, video_id: str, start_s: float, end_s: float
) -> str:
    rows = conn.execute(
        "SELECT start_s, text FROM segments WHERE video_id = ? AND end_s >= ? AND start_s <= ? ORDER BY idx",
        (video_id, start_s, end_s),
    ).fetchall()
    return " ".join(r[1] for r in rows).strip()


def salvage_vlm_analysis(analysis: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    """Attempt gentle recovery if Colab hit parse_error (e.g., truncated JSON at max_new_tokens)."""
    if not analysis.get("parse_error"):
        return analysis, False
    raw = str(analysis.get("raw_response", "")).strip()
    fence = re.search(r"```(?:json)?\s*(\{.*)", raw, flags=re.S)
    text = fence.group(1) if fence else raw
    brace_start = text.find("{")
    if brace_start == -1:
        return {"_raw_fallback": raw[:500]}, True
    text = text[brace_start:]
    # Try progressive truncation repair by closing open arrays/braces
    for trim_end in (len(text), text.rfind("}"), text.rfind("]"), text.rfind('"')):
        if trim_end <= 0:
            continue
        candidate = text[:trim_end].rstrip(", \n\r\t")
        # Close unclosed quotes/brackets/braces
        in_str = False
        esc = False
        stack: list[str] = []
        for ch in candidate:
            if esc:
                esc = False
                continue
            if ch == "\\" and in_str:
                esc = True
                continue
            if ch == '"':
                in_str = not in_str
                continue
            if not in_str:
                if ch in "{[":
                    stack.append("}" if ch == "{" else "]")
                elif ch in "}]" and stack and stack[-1] == ch:
                    stack.pop()
        if in_str:
            candidate += '"'
        candidate = re.sub(r",\s*$", "", candidate)
        candidate += "".join(reversed(stack))
        try:
            parsed = json.loads(candidate)
            if isinstance(parsed, dict):
                return parsed, True
        except json.JSONDecodeError:
            continue
    return {"_raw_fallback": raw[:500]}, True


def build_corpus_patterns(conn: sqlite3.Connection) -> str:
    conn.row_factory = sqlite3.Row
    videos = [dict(r) for r in conn.execute("SELECT * FROM videos ORDER BY channel, title").fetchall()]
    by_channel: dict[str, list[dict[str, Any]]] = {ch: [] for ch in CHANNELS}
    for v in videos:
        by_channel.setdefault(v["channel"], []).append(v)

    lines: list[str] = [
        "# Stage 3A Evidence Digest: 107-Video Cross-Channel Corpus Patterns",
        "",
        f"Total corpus: **{len(videos)} videos** across Benjamin ({len(by_channel['Benjamin'])}), "
        f"Dani ({len(by_channel['Dani'])}), and Michael-Reeves ({len(by_channel['Michael-Reeves'])}).",
        "",
        "## 1. Quantitative Comparison Across All 107 Videos",
        "",
        "| Metric | Benjamin | Dani | Michael-Reeves |",
        "|---|---:|---:|---:|",
    ]

    def med_mean(rows: list[dict[str, Any]], key: str, scale: float = 1.0, suffix: str = "") -> str:
        vals = [float(r[key]) * scale for r in rows]
        return f"{statistics.median(vals):.2f}{suffix} (mean {statistics.mean(vals):.2f}{suffix})"

    def rng(rows: list[dict[str, Any]], key: str, scale: float = 1.0, suffix: str = "") -> str:
        vals = [float(r[key]) * scale for r in rows]
        return f"{statistics.median(vals):.2f}{suffix} ({min(vals):.1f}–{max(vals):.1f})"

    metric_specs = [
        ("Video count", lambda rs: str(len(rs))),
        ("Duration (min)", lambda rs: rng(rs, "duration_s", 1 / 60.0, "m")),
        ("Speech pace (WPM)", lambda rs: med_mean(rs, "wpm")),
        ("Intro 30s WPM", lambda rs: med_mean(rs, "intro_30s_wpm")),
        ("Cuts / min", lambda rs: rng(rs, "cuts_per_min")),
        ("Intro 30s cuts / min", lambda rs: med_mean(rs, "intro_30s_cuts_per_min")),
        ("1st-half cuts / min", lambda rs: med_mean(rs, "first_half_cuts_per_min")),
        ("2nd-half cuts / min", lambda rs: med_mean(rs, "second_half_cuts_per_min")),
        ("Median shot length (s)", lambda rs: med_mean(rs, "median_shot_s", 1.0, "s")),
        ("p10 shot length (s)", lambda rs: med_mean(rs, "p10_shot_s", 1.0, "s")),
        ("p90 shot length (s)", lambda rs: med_mean(rs, "p90_shot_s", 1.0, "s")),
        ("Silence %", lambda rs: med_mean(rs, "silence_pct", 1.0, "%")),
        ("Pauses / min (>=0.35s)", lambda rs: med_mean(rs, "pauses_per_min")),
        ("Audio spikes / min", lambda rs: med_mean(rs, "spikes_per_min")),
        ("Dynamic range (dB)", lambda rs: med_mean(rs, "dynamic_range_db", 1.0, " dB")),
    ]
    for label, fn in metric_specs:
        lines.append(f"| {label} | {fn(by_channel['Benjamin'])} | {fn(by_channel['Dani'])} | {fn(by_channel['Michael-Reeves'])} |")

    # Section 2: Complete title lists
    lines.extend(["", "## 2. Complete Title Catalog (All 107 Videos)", ""])
    for ch in CHANNELS:
        lines.append(f"### {ch} ({len(by_channel[ch])} videos)")
        for v in by_channel[ch]:
            star = " ★VLM" if v["video_id"] in VLM_VIDEOS[ch] else ""
            lines.append(
                f"- `{v['video_id']}`{star} — {v['title']} "
                f"({v['duration_s']/60.0:.1f}m | {v['wpm']} wpm | {v['cuts_per_min']} cuts/m | {v['spikes_per_min']} spikes/m)"
            )
        lines.append("")

    # Section 3: Intro 30s Hooks (10 per channel: 3 VLM + 7 diverse)
    lines.extend(["## 3. Intro 30-Second Hooks (10 Representative Videos per Channel)", ""])
    for ch in CHANNELS:
        lines.append(f"### {ch}")
        ch_rows = by_channel[ch]
        vlm_set = set(VLM_VIDEOS[ch])
        picked = [r for r in ch_rows if r["video_id"] in vlm_set]
        others = [r for r in ch_rows if r["video_id"] not in vlm_set]
        others.sort(key=lambda r: r["cuts_per_min"], reverse=True)
        # Pick 7 spread evenly across pacing spectrum
        if len(others) >= 7:
            step = (len(others) - 1) / 6.0
            picked.extend(others[int(round(i * step))] for i in range(7))
        else:
            picked.extend(others)
        for r in picked:
            lines.append(
                f"- **`{r['video_id']}` — {r['title']}** "
                f"*(Intro: {r['intro_30s_wpm']} wpm, {r['intro_30s_cuts_per_min']} cuts/m)*: "
                f"{r['intro_30s_text']}"
            )
        lines.append("")

    # Section 4: Outro 25s Closers (6 per channel: 3 VLM + 3 others)
    lines.extend(["## 4. Outro Last-25-Second Closers (6 Videos per Channel)", ""])
    for ch in CHANNELS:
        lines.append(f"### {ch}")
        ch_rows = by_channel[ch]
        vlm_set = set(VLM_VIDEOS[ch])
        picked = [r for r in ch_rows if r["video_id"] in vlm_set]
        others = [r for r in ch_rows if r["video_id"] not in vlm_set][:3]
        picked.extend(others)
        for r in picked:
            dur = float(r["duration_s"])
            outro = get_transcript_window(conn, r["video_id"], max(0.0, dur - 25.0), dur)
            lines.append(f"- **`{r['video_id']}` — {r['title']}**: {outro or '(no speech in last 25s)'}")
        lines.append("")

    # Section 5: Timing-cue context around audio spikes & deadpan pauses for 9 VLM videos
    lines.extend(["## 5. Audio Spike & Deadpan Pause Context (9 Signature Videos)", ""])
    for ch in CHANNELS:
        lines.append(f"### {ch}")
        for vid in VLM_VIDEOS[ch]:
            v = next(r for r in by_channel[ch] if r["video_id"] == vid)
            lines.append(f"#### `{vid}` — {v['title']}")
            spikes = conn.execute(
                "SELECT start_s, value FROM events WHERE video_id = ? AND event_type = 'audio_spike' ORDER BY value DESC LIMIT 8",
                (vid,),
            ).fetchall()
            spikes = sorted(spikes, key=lambda x: x[0])
            lines.append("- **Top Audio Spikes:**")
            if not spikes:
                lines.append("  - *(none above threshold)*")
            for st, val in spikes:
                ctx = get_transcript_window(conn, vid, max(0.0, st - 4.0), st + 3.0)
                lines.append(f"  - `{fmt_mmss(st)}` ({val:.1f} dB): {ctx or '(non-speech SFX/scream)'}")

            pauses = conn.execute(
                "SELECT start_s, end_s, (end_s - start_s) AS dur FROM events "
                "WHERE video_id = ? AND event_type = 'silence' AND (end_s - start_s) BETWEEN 0.5 AND 3.0 "
                "ORDER BY dur DESC LIMIT 8",
                (vid,),
            ).fetchall()
            pauses = sorted(pauses, key=lambda x: x[0])
            lines.append("- **Top Deadpan / Comedic Pauses (0.5s–3.0s):**")
            if not pauses:
                lines.append("  - *(none in 0.5–3.0s range)*")
            for st, en, dur_p in pauses:
                before = get_transcript_window(conn, vid, max(0.0, st - 4.0), st)
                after = get_transcript_window(conn, vid, en, en + 3.0)
                lines.append(f"  - `{fmt_mmss(st)}–{fmt_mmss(en)}` ({dur_p:.2f}s): ...{before} **[PAUSE]** {after}...")
            lines.append("")

    # Section 6: Sponsor integration detection across all 107 videos
    lines.extend(["## 6. Sponsor Segue Patterns Across All 107 Videos", ""])
    for ch in CHANNELS:
        hits: list[str] = []
        for r in by_channel[ch]:
            vid = r["video_id"]
            dur = max(float(r["duration_s"]), 1.0)
            segs = conn.execute(
                "SELECT start_s, text FROM segments WHERE video_id = ? ORDER BY idx", (vid,)
            ).fetchall()
            found_for_vid = False
            for idx_s, (st, txt) in enumerate(segs):
                low = txt.lower()
                if any(kw in low for kw in SPONSOR_KEYWORDS):
                    pct = (st / dur) * 100.0
                    ctx = " ".join(s[1] for s in segs[max(0, idx_s - 1) : min(len(segs), idx_s + 3)])
                    hits.append(f"- `{vid}` @ `{fmt_mmss(st)}` ({pct:.0f}%): {ctx}")
                    found_for_vid = True
                    break
            if not found_for_vid:
                # Check bigram across adjacent lines
                full_segs = [(st, txt) for st, txt in segs]
                for idx_s in range(len(full_segs) - 1):
                    pair = (full_segs[idx_s][1] + " " + full_segs[idx_s + 1][1]).lower()
                    if any(kw in pair for kw in SPONSOR_KEYWORDS):
                        st = full_segs[idx_s][0]
                        pct = (st / dur) * 100.0
                        ctx = " ".join(s[1] for s in full_segs[max(0, idx_s - 1) : min(len(full_segs), idx_s + 3)])
                        hits.append(f"- `{vid}` @ `{fmt_mmss(st)}` ({pct:.0f}%): {ctx}")
                        break
        lines.append(f"### {ch} ({len(hits)} sponsor segments detected)")
        if hits:
            lines.extend(hits[:15])
        else:
            lines.append("- *(no sponsor keywords matched)*")
        lines.append("")

    return "\n".join(lines)


def fmt_item(item: Any) -> str:
    if isinstance(item, str):
        return item.strip()
    if isinstance(item, dict):
        ts = item.get("timestamp", "")
        prefix = f"[{ts}] " if ts else ""
        parts = [f"{v}" for k, v in item.items() if k != "timestamp" and v]
        return prefix + " — ".join(parts)
    return str(item)


def build_channel_vlm_digest(conn: sqlite3.Connection, channel: str) -> tuple[str, dict[str, int]]:
    conn.row_factory = sqlite3.Row
    lines: list[str] = [
        f"# Stage 3A VLM Visual & Timing Digest: {channel}",
        "",
    ]
    stats = {"sheets_total": 0, "parse_errors_raw": 0, "salvaged": 0, "unsalvaged": 0}

    for vid in VLM_VIDEOS[channel]:
        v_row = conn.execute("SELECT * FROM videos WHERE video_id = ?", (vid,)).fetchone()
        vlm_path = VLM_DIR / channel / f"{vid}_vlm.json"
        vlm_doc = json.loads(vlm_path.read_text(encoding="utf-8"))
        dur = float(v_row["duration_s"])

        lines.extend(
            [
                f"## `{vid}` — {v_row['title']}",
                f"- **Metrics:** {dur/60.0:.1f} min | {v_row['wpm']} WPM (intro 30s: {v_row['intro_30s_wpm']}) | "
                f"{v_row['cuts_per_min']} cuts/min (intro 30s: {v_row['intro_30s_cuts_per_min']}) | "
                f"median shot {v_row['median_shot_s']}s | {v_row['pauses_per_min']} pauses/m | {v_row['spikes_per_min']} spikes/m",
                f"- **Opening 45s transcript:** {get_transcript_window(conn, vid, 0.0, 45.0)}",
                f"- **Closing 30s transcript:** {get_transcript_window(conn, vid, max(0.0, dur - 30.0), dur)}",
                "",
            ]
        )

        for sheet in vlm_doc.get("sheets_analyzed", []):
            stats["sheets_total"] += 1
            raw_analysis = sheet.get("analysis", {})
            if raw_analysis.get("parse_error"):
                stats["parse_errors_raw"] += 1
            analysis, was_err = salvage_vlm_analysis(raw_analysis)
            if was_err:
                if "_raw_fallback" in analysis:
                    stats["unsalvaged"] += 1
                else:
                    stats["salvaged"] += 1

            s_num = sheet.get("sheet_index")
            w_str = f"{sheet.get('start_mmss')}–{sheet.get('end_mmss')}"
            lines.append(f"### Sheet {s_num} (`{w_str}`)")
            if "_raw_fallback" in analysis:
                lines.append(f"- **Raw fallback:** {analysis['_raw_fallback']}")
                lines.append("")
                continue

            if analysis.get("pacing_feel"):
                lines.append(f"- **Pacing:** {analysis['pacing_feel']}")

            field_labels = [
                ("visual_style_elements", "Visual style"),
                ("meme_or_broll_cutaways", "Cutaways/memes"),
                ("on_screen_text_overlays", "On-screen text"),
                ("visual_jokes_linked_to_transcript", "Visual jokes"),
                ("editing_timing_cues", "Timing cues"),
                ("music_or_sfx_inferred_cues", "Audio/SFX cues"),
            ]
            for key, label in field_labels:
                items = analysis.get(key)
                if not items:
                    continue
                if isinstance(items, list):
                    formatted = [fmt_item(x) for x in items if x]
                    if formatted:
                        lines.append(f"- **{label}:** " + " | ".join(formatted))
                else:
                    lines.append(f"- **{label}:** {items}")
            lines.append("")

    return "\n".join(lines), stats


def main() -> int:
    conn = sqlite3.connect(DB_PATH)
    patterns_md = build_corpus_patterns(conn)
    patterns_path = DATA_DIR / "corpus_patterns.md"
    patterns_path.write_text(patterns_md, encoding="utf-8")
    print(f"Wrote {patterns_path} ({patterns_path.stat().st_size:,} bytes)")

    slugs = {
        "Benjamin": "benjamin",
        "Dani": "dani",
        "Michael-Reeves": "michael_reeves",
    }
    for ch in CHANNELS:
        digest_md, st = build_channel_vlm_digest(conn, ch)
        out_p = DATA_DIR / f"vlm_digest_{slugs[ch]}.md"
        out_p.write_text(digest_md, encoding="utf-8")
        print(
            f"Wrote {out_p} ({out_p.stat().st_size:,} bytes) | "
            f"sheets={st['sheets_total']}, raw_parse_err={st['parse_errors_raw']}, "
            f"salvaged={st['salvaged']}, unsalvaged={st['unsalvaged']}"
        )

    conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
