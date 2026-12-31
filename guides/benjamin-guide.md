# Benjamin — Reverse-Engineered YouTube Playbook

> **Corpus analyzed:** 34 videos (0.9–18.1 min) in `corpus.db` + 45 timestamped VLM contact sheets across `1UY0uS6Z6oE` (*The Most Violent Wallstreetbets Losses*), `AyJdUFeYHYs` (*Sources of Uncorrelated Returns*), and `lUv27513cfU` (*Unemployed Guy Explains Option Trading in 5 Levels of Complexity*).

---

## 1. Quantitative Signature (34-Video Benchmarks)

| Metric | Benjamin Median | Benjamin Mean / Range | How to Target It |
|---|---:|---:|---|
| Video duration | **11.36 min** | 0.9–18.1 min | Sweet spot: **10–16 min** |
| Speech pace (WPM) | **184.95 WPM** | mean 183.36 (up to 207.8) | Fast, clipped essay delivery; zero rambling |
| Intro 30s WPM | **197.00 WPM** | mean 188.12 (peaks 236.0) | Hit top verbal speed in seconds 0–30 |
| Cuts / min | **12.04** | range 0.6–20.7 | ~1 visual beat every **3.5–5.0s** |
| Intro 30s cuts / min | **12.00** | mean 12.82 (up to 28.0) | Rapid visual punchline every 2–4s |
| Pacing curve (1st → 2nd half) | **11.47 → 11.36 cuts/m** | Steady all the way through | Never let mid-video explanations go static |
| Shot length (p10 / median / p90) | **1.27s / 3.75s / 9.85s** | Tight ceiling | Cut away from any chart/slide before 10s |
| Silence % | **1.96%** | mean 2.95% | Strip almost all natural breaths |
| Pauses / min (>=0.35s) | **1.81** | mean 2.66 | Save 0.7s–2.4s silences strictly for deadpan jokes |
| Audio spikes / min | **0.12** | mean 0.59 (hits 3.3–4.78) | Calm narration + sudden sarcastic SFX/voice pops |
| Dynamic range | **9.82 dB** | mean 9.74 dB | Controlled, dry, even voiceover mix |

---

## 2. Ideation & Title Archetypes

Benjamin turns dry, intimidating quantitative/financial topics into dark comedy by **inverting status**: he talks like a WallStreetBets degenerate while demonstrating institutional-grade understanding of volatility, hedging, and market structure.

### Proven Title Formulas (from all 34 titles)
1. **Extreme Failure / Schadenfreude**
   - *The Most Violent Wallstreetbets Losses* (`1UY0uS6Z6oE`, 11.9m)
   - *the worst trading algorithm ever created* (`IQ8Giwy8qmE`, 17.6m)
   - *Investing Backtests That Make Me Sad* (`jm55pm_ZIdI`, 9.0m)
2. **Status-Inverting / Format-Spoof Explainer**
   - *Unemployed Guy Explains Option Trading in 5 Levels of Complexity* (`lUv27513cfU`, 17.0m)
   - *This Stock Analysis Costs $100,000* (`DEA2sCE2CJs`, 11.9m)
   - *3 REAL Ways to Turn 1k Into 100k in the Stock Market* (`CWXvIwv3pg4`, 15.5m)
3. **Debunking / Stress-Testing Internet Myths**
   - *Testing Awful TikTok Investment Strategies* (`iFBoOGMjxI0`, 11.5m)
   - *Testing the Biggest TikTok Daytrader's Course* (`CSz67F0ZS0w`, 12.0m)
   - *Beat the Market with Scary Youtube Finance Thumbnails* (`v3NUSNQafYM`, 10.7m)
4. **Absurdist True Lore / Case Study**
   - *Secretly digging a $300,000,000 hole for 3 milliseconds because stonks* (`DgqkaEIcPOk`, 8.8m)
   - *How Martin Shkreli Became a Wallstreetbets Legend* (`80BXR4zX2EE`, 16.9m)
   - *The Barclays Trading Strategy that Outperforms the Market* (`8pYgz4YlQnE`, 9.5m)

---

## 3. Hook Formulas (0:00–0:45)

Benjamin almost **never** opens with `"Today we're going to learn about..."`. He uses three distinct cold opens:

1. **The Mythic / Historical Parody (`AyJdUFeYHYs` 00:00–00:45)**
   - Opens with cosmic scale and fake misattributed quotes over stock charts, galaxies, and Gandhi/Shakespeare/Confucius portraits:
   - *"55.2 billion quarters ago God created the S&P 500 and then said 'maybe I'll create a universe too'... 'be the change you wish to see in equity prices' — Gandhi. 'there is nothing either good or bad, but using the word AI on your earnings call will definitely make things good' — William Shakespeare."*
2. **Hyper-Specific Relatable Embarrassment → Perspective Pivot (`1UY0uS6Z6oE` 00:08–00:45)**
   - Lists painfully specific everyday failures before zooming out to catastrophic financial losses:
   - *"You pushed on a pull handle for way too long in front of six people to the point where someone actually stopped what they were doing so they could come over and try to help you... [black screen pause at 00:31] ...sometimes all it takes is a little perspective."*
3. **Anti-Authority Format Spoof (`lUv27513cfU` 00:00–00:35)**
   - Immediately discredits himself while introducing a prestigious format (WIRED's *5 Levels*):
   - *"Hi, my name is Ben. I'm an unemployed financial professional on YouTube with zero certification, training, or formal education. That's why today I've been asked to explain option trading to you in five levels of increasing complexity... also I decided to do some picture book drawings because I'm better at reading. Yeah, for the child level only... because I have no friends."*

---

## 4. Faceless 3-Layer Visual Grammar

Because Benjamin is faceless, **visual rhythm replaces facial expression**. His VLM-verified visual palette mixes three distinct layers every 3–5 seconds:

1. **Layer A — Minimalist Stick-Figure Avatars & Meme Props**
   - White/dark-grid stick figures with recognizable props: cowboy hats, rainbow clown wigs, alien & Bigfoot heads (`AyJdUFeYHYs` 06:56 `"pure arbitrage is like a UFO... think aliens, Bigfoot"`), worried vs. ecstatic stick traders (`lUv27513cfU` 04:22, 08:16).
   - Used as recurring visual shorthand for archetypes (`The HFT Quant`, `The Discretionary Trader`, `The Value Investor` at `AyJdUFeYHYs` 05:55–06:03).
2. **Layer B — Annotated Dark-Mode UI, Charts & Real Documents**
   - Never shows a naked stock chart without comedic annotation: Robinhood equity curve annotated with phases `"Experimentation"` → `"Blue Chip Stocks"` → `"*Enables Options*"` → `"Volatility Exposure Therapy"` (`1UY0uS6Z6oE` 03:24–04:07, 06:18).
   - Real primary artifacts read deadpan on screen: Investopedia pages (`1UY0uS6Z6oE` 07:42), academic PDFs (*Hedging Pressure and Commodity Option Pricing* at `lUv27513cfU` 13:12–14:27), real Reddit comments (`"hmm let me spend $90k on options expiring.... Tomorrow sounds good"` at `1UY0uS6Z6oE` 07:12), and the actual **Fidelity "are you still alive" wellness letter** (`1UY0uS6Z6oE` 08:14–09:02) labeled `*Actual letter from Fidelity` / `Certified Loss Pen`.
3. **Layer C — Ironic Stock Footage & Absurdist Cutaways**
   - High-contrast stock B-roll that takes a metaphor literally or pushes it to absurdity:
     - Pouring gasoline / burning cash (`1UY0uS6Z6oE` 01:47–01:49: *"Like, that would take longer"*).
     - White van reading `"Need Child for Video. Have Candy."` when explaining why he has no child to teach Level 1 (`lUv27513cfU` 01:21).
     - Pregnant woman holding a wine glass (`"No, it doesn't affect my baby..."` at `lUv27513cfU` 04:25) to mock market rationality.
     - Ornamental gourds floating in outer space + man drinking from bottle (`lUv27513cfU` 13:26–14:09).
     - Clown sitting at a trading desk (`lUv27513cfU` 16:45).

---

## 5. Comedy & Writing Mechanics

- **Self-Implicating Expertise:** Always lump yourself in with the degenerates (`"as a risk-taking retail degenerate"`, `"this is why alcohol is such a good tool to use while investing"`), then immediately drop accurate math (Black-Scholes intuition, implied vs. realized volatility `IV / sqrt(252) ≈ IV / 16` at `lUv27513cfU` 11:23–11:48, hedging pressure in commodity options).
- **Literal Wordplay Puns:** `AyJdUFeYHYs` 04:32 (*"if you knew Coke stock was going to outperform Pepsi, you could buy some coke, then buy Coca-Cola stock... if it doesn't work out you have all of this coke to make you feel better"*).
- **The Escalating Rule-of-Three List:** Two normal items followed by one deranged personal admission, punctuated by silence (`lUv27513cfU` 13:59–14:06: *"I've got other problems to worry about like [1.45s PAUSE] um [2.45s PAUSE] diseases and aphids and the half bottle of wild turkey I've been downing"*).
- **Dry Understatement:** Calling catastrophic blowups *"volatility exposure therapy"* or a Fidelity suicide-prevention check-in letter a *"Certified Loss Pen / nice conversation starter to hang over the fireplace"*.

---

## 6. Audio & Editing Timing Cues

- **Baseline Flow:** Keep narration at **180–200 WPM** on a tight grid background (`dark theme + subtle blue/green grid + faint background instrumental`).
- **Hard Cut to Black Screen (`0.5s–2.0s`):** Drop audio/music completely on a punchline or rhetorical turn (`1UY0uS6Z6oE` 00:31, 04:43) to reset viewer attention before the next act.
- **Deadpan Pause Windows (`0.7s–2.45s`):**
  - *Before a cynical reveal:* `1UY0uS6Z6oE` 10:23–10:26 (`"Love to see it. So, [0.55s] [sighs] [0.55s] what was the thought process here?"`).
  - *Before a flat-out absurd premise:* `AyJdUFeYHYs` 04:36 (`"other more plausible theories out there like [0.65s PAUSE] the Earth being flat"`).
  - *After a sarcastic math claim:* `lUv27513cfU` 04:06 (`"...subtract infinity, this will get you your Robinhood portfolio value P [1.30s PAUSE]"`).
- **Audio Spikes (`-7.5 to -12.3 dB`):** Used sparingly (`0.12–3.3/min`) for brief comedic skit voices (`AyJdUFeYHYs` 02:50 police chase bit `"I got to run for it, no!"` at `-7.5 dB`) or sudden music drops (`lUv27513cfU` 01:01 `"you lose all your f***ing money"` → sudden upbeat kid-level music).

---

## 7. Sponsor & Outro Blueprint

- **Sponsor Integration (Two Proven Slots):**
  1. **1% Cold-Open Brutal Honesty (`1UY0uS6Z6oE`, `KgH4rDtxqHg`):** Put a 12-second disclosure right at `00:00`: *"This video was made in partnership with The Daily Upside... I said I'd take a look at it because I wanted to get paid. Now, I actually read this religiously. Visit the link in the description."*
  2. **45–65% Mid-Roll Irony Pivot (`CWXvIwv3pg4` 45%, `lUv27513cfU` 63%, `1UY0uS6Z6oE` 45%):** Bridge directly out of pain (`"I always want to try to give you something free if possible"` + `$100 bill` + `30 Days Free` red arrow) and snap back with a meta joke (`"Now, back to your regularly scheduled financial losses"`).
- **Outro Ritual (No Subscribe Begging):**
  - Never beg for likes/subscribes. End on a **20-second existential/cynical twist** as uplifting/melancholic music swells (`1UY0uS6Z6oE`: *"Create a solid exit plan... Or just buy index funds and actually make money. But where's the fun in that?"* | `lUv27513cfU`: *"existence is but a blip in the geologic time scales of infinity... so why not spend the precious moments you have sitting at a computer making money for the sake of making money. That's the path I chose and I turned out great."*).

---

## 8. Pre-Production & Edit Checklist

- [ ] Does the title either promise schadenfreude, invert status (`Unemployed Guy Explains...`), or stress-test a dumb internet claim?
- [ ] Does 0:00–0:30 avoid `"In this video I'll explain..."` and instead hit ~195 WPM with a parody, embarrassment, or spoof?
- [ ] Is there at least one visual change (stick figure, annotated UI, real screenshot, or ironic stock B-roll) every **3.5–4.5 seconds**?
- [ ] Are all charts/documents annotated with comedic labels instead of raw screenshots?
- [ ] Are deadpan pauses (`0.7s–2.4s`) placed right before cynical turns or absurd list items?
- [ ] Does the ending land an existential punchline with zero begging?
