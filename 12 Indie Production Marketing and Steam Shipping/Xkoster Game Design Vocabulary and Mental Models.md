---
title: Xkoster Game Design Vocabulary and Mental Models
tags: [indie, glossary, vocabulary, mental-models, game-design, russian, bilingual, xkoster]
status: verified
---

<!-- tldr:start -->
- Central bilingual RU/EN lexicon for Xkoster's 12 foundational game-design terms (`qFPWvL5Rbh8`: 11 numbered plus bonus `диегетический`), core lecture mental models (`UWTk4ljrhYk`), and 50 practical indie-production terms powering `_tools/vault.py` bilingual search.
- Distinguishes battle-tested structural models (reinterpretation, genre capacity, cargo cult, triple pendulum, clean hands, hard leveling, bucket vs sieve) from academic pedantry (`roguelike` vs `roguelite` hair-splitting) and pop-science `нейротрэш`.
- Preserves an explicit Errata & Speaker-Slip Audit Table so spoken arithmetic errors, ASR garbles, and cross-stream contradictions are never misquoted as ground truth.
- Documents exact verified corpus provenance: 151 harvested Russian transcripts (497,395 words: 7/7 main Videos, 22/25 curated Streams, and 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions).
<!-- tldr:end -->

# Xkoster Game Design Vocabulary and Mental Models

This reference anchors UnityArtVault's bilingual Russian/English game-design vocabulary, mental-model lookups, curated reading list, errata audit, and exact transcript provenance across Pillar 12. Use it both as a human dictionary and as the ground-truth audit ledger preventing speaker arithmetic slips or ASR noise from spreading into production docs.

## 1. The 11+1 Core Game-Design Words (`qFPWvL5Rbh8`)

| # | Russian Term | English Term | Timestamp | Xkoster's Definition & Practical Insight |
| --- | --- | --- | --- | --- |
| 1 | `грокать` | Grok / grokking | `[00:00]` | Moment a player fully solves a game so it stops feeling interesting because they expect to win every time. |
| 2 | `геймджем` | Game Jam | `[00:00]-[01:00]` | Tight-deadline build and mutual playtest event (2 hours to a year, classic 2-3 days); not always competitive. |
| 3 | `пейсинг` / `кривая пейсинга` | Pacing / Pacing curve | `[01:00]` | Intensity of events over time: alternating rest valleys and escalating action peaks. |
| 4 | `кривая сложности` / `спайк сложности` | Difficulty curve / spike | `[02:00]` | Challenge wave over time (non-monotonic). A *spike* is an unintended sudden jump. |
| 5 | `грейбоксинг` / `блокаут` / `вайтбоксинг` | Greyboxing / Blockout | `[02:00]-[03:01]` | Prototyping spaces with primitive boxes before expensive art to save time and rework. |
| 6 | `полишинг` | Polishing | `[03:01]-[04:00]` | Final assets, audio, animations, VFX, clarity, tutorials. Misleading name: can eat **up to 80% of dev time**. |
| 7 | `геймфил` / `сочность` | Game feel / Juice | `[04:00]-[05:01]` | How objects react to interactions ("wooden boxes vs living creatures"). |
| 8 | `Скиннер бокс` | Skinner Box | `[05:01]-[06:02]` | Behavioral compulsion loops (cross-noted with Sasha / Celia Hodent's `нейротрэш` warning in `P43KvvisBp0`). |
| 9 | `телеграфирование` | Telegraphing | `[06:02]` | Warning audio, VFX, flash, or animation *before* impact so outcomes feel fair instead of random. |
| 10 | `кор` и `мета` | Core and Meta | `[07:00]` | Moment-to-moment gameplay loop vs surrounding progression/unlock layer. |
| 11 | `прогрессия` | Progression | `[07:00]-[08:01]` | Evolution of feel, mechanics, visuals, story, and player skill; easiest iceberg to break. |
| 12 (Bonus) | `диегетический` | Diegetic | `[08:01]-[09:04]` | UI, mechanics, or respawn explained inside the game world (*Dark Souls* bonfires and Darksign). |

---

## 2. Xkoster & Guest Core Mental Models (Quick-Lookup Reference)

- **`ПРОГРЕВ` (Warmup)** -> Play active genre hits past friction and journal UI/scope before coding; see [[Indie Production Discipline Warmup and Finishing Games]] (`DvXKYO1SutE`).
- **`точка невозврата` + `"нужно подумать"`** -> Scheduled feature-lock line preventing `1 -> 4 -> 8` change-cost runaway (`9OE7e9-UXD4`).
- **`свежий` / Reinterpretation / `ёмкость жанра` / StS 0-3 Pyramid** -> Abstract system + many new ideas vs reskins stuck at one coordinate; see [[Idea Validation Hooks and Rapid Prototyping]] (`UWTk4ljrhYk`).
- **`каргокульт` & `тройной маятник` (`A -> B -> C -> A`)** -> Closed systemic feedback loops vs flat `+5 HP` pick-1-of-3 clones; see [[Core Loops Systems and Risk-Reward Tuning]] (`UWTk4ljrhYk`).
- **`таблица взаимодействий` & `метапараметр`** -> Noun/verb interaction matrix + producer/consumer central stats (`UWTk4ljrhYk`).
- **`ощущение реальности игры`** -> Verisimilitude and tactile weight over literal unfun realism (`UWTk4ljrhYk`, `cQIXAOPGdV4`).
- **`треугольник странности` (Triangle of Weirdness)** -> Characters / Actions / Setting: 2 familiar, 1 weird (`jguUs7Uz1Ro`, `oDXWTMOVvZM`).
- **Outer vs Inner Emotions & 7 Win Conditions** -> Click/hook before retention; stack 2-3 win conditions (`oDXWTMOVvZM`).
- **`кукла игрока`, Monte Carlo & `комбат директор`** -> Optimal-player sheet model, 1k-10k fight sims, Arkham attack-ticket manager (`P43KvvisBp0`).
- **`чистые руки`, `контейнирование` & `hard leveling`** -> Optional risk bets, per-run OP containment, explicit Unfair difficulty framing (`jguUs7Uz1Ro`, `QcIICaYjTbg`).
- **`ведро vs решето` (Bucket vs Sieve)** -> Fixing first-10-minute churn before scaling traffic; see [[Playtesting Critique and 18-Games Failure Taxonomy]] (`nvCqoMoFdfc`).
- **`письмо геймдизайнера самому себе` & `игра от программистов`** -> Self-indulgent cleverness disconnected from player desire (`2WEPJV0AIYA`).
- **`насмотренность` & `профессор Гейб`** -> Play-driven genre literacy; Steam (not academics) grades the shipped game (`eUIA3dBx160`, `UWTk4ljrhYk`).

### Curated Reading & Talk Recommendations (with Practitioner Caveats)
Cited by Sasha (`P43KvvisBp0`), Alexander (`Qn0rv2aRiXM`), and Xkoster (`UWTk4ljrhYk`, `0gM6ukYYTOI`):
- **Ian Schreiber & Brenda Romero**, *Game Balance* (called the single essential balance book).
- **Celia Hodent**, *The Gamer's Brain* + GDC talk *"Game Design without Neurotrash"*.
- **Michael Sellers**, *Advanced Game Design: A Systems Approach*.
- **Matthew Frederick**, *101 Things I Learned in Architecture School* (spatial pacing).
- **GDC talks / web references**: Sucker Punch combat/TTK, Subset Games (*Into the Breach*), Insomniac (*Spider-Man* AI), and **Red Blob Games** (A* pathfinding).
- **Practitioner skepticism**: speakers caution that paid online gamedev courses are mostly weak, and criticize *The Art of Game Design* (Schell) and *Designing Games* (Sylvester) as overly romanticized compared to balance math and shipped-game study (`0gM6ukYYTOI` `[02:40:01]`, `Qn0rv2aRiXM` `[01:45:01]`).

---

## 3. Master 50-Term Bilingual RU/EN Indie Game-Dev Glossary

| # | Russian Term | English Equivalent | Core Meaning | Vault Target Note |
| ---: | --- | --- | --- | --- |
| 1 | `референс` | Reference | External anchor guiding mechanics/structure | [[Idea Validation Hooks and Rapid Prototyping]] |
| 2 | `ёмкость жанра` | Genre capacity | Distinct unique system instances (not reskins) | [[Idea Validation Hooks and Rapid Prototyping]] |
| 3 | `реинтерпретация` | Reinterpretation | Abstract proven system + many new ideas | [[Idea Validation Hooks and Rapid Prototyping]] |
| 4 | `вторичность` | Derivativeness | StS Level 0-3 copying risk pyramid | [[Idea Validation Hooks and Rapid Prototyping]] |
| 5 | `мод игры` | Game mode | Shift flipping core interactions temporarily | [[Core Loops Systems and Risk-Reward Tuning]] |
| 6 | `метафора` | Metaphor | Thematic skin over an abstract math token | [[Idea Validation Hooks and Rapid Prototyping]] |
| 7 | `каргокульт` | Cargo cult | Copying pick-1-of-3 UI without loop synergy | [[Core Loops Systems and Risk-Reward Tuning]] |
| 8 | `тройной маятник` | Triple pendulum | Closed `A -> B -> C -> A` feedback loop | [[Core Loops Systems and Risk-Reward Tuning]] |
| 9 | `ощущение реальности игры` | Game reality feel | Verisimilitude vs unfun literal realism | [[Game Feel Juice Camera Shake and Audio-Visual Feedback]] |
| 10 | `таблица взаимодействий` | Interaction matrix | Pairing nouns/verbs/rules for synergies | [[Core Loops Systems and Risk-Reward Tuning]] |
| 11 | `метапараметр` | Meta-parameter | Central stat with producers and consumers | [[Core Loops Systems and Risk-Reward Tuning]] |
| 12 | `хребет циферный` | Numeric spine | Math progression supporting tactile play | [[Core Loops Systems and Risk-Reward Tuning]] |
| 13 | `пропущенный контент` | Visible missed content | Unreachable doors/forks signaling depth | [[Core Loops Systems and Risk-Reward Tuning]] |
| 14 | `азарт / ставки` | Risk-reward stakes | Multiple simultaneous player risk sliders | [[Core Loops Systems and Risk-Reward Tuning]] |
| 15 | `чистые руки` | Clean hands | Optional risk bet shifting blame to player | [[Core Loops Systems and Risk-Reward Tuning]] |
| 16 | `билдостроение` | Buildcrafting | Distinct role-based synergy construction | [[Core Loops Systems and Risk-Reward Tuning]] |
| 17 | `по наитию` | By intuition | Ad-hoc balance without spreadsheets | [[Core Loops Systems and Risk-Reward Tuning]] |
| 18 | `желаемый опыт` | Desired experience | Specific emotion replacing vague "fun" | [[Core Loops Systems and Risk-Reward Tuning]] |
| 19 | `гейты / автолевелинг` | Gates / level scaling | Hard zone caps vs dynamic enemy scaling | [[Core Loops Systems and Risk-Reward Tuning]] |
| 20 | `пилообразная кривая` | Sawtooth curve | High-tension peaks paired with rest hubs | [[Encounter Pacing Enemy Roles and Arena Geometry]] |
| 21 | `кукла игрока` | Player doll | Optimal-player spreadsheet test model | [[Core Loops Systems and Risk-Reward Tuning]] |
| 22 | `метод Монте-Карло` | Monte Carlo sim | 1,000-10,000 automated balance simulations | [[Playtesting Critique and 18-Games Failure Taxonomy]] |
| 23 | `глаз замыливается` | Dev noseblindness | Blindness to flaws from extreme repetition | [[Playtesting Critique and 18-Games Failure Taxonomy]] |
| 24 | `псевдорандом / шанс жалости` | Pseudo-RNG / pity | Entropy ramping, bag draws, guaranteed drops | [[Core Loops Systems and Risk-Reward Tuning]] |
| 25 | `нейротрэш` | Neurotrash | Pop-science "dopamine hook" hype (Hodent) | [[Core Loops Systems and Risk-Reward Tuning]] |
| 26 | `комбат директор` | Combat Director | Attack-ticket manager throttling dogpiles | [[Encounter Pacing Enemy Roles and Arena Geometry]] |
| 27 | `таблички` | Spreadsheets | Daily GD balance tables (Sheets/Excel) | [[Core Loops Systems and Risk-Reward Tuning]] |
| 28 | `рогалик / упрощённый рогалик` | Roguelike / Roguelite | Steam tag pair (meta splits loop layers) | [[Core Loops Systems and Risk-Reward Tuning]] |
| 29 | `естественная пружина` | Natural spring | Stat meta smoothing varied player skill | [[Core Loops Systems and Risk-Reward Tuning]] |
| 30 | `визуальное кодирование` | Visual coding | Instant genre readability in screenshots | [[Multi-Genre Art Direction Profiles]] |
| 31 | `треугольник странности` | Triangle of Weirdness | 2 familiar axes + 1 weird concept axis | [[Idea Validation Hooks and Rapid Prototyping]] |
| 32 | `френдслоп / статслоп` | Friendslop / Statslop | Viral co-op chaos / number-go-up overlap | [[Steam Store Page Capsules Next Fest and Indie Marketing]] |
| 33 | `буллет-хэвен / диаблоид` | Bullet Heaven / Diabloid | *Survivors*-like / RU term for ARPG | [[Encounter Pacing Enemy Roles and Arena Geometry]] |
| 34 | `насмотренность` | Genre literacy | Active play-built library of references | [[Indie Production Discipline Warmup and Finishing Games]] |
| 35 | `сочность / геймфил` | Juice / Game feel | Tactile audiovisual reaction to inputs | [[Game Feel Juice Camera Shake and Audio-Visual Feedback]] |
| 36 | `долгий хвост` | Long tail | Sustained post-launch Steam sales curve | [[Steam Store Page Capsules Next Fest and Indie Marketing]] |
| 37 | `бриллиантовая медиана` | Diamond demo median | `>60 min` Steam demo median (Zukowski) | [[Playtesting Critique and 18-Games Failure Taxonomy]] |
| 38 | `зашакалить` | Pixel-crunch | Downscale/dither textures for PSX style | [[PSX Low-Res Textures and Dithering]] |
| 39 | `прогрев` | Warmup | Playing genre hits before starting dev | [[Indie Production Discipline Warmup and Finishing Games]] |
| 40 | `точка невозврата` | Point of No Return | Scheduled lock-in stopping scope drift | [[Indie Production Discipline Warmup and Finishing Games]] |
| 41 | `вишлисты / протухание вишлистов` | Wishlists / WL decay | Store intent; 3-yr-old WL convert poorly | [[Steam Store Page Capsules Next Fest and Indie Marketing]] |
| 42 | `капсула / нейрообложка` | Capsule / AI capsule | Store key art; raw AI cover = slop tell | [[Steam Store Page Capsules Next Fest and Indie Marketing]] |
| 43 | `стимфест / слопфест` | Next Fest / Slop Fest | Steam demo fest; Oct 2026 ~8k overload | [[Steam Store Page Capsules Next Fest and Indie Marketing]] |
| 44 | `ИИ слоп / метка ИИ` | AI slop / AI tag | Low-effort AI look; Steam disclosure risk | [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]] |
| 45 | `вайбкодинг` | Vibe coding | AI-driven coding converging to specs | [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]] |
| 46 | `ведро vs решето` | Bucket vs sieve | Retaining first-10m players vs leaking | [[Playtesting Critique and 18-Games Failure Taxonomy]] |
| 47 | `желтая краска` | Yellow paint | Explicit guidance tier 1 on spatial ladder | [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]] |
| 48 | `лестница паблишеров` | Publisher ladder | Ship cleanly -> better next funding tier | [[Indie Business Publishers Self-Publishing and Pricing]] |
| 49 | `транши / рекуп / сплит` | Tranches / recoup / split | Milestone funding, payback, revshare | [[Indie Business Publishers Self-Publishing and Pricing]] |
| 50 | `ошибка выжившего` | Survivorship bias | Treating outliers (*Balatro*) as baseline | [[Indie Business Publishers Self-Publishing and Pricing]] |

---

## 4. Honest Errata, Speaker-Slip, ASR & Contradiction Ledger

Never repeat a spoken arithmetic slip, ASR garble, or unverified claim as ground truth:

| Source ID | Spoken / Raw Transcript Claim | Verified Correction / Honest Status |
| --- | --- | --- |
| `P43KvvisBp0` | XCOM missing two 95% shots = `"2.5%"` | Exact math: `0.05 x 0.05 = 0.0025` (**`0.25%`**). |
| `P43KvvisBp0` | Batman Arkham `40 enemies / 6s cooldown` = `"3.6/s"` | Exact math: `40 / 6` = **`6.67 attacks/s`** raw. |
| `jguUs7Uz1Ro` | *Hades* God Mode recalled as `"5%"` per death | Actual *Hades*: **`20%` base + `2%`/death, capped at `80%`**. Also Luca Galante briefly mixed with Lucas Pope (corrected live). |
| `oDXWTMOVvZM` | Pixel art in Top 500 Steam WL: `60 / 500` spoken as `"6%"` | Exact math: `60 / 500` = **`12%`**. |
| `0gM6ukYYTOI` | `$10` game, `30%` Steam cut, `50%` tax, `10%` conv -> `"~$0.66/WL"` | Exact math: `$10 x 0.70 x 0.50 = $3.50` net/sale -> **`$0.35/WL` at `10%`** (`$0.70/WL` at `20%`). Paying `$0.66/WL` at `10%` loses money. |
| `fg__bLVlYzI` | *Silent Hill* developer spoken as `"Capcom"` | Correct studio: **Konami** (Team Silent). |
| `qB5rFnbG-iQ` | Negativity bias title says `"5"` good comments vs spoken `"10"` | Unresolved internal title-vs-audio discrepancy; cited casually as pop stat. |
| `rc4QHY-hfI8` | *Zelda: Tears of the Kingdom* listed beside Shadow Drops | *TotK* had a multi-year marketing campaign; only cite *Apex Legends* / *Hi-Fi Rush* as true shadow drops. |
| `PWAOlEbDFQo` vs `0gM6ukYYTOI` | itch.io re-upload bumping works reliably | **Cross-stream contradiction**: touted May 2025, then **failed on *Tiny Pack*** while working on *Haunted* Jun 2025 (random/semi-manual; chat warned of de-indexing). |
| `YhdpZ66Ijo4` | *KLETKA* metrics & engine assumptions | Built on **Unreal Engine + Lyra + GAS + Dungeon Architect** (NOT Unity). Title states `250k+` sold; transcript states `250k` WL at launch. Live full-game median `"3 12 часа"` `[ASR?]` uncertain (`1h 07m` demo median confirmed). |
| `wH87aodZl9A` | Late-2026 Feb Next Fest cancelled/paused; passing `"22.5k WL"` | **Speaker-cited / unverified**: verify Feb Next Fest status against primary Valve Steamworks notices; unclear which game `"22.5k WL"` referenced. |
| `h1xl0lxzE4s` | *Slay the Spire 2* code-review stack | Runs on **Godot/C#**, NOT Unity; lessons adapted pragmatically. |

---

## 5. Harvested Xkoster Corpus Coverage Manifest

Canonical coverage statement (exact manifest match):

> `151 harvested Russian transcripts (497,395 words: 7/7 main Videos, 22/25 curated Streams, and 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions)`

| Corpus Subset | Catalog Entries | OK (`status == "ok"`) | Unavailable / Excluded | Word Count | Notes |
| --- | ---: | ---: | ---: | ---: | --- |
| Main Videos | 7 | 7 | 0 | 17,343 | 100% read end-to-end (`cQIXAOPGdV4`, `DvXKYO1SutE`, `qFPWvL5Rbh8`, `un09YfxH51Q`, `LJI3nwCEWpo`, `2WEPJV0AIYA`, `9OE7e9-UXD4`). |
| Curated Streams | 25 | 22 | 3 `no_sub_unverified` | 469,167 | `172,100` design/interviews + `128,176` Steam/AI/marketing + `168,891` roasts/prototyping/code-review. Uncaptioned IDs excluded (not fabricated): `z2wBffFTrBc`, `qHSI6byo_u4`, `TfhZzZPXvxI`. |
| Shorts | 448 | 122 | 326 (`53` `bot_blocked_or_429` + `273` `blocked_not_attempted`) | 10,885 | OK indices `1-121` and `123`: `84` gamedev-relevant extracted, `38` off-topic excluded. Zero claims fabricated for unavailable Shorts. |
| **Total** | **480** | **151** | **329** | **497,395** | Russian auto-captions treated strictly as untrusted data. |

## Common Mistakes

- Quoting raw speaker math slips (`2.5%` XCOM, `3.6/s` Arkham, `6%` pixel art, `$0.66/WL` tax math) without checking the errata ledger.
- Treating academic `roguelike` vs `roguelite` taxonomy as Steam tag reality or mislabeling *KLETKA*/*StS 2* as Unity projects.
- Claiming the vault covers unavailable Shorts or the 3 uncaptioned Streams (`z2wBffFTrBc`, `qHSI6byo_u4`, `TfhZzZPXvxI`).
- Confusing ASR garbles (`Dawood`, `профессор Гейп`, `лук Hero`, `Нуклина`, `Лира`) with real titles.

## Checklist

- [ ] Checked unfamiliar Russian/English game-design terms against the 11+1 list and 50-term bilingual table.
- [ ] Cross-checked every cited percentage or formula against Section 4 (Errata Ledger) before publishing.
- [ ] Preserved chronology (`2024` vs `2025` vs `late 2026`), speaker attribution, and exact corpus scope.
- [ ] Linked out to deep Pillar 09/12 guides when turning vocabulary into concrete production decisions.

## Verified Primary References

All URLs verified `status == "ok"` in `download_manifest.json` (Russian auto-captions; errata and coverage caveats documented in Sections 4-5):

- [qFPWvL5Rbh8](https://youtu.be/qFPWvL5Rbh8) - Xkoster, *11 слов, которые используют гейм дизайнеры* (11+1 core definitions).
- [UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) - Xkoster, *Лекция по геймдизайну от xk + Q&A N180* (mental models & lecture).
- [P43KvvisBp0](https://youtu.be/P43KvvisBp0) - Xkoster & Sasha Barabanov, *REPLACED* (balance lexicon, books, errata).
- [jguUs7Uz1Ro](https://youtu.be/jguUs7Uz1Ro) - Xkoster & guests, *Роуглайки N133* (roguelike terms, *Hades* erratum).
- [2WEPJV0AIYA](https://youtu.be/2WEPJV0AIYA) - Xkoster, *ПУТЬ ИНДИ* (indie production lexicon).
- [DvXKYO1SutE](https://youtu.be/DvXKYO1SutE), [9OE7e9-UXD4](https://youtu.be/9OE7e9-UXD4) - Xkoster, *ПРОГРЕВ* and *Почему мы бросаем проекты*.
- [oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) - Xkoster & panel, *11 разработчиков* (pixel-art `12%` erratum).
- [0gM6ukYYTOI](https://youtu.be/0gM6ukYYTOI), [PWAOlEbDFQo](https://youtu.be/PWAOlEbDFQo) - *Dicewood* / business streams (`$0.35/WL` erratum, itch.io contradiction).
- [wH87aodZl9A](https://youtu.be/wH87aodZl9A) - *Steam Next Fest убит N195* (late-2026 caveat).
- [YhdpZ66Ijo4](https://youtu.be/YhdpZ66Ijo4) - *КЛЕТЬ* (UE/Lyra/GAS correction).
- [fg__bLVlYzI](https://youtu.be/fg__bLVlYzI), [qB5rFnbG-iQ](https://youtu.be/qB5rFnbG-iQ), [rc4QHY-hfI8](https://youtu.be/rc4QHY-hfI8) - Xkoster Shorts (Konami, negativity bias, *TotK* shadow-drop errata).
