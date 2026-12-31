# Viral YouTube Reverse-Engineering Guide: Benjamin × Dani × Michael Reeves

> **Evidence base:** 107 offline `.mp4` + `.srt` videos (`34` Benjamin, `30` Dani, `43` Michael Reeves) analyzed via `ffprobe`, `ffmpeg` scene detection, `numpy` audio envelope analysis, and `155` timestamped contact sheets (`1,810` keyframes) evaluated by `Qwen2.5-VL-7B-Instruct`.
>
> **Deep-Dive Creator Playbooks:**
> - [Benjamin Playbook](file:///C:/Users/MyNameisJack2261/proj/2-ai-workplace/10-antigravity/yt-style-analyzer/guides/benjamin-guide.md)
> - [Dani Playbook](file:///C:/Users/MyNameisJack2261/proj/2-ai-workplace/10-antigravity/yt-style-analyzer/guides/dani-guide.md)
> - [Michael Reeves Playbook](file:///C:/Users/MyNameisJack2261/proj/2-ai-workplace/10-antigravity/yt-style-analyzer/guides/michael-reeves-guide.md)
> - **Antigravity Skill:** `yt-viral-storyteller` (installed globally in `0-skills/0-installed/yt-viral-storyteller/`)

---

## 1. The 107-Video Quantitative Benchmark Table

| Metric (Median / Mean) | Benjamin (34) | Dani (30) | Michael Reeves (43) |
|---|---:|---:|---:|
| **Duration** | 11.36m *(0.9–18.1)* | 12.29m *(6.9–21.1)* | 10.26m *(3.8–17.5)* |
| **Speech pace (WPM)** | **184.95** *(mean 183.36)* | 171.50 *(mean 169.05)* | 175.00 *(modern hits 201–215)* |
| **Intro 30s WPM** | **197.00** *(peaks 236)* | 162.00 *(mean 151.40)* | 182.00 *(modern hits 190–262)* |
| **Cuts / min** | **12.04** *(0.6–20.7)* | 11.32 *(hits 15.6–20.2)* | 7.96 *(modern hits 17.5–22.5)* |
| **Intro 30s cuts / min** | 12.00 *(mean 12.82)* | **16.00** *(hits **28–50**!)* | 10.00 *(modern hits 24–28)* |
| **1st-half → 2nd-half cuts/min** | 11.47 → 11.36 *(steady)* | **12.54 → 9.82** *(front-loaded)* | **7.44 → 8.27** *(escalates)* |
| **Shot length (p10 / med / p90)** | 1.27s / 3.75s / **9.85s** | **0.75s** / **3.00s** / 12.71s | 0.93s / 3.75s / 16.58s |
| **Silence %** | 1.96% | 2.29% | **1.78%** |
| **Pauses / min (>=0.35s)** | 1.81 | **2.31** | 1.98 |
| **Audio spikes / min** | 0.12 *(mean 0.59)* | **1.58** *(hits 2.98–3.89)* | 0.14 *(roasts hit 7.85)* |
| **Dynamic range** | 9.82 dB | **11.66 dB** | 10.61 dB |

---

## 2. The Shared "Chaos-Meets-Competence" Viral Engine

Despite covering finance, indie game dev, and hardware robotics, all three creators run on the exact same four psychological pillars:

1. **High-Skill Core + Low-Status Persona:** Show real competence (institutional options/arbitrage math, solo 3D multiplayer networking, CV + Raspberry Pi robotics) while insisting you are an incompetent idiot (`"unemployed financial professional"`, `"i am an idiot (again)"`, `"30 hours of spaghetti code"`). Viewers stay for the impressive build and share for the humility.
2. **Zero Dead Air (~2% Silence):** Almost all natural breathing gaps are edited out. Every remaining `0.5s–2.4s` silence is a deliberate **comedic weapon** (setup → deadpan silence → visual contradiction or awkward human reaction).
3. **Visual-Verbal Contradiction Engine:** Never just illustrate what you're saying; show the ironic opposite or literal extreme (`"nobody's going to play it"` → `3,588,969 downloads`; `"our trading algorithm"` → goldfish tank on a Bloomberg-style chart; `"investing is fun"` → clown sitting at a trading desk).
4. **Escalating 10–15 Min Narrative Arc:** Hook immediately in 0–15s, lock the absurd premise by 0:45, escalate stakes every 60–120s, and subvert normal YouTube sponsor & outro clichés.

---

## 3. Side-by-Side Creator Comparison Matrix

| Dimension | Benjamin | Dani | Michael Reeves |
|---|---|---|---|
| **Core Premise** | Finance & degenerate gambling lore | Spite/trend solo game-dev chaos | Weaponized petty robotics & software |
| **Title Archetype** | Extreme loss / status-inverted explainer | `"He said I couldn't..."` / fake legal panic | Hostile appliance / absurd high-stakes bet |
| **0:00–0:30 Hook** | Mythic parody or hyper-specific embarrassment | Understatement shattered by scream montage | Mockumentary skit fakeout or comment roast |
| **Body Structure** | Thesis → Escalating Case Studies → Nihilistic Moral | 60–90s `Claim → Fail → Build → Playtest` loops | 4-Act: Skit → Build → **Real-World Friction** → Resolution |
| **Visual Grammar** | Faceless 3-layer collage (stick figures + annotated UI + ironic B-roll) | Green-screen reaction zooms + Unity/Blender + 0.5s flash memes | Garage hardware verité + code-mocking captions + reaction cuts |
| **Signature Timing Cue** | Hard cut to black screen + deadpan 0.7–2.4s pause before absurd lists | `-1.8 to -5.6 dB` scream/SFX spikes + `1.1–1.9s` music-drop reveal pauses | `1.4–2.4s` unedited awkward human silences + sudden rage bursts |
| **Sponsor Placement** | **1%** blunt cold-open OR **45–65%** irony pivot | **75–92%** self-promo (free game / Karlson) | **85–92%** adversarial anti-ad skit |
| **Outro Ritual** | Existential/cynical punchline, zero sub-begging | Fake subscriber stats + mantra + post-outro stinger | Smooth sponsor pivot or candid post-credits stinger |

---

## 4. Three Hybrid Style Recipes

1. **Recipe A — "Benjamin × Michael Reeves" (Faceless Technical Roast / Quant Experiment)**
   - **Use for:** Coding/AI experiments, finance/crypto backtests, dataset/scraper experiments without needing heavy on-camera skits.
   - **Formula:** Michael's petty, absurd experimental premise + Benjamin's 185 WPM faceless 3-layer collage (stick figures, annotated UI, ironic stock footage) + Michael's real-world social test (e.g., pitching the cursed AI output to real experts with 1.8s awkward pauses).
2. **Recipe B — "Dani × Michael Reeves" (High-Energy Maker Devlog)**
   - **Use for:** Building apps, games, AI agents, or hardware in a timed sprint.
   - **Formula:** Dani's `28–40 cuts/min` 0:00–0:30 hook + 60–90s `Claim → Fail → Build` micro-loops + Michael's hostile humor and Act 3 real-world friction test + Dani's loud SFX spikes (`-3 dB`) and post-outro stinger.
3. **Recipe C — "Faceless Dani-Paced Essay" (Hyper-Visual Breakdown)**
   - **Use for:** Explaining complex tech/AI/business stories at maximum retention.
   - **Formula:** Benjamin's deadpan intellectual script + Dani's `0.75s` p10 flash-meme cadence and running inside-joke vocabulary + Benjamin's zero-begging existential closer.

---

## 5. Fifteen Original Video Ideas Ready to Produce

### A. Benjamin-Style Ideas (3)

#### 1. *I Backtested Every "Guaranteed Profit" AI Trading Bot on GitHub*
- **Thumbnail:** Dark Robinhood-style equity curve plunging `-99.8%` vertically through the floor, a stick figure in a suit crying next to a burning laptop, big yellow text: `"FREE ALPHA"`.
- **0:00–0:30 Cold-Open Hook:** *"Every week a developer on GitHub uploads a Python script claiming 400% annualized returns using 'deep reinforcement learning' and a suspiciously confident README. Naturally, instead of getting a real job, I downloaded the top 15 and gave them fake money. Good news: none of them beat a savings account. Bad news: three of them tried to short Apple during a stock split."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–3:30):* Explain why public alpha decays to zero (efficient markets) using stick-figure buyers/sellers; tier-list the GitHub READMEs from `"slightly delusional"` to `"federal indictment"`.
  - *Act 2 (3:30–8:30):* Run backtests on the worst 5 bots; reveal hidden look-ahead bias (`"predicting yesterday's price with tomorrow's data"`), zero transaction-cost assumptions, and survivorship bias.
  - *Act 3 (8:30–11:30):* Pit the "best" AI bot against a literal random coin flip over 5 years — the coin flip wins on Sharpe ratio. Existential closer on why selling the shovel beats digging.
- **Key Visual & Audio Timing Cues:** Annotated GitHub `README.md` screenshots highlighted in red (`00:18`); black-screen `1.2s` pause right after `"tried to short Apple"` (`00:26`); `190 WPM` steady narration over dark grid UI with `3.5s` median cuts.

#### 2. *The $4 Billion Arbitrage Mistake Nobody Noticed for 6 Years*
- **Thumbnail:** High-contrast Split: clean Wall Street skyscraper on left, stick figure wearing a tinfoil hat pointing at a tiny 1-pixel green spike on a chart: `"FREE MONEY?"`.
- **0:00–0:30 Cold-Open Hook:** *"In 2012, three guys realized two identical securities were trading at slightly different prices because one exchange updated its feed 11 milliseconds slower than the other. Before we laugh at how boring that sounds, remember that this 11-millisecond rounding error printed more money than your entire bloodline."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–3:45):* Mythic parody of market efficiency; explain statistical/latency arbitrage with Coke vs. Pepsi / stick-figure trading booths.
  - *Act 2 (3:45–8:00):* Walk through the actual mechanism (microstructure, fee rebates, tick-size quirks) paired with ironic B-roll of medieval accountants and space rockets.
  - *Act 3 (8:00–11:30):* How HFT arms races killed the edge (`0ms` microwave towers) → moral on why retail traders are the liquidity, not the shark.
- **Key Visual & Audio Timing Cues:** `0.8s` deadpan pause before `"more money than your entire bloodline"` (`00:24`); rapid 3-frame chart zoom montage at `04:15`; `45%` mid-roll sponsor bridge (`"speaking of things you can't afford..."`).

#### 3. *Unemployed Developer Explains Quant Finance in 5 Levels of Delusion*
- **Thumbnail:** WIRED-style 5-panel vertical gradient from `"Index Fund Enjoyer"` (happy stickman) down to `"0DTE Options Wizard"` (rainbow clown wig at 6 monitors).
- **0:00–0:30 Cold-Open Hook:** *"Hi, I'm an uncertified guy with an internet connection and a dangerous amount of free time. Today I'm explaining quantitative finance in five levels of increasing delusion—starting with someone who touches grass, and ending with a guy writing C++ kernel bypasses to front-run your $40 Robinhood order."*
- **3-Act Escalation Beat Sheet:**
  - *Level 1–2 (0:30–4:30):* Buy-and-hold vs. factor investing (Momentum, Value) with stick-figure bar charts.
  - *Level 3–4 (4:30–10:30):* Market-neutral pairs trading + implied vs. realized volatility (`IV / 16` rule of thumb) + academic paper screenshot gag.
  - *Level 5 (10:30–14:30):* Stochastic calculus & market-maker delta-gamma hedging → zooms out to cosmic earth shot on existential closer.
- **Key Visual & Audio Timing Cues:** White-van cutaway when explaining Level 1 (`01:15`); `1.8s` black-screen pause before Level 5 equations (`10:30`); calm `9.8 dB` voiceover mix throughout.

---

### B. Dani-Style Ideas (3)

#### 4. *He Said I Couldn't Build a Multiplayer Battle Royale in 24 Hours... So I Did!*
- **Thumbnail:** Giant 3D low-poly character T-posing over a burning island with huge curved red arrow pointing to a YouTube comment: `"you can't do this"`.
- **0:00–0:30 Cold-Open Hook:** *"Someone in my comments wrote 'make a 100-player battle royale in a day or you're washed'—which is rude, because I am already washed, so now I have to suffer. [0.8s pause] Wait, why did 40,000 people join my test server?!"* → 15-frame 0.5s flash montage of server crash logs & Discord screaming.
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–4:00):* Micro-loop 1: Unity terrain + capsule player + `"old virgin movement"` → `"new chad movement"` with wall-running.
  - *Act 2 (4:00–8:30):* Micro-loop 2: Networking nightmare (`"walk in the park [1.2s pause] I haven't slept in 19 hours"` + `i am an idiot` card) + fake support email skit to Unity/Steam.
  - *Act 3 (8:30–12:00):* Playtest with friends where shrinking zone bugs out and flings everyone into orbit → loud scream spikes (`-2.5 dB`) → outro mantra + 8s bean-transformation stinger.
- **Key Visual & Audio Timing Cues:** `38 cuts/min` in 0:00–0:30; bass-boosted distortion on *"wishlist my game"* gag at `05:10`; `2.5+` audio spikes/min during playtest.

#### 5. *I Replaced Every Sound Effect in My Game With Subscribers Screaming*
- **Thumbnail:** Dani wide-eyed holding a glowing red microphone while low-poly enemies explode with speech bubbles saying `"AAAAAAAA"`.
- **0:00–0:30 Cold-Open Hook:** *"Everyone kept complaining my game didn't have enough audio juice, and hiring a real composer costs money I already spent on milk. So I opened a Discord channel and let 5,000 subscribers record every gunshot, footstep, and explosion. [1.4s pause] Big mistake."* → smash-cut 0.6s clips of cursed mic-peaking gunshots.
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–3:30):* Auditing horrifying Discord voice submissions (meme reaction zoom-ins + waveform clipping gag).
  - *Act 2 (3:30–7:30):* Wiring voice clips to footsteps, boss roars, and UI clicks (`"old boring SFX"` vs. `"cursed chad SFX"`).
  - *Act 3 (7:30–11:30):* Full multiplayer match where 12 players firing simultaneously creates an unholy symphony of human voices → self-promo download + post-outro stinger.
- **Key Visual & Audio Timing Cues:** Intentionally clipped `-2.0 dB` audio spikes on each weapon test (`02:15`, `04:40`, `08:30`); `1.5s` sudden silence before `"Big mistake"` (`00:20`).

#### 6. *Adding a Secret Boss Because My Players Broke the Speedrun Record in 0.2 Seconds*
- **Thumbnail:** Speedrun.com leaderboard showing `00:00.214s` next to a gigantic glowing low-poly boss stomping a tiny player capsule.
- **0:00–0:30 Cold-Open Hook:** *"Last month I added a 10-hour survival mode so nobody could beat my game quickly. Yesterday someone beat it in 0.2 seconds by clipping through a tree with a rock. [1.1s pause] Now I am legally obligated to ruin their lives."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–3:30):* Recreate the cursed speedrun glitch on camera with `SCUFFED EDITION` meme overlays.
  - *Act 2 (3:30–7:30):* Blender modeling + AI state-machine boss that specifically detects glitch movement and spawns behind the player (`"linear difficulty"` vs. `"exponential pain"` chart).
  - *Act 3 (7:30–11:00):* Invite the actual world-record speedrunner into a live test lobby and watch him get annihilated → `"Microsoft buy my game for $12B"` outro.
- **Key Visual & Audio Timing Cues:** `42 cuts/min` intro; `1.75s` median shot during build; `1.8s` music cut right before boss ambushes the speedrunner (`08:45`).

---

### C. Michael Reeves-Style Ideas (3)

#### 7. *A Desk Lamp That Blinds You Whenever You Open Social Media*
- **Thumbnail:** Michael squinting in sheer agony under a 50,000-lumen stadium floodlight wired to a laptop with the YouTube/TikTok logo on screen.
- **0:00–0:30 Cold-Open Hook:** *"Every productivity YouTuber says you just need 'mindfulness' and a Notion template to stop doomscrolling. That's a great idea if you're a coward. Today we're using computer vision and a stadium-grade LED array to flashbang my retinas every time I open Twitter."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:00–1:15):* Mock productivity morning-routine skit → fake `"THANKS FOR WATCHING"` screen → stark black-and-white title card.
  - *Act 2 (1:15–6:30):* Chrome extension + Python WebSocket + high-voltage relay wiring (`*some logic = 28 hours of spaghetti code` caption, `CTRL+C CTRL+V` flash, callback to laser/taser builds).
  - *Act 3 (6:30–11:30):* **Real-world friction:** Put it on unsuspecting friends' desks during work hours + try to beat a coding deadline while the lamp escalates brightness → **88% sponsor skit** where he tries to read the sponsor copy while being blinded.
- **Key Visual & Audio Timing Cues:** `1.8s` deadpan silence while a friend stares blankly after getting flashbanged (`08:10`); `-6 dB` scream spikes on first full-power test (`05:45`).

#### 8. *I Let an AI Roast My Friends' Dating Profiles in Real Time Over a Megaphone*
- **Thumbnail:** Robotic wheeled speaker with a megaphone strapped to a tablet displaying a 1-star rating, friends covering their faces in horror in the background.
- **0:00–0:30 Cold-Open Hook:** *"You guys keep commenting 'Michael, build a helpful AI assistant.' Cool. Instead of writing emails, I trained a vision model on terrible Hinge bios, strapped it to a megaphone, and invited my friends over without telling them what it does."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:00–1:15):* Comment-trash-bin roast intro → title card.
  - *Act 2 (1:15–6:00):* Scraping/labeling bad prompts via a quick React voting site (`"crowdsourcing emotional damage"`) + TTS voice synthesis setup.
  - *Act 3 (6:00–11:30):* **Real-world friction:** Live sitting-room confrontation as each friend hands over their phone and the megaphone blasts brutal critiques with **2.0s unedited awkward silences** → **87% sponsor bit** + post-credits blooper.
- **Key Visual & Audio Timing Cues:** Multi-cam reaction splits; `1.5s–2.4s` deadpan pauses right after the megaphone finishes a brutal roast (`07:20`, `09:05`).

#### 9. *I Built a Shopping Cart That Locks Its Wheels If You Buy Unhealthy Food*
- **Thumbnail:** Michael holding a receipt in a real grocery aisle while a hacked shopping cart with exposed wires and a barcode scanner sparks beneath him.
- **0:00–0:30 Cold-Open Hook:** *"Doctors say 70% of health starts in the grocery aisle, which means willpower is basically a failed software architecture. To fix this, I welded motorized brakes onto a shopping cart and connected a barcode scanner to a nutritional API that shames you publicly."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:00–1:15):* Fake wellness-guru skit → title card.
  - *Act 2 (1:15–6:30):* Garage welding + Raspberry Pi barcode API + loud pre-recorded judgmental audio lines from friends (`"calling iDubbbz/friends for voice lines"`).
  - *Act 3 (6:30–11:30):* **Real-world friction:** Taking the cart into a real supermarket aisle (`mvz3LRK263E` style) where scanning Oreo cookies slams the brakes mid-aisle while shoppers stare (`1.6s` awkward pauses) → **89% sponsor skit**.
- **Key Visual & Audio Timing Cues:** Upbeat corporate elevator music juxtaposed with brutal cart screeching; `1.5s–2.2s` unedited pauses when strangers look over.

---

### D. Cross-Channel Hybrid Ideas (6)

#### 10. *[Benjamin × Michael Reeves] I Gave 5 Local LLMs $1,000 Each and Forced Them to Run a Fake Company*
- **Thumbnail:** 5 glowing server/terminal icons sitting around a corporate boardroom table while a fire burns in the middle (`"FIRED BY AI"`).
- **0:00–0:30 Cold-Open Hook:** *"Silicon Valley says AI agents are ready to replace your entire executive team. Being an unemployed developer with too much free VRAM, I put five open-weight models in a Slack channel, gave them real Stripe/store budgets, and watched them bankrupt a lemonade stand in four days."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–3:30):* Benjamin-style satire of LinkedIn AI hype + stick-figure org chart (`CEO = Qwen`, `CFO = Llama`, `Intern = 3B model`).
  - *Act 2 (3:30–8:30):* Watch the agents hallucinate fake invoices, argue in loops, and spend 80% of the budget on GPU credits (`*some logic = 40 hours of prompt spaghetti`).
  - *Act 3 (8:30–12:30):* Michael-style real-world friction: present the AI's insane business pitch deck to a real small-business owner on camera (`2.0s` deadpan silences) → **86% sponsor** + nihilistic closer.
- **Key Visual & Audio Timing Cues:** `190 WPM`, `14 cuts/min`; annotated Slack UI screenshots; `1.8s` awkward silences during the human pitch.

#### 11. *[Dani × Michael Reeves] Making an AI Game Where the NPCs Can Control My Real-Life Desk Lights & Shock Collar*
- **Thumbnail:** Split screen: terrified player in chair holding a controller vs. glowing red-eyed low-poly NPC inside Unity pointing at a real power strip.
- **0:00–0:30 Cold-Open Hook:** *"Someone commented 'NPCs in your game are too dumb to be scary.' Fair enough. So I gave the boss monster direct HTTP access to my room's smart plugs, my Spotify volume, and a dog shock collar. [1.0s pause] Now if I miss a parry, my room goes dark."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:00–3:30):* Dani `35 cuts/min` intro + rapid Unity boss build + `old virgin AI` vs. `new chad hardware-access AI` meme.
  - *Act 2 (3:30–7:30):* Wiring local Python hardware server to Unity C# (`i am an idiot` card when it triggers in an infinite loop during testing).
  - *Act 3 (7:30–12:00):* Friends forced to playtest in the rigged room — escalating physical chaos + `-2.5 dB` scream spikes → Dani-style outro + 8s stinger.
- **Key Visual & Audio Timing Cues:** `18 cuts/min`, `3.0 spikes/min` during Act 3 test; `1.5s` sudden silence right before the infinite-loop shock bug triggers.

#### 12. *[Benjamin × Dani] Testing If "Vibe Coding" Can Build a Real Steam Game in 1 Hour (No Typing Allowed)*
- **Thumbnail:** Dani-style green-screen head screaming at a keyboard covered in duct tape while an AI terminal writes 4,000 errors in bright red.
- **0:00–0:30 Cold-Open Hook:** *"Tech Twitter claims 'coding is dead' and anyone can ship a full 3D game in an afternoon just by talking to an AI. As someone who barely knows how to code the normal way, I taped my hands behind my back and tried to ship a multiplayer game on Steam using only voice prompts."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–3:30):* Benjamin-style roast of LinkedIn `"100x prompt engineer"` posts over annotated tweets + 1-hour countdown clock.
  - *Act 2 (3:30–8:00):* Dani micro-loops as the AI deletes the player controller three times and invents fake Unity APIs (`SCUFFED EDITION` flashes + `0.75s` error montages).
  - *Act 3 (8:00–11:30):* Playtesting the resulting nightmare physics abomination with friends → honest verdict on where AI helps vs. collapses → ironic closer.
- **Key Visual & Audio Timing Cues:** `16 cuts/min`, `0.8s` meme flashes every 15–20s; `1.2s` deadpan pause when the AI deletes the entire scene (`06:10`).

#### 13. *[Benjamin × Dani] I Built an Algorithmic YouTube Thumbnail Predictor — Then Let It Ruin My Channel*
- **Thumbnail:** Giant red arrow pointing at a cursed AI-generated thumbnail of a screaming stick figure holding a Crab next to `CTR: -4.2%`.
- **0:00–0:30 Cold-Open Hook:** *"Every creator claims there's a secret mathematical formula behind viral thumbnails: shocked face, giant red arrow, glowing numbers. Instead of using human taste, I trained a classifier on 50,000 viral thumbnails and forced myself to publish whatever garbage got the highest score."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:30–3:30):* Benjamin-style quantitative breakdown of thumbnail tropes (`"Scary Finance Thumbnail"` index) with stick-figure charts.
  - *Act 2 (3:30–7:30):* Dani-style fast-cut Python/ML training loop (`from this [1.5s pause] to this` horrifying monster thumbnail).
  - *Act 3 (7:30–11:00):* A/B test results & viewer comments roasting the cursed thumbnail → self-deprecating moral on data vs. soul.
- **Key Visual & Audio Timing Cues:** `185 WPM`, `14 cuts/min`; annotated A/B CTR graphs; `0.7s` black-screen pause before revealing the top-scoring cursed thumbnail.

#### 14. *[Michael Reeves × Benjamin] I Built a Chrome Extension That Converts Every Price Online Into Hours of Your Actual Life*
- **Thumbnail:** Amazon checkout page showing `"$1,299 MacBook"` crossed out and replaced with `"64.9 Hours of Suffering at Your Desk"`.
- **0:00–0:30 Cold-Open Hook:** *"Tech companies spend billions optimizing '1-Click Buy' so your brain never feels the pain of spending money. Let's fix that. I wrote a browser extension that scrapes your real after-tax hourly wage, hijacks Amazon and Uber Eats, and forces you to watch a countdown of your literal lifespan before checkout."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:00–2:30):* Benjamin-style opportunity-cost math (`"compound interest vs. DoorDash burrito"` stick-figure graph) + Michael-style fake productivity skit.
  - *Act 2 (2:30–6:30):* Fast DOM-injection coding montage + escalating punishment features (grayscale filter, guilt-trip TTS voiceover).
  - *Act 3 (6:30–11:30):* Install it secretly on 3 friends' browsers and watch them try to order late-night food on camera (`1.8s` awkward silences as the browser shames them) → **88% sponsor bit**.
- **Key Visual & Audio Timing Cues:** Annotated checkout UI; `1.5s–2.0s` unedited reaction pauses in Act 3; calm narrator vs. loud TTS shaming voice.

#### 15. *[All-Three Ultimate Blend] Can You Beat a Real Quant Firm Using a $30 Webcam and a Hamster Wheel?*
- **Thumbnail:** Hamster inside a glowing neon wheel wired to an Arduino beside a Wall Street trading terminal reading `+$1,420 vs. S&P 500`.
- **0:00–0:30 Cold-Open Hook:** *"Wall Street spends $300 million digging fiber-optic tunnels to shave 3 milliseconds off a trade. Meanwhile, my hamster runs at 3 a.m. for free. Today we combine institutional portfolio math, cursed microcontroller hardware, and questionable game-engine UI to see if a rodent can beat the NASDAQ."*
- **3-Act Escalation Beat Sheet:**
  - *Act 1 (0:00–3:30):* Benjamin-style mythic parody of quant hedge funds + stick-figure comparison (`$300M fiber tunnel` vs. `$19 Petco wheel`).
  - *Act 2 (3:30–8:00):* Michael + Dani hardware/Unity dashboard build (`Hall-effect sensor` + `Unity 3D hamster ticker UI` + `30 hours of spaghetti code` gag + `i am an idiot` bug moment).
  - *Act 3 (8:00–13:30):* 30-day paper/real backtest race (`Hamster vs. WallStreetBets vs. S&P 500`) → pitching the results to a finance friend (`2.0s` awkward silence) → **87% sponsor skit** + existential closer.
- **Key Visual & Audio Timing Cues:** `190 WPM` essay narration, `16 cuts/min`, `1.8s` black-screen pauses before big reveals, `-4 dB` hype scream spike if the hamster temporarily beats the index.
