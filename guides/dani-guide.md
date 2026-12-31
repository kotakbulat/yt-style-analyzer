# Dani — Reverse-Engineered YouTube Playbook

> **Corpus analyzed:** 30 videos (6.9–21.1 min) in `corpus.db` + 66 timestamped VLM contact sheets across `K0X5A6aURms` (*I Made Among Us, but it's 3D*), `qPly1M-JEqc` (*Adding a Dragon Boss to my Game Because Steam is Mad at me*), and `iP_F_k2rtpg` (*Adding a Giant Crab to my Game So Netflix doesn't Sue me*).

---

## 1. Quantitative Signature (30-Video Benchmarks)

| Metric | Dani Median | Dani Mean / Range | How to Target It |
|---|---:|---:|---|
| Video duration | **12.29 min** | 6.9–21.1 min | Sweet spot: **10–14 min** |
| Speech pace (WPM) | **171.50 WPM** | mean 169.05 (134–196) | Conversational, leaves room for SFX & screams |
| Intro 30s WPM | **162.00 WPM** | mean 151.40 | Short punchy lines + montage clips |
| Cuts / min | **11.32** | hits **15.6–20.2** on top hits | Target **15–20 cuts/min** on modern devlogs |
| Intro 30s cuts / min | **16.00** | mean 17.80 (**hits 28–50!**) | **Highest intro cut velocity of all 3 creators** |
| Pacing curve (1st → 2nd half) | **12.54 → 9.82 cuts/m** | Front-loaded! | Hyper-fast hook & build → longer chaotic playtest |
| Shot length (p10 / median / p90) | **0.75s / 3.00s / 12.71s** | Hits **1.75–2.25s** median | Rapid 0.5–0.8s meme flashes + 2s base rhythm |
| Silence % | **2.29%** | mean 2.83% | Tightly edited with sharp reaction beats |
| Pauses / min (>=0.35s) | **2.31** | mean 2.62 | Beat-drop pauses right before reveals (`1.0–1.95s`) |
| Audio spikes / min | **1.58** | hits **2.98–3.89/min** | **12x more spikes** than Benjamin/Michael! |
| Dynamic range | **11.66 dB** | Highest of all 3 channels | Whisper/deadpan → screaming/bass-boost hits |

---

## 2. Ideation & Title Archetypes

Dani's genius is **turning mundane coding/game-dev labor into an urgent comedy heist** driven by external pressure (haters, Steam, Netflix, impossible clocks, or viral games).

### Proven Title Formulas (from all 30 titles)
1. **Spite / "Prove Them Wrong" Dare**
   - *He said I Couldn't Make a 3D Game... So I Made One!* (`rb0EhmyQ0aM`)
   - *He said I Couldn't Make a Multiplayer Survival Game... So I Made One!* (`GWc7QppCPHM`)
   - *He said I Couldn't Make a VR Game... So I Bought a VR Headset and Made One!* (`nR9UfOueJPU`)
2. **Viral Trend + Escalated Twist**
   - *I Made Among Us, but it's 3D* (`K0X5A6aURms`, 15.9m)
   - *I Made Squid Game, But it's a Multiplayer Game* (`_ze26M_Fm6g`, 14.2m)
   - *I Made Fall Guys in 1 Week... and Tricked Them to Think it's Real!* (`vXQpgq1aVoU`)
3. **Fake Escalating Threat / Legal Paranoia**
   - *Adding a Dragon Boss to my Game Because Steam is Mad at me* (`qPly1M-JEqc`, 10.4m)
   - *Adding a Giant Crab to my Game So Netflix doesn't Sue me* (`iP_F_k2rtpg`, 13.0m)
4. **Absurd Constraint / Hardware Gimmick**
   - *I Made a Game Controlled by A Banana* (`vq3NyBt__PE`)
   - *Making a Game in 30 Minutes* (`vrrR_8USmns`) / *ONE HOUR* (`EGBvvlgbJVM`) / *Only Have 3 Days* (`S7Dl6ATRK2M`)

---

## 3. Hook Formulas (0:00–0:35 — 28 to 50 Cuts/Min!)

Dani's first 30 seconds are engineered like a trailer on 1.5x speed: **confident understatement → instant reality explosion → rapid-fire reaction montage**:

1. **The Understatement → Explosion Hook (`qPly1M-JEqc` 00:00–00:25, 50 cuts/min!)**
   - Starts quiet over Unity/Steam UI: *"Recently I made and released my first Steam game, Muck... it's fine since nobody's going to play it anyway."*
   - **00:09–00:25:** Smash-cut to `3,588,969 downloads` on Steam dashboard → rapid 0.5–1.5s barrage of top Twitch streamers screaming `"MUCK!"` (`-2.5 to -5.1 dB` audio spikes) → cuts back to Dani claiming *"Steam has sent a hitman to take me out."*
2. **The Counter-Reality Hook (`iP_F_k2rtpg` 00:00–00:31, 28 cuts/min)**
   - Shows `Downloads: 0` → `Downloads: 105` → Dani yelling *"stop, stop"* → **1.80s pause** → *"oh no, within a week it had 50,000 concurrent players, first place on Steam, all over the news."*
3. **The Trend Mashup Hook (`K0X5A6aURms` 00:00–00:45, 36 cuts/min)**
   - Opens with rapid-fire streamer clips chanting `"Among Us"`, cuts to literal stock photo of a rock (`"if you're living under a rock"`), gives a 10-second rule summary, then drops the twist: *"since I made Fall Guys recently, I'm gonna take a break... nope, we're making Among Us in 3D."*

---

## 4. The 60–90 Second Devlog Micro-Loop

Dani never teaches a long linear coding tutorial. Every feature in the middle 8 minutes runs through the **exact same 5-step comedy loop**:

1. **Overconfident Claim:** *"Really simple game right, so this should be a walk in the park."* (`K0X5A6aURms` 06:15)
2. **Immediate Self-Own + Beat Pause:** `[1.15s PAUSE]` → `"I was wrong, I haven't slept in 3 days"` + on-screen label `i am an idiot` → `i am an idiot (again)` (`07:54`) or `"old virgin code"` → `"new chad code"` (`iP_F_k2rtpg` 00:58–01:25).
3. **Hyper-Compressed Build Montage:** 10–25 seconds showing Blender modeling / Unity particle systems (`"using Unity's particle system"` running gag) / code snippets, summarized as `"from this [1.95s PAUSE] to uh to this"` (`K0X5A6aURms` 07:19).
4. **Skit / External Escalation:** Fake emails to Steam support (`"Hi Jeremy"` → `"Constant"` → `"Best regards, Andrew"` across both `qPly1M-JEqc` 06:04 & `iP_F_k2rtpg` 06:43), `"END RACISM"` cardboard sign + mock president at podium (`iP_F_k2rtpg` 03:42–03:51), or kidnapping/coercing composer Evan King / Context Sensitive for music (`qPly1M-JEqc` 07:52).
5. **Chaotic Multiplayer Payoff:** Friends or public lobby screaming in Discord as the new boss/feature breaks everything (`qPly1M-JEqc` 04:17–04:30 `"-4.8 dB"` spikes, `K0X5A6aURms` 12:03–15:05 `"-1.8 to -2.3 dB"` screams).

---

## 5. Visual, Meme & Running-Lore System

- **Camera & Framing:** Green-screen Dani (hoodie/tracksuit + boom mic) punched in with sudden zoom-ins for emotional outbursts, layered directly over Blender, Unity, Steamworks, VS Code, or Discord grid calls.
- **0.5–1.0s Flash Memes:** `SCUFFED EDITION`, `DEAD BODY REPORTED`, Spongebob `"4 days later"` cards, `"You can't just..." / "difficulty curve go brrr"`, sad/happy blue-cat memes (`qPly1M-JEqc` 08:03–08:16), `"100% legit"` Steam charts, `BASS BOOSTED` distortion.
- **Recurring Inside-Joke Lore (Builds Parasocial Retention):**
  - **Milk & Bones:** `"Always drink your milk for big and healthy bones"` (`K0X5A6aURms` 03:39).
  - **THICC:** Calling 3D boat/crab models `"looking kind of THICC"` (`qPly1M-JEqc` 03:36).
  - **Karlson Mid-Roll Bait:** Any time a fan or script asks `"what is Karlson?"`, distort the audio/visuals and blast `"OH YOU DON'T KNOW WHAT KARLSON IS?!"` + *"smash wishlist now gamers"* (`qPly1M-JEqc` 02:58, 07:30, 10:24).
  - **Unity's Particle System / Dani-doesn't-know-3D-art:** *"looks like a seal"* instead of a wolf (`qPly1M-JEqc` 02:05).
  - **Billion-Dollar Buyout Joke:** *"Microsoft, if you want to buy Muck/Crab Game for $2B / $50B, I'm all ears."*

---

## 6. Audio & Editing Timing Cues

- **Peak-Heavy Dynamic Mix (`11.66 dB` dynamic range, `1.58–3.89 spikes/min`):**
  - Use **loudness spikes (`-1.8 to -6.0 dB`)** on:
    1. Streamer/friend scream reactions (`K0X5A6aURms` 12:03 `-2.3 dB`, 14:21 `-1.8 dB`).
    2. Boss spawn chaos (`qPly1M-JEqc` 01:52 `-5.6 dB`, 04:17 `-4.8 dB`).
    3. Cursed SFX tests (`qPly1M-JEqc` 02:29 `-3.5 dB` wolf sound test → immediately abandons idea).
- **Beat-Drop Silence Pauses (`0.85s–2.25s`):**
  - Cut background music abruptly right before a punchline or before/after transition:
    - `K0X5A6aURms` 06:15 (`"walk in the park [1.15s PAUSE] i was wrong"`).
    - `K0X5A6aURms` 07:19 (`"from this [1.95s PAUSE] to uh to this"`).
    - `iP_F_k2rtpg` 00:29 (`"stop stop [1.80s PAUSE] oh no, 50,000 players"`).
- **Pacing Shift Rule:** Keep first half dense (**12.5–19+ cuts/min**) while building; let second half breathe slightly (**9.8 cuts/min**) during uninterrupted multiplayer chaos so jokes land naturally.

---

## 7. Sponsor & Outro Ritual

- **CTA / Self-Promo Placement (75–92%):** Instead of third-party mid-rolls in most hit devlogs, Dani plugs his **own free game download / Karlson Steam wishlist** after the climax (`qPly1M-JEqc` 92%, `GWc7QppCPHM` 85%, `K0X5A6aURms` 56% *"because of legal reasons I cannot release this game"*).
- **Outro Mantra + Fake Analytics + Post-Outro Stinger:**
  1. Fake subscriber stat guilt-trip (`"actually only 0% are subscribed, smash subscribe or I smash you"`).
  2. Mantra (`"As always, drink your milk, hit Billy, and don't beat your will"`).
  3. **5–15s Absurdist Stinger:** Ends on a green-screen gag (`K0X5A6aURms` 15:34–15:55 `"turning into bean in 3, 2, 1, bean"`) or cutoff Karlson jumpscare (`qPly1M-JEqc` 10:22).

---

## 8. Pre-Production & Edit Checklist

- [ ] Does the title carry spite (`He said I couldn't...`), viral IP + twist (`X, but it's 3D`), or fake legal/platform panic?
- [ ] Does 0:00–0:30 hit **25+ cuts/min** with an understatement instantly shattered by reality/reactions?
- [ ] Is every coding/technical step compressed into a **60–90s Claim → Fail → Build → Chaos** loop?
- [ ] Are there `1.5–3.5` intentional audio spikes/min (screams, cursed SFX, bass-boost jokes) paired with `1.0–1.9s` music-drop pauses before reveals?
- [ ] Did you weave in at least 2 running lore callbacks and a 5–10s post-outro stinger?
