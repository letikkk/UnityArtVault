---
title: Idea Validation Hooks and Rapid Prototyping
tags: [indie, ideation, prototyping, hooks, validation, scope, xkoster, gamedev]
status: verified
---

<!-- tldr:start -->
- Aim for fresh (`свежий`) reinterpretation (proven abstract system plus many new ideas or twist) rather than blank-sheet "originality" or lazy reskins stuck at the same coordinate of genre capacity (`ёмкость жанра`).
- Score every concept on BOTH Outer Emotions (3-second hook, capsule, GIF, 15-second playable fantasy) and Inner Emotions (gameplay and anchor), hitting 2-3 of Pasha's 7 Win Conditions while honoring the Triangle of Weirdness (2 familiar axes, 1 weird).
- Map solo ideas on Popularity vs True Dev Cost (including health, burnout, and opportunity cost), pass Sakurai's honesty test ("why play this over cheaper hit X?"), and filter out 11-Ideas traps before writing production code.
- Validate rapidly in a fast stack you already know well (ugly-first in-engine; skip unfamiliar heavy stacks for 30-minute tests), audit micro-scope for intentional experiential value, and kill weak cores early.
<!-- tldr:end -->

# Idea Validation Hooks and Rapid Prototyping

Most indie concepts fail before production polish ever begins. They either chase blank-page "originality" without reference grounding, ignore Steam market capacity, hide their hook inside a text description, or spend months prototyping in the wrong tech stack. This guide synthesizes Xkoster's ideation, hook-validation, and rapid-prototyping frameworks alongside publisher feedback from Pasha Belchenko, Danya (IndieGo), Dima (Skystone Games), and Yaroslav (Critical Reflex / Inner Pocket). Treat market figures and panel verdicts as speaker-cited practitioner heuristics from 2024-2026 rather than universal laws.

## 1. Copy + Twist ("Свежий") and the Reinterpretation Formula

Programmers reuse engines, frameworks, and design patterns freely, yet beginner designers try to invent games from a blank page. Xkoster warns that **99% of "truly original" ideas were already built, failed, and stayed invisible because they failed** ([un09YfxH51Q](https://youtu.be/un09YfxH51Q) `[00:00]-[02:01]`). Designing without a reference (`референс` / `реф` - any external game, film, historical artifact, or system mined for structure) is frequently fatal ([UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) `[00:10:02]`, [eUIA3dBx160](https://youtu.be/eUIA3dBx160) `[00:40:00]`).

Drop the label "original" and target **`свежий` (fresh)**: a proven abstract core combined with enough new ideas that players react with "Oh, this is like X, but cool!" (`О, это как X, но прикольно`).

### Good Structural Reference vs Bad Identity Cloning (*Vampire Survivors*)
Xkoster splits references into two distinct layers ([UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) `[00:15:03]-[00:20:01]`):
- **Safe to reference (structure)**: run timer, control scheme, upgrade-choice cadence, chests, and evolution/combo loop. Meta-progression sits on the boundary and offers a prime lever for innovation.
- **Dangerous to reference (identity)**: specific weapons, characters, art style, and setting. Copying *Vampire Survivors* weapons verbatim is a "shot in the foot ricocheting into the head" (`выстрел в ногу с отскоком в голову`).
- **Cultural perception beats lineage trivia**: *Vampire Survivors* descends from older titles (Xkoster cites *Magic Battle Ar* `[ASR?]` -> *Crimsonland* -> *Alien Shooter* -> *Asteroids*/*Galaga*), yet players culturally experience it as fresh because it rearranged the structure into a clean, fast formula.

### Genre Capacity (`ёмкость жанра`) and Reinterpretation Formula
Above every hit game sits an abstract ideal system. **Genre capacity** measures how many *distinct unique instances* (`уникальный случай`) that system can support - not how many reskins exist ([UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) `[00:45:01]-[00:55:00]`):

```text
Reinterpretation = Abstract Proven System + MANY New Ideas
                   (weapons, upgrades, metaphors, mechanics, meta, space)
```

- **Lazy reskin**: swapping *Asteroids* into pink sprites or changing a card skin keeps the game stuck at the exact same coordinate of genre capacity.
- **Valid reinterpretations of *Vampire Survivors***: *Brotato* (firearms arena and tight shop build feel) and *Megabonk* (3D space, jumping, and in-world unlocks).
- **Differentiation threshold example (saturated tags)**: 2D platformers carry high commercial saturation on Steam because many system instances already exist. A 2025 tag-viability table modeled on Chris Zukowski's method (games per tag hitting 100/250/500/1,000 reviews; compiled in Discord and cited by Xkoster) flagged **2D platformers as heavily saturated** (colloquially called a "dead tag") and management simulators as medium ([C7_15hEj1vo](https://youtu.be/C7_15hEj1vo); [UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) `[00:50:01]`). Treat this as a **higher differentiation threshold** (requiring standout art, craft, or twist), not a ban against building 2D platformers.
- **Adding complexity can regress a genre**: bolting manual aiming or extra systems onto *Vampire Survivors* pushes the game *backward* into an older, already-solved niche rather than forward ([1OasTcGh8vk](https://youtu.be/1OasTcGh8vk)).

### *Slay the Spire* Derivativeness Pyramid (Levels 0-3)
Use this 4-tier check whenever adapting a hit framework ([UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) `[00:55:00]-[01:00:01]`):

| Level | Risk | What Lives Here | Practical Guidance |
| --- | --- | --- | --- |
| Level 0 | Safe (universal grammar) | HP, block, deck, discard, exhaust | Reuse freely; players treat these as genre language. |
| Level 1 | Safe (recognizable) | Statuses (Strength, Weak), relics, consumables, enemy archetypes | Reuse freely while shifting theme and mechanics. |
| Level 2 | Caution (orange) | Elites, shops, event structure, specific basic relics (heal 6 HP post-fight, discard 2, start with 10 block) | Adds zero novelty for veterans. Xkoster admits *Dicewood* keeps some Level 2 elements as deliberate trade-offs. |
| Level 3 | Danger (red) | Verbatim text events (leaving a card on a wall for the next run, identical transform choices) | Deconstruct down to the underlying mechanic (deck replacement raising HP pressure) and swap the `метафора` (thematic skin). |

### Practical Idea-Mining Sources & First-Mover Nuance
- **Platform arbitrage**: scan **Roblox** for emerging social/co-op trends, and inspect **Kongregate** or legacy web portals for forgotten incremental games not yet ported to Steam ([tS1FkrGh-HM](https://youtu.be/tS1FkrGh-HM)).
- **Negative-review mining**: read competitor negative Steam reviews during ideation to identify recurring player pain you can solve upfront ([GKoqISBCPD4](https://youtu.be/GKoqISBCPD4) `[00:55:02]`).
- **Kolya's Remix Formula** (Konfa Games): pair the **meta of a hit roguelike** (e.g., *Balatro*) with the **core or theme of a non-roguelike** (e.g., *Death Stranding*). The roguelike layer drives retention; the non-roguelike theme drives marketing ([jguUs7Uz1Ro](https://youtu.be/jguUs7Uz1Ro) `[01:30:00]`).
- **First-mover myth**: pioneers absorb R&D cost while polish followers capture revenue - *Ultima Online* lost to *World of Warcraft*, and *Quake* lost commercial dominance to *Counter-Strike* and *Call of Duty* ([IfdlJyiGaV8](https://youtu.be/IfdlJyiGaV8)).
- **Counter-nuance on radical novelty** (Dima, Skystone Games, 2025/2026): radical uniqueness is *not* mandatory when high craft, nostalgia, roguelike meta, and tight scope align. Skystone signed *Afterquest* (4-person Canadian debut, SNES-style pixel RPG + roguelike meta, $90k for 8 months) without a wild gimmick ([jEFzuT2wx4A](https://youtu.be/jEFzuT2wx4A) `[02:30:02]-[02:45:01]`).

---

## 2. Solo Popularity-vs-Cost Matrix and Market Reality

Xkoster maps candidate concepts on a 2D coordinate grid before committing months ([UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) `[00:20:01]-[00:40:10]`):
- **Horizontal axis**: genre popularity and current Steam activity.
- **Vertical axis**: **true development cost** - cash and hours *plus* non-cash penalties: eyesight/physical health, psychological burnout, strained relationships, life-stage/age window, opportunity cost (day job or other games), market timing, and ego damage. Xkoster invokes Tynan Sylvester's "dark forest" metaphor: commercial gamedev stings and numbs rather than progressing along a clean textbook line.

| Quadrant | Example Anchors | Solo Verdict |
| --- | --- | --- |
| Low/medium cost + high activity | *Vampire Survivors*-likes, friendslop co-op, tight incrementals | Highest solo survival odds; watch fast-follower saturation. |
| High cost + saturated | 2D platformers, *Hollow Knight*-scale metroidvanias `[ASR?]` | High differentiation threshold for solo debuts; needs standout visual/mechanic hook and tight animation scope. |
| Zero recent releases in genre | Classic RTS examples | Ambiguous signal: either pent-up freed demand OR a dead market with zero buyers. |
| Off-scale spectacle | *GTA 5*, MMO PvP clones | Non-viable outside AAA capital. |

### Steam Pixel-Art & 2D-vs-3D Market Reality
Pasha Belchenko shared a live Steam wishlist/seller audit during the 11-Ideas stream ([oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[01:00:02]-[01:15:01]`):

| Steam Cohort | Pixel-Art Games | Exact Share |
| --- | ---: | ---: |
| Top 50 Wishlists | 0 | 0% |
| Top 100 Wishlists | 3 (*Kora*, *REPLACED*, *Holst* `[ASR?]`) | 3% |
| Top 500 Wishlists | 60 | **12%** (speaker slipped "6%" aloud) |
| Top 4,000 Wishlists | 690 | ~17% |
| Top 1,000 annual sellers | 31 | ~3.1% |

Key implications for art-direction scope:
- Xkoster estimates only **~350 Steam games per year** gross over $1M (cited as consistent across 4 years).
- Pixel art still succeeds, but rarely on average quality: it demands 20/10 craft (*REPLACED*, *Cast n Chill* `[ASR?]`), concept inversion (*Dark Queen of Mortholme* `[ASR?]`), or a standout gameplay hook (*The King Is Watching*).
- **2D is not automatically easier than 3D**: high-craft 2D demands enormous manual frame labor, whereas 3D delivers atmospheric spectacle cheaper per unit effort (giant plane plus towering columns) and tends to convert better on TikTok and Twitch streams ([LJI3nwCEWpo](https://youtu.be/LJI3nwCEWpo) `[04:00]-[05:01]`; [cZh5YN0qjx8](https://youtu.be/cZh5YN0qjx8) `[04:00:01]`; [oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[01:05:02]`).
- **Pick-Two Narrative Triangle** (Sergey Buglak): `Roguelike / Linear Story / Gameplay` - pick two. Forcing a linear plot onto *The Unliving* hurt the loop; *Hades* succeeded at massive cost, and *Blue Prince* is a rare cross-run detective exception ([jguUs7Uz1Ro](https://youtu.be/jguUs7Uz1Ro) `[01:00:00]`, `[02:30:02]`).

---

## 3. Hooks, Outer vs Inner Emotions, 7 Win Conditions, and Triangle of Weirdness

### Outer vs Inner Emotions & Hook vs Anchor
Pasha separates game appeal into two sequential gates ([oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[00:05:00]-[00:20:01]`):
- **Outer Emotions** (pre-purchase): hook, concept, capsule/visual style, and developer persona. Earn the click and wishlist.
- **Inner Emotions** (post-purchase): gameplay loop, lore, secrets, and polish. Earn retention and reviews.
- Steam contains a graveyard of **96%-positive games with 50 reviews** because Inner emotions never matter if Outer emotions fail.
- Yaroslav (Critical Reflex / Inner Pocket) pairs **Hook** (pulls passersby into the store page) with **Anchor** (keeps players invested and powers word-of-mouth, e.g., *Outer Wilds*).

### Pasha's 7 Win Conditions (Civ 6 Metaphor)
Aim to stack **2-3 win conditions** simultaneously rather than betting everything on one ([oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[00:10:01]-[00:15:00]`):

1. **Budget / Production** (10/10+ scale; rarely reachable for small indies).
2. **Style** (distinct visual identity; *not* synonymous with "pretty").
3. **Weirdness (`шиза`)** (unforgettable bizarre premise, e.g., *Vangers*).
4. **Idea** (highest indie leverage per dollar, e.g., *Mage Arena* voice-spell casting).
5. **Trend / Meme** (timely cultural wave; high decay risk if late).
6. **Niche Knowledge** (deep enthusiast authenticity; e.g., niche simulation communities).
7. **Playtime / Addiction** (compulsive systemic replay loop, e.g., *Balatro*).

### Triangle of Weirdness (`треугольник странности`), 15-Second Rule, and Sakurai Test
- **Triangle of Weirdness** ([jguUs7Uz1Ro](https://youtu.be/jguUs7Uz1Ro) `[01:05:01]`; [oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[01:40:00]`; [GKoqISBCPD4](https://youtu.be/GKoqISBCPD4) `[00:55:02]`): map **Characters**, **Actions**, and **Setting**. Keep **2 axes familiar** and make **1 axis weird** so players grasp the fantasy instantly. In grounded realistic settings, raise *drama and stakes* instead of absurdity.
- **Kolya's novelty balance**: if the core mechanic is unusual, make the meta immediately readable; if the core is familiar, twist the meta ([jguUs7Uz1Ro](https://youtu.be/jguUs7Uz1Ro) `[01:05:01]`).
- **15-Second Rule** (Danya, IndieGo): if a viewer cannot imagine themselves playing the game within 15 seconds of seeing it, it will not sell ([oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[01:00:02]`).
- **Sakurai Honesty Test** (cited by Xkoster): answer honestly why a player would buy and launch your game *instead of* a cheaper proven hit (e.g., *Ultrakill*, *Deadlink*, or *Darkest Dungeon 1* on a $2 sale) ([oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[00:55:01]`).
- **Lateral thinking and role inversion**: play as the tavern keeper instead of the hero (*Tavern Manager Simulator*), or flip an entire mechanic on panel feedback - *Headkeeper* pivoted from an unreadable dark-pixel card battler into a domino battler on Danya's live suggestion, added Pasha as co-dev, upgraded art and music, and hit **~300k trailer views** ([i4DFelpBalk](https://youtu.be/i4DFelpBalk) `[00:05:00]-[00:10:02]`; [oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) `[01:40:00]-[01:45:00]`).

---

## 4. The 11-Ideas Kill List (Why Concepts Die Before Code)

Across 15 reviewed concepts in `oDXWTMOVvZM` (11 main plus bonus pitches), the same pre-code traps killed strong teams repeatedly:

| Trap | Case Example from `oDXWTMOVvZM` | Why It Dies / Fix |
| --- | --- | --- |
| Polished clone, zero hook | Cyber-glam FPS roguelike vs *Ultrakill* / *Roboquest*; "deckbuilder + anime girls" | Infinite budget only builds *Concord* or *Valorant*. Pass Sakurai's honesty test first. |
| `X + Y + Z` clashing tempos | *PalmSpin* (chess + slots + Russian roulette + *Liar's Bar*); *Lotta* (half-rhythm + farming + alchemy) | Slow tactics kill chaotic party pacing. Commit to half-rhythm or cut it (*Magic Blast* wisely cut deckbuilding). |
| Impossible solo scope | Solo WoW clone: **37 classes x 16 skills**, 3-faction World PvP ("400 years solo") | Scope to team size and realistic months, not nostalgia memory. |
| Boring core verb, zero pressure | *The Loopers* (space trash sorting without *Overcooked* chaos); *Sabi* (collect 5 flowers) | Add dread, clumsiness, time pressure, or a clear visible conflict. |
| Second-wave trend + crowded setting | Late *Buckshot*/*Liar's Bar* clones; generic sci-fi corridor shooters (*Space Bridge* VS-like panel anecdote: `"space is worst-selling setting"`) | Higher differentiation bar required (space hits like *FTL*, *Outer Wilds*, *Lethal Company*, and *Risk of Rain* succeed through standout identity, not generic tropes). |
| Hidden killer feature | Red Virtual-Boy autobattler (10x10 combo evolution absent from GIFs); *Cat Solitaire* (style only, no combat GIF) | Secrets matter only *after* purchase. Put the killer loop in the first GIF. |
| Premature silent Steam page | *Sabi* launched silently with **8 followers** | Scrapers mark the game old news and burn the one-shot Announce beat. Relaunch with an actual announce plus Playtest button. |
| Eye-searing / unstreamable UI | Monochrome red Virtual-Boy palette; heavy silent turn-based crunch | Protects neither player eyes nor streamer entertainment value. |
| Deferring visual hook until "later" | Megurt deckbuilder vs Devolver-backed stylized rival (~100k WL) | Visual hook is part of concept validation, not late polish. |

For storefront execution once a hook survives this kill list, see [[Steam Store Page Capsules Next Fest and Indie Marketing]].

---

## 5. Rapid Prototyping, Fractal Scope, and 2:30 Live Timing Audits

### 3-Pillar Brainstorm and 10-Slot Photoshop Buffer Clear
Before Ludum Dare 52 (3rd / 424 qualified), Xkoster opened Photoshop with **10 blank numbered slots** because empty space pushes the brain to fill it ([cQIXAOPGdV4](https://youtu.be/cQIXAOPGdV4) `[02:01]-[03:00]`). Dump every obvious idea plus Pinterest references to clear the cliche buffer (35 ideas generated live, then ranked for originality). Split concepts across three axes:
1. **Core mechanic** (what the player does).
2. **Visual style** (how it renders within your real art skill).
3. **Theme / narrative** (easiest axis to twist for freshness).

### 5-in-150 Rapid Prototyping Rules (`GKoqISBCPD4`)
Spinning random Genre/Setting/Twist wheels to build 5 live prototypes with Claude Code (intended 150 minutes, actual **4h 45m**) produced sharp empirical prototyping rules:

1. **Stay on a fast, familiar stack**: Game #1 (*Steam Robot Toilet*) used **Rust**; each edit took **5-20 minutes** (vs ~2 minutes in web HTML/JS), worsened by AI running heavy test suites. Verdict: *"performant pixel physics, zero game"* ([GKoqISBCPD4](https://youtu.be/GKoqISBCPD4) `[01:10:23]-[01:20:03]`; [cZh5YN0qjx8](https://youtu.be/cZh5YN0qjx8) `[00:40:02]`).
2. **Specify core verb + win/fail condition upfront**: never expect AI or vague briefs to invent the playable objective (`[01:25:00]`).
3. **Veto incompatible twists early**: Game #3 rolled "MMORPG + everything backwards"; even after rerolling to Tarot, building a live MMO on DigitalOcean died in ~10 minutes (`[02:25:01]-[03:00:06]`).
4. **Use `low effort` AI turns to keep designer agency**: `high effort` waits (25 min) turn you into a spectator; short iterations let you steer gameplay live on Games #4 and #5 (`[01:35:00]`, `[03:25:03]`).
5. **Kill dead cores fast and pivot toward emergent hooks**: *Valera 5D* dropped a generic arena for dual-world switching (cyber-prison vs homeless man fighting pigeons); Game #5 dropped "sausage tower defense" for a snowy 2000s shawarma/shell-game stall repaying a 2,500 RUB bandit debt in 7 nights (`[01:45:02]`, `[04:10:07]-[04:25:17]`).
6. **Ugly-first in-engine vs concept-art delusion**: *"Concepts always look cool... throw everything into the engine as fast as possible."* Place your live build side-by-side with a reference game to judge style and feel honestly (`[01:00:02]`).

### Fractal Scope and the 2:30 Semantic-Load Audit
During *Prygunets* (*Прыгунец*, a narrative platformer built with artist Tanya), Xkoster planned ~10 lore sections and spent 5-6 months assembling a demo before hitting **fractal scope expansion**: each platformer section broke into ~5 subsections, each needing micro-beats comparable to a full *Celeste* chapter ([2WEPJV0AIYA](https://youtu.be/2WEPJV0AIYA) `[00:00]-[03:01]`, `[14:05]-[24:05]`). Untextured blockouts and AAA-style "gym levels" did *not* save the level because genre intuition was missing (see [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]).

Audit every early playable slice with a **2:30 live timer** measuring semantic load / points of interest (`смысловая нагрузка`, `точки интереса`) per second: swaying grass, grapple hook, bug, lever, optional crate, first big puzzle at 1:30. Empty stretches lasting 10-20 seconds signal dead air requiring cuts or experiential beats.

### Cheap External Market-Validation Gates
Validate demand *before* burning 6-12 months of full production:
- ***Tiny Pack* web prototype** ([PWAOlEbDFQo](https://youtu.be/PWAOlEbDFQo) `[01:40:02]`): Xkoster froze unvalidated *Helldesk* (needed 7 more months) and built a ~2-day web slice with `<50%` of planned features. It hit **50,000 itch.io web plays**, validating *Dicewood*.
- **The GIF test**: *Potion Craft* built its first Unity prototype literally *"to make a GIF"* (`19,000` Reddit upvotes; [eUIA3dBx160](https://youtu.be/eUIA3dBx160) `[00:20:00]`, `[02:10:00]`). Sasha (*REPLACED*) cites a **500-like early GIF gate** ([P43KvvisBp0](https://youtu.be/P43KvvisBp0) `[01:45:00]`).
- **Paid micro-test**: in hindsight, Pavel (*Dead Weight*) recommends testing each prototype with a free Reddit post plus **$15 in Twitter/X ads** to measure clicks before committing ([z_mz3VvpIsg](https://youtu.be/z_mz3VvpIsg) `[00:10:02]`).
- **itch.io rough month-1 signal**: ~**10,000 views/month** from itch's Fresh tab indicates real pull; near-zero views flags an unattractive hook ([FgHohjWpO6Q](https://youtu.be/FgHohjWpO6Q)).

Cross-check loop depth in [[Core Loops Systems and Risk-Reward Tuning]], execution discipline in [[Indie Production Discipline Warmup and Finishing Games]], and deal-readiness in [[Indie Business Publishers Self-Publishing and Pricing]].

## Common Mistakes

- Designing from a blank page without naming structural references or mapping genre capacity (`ёмкость жанра`).
- Polishing a generic clone for months while deferring the Outer-emotion hook or assuming players will discover hidden mechanics later.
- Mixing 3+ clashing genre tempos (`X + Y + Z`), chasing second-wave trends into weak settings like space, or scoping solo games to MMORPG math.
- Prototyping 30-minute idea tests in slow, unfamiliar stacks (like Rust) or waiting passively on long `high effort` AI batches.
- Assuming untextured greybox/gym levels validate game feel on their own without genre fluency or a live 2:30 semantic-load check.
- Opening a silent Steam page with 8 followers or running a viral tech-demo clip with zero Steam page attached (*Shiver My Bricks* wasted 7M views).

## Checklist

- [ ] Named structural reference(s) separated from cloned identity elements, plus Level 0-3 *Slay the Spire* derivativeness check passed.
- [ ] Passed Sakurai's honesty test ("why play this over cheaper hit X?") and the 15-second playable fantasy rule.
- [ ] Stacked 2-3 of the 7 Win Conditions and verified the Triangle of Weirdness (2 familiar axes, 1 weird; high drama in realism).
- [ ] Verified solo/team position on Popularity vs True Dev Cost (including burnout, health, and pixel-art vs 3D labor).
- [ ] Cleared the 11-Ideas Kill List (no clashing tempos, no hidden killer feature, no premature silent Steam page).
- [ ] Validated ugly-first in a fast, familiar engine stack (any language/tool where you iterate rapidly) with core verb and win/fail condition written upfront.
- [ ] For commercial Steam targets, audited pacing/value and ran a cheap external micro-gate matching runtime constraints (GIF, Reddit + $15 test, Steam Playtest, or itch prototype; exempt jams, learning projects, and non-commercial art builds).

## Verified Primary References

All URLs verified `status == "ok"` in `download_manifest.json` (Russian auto-captions; speaker-cited figures and ASR uncertainties noted inline):

- [un09YfxH51Q](https://youtu.be/un09YfxH51Q) - Xkoster, *3 Совета Для Начинающих Инди Разработчиков* (`[00:00]-[02:01]` blank-page myth & `свежий`).
- [UWTk4ljrhYk](https://youtu.be/UWTk4ljrhYk) - Xkoster, *Лекция по геймдизайну от xk + Q&A N180* (`[00:10:02]-[01:00:01]` references, genre capacity, cost matrix, StS pyramid).
- [oDXWTMOVvZM](https://youtu.be/oDXWTMOVvZM) - Xkoster, Pasha, Danya, Yaroslav, *11 разработчиков прислали свои идеи нам на обзор* (`[00:05:00]-[03:25:02]` Outer/Inner emotions, 7 Win Conditions, pixel-art Steam data, 15 reviewed concepts).
- [GKoqISBCPD4](https://youtu.be/GKoqISBCPD4) - Xkoster, *ВЫ придумываете - я делаю: 5 игр за 150 минут N197* (4h45m rapid prototyping, Triangle of Weirdness, Rust vs web velocity).
- [2WEPJV0AIYA](https://youtu.be/2WEPJV0AIYA) - Xkoster, *ПУТЬ ИНДИ* (`[00:00]-[24:05]` fractal scope, 2:30 semantic-load audit, blockout limits).
- [cQIXAOPGdV4](https://youtu.be/cQIXAOPGdV4) - Xkoster, *15 часов в день чтобы сделать лучшую игру* (`[02:01]-[03:00]` 3-pillar brainstorm & 10-slot buffer).
- [jguUs7Uz1Ro](https://youtu.be/jguUs7Uz1Ro) - Xkoster, Mikhail, Semyon, Sergey, Kolya, *Стрим про роуглайки N133* (`[01:00:00]-[01:30:00]` pick-two triangle, Triangle of Weirdness, remix formula; 2026).
- [jEFzuT2wx4A](https://youtu.be/jEFzuT2wx4A) - Xkoster, Dima, Danya, Pasha, Yaroslav, *Прожариваем 10 игр N121* (`[00:55:02]`, `[02:30:02]-[02:45:01]` *Shiver My Bricks*, *Afterquest*).
- [i4DFelpBalk](https://youtu.be/i4DFelpBalk) - Xkoster, Yaroslav, Pasha, *Прожариваем 10 игр N200* (`[00:05:00]-[00:10:02]` *Headkeeper* domino pivot).
- [P43KvvisBp0](https://youtu.be/P43KvvisBp0) - Xkoster & Sasha Barabanov, *Интервью с гейм дизайнером REPLACED* (`[01:45:00]` 500-like GIF gate).
- [eUIA3dBx160](https://youtu.be/eUIA3dBx160) - Xkoster & Mikhail Cheprakov, *Стрим с разработчиком Potioncraft! N131* (`[00:20:00]`, `[00:40:00]`, `[02:10:00]` prototype-for-a-GIF).
- [PWAOlEbDFQo](https://youtu.be/PWAOlEbDFQo) - Xkoster, *Демо моей игры теперь в steam!* (May 2025; `[01:40:02]` *Tiny Pack* 50k validation).
- [z_mz3VvpIsg](https://youtu.be/z_mz3VvpIsg) - Xkoster & Pavel, *Продвижение своей игры от прототипа до паблишера* (2024; `[00:10:02]` Reddit + $15 test).
- [LJI3nwCEWpo](https://youtu.be/LJI3nwCEWpo) - Xkoster, *Как не застрять в разработке* (`[04:00]-[05:01]` 2D vs 3D effort).
- [cZh5YN0qjx8](https://youtu.be/cZh5YN0qjx8) - Xkoster, *18 Игр за 180 Минут N198* (`[00:40:02]`, `[04:00:01]` Rust velocity clarity, 2D vs 3D).
- [tS1FkrGh-HM](https://youtu.be/tS1FkrGh-HM), [C7_15hEj1vo](https://youtu.be/C7_15hEj1vo), [IfdlJyiGaV8](https://youtu.be/IfdlJyiGaV8), [FgHohjWpO6Q](https://youtu.be/FgHohjWpO6Q), [1OasTcGh8vk](https://youtu.be/1OasTcGh8vk) - Xkoster Shorts (idea mining, 2025 tag viability table, first-mover myth, itch ~10k/mo signal, *VS* complexity regression).
