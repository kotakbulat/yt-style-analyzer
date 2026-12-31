---
name: yt-viral-storyteller
description: >-
  Generate YouTube video ideas, cold-open hooks, scripts, comedic beats, visual/meme
  layering plans, and timecoded audio/editing cue sheets modeled on Benjamin, Dani,
  Michael Reeves, or custom hybrids. Use when the user asks to brainstorm viral YouTube
  concepts, write a script or hook, plan editing/SFX/pause timing cues, or adapt a
  topic into any of these three creator styles.
---

# YouTube Viral Storyteller (`Benjamin` × `Dani` × `Michael Reeves`)

Data-backed creative workflow reverse-engineered from 107 videos (`34` Benjamin, `30` Dani, `43` Michael Reeves) and 155 VLM-analyzed contact sheets.

## Progressive Disclosure — Load Only What You Need

Before drafting, check which style the user requested and read **only** the matching reference card(s):
- **Benjamin** (faceless finance/tech essays, deadpan satire, 3-layer collage): [benjamin.md](./references/benjamin.md)
- **Dani** (hyper-cut devlogs, spite/challenge arcs, loud SFX & flash memes): [dani.md](./references/dani.md)
- **Michael Reeves** (petty robotics/software experiments, 4-act real-world friction, awkward silences): [michael-reeves.md](./references/michael-reeves.md)
- **Hybrids, shared mechanics, or timing cue dictionary** (always read for blends or full cue sheets): [cross-channel-and-timing.md](./references/cross-channel-and-timing.md)

## Workflow

### Step 1: Lock Mode, Blend Ratio & Ideation Premise
1. Identify the target style (`benjamin`, `dani`, `michael-reeves`, or explicit blend like `60% Benjamin + 40% Michael Reeves`).
2. Stress-test the concept against the **Chaos-Meets-Competence Rule**:
   - **Competence core:** What genuine technical/analytical skill anchors the video?
   - **Low-status persona:** How does the narrator stay self-deprecating (`"unemployed"`, `"idiot"`, `"30 hours of spaghetti code"`)?
   - **Visual contradiction:** What absurd visual will contradict the calmest/cockiest spoken line?
3. Generate **3 title options** using the chosen creator's proven archetypes + a concrete thumbnail layout.

### Step 2: Draft the 0:00–0:30 Cold-Open Hook
- **Never** open with `"Hey guys, welcome back"` or `"Today we're going to learn about..."`.
- Enforce the creator's measured intro targets:
  - **Benjamin:** `~197 WPM`, `12+ cuts/min` — mythic parody, hyper-specific embarrassment, or format spoof.
  - **Dani:** `~162 WPM`, `28–50 cuts/min` — confident understatement instantly shattered by reality/scream montage.
  - **Michael Reeves:** `~182–210 WPM`, `10–24 cuts/min` — deadpan mockumentary fakeout OR hostile comment roast + stark title card.

### Step 3: Build the Escalating Beat Sheet & Script
- **Benjamin:** Thesis → Escalating Case Studies / Backtests → Existential Closer (zero sub-begging; `185 WPM`, steady `12 cuts/min`).
- **Dani:** 60–90s `Overconfident Claim → Instant Self-Own → Compressed Build → Chaotic Playtest` micro-loops (`15–20 cuts/min` first half → `10 cuts/min` second half).
- **Michael Reeves:** 4-Act Arc: `Skit/Hostility → Compressed Build → Real-World Social Friction (public/experts) → Absurd Resolution` (`175–210 WPM`, cuts escalate toward Act 3/4).
- Include **sponsor placement** matching the creator: Benjamin (`1%` blunt cold-open or `45–65%` irony pivot), Dani (`75–92%` self-promo/CTA), Michael (`85–92%` adversarial anti-ad skit).

### Step 4: Produce the Timecoded Visual, Audio & Editing Cue Sheet
For scripts or scenes, output a 4-column production table using exact cue syntax from [cross-channel-and-timing.md](./references/cross-channel-and-timing.md):

| Timecode | Spoken Line (VO / Cam) | Visual / Meme / UI Layer | Cut / Pause / SFX / Music Cue |
|---|---|---|---|
| `00:00` | *"..."* | `[LAYER]` exact visual/text overlay | `[HARD CUT]` / `[PAUSE 1.4s]` / `[SPIKE -4dB]` |

### Step 5: Quantitative Style Self-Check
Before delivering, verify the output hits every target for the chosen style:
- [ ] **No dead air:** Every pause > `0.4s` has an explicit comedic purpose (`0.7–2.4s` deadpan silence or beat-drop).
- [ ] **Annotated UI, never raw:** Any chart, code editor, or screenshot includes a comedic label/highlight.
- [ ] **Visual-verbal contradiction:** At least 1 ironic visual flip per 45–60 seconds.
- [ ] **Correct pacing & climax placement:** Intro cut velocity, mid-video pacing shift, sponsor slot, and outro ritual match the selected creator card.
