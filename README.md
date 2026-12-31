# YouTube Style Analyzer

Multi-stage offline + VLM pipeline for reverse-engineering viral YouTube editing, pacing, audio dynamics, and visual-verbal storytelling patterns across creator corpora.

## Pipeline Overview

1. **Stage 1 (`scripts/stage1_extract.py`):** Extracts cut cadence, shot lengths, WPM speech pace, silence ratios, audio spikes, and dynamic range from local videos and SRTs.
2. **Stage 2 (`scripts/stage2_prepare_sheets.py`):** Generates contact sheets for multimodal vision-language model (VLM) review.
3. **Colab VLM Pass (`colab/yt_vlm_analyzer.ipynb`):** Runs structured VLM annotation across contact sheets.
4. **Stage 3 (`scripts/stage3_aggregate.py`):** Aggregates channel statistics into creator guides (`guides/`) and a reusable AI storytelling skill (`skills/yt-viral-storyteller/`).

## Included Artifacts

- `guides/` — Comparative style guides across 107 analyzed videos (Benjamin, Dani, Michael Reeves).
- `data/*.md` & `data/corpus_summary.json` — Aggregated stats and VLM pattern digests.
- `skills/yt-viral-storyteller/` — Packaged storytelling reference skill.
- Raw videos, contact-sheet ZIPs, SQLite DBs, and transcripts are excluded via `.gitignore`.
