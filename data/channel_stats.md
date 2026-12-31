# Stage 1 Offline Corpus Analysis

Total videos analyzed: **107** (100% offline from local `.mp4` + `.srt`).

## Channel Comparison (Medians & Ranges)

| Metric | Benjamin | Dani | Michael-Reeves |
|---|---:|---:|---:|
| Video count | 34 (7 Whisper) | 30 (1 Whisper) | 43 (3 Whisper) |
| Duration (min) | 11.36 (min 0.87–18.09) | 12.29 (min 6.94–21.13) | 10.26 (min 3.81–17.5) |
| Speech pace (WPM) | 184.95 (mean 183.36) | 171.5 (mean 169.05) | 175.0 (mean 176.08) |
| Intro 30s WPM | 197.0 (mean 188.12) | 162.0 (mean 151.4) | 182.0 (mean 176.09) |
| Cuts / min | 12.04 (range 0.58–20.74) | 11.32 (range 4.84–20.17) | 7.96 (range 2.26–22.46) |
| Intro 30s cuts / min | 12.0 (mean 12.82) | 16.0 (mean 17.8) | 10.0 (mean 11.77) |
| Median shot length (s) | 3.75s | 3.0s | 3.75s |
| Silence % | 1.96% | 2.29% | 1.78% |
| Pauses / min (>=0.35s) | 1.81 | 2.31 | 1.98 |
| Audio spikes / min | 0.12 | 1.58 | 0.14 |
| Dynamic range (dB) | 9.82 dB | 11.66 dB | 10.61 dB |

## Data-Driven Signature Candidates (Top 5 per Channel)

### Benjamin

| Video ID | Title | Min | Cuts/min | Intro Cuts/min | WPM | Spikes/min | Signal Score |
|---|---|---:|---:|---:|---:|---:|---:|
| `Mvixia9iUWs` | Legendary Investors Tier List | 11.9 | 17.61 | 24.0 | 179.2 | 3.03 | 4.18 |
| `TMO42qkPiio` | Ballin' Like Bill | 10.5 | 8.6 | 18.0 | 199.2 | 4.78 | 3.7 |
| `CWXvIwv3pg4` | 3 REAL Ways to Turn 1k Into 100k in the Stock Market | 15.5 | 10.6 | 24.0 | 197.5 | 3.3 | 3.65 |
| `T7RYnvAoTN4` | The Forgotten Michael Burry Archives - Explained | 8.0 | 14.12 | 22.0 | 185.3 | 0.62 | 3.34 |
| `FEMFVM1PskM` | How To YOLO Your Life Savings (and make millions) | 8.0 | 16.41 | 14.0 | 207.8 | 0.0 | 3.24 |

### Dani

| Video ID | Title | Min | Cuts/min | Intro Cuts/min | WPM | Spikes/min | Signal Score |
|---|---|---:|---:|---:|---:|---:|---:|
| `qPly1M-JEqc` | Adding a Dragon Boss to my Game Because Steam is Mad at me | 10.4 | 19.61 | 50.0 | 180.1 | 2.98 | 5.8 |
| `_ze26M_Fm6g` | I Made Squid Game, But it's a Multiplayer Game | 14.2 | 19.32 | 48.0 | 155.4 | 3.67 | 5.71 |
| `K0X5A6aURms` | I Made Among Us, but it's 3D | 15.9 | 15.57 | 36.0 | 134.2 | 3.89 | 4.8 |
| `vq3NyBt__PE` | I Made a Game Controlled by A Banana | 13.8 | 19.01 | 24.0 | 160.2 | 1.81 | 4.31 |
| `Pn57dz6bR2I` | I Made my Own VR Headset... using duct tape and milk cartons | 10.3 | 14.2 | 24.0 | 152.8 | 2.92 | 4.3 |

### Michael-Reeves

| Video ID | Title | Min | Cuts/min | Intro Cuts/min | WPM | Spikes/min | Signal Score |
|---|---|---:|---:|---:|---:|---:|---:|
| `oA85M9JHsW0` | I Built a Dog Catapult | 14.3 | 21.4 | 24.0 | 212.1 | 0.77 | 5.86 |
| `LwOITqr_fz4` | A Bot that Scams People | 15.3 | 21.21 | 22.0 | 215.2 | 0.52 | 5.52 |
| `vrk40pZ8Kc8` | a boring video | 10.2 | 17.51 | 30.0 | 188.9 | 0.49 | 5.31 |
| `USKD3vPD6ZA` | I Gave My Goldfish $50,000 to Trade Stocks | 15.3 | 17.96 | 24.0 | 201.0 | 0.78 | 5.3 |
| `ZIxaGgTY8UM` | I Hate Your Robot Ideas | 9.4 | 9.75 | 18.0 | 202.9 | 7.85 | 5.22 |

## All 107 Videos

| Channel | Video ID | Title | Min | SRT | WPM | Cuts/min | Med Shot (s) | Silence % | Spikes/min |
|---|---|---|---:|---|---:|---:|---:|---:|---:|
| Benjamin | `CWXvIwv3pg4` | 3 REAL Ways to Turn 1k Into 100k in the Stock Market | 15.5 | youtube | 197.5 | 10.6 | 3.75 | 1.65 | 3.3 |
| Benjamin | `TMO42qkPiio` | Ballin' Like Bill | 10.5 | youtube | 199.2 | 8.6 | 4.75 | 1.86 | 4.78 |
| Benjamin | `v3NUSNQafYM` | Beat the Market with Scary Youtube Finance Thumbnails | 10.7 | youtube | 186.2 | 12.35 | 3.5 | 2.61 | 0.09 |
| Benjamin | `8QaP43sFO5A` | Complex Adaptive Systems (Stonk Market) and How to Beat Them | 18.1 | youtube | 187.2 | 13.76 | 3.5 | 2.93 | 0.17 |
| Benjamin | `80BXR4zX2EE` | How Martin Shkreli Became a Wallstreetbets Legend | 16.9 | whisper | 169.7 | 11.87 | 4.0 | 1.91 | 0.12 |
| Benjamin | `FEMFVM1PskM` | How To YOLO Your Life Savings (and make millions) | 8.0 | whisper | 207.8 | 16.41 | 2.75 | 2.23 | 0.0 |
| Benjamin | `uEI60-FcrsE` | I Tested The Most Terrifying Investment Strategy | 16.6 | youtube | 180.6 | 13.88 | 3.25 | 3.62 | 0.12 |
| Benjamin | `jm55pm_ZIdI` | Investing Backtests That Make Me Sad | 9.0 | youtube | 179.5 | 11.39 | 4.0 | 3.5 | 0.0 |
| Benjamin | `Mvixia9iUWs` | Legendary Investors Tier List | 11.9 | youtube | 179.2 | 17.61 | 2.75 | 2.01 | 3.03 |
| Benjamin | `XKPmtbCmkE4` | Legendary Wallstreetbets YOLOs ｜ Tier List | 12.8 | whisper | 167.2 | 17.21 | 2.5 | 0.23 | 0.08 |
| Benjamin | `TrTeLB8F98k` | Michael Burry's Investing Formula | 12.3 | youtube | 194.0 | 8.46 | 4.5 | 0.35 | 0.81 |
| Benjamin | `9ZVvgxLhs2M` | More Awful TikTok Trading Strategies？ | 14.2 | youtube | 197.5 | 13.28 | 3.25 | 1.69 | 0.14 |
| Benjamin | `xr2DfWmQ4_Y` | Poor Man's Covered Calls Strategy in Robinhood | 10.8 | youtube | 207.4 | 7.06 | 4.5 | 0.02 | 0.0 |
| Benjamin | `DgqkaEIcPOk` | Secretly digging a $300,000,000 hole for 3 milliseconds because stonks | 8.8 | youtube | 179.3 | 5.35 | 8.0 | 4.12 | 0.0 |
| Benjamin | `AyJdUFeYHYs` | Sources of Uncorrelated Returns | 10.1 | youtube | 184.6 | 7.59 | 5.12 | 5.34 | 2.27 |
| Benjamin | `WCDCMQzBb9s` | Terrible Youtube Crypto Scams | 10.6 | youtube | 194.4 | 12.21 | 3.5 | 2.91 | 0.0 |
| Benjamin | `iFBoOGMjxI0` | Testing Awful TikTok Investment Strategies | 11.5 | youtube | 201.9 | 10.26 | 4.0 | 1.38 | 0.09 |
| Benjamin | `CSz67F0ZS0w` | Testing the Biggest TikTok Daytrader's Course | 12.0 | youtube | 191.0 | 13.94 | 3.38 | 3.65 | 0.0 |
| Benjamin | `8fqGgIYggig` | The 3 Types of Stock Analysis | 2.2 | youtube | 157.1 | 10.63 | 4.38 | 15.89 | 0.0 |
| Benjamin | `8pYgz4YlQnE` | The Barclays Trading Strategy that Outperforms the Market | 9.5 | whisper | 179.5 | 8.75 | 5.0 | 0.43 | 0.21 |
| Benjamin | `WCD58idv_U0` | The Chronology of Gamestop | 12.1 | youtube | 181.7 | 13.83 | 3.0 | 0.47 | 0.0 |
| Benjamin | `KgH4rDtxqHg` | The Craziest Wallstreetbets Trades You Never Heard About | 11.9 | youtube | 193.7 | 12.4 | 3.5 | 2.73 | 0.17 |
| Benjamin | `2Zus6SyQhW4` | The Deep Value Investing Formula | 10.2 | youtube | 200.4 | 13.08 | 3.75 | 1.16 | 0.2 |
| Benjamin | `T7RYnvAoTN4` | The Forgotten Michael Burry Archives - Explained | 8.0 | youtube | 185.3 | 14.12 | 3.0 | 1.3 | 0.62 |
| Benjamin | `1UY0uS6Z6oE` | The Most Violent Wallstreetbets Losses | 11.9 | youtube | 187.0 | 13.5 | 3.25 | 1.65 | 0.0 |
| Benjamin | `dgisRHEQ2FM` | The Power of Options Investing | 10.1 | whisper | 199.7 | 10.8 | 3.5 | 1.07 | 0.0 |
| Benjamin | `ZN6P9ErUcOg` | The Truth About Technical Analysis | 11.2 | whisper | 180.3 | 12.66 | 4.0 | 0.91 | 0.27 |
| Benjamin | `m4qJD6AcWQo` | The guy on the other side of your trade | 0.9 | youtube | 109.4 | 20.74 | 2.25 | 0.0 | 1.15 |
| Benjamin | `DEA2sCE2CJs` | This Stock Analysis Costs $100,000 | 11.9 | whisper | 184.1 | 9.59 | 5.0 | 0.55 | 1.09 |
| Benjamin | `lUv27513cfU` | Unemployed Guy Explains Option Trading in 5 Levels of Complexity | 17.0 | youtube | 182.9 | 12.27 | 3.75 | 3.07 | 0.94 |
| Benjamin | `DMw10sVuQn4` | Wallstreetbets YOLO vs Index Fund ｜ Strategy Analysis | 6.7 | youtube | 183.4 | 6.53 | 5.5 | 8.78 | 0.0 |
| Benjamin | `DJZRUryrZnc` | What's The Most Fun Way to Lose Money in Stonk Market？ | 4.6 | youtube | 154.4 | 7.15 | 7.38 | 10.64 | 0.0 |
| Benjamin | `IQ8Giwy8qmE` | the worst trading algorithm ever created | 17.6 | youtube | 163.5 | 6.87 | 5.88 | 5.25 | 0.4 |
| Benjamin | `_wPSSUjpnPE` | ＂Ben Lost Everything＂ - Patreon Video | 15.6 | youtube | 187.8 | 0.58 | 29.38 | 4.38 | 0.0 |
| Dani | `qM7LhN7N7o8` | Adding New Weapons to my Game! | 12.2 | whisper | 184.9 | 11.44 | 3.0 | 1.1 | 1.55 |
| Dani | `qPly1M-JEqc` | Adding a Dragon Boss to my Game Because Steam is Mad at me | 10.4 | youtube | 180.1 | 19.61 | 1.75 | 1.78 | 2.98 |
| Dani | `iP_F_k2rtpg` | Adding a Giant Crab to my Game So Netflix doesn't Sue me | 13.0 | youtube | 148.7 | 19.29 | 2.0 | 1.98 | 1.23 |
| Dani | `rb0EhmyQ0aM` | He said I Couldn't Make a 3D Game... So I Made One! | 10.5 | youtube | 183.8 | 9.17 | 4.5 | 2.24 | 0.29 |
| Dani | `GWc7QppCPHM` | He said I Couldn't Make a Multiplayer Survival Game... So I Made One! | 13.3 | youtube | 165.4 | 15.52 | 2.25 | 3.31 | 1.43 |
| Dani | `nR9UfOueJPU` | He said I Couldn't Make a VR Game... So I Bought a VR Headset and Made One! | 12.0 | youtube | 164.1 | 13.75 | 2.38 | 10.45 | 1.75 |
| Dani | `54GoOsHQQD0` | How Much Money my Mobile Game Made  (After 1 week) | 6.9 | youtube | 185.2 | 6.77 | 5.62 | 1.79 | 0.14 |
| Dani | `WU_V6vp9sAc` | I Accidentally Made an Evil Robot my Friend | 12.8 | youtube | 183.4 | 10.98 | 3.0 | 1.38 | 2.41 |
| Dani | `rICunDRc_WM` | I Let Twitter Make a Game... (and it's really weird) | 12.4 | youtube | 175.7 | 12.57 | 3.25 | 1.93 | 1.61 |
| Dani | `K0X5A6aURms` | I Made Among Us, but it's 3D | 15.9 | youtube | 134.2 | 15.57 | 2.25 | 3.6 | 3.89 |
| Dani | `vXQpgq1aVoU` | I Made Fall Guys in 1 Week... and Tricked Them to Think it's Real! | 13.1 | youtube | 155.4 | 13.36 | 3.0 | 1.99 | 2.14 |
| Dani | `_ze26M_Fm6g` | I Made Squid Game, But it's a Multiplayer Game | 14.2 | youtube | 155.4 | 19.32 | 1.75 | 1.84 | 3.67 |
| Dani | `nYIbDAW950s` | I Made a 3D Game To Prove Him Wrong (Part 2) | 12.9 | youtube | 170.4 | 10.11 | 4.5 | 1.41 | 1.01 |
| Dani | `Rq8ZZWKiX-0` | I Made a Game About MrBeast Planting Trees! | 12.8 | youtube | 185.0 | 7.74 | 3.12 | 2.04 | 0.63 |
| Dani | `vq3NyBt__PE` | I Made a Game Controlled by A Banana | 13.8 | youtube | 160.2 | 19.01 | 1.75 | 1.86 | 1.81 |
| Dani | `Pn57dz6bR2I` | I Made my Own VR Headset... using duct tape and milk cartons | 10.3 | youtube | 152.8 | 14.2 | 2.5 | 6.91 | 2.92 |
| Dani | `KFHYHuyBxtY` | I Put the Biggest Youtubers in a Fight Arena! | 21.1 | youtube | 181.4 | 9.37 | 4.0 | 3.35 | 3.6 |
| Dani | `7tC6DUaPqfM` | I Turned Youtube into a Giant Battle Royale Game | 11.5 | youtube | 196.1 | 6.5 | 4.62 | 2.41 | 2.95 |
| Dani | `yqmiuPF9YEU` | Making a Game Because He Said I Couldn't | 13.2 | youtube | 189.3 | 9.77 | 3.5 | 2.64 | 1.89 |
| Dani | `vrrR_8USmns` | Making a Game in 30 Minutes | 7.6 | youtube | 157.3 | 14.68 | 2.88 | 2.51 | 3.57 |
| Dani | `mFNrOGPVls0` | Making a Game in ONE Day   (12 Hours) | 10.4 | youtube | 165.1 | 9.3 | 3.62 | 2.61 | 0.58 |
| Dani | `EGBvvlgbJVM` | Making a Game in ONE HOUR | 7.4 | youtube | 142.4 | 8.73 | 3.49 | 3.07 | 2.55 |
| Dani | `S7Dl6ATRK2M` | Making a Game, But I Only Have 3 Days | 10.8 | youtube | 186.4 | 18.62 | 2.25 | 2.35 | 1.11 |
| Dani | `nhhSDrA6stw` | Programming a Boss Battle For my Game | 11.7 | youtube | 178.9 | 14.07 | 2.75 | 1.95 | 2.47 |
| Dani | `YUcLPuFk9FM` | So I Became One of The Fastest Minecraft Speedrunners | 10.3 | youtube | 177.2 | 20.17 | 1.75 | 2.05 | 0.97 |
| Dani | `kowCrRPqRMM` | Stickman A.I. Learns To Walk | 12.6 | youtube | 174.7 | 6.6 | 5.25 | 3.19 | 0.16 |
| Dani | `JxdcuHXn9dc` | Teaching A.I. to Play my Game! | 10.7 | youtube | 165.4 | 4.84 | 5.14 | 2.64 | 0.19 |
| Dani | `e9eypZCGEZQ` | The History of Dani - Why Youtube Banned me for 5 Years | 14.3 | youtube | 145.8 | 11.21 | 3.75 | 5.13 | 1.26 |
| Dani | `gAXVzzZsmE4` | The Making of Karlson 2D (Game) | 11.7 | youtube | 172.6 | 9.6 | 2.75 | 3.6 | 1.03 |
| Dani | `TtdBAA3hCxY` | They Said I Couldn't Make an Online Multiplayer Game... So I Made One! | 12.3 | youtube | 154.1 | 10.62 | 3.5 | 1.78 | 1.46 |
| Michael-Reeves | `LwOITqr_fz4` | A Bot that Scams People | 15.3 | youtube | 215.2 | 21.21 | 1.75 | 1.77 | 0.52 |
| Michael-Reeves | `V1hF1KvfQqo` | A Machine That Lets You Play With Cats | 6.9 | youtube | 175.0 | 5.35 | 7.88 | 5.01 | 0.0 |
| Michael-Reeves | `D75ZuaSR8nQ` | A Robot Shoots Me When I Get Shot in Fortnite | 12.5 | youtube | 167.2 | 4.34 | 9.0 | 0.89 | 0.0 |
| Michael-Reeves | `fzJrH_DR6SY` | A Robot Teaches Me Boxing | 15.0 | youtube | 194.1 | 17.59 | 2.0 | 2.22 | 0.47 |
| Michael-Reeves | `c2gq4IwIc_s` | A Robot That Picks Tomatoes Out of Your Salad | 11.6 | youtube | 165.7 | 7.84 | 3.25 | 1.06 | 0.09 |
| Michael-Reeves | `d5d02U5YYfk` | A Robot That Shoots Energy Drink at You When You Get Tired | 9.8 | youtube | 170.7 | 9.12 | 3.5 | 0.95 | 3.07 |
| Michael-Reeves | `1DkoicM0zcI` | Avoiding Psychosis From Boredom (Vlog sort of) | 4.9 | youtube | 132.1 | 13.56 | 3.25 | 5.7 | 0.0 |
| Michael-Reeves | `zrrs9LGIfyQ` | Building A Laser Baby | 9.6 | youtube | 169.1 | 15.68 | 2.0 | 2.16 | 1.57 |
| Michael-Reeves | `ZpdvnHVIeyI` | DIY Laser Turret ｜ Part 1 The Hardware | 10.3 | youtube | 180.9 | 2.44 | 12.88 | 2.35 | 0.1 |
| Michael-Reeves | `_P24em7Auq0` | DIY Laser Turret ｜ Part 2 The Software | 15.5 | youtube | 171.7 | 2.26 | 5.25 | 1.51 | 0.0 |
| Michael-Reeves | `zfYTu4T6krI` | Dangerously Powerful Confetti Cannons | 4.3 | whisper | 175.4 | 3.49 | 14.38 | 3.9 | 0.0 |
| Michael-Reeves | `5QYpD428hAQ` | Electrocuting My Muscles to Force me to Dab | 14.4 | youtube | 158.8 | 4.99 | 6.25 | 3.91 | 0.14 |
| Michael-Reeves | `KPQcy0dylrM` | Gas Powered Fishing Pole | 11.5 | youtube | 170.6 | 14.03 | 2.5 | 0.38 | 0.09 |
| Michael-Reeves | `bZDE6I5B9-E` | Hacking Drones With a Child's Toy | 9.2 | youtube | 188.8 | 4.47 | 8.12 | 0.68 | 0.0 |
| Michael-Reeves | `Hu3p5ZR_i5s` | Head Hunting Drone Swarm | 10.0 | youtube | 171.8 | 8.4 | 3.5 | 0.4 | 0.1 |
| Michael-Reeves | `A_BlNA7bBxo` | I Built A Surgery Robot | 12.6 | youtube | 193.1 | 13.99 | 2.0 | 1.17 | 2.46 |
| Michael-Reeves | `eJZqlQ3xvAo` | I Built The Stupidest Gun In The World | 10.7 | youtube | 194.1 | 4.68 | 8.5 | 3.47 | 0.0 |
| Michael-Reeves | `hkHCnZ5GrNc` | I Built a Car out of Scooters | 17.5 | whisper | 207.4 | 22.46 | 1.75 | 1.42 | 0.4 |
| Michael-Reeves | `oA85M9JHsW0` | I Built a Dog Catapult | 14.3 | youtube | 212.1 | 21.4 | 2.0 | 2.21 | 0.77 |
| Michael-Reeves | `O502R_LugE4` | I Freak Out Over a Copyright Claim | 4.7 | youtube | 196.8 | 4.87 | 8.62 | 1.43 | 0.0 |
| Michael-Reeves | `USKD3vPD6ZA` | I Gave My Goldfish $50,000 to Trade Stocks | 15.3 | youtube | 201.0 | 17.96 | 2.0 | 3.07 | 0.78 |
| Michael-Reeves | `ZIxaGgTY8UM` | I Hate Your Robot Ideas | 9.4 | youtube | 202.9 | 9.75 | 4.25 | 1.09 | 7.85 |
| Michael-Reeves | `hBP-NzOadL0` | I Let a Twitter Bot Decorate My Room | 13.1 | youtube | 176.9 | 11.34 | 3.25 | 1.33 | 1.38 |
| Michael-Reeves | `B0eSPogdaHs` | If You Can't Drink Fast Enough This Cup Tazes You | 10.8 | youtube | 183.4 | 7.53 | 3.5 | 0.53 | 0.09 |
| Michael-Reeves | `hLDifD8nz7o` | If You Can't Find Waldo You Get Tazed | 7.7 | youtube | 182.7 | 17.05 | 2.0 | 0.84 | 0.78 |
| Michael-Reeves | `xoOyuTcRLOE` | Million Subscriber Celebration Robot | 4.9 | youtube | 151.3 | 4.94 | 7.25 | 5.75 | 0.0 |
| Michael-Reeves | `CQKAX6jio7s` | My Comment Section is Poison ｜ Arduino and Ding Ding Winners | 7.7 | youtube | 158.4 | 3.12 | 9.25 | 0.97 | 0.0 |
| Michael-Reeves | `y5ib1V1eobQ` | Ruining My Day With Voice Recognition ｜ Hacking Alexa | 7.6 | youtube | 184.0 | 4.23 | 12.25 | 7.95 | 0.13 |
| Michael-Reeves | `pE39KdptM40` | Scream Powered Microwave | 8.2 | youtube | 160.8 | 9.39 | 4.0 | 1.2 | 2.8 |
| Michael-Reeves | `f0j--Y6G4Fg` | Taser Machine Fixes My Swearing Problem | 10.9 | youtube | 161.4 | 4.05 | 7.0 | 3.05 | 2.12 |
| Michael-Reeves | `DvrkHAWj1Sk` | Tazer Camera Makes Me The Tallest Person in The Picture | 12.8 | whisper | 189.3 | 9.59 | 3.0 | 1.51 | 2.18 |
| Michael-Reeves | `9q3_8N4YZRI` | Tazer Tag | 8.9 | youtube | 148.5 | 17.77 | 2.0 | 0.49 | 2.36 |
| Michael-Reeves | `tqsy9Wtr1qE` | Teaching a Robot Dog to Pee Beer | 16.1 | youtube | 179.7 | 13.36 | 2.5 | 1.92 | 0.68 |
| Michael-Reeves | `WhtbyUMnalY` | The Annoying Machine ｜ Channel Update | 3.8 | youtube | 165.4 | 7.34 | 2.5 | 4.18 | 0.0 |
| Michael-Reeves | `MVIiDpf4gO0` | The Most Useful Robot EVER MADE | 11.3 | youtube | 157.6 | 4.67 | 6.62 | 5.23 | 1.23 |
| Michael-Reeves | `Q8zC3-ZQFJI` | The Robot That Shines a Laser in Your Eye | 4.7 | youtube | 187.4 | 6.13 | 4.62 | 8.93 | 0.0 |
| Michael-Reeves | `mvz3LRK263E` | The Roomba That Screams When it Bumps Into Stuff | 11.0 | youtube | 165.6 | 7.75 | 4.0 | 2.04 | 0.0 |
| Michael-Reeves | `VD-3gGnEhEQ` | The Subscriber Robot | 4.7 | youtube | 155.9 | 8.33 | 2.0 | 8.57 | 0.0 |
| Michael-Reeves | `Q8QlNuTUe4M` | Trigger Me Elmo ｜ World's First Race Detecting Toy | 16.6 | youtube | 165.3 | 5.95 | 4.75 | 5.96 | 0.66 |
| Michael-Reeves | `mPbtR4vorgY` | Using Mind Control to Drive a Car | 12.8 | youtube | 142.9 | 8.77 | 4.25 | 1.23 | 1.02 |
| Michael-Reeves | `W5Dpjvbi7ho` | Using a Hacked Bop-It to Fix Hawaii's Missile System | 9.8 | youtube | 173.7 | 7.96 | 3.75 | 2.38 | 0.1 |
| Michael-Reeves | `B1dWbiXnz_s` | Your Robot Ideas Are Stupid | 7.6 | youtube | 177.7 | 6.21 | 4.0 | 1.78 | 0.4 |
| Michael-Reeves | `vrk40pZ8Kc8` | a boring video | 10.2 | youtube | 188.9 | 17.51 | 2.25 | 0.95 | 0.49 |
