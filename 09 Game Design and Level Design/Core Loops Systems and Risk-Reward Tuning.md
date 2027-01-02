---
title: Core Loops Systems and Risk-Reward Tuning
tags: [game-design, core-loop, mda, economy, risk-reward, tuning, balance, pseudo-rng, roguelike, xkoster, unity6, co-op, friendslop, progression, фарм, фармилки, кооператив, френдслоп, прогрессия, R.E.P.O., REPO, How to Fish, Content Warning]
status: verified
---

<!-- tldr:start -->
- Co-op extraction and progression: compare how *R.E.P.O.*, *How to Fish*, and *Content Warning* reshape the next run through haul-vs-survival risk, tool-enabled team mastery, and visible loss consequences.
- Use MDA, 10-30 second micro-loops, scarcity bands, and balance spreadsheets as complexity-appropriate lenses rather than universal dogma: reactive 1-HP games can tune by feel, horror drops below 15%, and atmospheric indies validate hooks with early look-dev alongside greybox.
- Replace vague "fun" (`интересно`) and pop-neuroscience "dopamine hooks" (`нейротрэш`) with concrete desired experience (`желаемый опыт`), closed systemic feedback loops (`A -> B -> C -> A`), interaction matrices, and meta-parameter transformers rather than cargo-cult `+5 HP / +5 dmg` picks.
- For systemic/multi-entity games, collapse stats to `eDPS`/`eHP`, anchor TTK from the weakest enemy using a Player Doll spreadsheet, validate with `1,000-10,000` Monte Carlo runs, and replace raw RNG with pity timers, entropy ramping, or shuffled bag draws.
- Deliver the game's core hook and distinctive verbs early before typical churn windows (in progression-driven commercial Steam games, front-load major toys inside the 2-hour refund window; exempt slow-burn narrative, cozy, or puzzle games from weapon-dump pacing), contain OP synergies per run (`контейнирование`), and expose optional "clean hands" risk bets rather than flat difficulty nerfs.
<!-- tldr:end -->

# Core Loops Systems and Risk-Reward Tuning

Strong visual craft cannot rescue a flat core loop, and dogmatic textbooks cannot replace playtest reality. Treat the models below as pragmatic lenses scaled to your genre and scope, mapped onto **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)** (note: Unity `6000.0` LTS reached EOL `2026-10-16`).

> **Concept-Framing Cross-Link**: Before diving into loop math, validate **Outer Emotions** (3-second capsule/GIF hook) vs **Inner Emotions** (gameplay retention), Pasha's **7 Win Conditions**, and the **Triangle of Weirdness** (2 familiar axes, 1 weird) in [[Idea Validation Hooks and Rapid Prototyping]]. Look up bilingual terms such as `грокать`, `пейсинг`, `Скиннер бокс`, and `диегетический` in [[Xkoster Game Design Vocabulary and Mental Models]].

## 1. Desired Experience (`желаемый опыт`) and MDA Decomposition

Use the Hunicke, LeBlanc, and Zubek MDA model as a two-way design lens, **scoped to your project**:
- Designers build **Mechanics** (rules, cooldowns, ammo limits, scoring formulas).
- Runtime play produces **Dynamics** (kiting, flanking, hoarding resources, pushing luck under pressure).
- Players feel **Aesthetics** (concrete desired experience, `желаемый опыт`).

**Reject empty labels**: As Xkoster (`2WEPJV0AIYA`, `[41:00]`-`[43:00]`) and *REPLACED* Senior GD Sasha Barabanov (`P43KvvisBp0`, `[00:40:01]`, `[02:10:02]`) warn, never treat "interesting" (`интересно`) or pop-neuroscience "dopamine hooks" (Celia Hodent's critique of `нейротрэш`) as design specs. Likewise, reject dogmatic "everything interesting must come from Core Mechanics" thinking: atmospheric sound, bell towers, scattering crows, rockfalls, and pacing sustain player engagement alongside mechanical verbs.

| Target Desired Experience | Desired Runtime Dynamic | Example Unity 6 Mechanic Lever |
| --- | --- | --- |
| Survival horror dread | Resource rationing and retreat evaluation | Tight inventory slots, slow reload interruptible by sprint, intentional deep scarcity |
| Action-combat mastery | Commit-and-punish spacing | Fixed attack startup/recovery frames, high parry payoff, stamina regen delay |
| Tactical stealth tension | Observation before movement | Clear enemy vision cones, loud footstep radius on sprints, finite distraction tools |
| Power-fantasy roguelike | Synergistic build escalation | Closed `A -> B -> C -> A` loops, contained OP combos per run, bursty reward cadence |
| Cozy exploration flow | Low-friction curiosity and collection | Zero fail-state traversal, visible distant landmarks, tactile craft feel |

Cross-check your target experience against [[Multi-Genre Art Direction Profiles]] so shape language, value key, and audio density reinforce the same emotion as the ruleset.

## 2. Three-Timescale Loop Architecture (Loops vs Arcs)

Following Daniel Cook's loop-and-arc model, structure gameplay across three nested horizons:

| Loop Layer | Target Cadence | What Happens | Failure Mode When Missing |
| --- | --- | --- | --- |
| Micro loop (Skill atom) | 5 - 30 seconds | Perceive cue -> execute input -> receive immediate audiovisual feedback -> update mental model | Controls feel unresponsive or repetitive with no skill ceiling |
| Macro loop (Session / encounter) | 2 - 15 minutes | Prepare kit -> enter arena/route -> manage risk-reward -> extract/bank progress -> upgrade | No tension curve, no strategic choice, flat pacing |
| Meta arc (Campaign / progression) | 30 minutes - 10+ hours | Unlock new verb, biome, narrative beat, or systemic twist that reshapes the micro loop | Content treadmill where later hours play identically to minute 10 |

**Nuanced prototyping rule**: Avoid hiding a broken 15-second micro loop behind a massive meta-progression tree. At the same time, recognize that visual/atmospheric hooks matter during validation - *Potion Craft* built its prototype "to make a GIF" (`eUIA3dBx160`, `[02:10:00]`), and Sasha warns you cannot properly evaluate combat or game feel without representative art (`P43KvvisBp0`, `[02:50:01]`).

## 3. Economy Faucets, Sinks, and Risk-Reward Tuning

Every currency, health pickup, ammo clip, or crafting resource obeys conservation flow (`Net Flow = Faucets - Sinks`). Unchecked faucets collapse tension; excessive starvation creates soft-locks.

### Genre-Scoped Pressure Targets (Heuristics, Not Universal Laws)
- **Action / shooter baseline pressure band**: A **20% to 70%** capacity window works well as a starting heuristic for consumable tension (ammo, healing, mana). Note deliberate inversions: **survival horror** intentionally drops below **15%** to force dread and flight, while **power-fantasy roguelikes / ARPGs** thrive on controlled abundance spikes and OP synergies before escalating threats.
- **Reward escalation ratio**: Pair riskier choices with meaningful payoff (typically **1.5x to 2.5x** return) while keeping baseline routes viable.
- **Anti-hoarding design**: Cap carry stacks tightly (3-5 medkits, 2-3 magazines) and add meaningful cross-uses (offense vs survival) so players spend tools instead of saving them for credits.

### Risk-Reward Patterns and "Clean Hands" Bets
- **Push-your-luck banking**: Streak multipliers or unbanked loot grow per room; dying before extraction drops unbanked value.
- **Multi-slider stakes (`азарт` / `ставки`)**: Let players balance multiple simultaneous risk sliders (HP investment, enemy distance, build greed; `UWTk4ljrhYk`, `[01:55:02]`). Excitement must be earned over play, rarely in minute 1.
- **"Clean hands" optional bets (`чистые руки`)**: Inspired by *The King Is Watching* (`jguUs7Uz1Ro`, `[02:05:01]`), let players *opt into* harder waves/modifiers for bigger rewards. When they overreach and lose, they blame their own greed, never the developer.
- **Visible missed content (`пропущенный контент`)**: Unreachable doors (*Dark Souls*), skipped forks, and sparse secrets create an illusion of immense depth - finding one secret makes players assume secrets lurk everywhere (`UWTk4ljrhYk`, `[01:45:01]`).

## 4. Unity 6 Tuning Workflow and Telemetry Hooks

1. Store numeric loop knobs (cooldowns, damage curves, drop weights, faucet/sink costs) in dedicated `ScriptableObject` assets so designers iterate in Play Mode without recompiling (see [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]).
2. Track tuning presets in version-controlled CSV/JSON or `ScriptableObject` assets scoped to complexity - simple reactive games do not need heavyweight Waterfall GDDs (*Potion Craft* ran Google Sheets + Nuclino wiki; *KLETKA* used daily task lists; `eUIA3dBx160`, `YhdpZ66Ijo4`).
3. Log compact internal playtest telemetry (TTK, death coordinates, damage source, resource % at encounter end, unused abilities, 3h/5h/10h milestones). Note the privacy trade-off from *Dicewood* (`PWAOlEbDFQo`, `[01:45:03]`): disable outbound network analytics in Steam demos to avoid OS firewall popups (write local Unity logs instead), while keeping web-build analytics enabled.
4. For Unity 6 CLI-driven telemetry setup in Unity 6.3 LTS / 6.7 LTS projects, route instrumentation to the official `using-unity` `instrument-game-telemetry` skill where applicable.

## 5. Practical Balance Math, Systemic Loops, Pseudo-RNG, and Indie Progression

Synthesized from Xkoster's GD lecture (`UWTk4ljrhYk`), Sasha Barabanov's *REPLACED* interview (`P43KvvisBp0`), and the 2026 Roguelike panel (`jguUs7Uz1Ro`):

### Closed Systemic Loops (`A -> B -> C -> A`) vs Cargo-Cult Upgrades
- **Anti-cargo-cult warning (`каргокульт`)**: Copying a "pick 1 of 3" menu filled with flat `+5 HP / +5 dmg / +1 speed` choices fails to create depth (`UWTk4ljrhYk`, `[01:15:00]`-`[01:20:04]`).
- **Triple-pendulum feedback (`A -> B -> C -> A`)**: Real *Vampire Survivors*-style depth links subsystems in closed cycles (e.g., `damage -> faster kills -> more XP gems -> faster evolutions -> stronger synergies`). Tuning `+10 damage` cascades across the whole cycle.
- **Two synergy invention methods** (`UWTk4ljrhYk`, `[01:30:01]`, `[01:40:09]`):
  1. **Interaction Matrix (`таблица взаимодействий`)**: List every noun, verb, and rule on both axes; connect random pairs (e.g., "hand not discarded" + "die on turn 5") to discover emergent game modes.
  2. **Meta-Parameter Transformers (`метапараметр`)**: Build central stats (such as Strength) with multiple **producers** (items, events, curses) and **consumers** ("convert Block to Strength"), plus clear thresholds reachable through multiple strategies ("0.5s stun at 20 Strength").

### Practical Spreadsheeting, `eDPS`/`eHP`, and Monte Carlo (Sasha, *REPLACED*)
- **No universal full-game sheet**: Sasha rebuilt balance spreadsheets from scratch across 6-9 projects (`P43KvvisBp0`, `[00:10:00]`). Intuition (`по наитию`) works only for simple 1-HP reactive games (*Hotline Miami*, *Katana Zero*); intuition-balancing 400 crafting recipes collapses when gathering time makes mushroom soup slower to craft than a steel sword (`[00:15:02]`).
- **Derivative metrics**: Collapse sprawling stats into `eDPS` (incorporating attack speed + crit) and `eHP` (armor + healing pools), then rank entities via `DPS x HP` strength score (`[00:50:00]`-`[01:05:00]`).
- **Transactional HP-drain and TTK anchoring**: Start from the weakest enemy, not arbitrary big numbers. Example: player `4 HP`, skeleton `1 dmg` (4 hits to kill player) and `5 hits` to die, assumed `75%` dodge, `2` potions restoring `3 HP` each -> `eHP = 4 + 3 + 3 = 10` (`[01:00:01]`).
- **Player Doll (`кукла игрока`) & simulations**: Test encounter tables against a spreadsheet model of a reasonable player (who spends potions instead of hoarding). For complex multi-entity games, spreadsheets beat visual graph tools like Machinations (`[01:35:01]`). Run **Monte Carlo simulations (`1,000-10,000` iterations)** in Python or Sheets and flag `> 60%-70%` winrate spikes as broken (`[00:35:03]`, `[01:35:01]`).
- **Incremental time-skip cheat**: Never manually test 25 hours of idle/incremental pacing; wire a **`x1,000,000` time multiplier** cheat so 20 hours resolves in ~10 minutes (`UWTk4ljrhYk`, `[01:25:04]`).

### Pseudo-RNG and Hidden Mercy
Humans misread probability (`50%` feels like `20%`). Sasha calls using raw true RNG in *Skyhill* combat (while using entropy in loot) his career-worst balance mistake (`P43KvvisBp0`, `[01:50:00]`-`[02:10:02]`, `[02:45:00]`):
- **Pity timer (`шанс жалости`)**: Guarantee a reward drop on the Nth roll after misses.
- **Entropy ramping**: Start at `25%`, add `+25%` per failed roll, reset on success (*Skyhill* food loot).
- **Bag / deck draw (`стопка / мешочек`)**: Pre-fill exact outcome ratios, shuffle, and draw without replacement so bursts stay bounded.
- **Calibrated perception tricks**: *Into the Breach* displays `15%-17%` grid resist while secretly raising odds as buildings fall; *Baldur's Gate 3* enables Karmic Dice by default in combat. (Note: speaker recalls *XCOM* double-95%-miss informally; exact independent probability is `0.05^2 = 0.25%`.)

### Early-Session Hook Front-Loading, Bursty Cadence, and Meta-Progression
- **Uneven front-loading (progression-driven commercial Steam games)**: Because Steam allows refunds under **2 hours** and ~20% of players drop at early skill checks (*Elden Ring* first boss cited by Sasha), front-load **3 of 5 core weapons/tools inside the first 2 hours** instead of pacing 1 every 2 hours evenly (`P43KvvisBp0`, `[01:20:00]`-`[01:25:00]`). Exempt slow-burn narrative, cozy, or puzzle games, where front-loading tone, hook, and core verb clarity matters more than weapon dumps.
- **Bursty reward cadence (`рывками`)**: Deliver upgrades in exciting clusters rather than flat linear drips - anticipation beats the reward (`UWTk4ljrhYk`, `[01:55:02]`).
- **Intentional OP synergies & containment**: *"Ideal balance is always boring balance"* (`P43KvvisBp0`, `[01:25:00]`). Contain game-breaking combos per run (`контейнирование`, *Balatro*, *Elden Ring*). Avoid knee-jerk PvE nerfs: in *The King Is Watching*, nerfing an OP king triggered Steam review backlash (`2rZOLxqtkvU`, `[01:45:01]`-`[01:50:02]`).
- **Meta-progression discipline (`jguUs7Uz1Ro`, `[01:40:00]`-`[01:50:03]`)**: *"Better no meta than bad meta"* (*Spelunky*). Never dump a massive coin-locked stat tree upfront (*King Is Watching* lesson); use **staggered reveals** (*Slay the Spire 2*) and **4 unlock triggers**: (1) passive over time, (2) on **loss**, (3) on **win**, (4) via **challenges**. Keep the pick-two triangle in mind: **`Roguelike / Linear Story / Gameplay`** (rarely excel at all three; *Blue Prince* is a rare exception, `[01:00:00]`, `[02:30:02]`).

## Co-op Progression and Friendslop Runs | Friendslop and co-op progression

After a run, ask the squad to finish the sentence "Next time we will...". An answer like "buy a better rod" says little about gameplay evolution; "you launch it, I shoot it mid-air, then we swap" describes a new way to play. The three case studies below ground those design decisions. Public sources describe the mechanics; the design questions, takeaways, and prototype outline belong to UnityArtVault.

| Game | Immediate Run Tradeoff | Carryover Across Runs | Best Used When |
| --- | --- | --- | --- |
| *R.E.P.O.* | Valuable haul doubles as a weapon, sacrificing payout value to stun threats | Better gear and higher extraction quotas across runs | You want squad debate over what to risk on extraction |
| *How to Fish* | Trick catches pay extra and change how teammates combo with the same fish | Gear, island progression, collection goals, and execution skill | You want old verbs to stay interesting after upgrades |
| *Content Warning* | Danger both threatens survival and supplies viral footage | Multi-day view quotas, gear cash, shared replay clip, and recovery runs | You want squads to remember specific failures and plan goals |

### *R.E.P.O.* | Haul as Both Quota and Defense

**Rule.** Players physically carry heavy, fragile valuables; payouts buy gear and weapons. In Museum v0.2.0, semiwork described scaling level size, enemy counts, and extraction quotas, tying stun capability to object mass while enemy hits deduct from an item's cash value ([semiwork store page](https://store.steampowered.com/app/3241660/REPO/), [Museum Update notes](https://store.steampowered.com/news/posts/?appgroupname=R.E.P.O.&appids=3241660&enddate=1761829298&feed=steam_community_announcements)).

**Design lesson.** One player mentally spent the haul value; the other sees a blunt stun tool right now. With quota surplus, spending value saves the run; near the quota edge, surviving can force a desperate replacement search.

**Transfer.** Show remaining quota and impact damage cost clearly to both players. Allow dropping the haul, retreating, or calling a teammate. Separate in-run upgrades from permanent profile unlocks. Test the same corridor across surplus and razor-thin quota states: if hitting is always optimal, raise value loss; if nobody tries it, improve affordance clarity.

### *How to Fish* | Mastery, Expedition, and Collection

**Rule.** Fishing and sales fund gear and weapons; trick shots boost payouts; quests and bosses unlock riskier islands and gear, while rare variants reward collectors. Players describe co-op tricks where one launches a fish and another shoots it mid-air (solo players swap tools after launch) ([How to Fish store page](https://store.steampowered.com/app/4001890/), [Steam community guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3786923803)).

**Design lesson.** Buying a weapon transforms how the rod itself is used, creating a tiny cooperative timing beat inside every catch.

**Transfer.** Separate three goals: baseline income, mastery-accelerated income, and boss/quest progression, keeping rare collectibles optional so bad RNG never blocks progression. Test both the baseline solo route and an experienced pair replaying the starter zone with new tools.

### *Content Warning* | Yesterday's Loss Shapes Today's Plan

**Rule.** Oxygen and camera battery cap each dive. Returning squads upload and watch the recording together; views decide the 3-day quota, ad cash funds gear, and sponsor contracts unlock cosmetics ([Content Warning store page](https://store.steampowered.com/app/2881650/Content_Warning/)). If the camera is lost with a day remaining, squads can return to recover it and extract the prior recording ([Lost & Found](https://contentwarning.wiki.gg/wiki/Achievements), [camera recovery guide](https://www.charlieintel.com/games/content-warning-how-to-get-camera-back-315611/)).

**Design lesson.** Risk-tolerance clashes arise organically (operator stays for footage while teammate wants to extract), and shared playback turns one player's panic into a squad artifact.

**Transfer.** Even in a lightweight prototype, save the last-loss coordinates, item ID, and brief timestamps to display a route recap showing where plans split. Note that a static map recap tests recovery motivation, not the social impact of watching captured video together.

### Generalized Co-op Prototype Exercise | Extraction Terminal

Using the baggage-tag premise from [[Narrative Through Gameplay]], test one change at a time inside the same terminal room (two primary items, one spare order, moving conveyor):

| Variant | Single Addition | Decision and Cost | Playtest Question |
| --- | --- | --- | --- |
| Baseline | Console pings the matching tag with audio + visual direction | Check nearby item or chase higher-value ping | Can players complete one order without text instructions? |
| Haul Risk | Closing gates let players jam an item inside the gap, denting payout (`-20` on `110` pair vs `100` quota) | Sacrifice value to finish early or run a safer second loop | Who suggested the risk and how did remaining quota alter choices? |
| Team Mastery | First payout unlocks a portable catch chute (solo players can mount it) | One sets launch angle, partner catches; miss loops around | Did upgrades change player positioning and role swaps, not just earn rate? |
| Recovery Consequence | Lost item moves to a distant holding bay next shift with its tag still posted | Detour for old haul or grab two closer orders | Did the squad discuss the prior loss before departing, without creating a dead end? |

**Verification.** Test without voice chat, swap roles, reload after payout (verify single payout only), and confirm solo mount/unmount works. If upgrades only speed up currency gain without changing team execution, track economy speed separately from new gameplay skill.

## 6. Multi-Horizon Escalation and Persistence Curves

When extending playtime without filler maps or repetitive grind, stack complementary progression horizons inside compact reusable spaces:

- **Three-curve persistence ecosystem (IO Interactive, *Hitman: Freelancer*, 2023)**: separate slow linear `Mastery` (retained even on death), steady `Gear Wall` (items lost only if carried into a mission and abandoned), and a sharp `Shark-Fin` pool of generous utility tools wiped on campaign failure to restart improvisation ([IOI Blog, 2023](https://ioi.dk/hitman/blogs/2023/freelancer-difficulty-and-the-persistency-rules-of-freelancer-tools)). Label persistence rules plainly so losses feel systemic rather than unfair.
- **Discrete rule constraints over stat bloat**: layer new systemic requirements rather than flat HP/damage multipliers - *Slay the Spire*'s Ascension 1-20 tiers alter AI patterns, healing, and economy while segmenting telemetry ("data is evidence, not a conclusion", [GDC 2019 Vault](https://www.gdcvault.com/play/1025731/-Slay-the-Spire-Metrics)); *Balatro* scales `Chips x Mult` across five mutation vectors and embeds delayed mechanical teachers like late-run Joker shuffling ([Game Developer, 2024](https://www.gamedeveloper.com/design/balatro-creator-unveils-a-few-slick-signposting-strategies)); *Papers, Please* stacks one new verification rule per workday while weaving scripted beats into procedural queues ([Game Developer, 2014](https://www.gamedeveloper.com/design/road-to-the-igf-lucas-pope-s-i-papers-please-i-)).
- **Action-coupled time and variety-weighted quotas**: advance clocks only when players act or sail so push-your-luck greed feels self-authored (*Dredge*, [Game Developer, 2023](https://www.gamedeveloper.com/design/trawling-in-the-deep-how-black-salt-games-made-spooky-fishing-rpg-i-dredge-i-)), or reward distinct captured events with diminishing returns per repeat (*Content Warning*, [Press Kit](https://landfall.se/content-warning-press-kit)).
- **Genre boundary**: sharp reset curves and rising quotas suit roguelikes, extraction runs, and mastery sandboxes; exempt meditative or cozy games, where forgiving micro-completion thresholds (`95-98%` auto-clear with crisp audio chime in *PowerWash Simulator*) sustain calm flow better than punishment.

Deep dives: [[Sustainable Content Stretching and Escalation Design]], [[Story Guidance, Player Pull and Non-Linear Discovery]], and [[Boredom Breakers, Tonal Contrast and Social Pacing]].

## Common Mistakes

- **Cargo-cult upgrades**: Copying `1-of-3` UI with flat stat bumps (`+5 HP / +5 dmg`) instead of closed systemic feedback loops and interacting meta-parameters.
- **Unbound intuition on complex economies**: Tuning 400 crafting recipes or multi-role synergies by "common sense" without `eDPS`/`eHP` spreadsheets or Monte Carlo checks.
- **Using raw true RNG in single-player combat**: Creates miserable losing streaks that players perceive as broken; apply pity timers, entropy ramping, or bag draws.
- **Evenly back-loading core toys**: Hiding 60% of interesting weapons/builds past Steam's 2-hour refund window.
- **Nerfing beloved PvE builds**: Sterilizing fun broken runs in single-player games damages reviews faster than leaving OP combos contained per run.
- **Dumping locked coin-grind trees upfront**: Makes players feel artificially blocked before tasting the game's real verbs.

## Checklist

- [ ] Concrete desired experience (`желаемый опыт`) written in one sentence (no vague "fun" or "dopamine hooks") and mapped via MDA.
- [ ] Core loop creates closed `A -> B -> C -> A` feedback (verified with an Interaction Matrix or Meta-Parameter producer/consumer map, avoiding cargo-cult `+5` picks).
- [ ] Economy faucets, sinks, and scarcity caps match the target genre (20%-70% starting action band; lower for survival horror, bursty spikes for power-fantasy roguelikes).
- [ ] Complex/multi-entity games maintain a living `eDPS`/`eHP` Player Doll sheet, weakest-enemy TTK anchor, and `1,000-10,000` Monte Carlo check (with `x1,000,000` time-skip cheat for incrementals).
- [ ] Single-player randomness uses pity timers, entropy ramping, or shuffled bag draws when unlucky streaks cause frustration (exempt transparent tabletop/probability sims and classic roguelikes that promise unrigged math, or expose an explicit toggle like *BG3* Karmic Dice).
- [ ] Core hook and distinctive verbs appear early before typical churn windows (for progression-driven commercial Steam games, front-load major toys inside the 2-hour refund window; exempt slow-burn narrative, cozy, or puzzle games).
- [ ] Tuning constants live in `ScriptableObject` assets, and meta-progression uses staggered reveals / 4 triggers (or is intentionally omitted).

## Verified Primary References

- Robin Hunicke, Marc LeBlanc, and Robert Zubek (2004), *MDA: A Formal Approach to Game Design and Game Research*: https://users.cs.northwestern.edu/~hunicke/MDA.pdf
- Daniel Cook (2012), *Loops and Arcs*, Lost Garden: https://lostgarden.com/2012/04/30/loops-and-arcs/
- Unity 6.7 LTS What's New: https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Xkoster (2025-2026), *Лекция по геймдизайну от xk + Q&A №180* (cargo-cult upgrades, `A->B->C->A`, interaction matrix, meta-parameters, bursty rewards, missed content): https://youtu.be/UWTk4ljrhYk (`[01:15:00]`-`[01:55:02]`)
- Xkoster & Alexander "Sasha" Barabanov (2026), *Интервью с гейм дизайнером REPLACED* (`eDPS`/`eHP`, Player Doll, Monte Carlo, pity/entropy/bag RNG, 2h refund front-loading, neurotrash critique): https://youtu.be/P43KvvisBp0 (`[00:10:00]`-`[02:50:01]`)
- Xkoster & guests (2026), *Стрим про роуглайки №133* (meta 4 triggers, staggered reveal, clean hands bets, pick-two triangle, run containment): https://youtu.be/jguUs7Uz1Ro (`[00:30:01]`-`[02:30:02]`)
- Xkoster & Semyon (2025), *The King Is Watching* post-launch (PvE nerf backlash): https://youtu.be/2rZOLxqtkvU (`[01:45:01]`-`[01:50:02]`)
- Xkoster (2024), *ПУТЬ ИНДИ* (critique of dogmatic core-mechanics-only thinking): https://youtu.be/2WEPJV0AIYA (`[41:00]`-`[43:00]`)
- Xkoster & Mikhail Cheprakov (2025), *Potion Craft* interview (prototype-to-GIF, Google Sheets + Nuclino): https://youtu.be/eUIA3dBx160 (`[02:10:00]`, `[03:30:01]`)
- Xkoster (2025), *Dicewood* launch retrospective (local logs vs network analytics firewall popup): https://youtu.be/PWAOlEbDFQo (`[01:45:03]`)
- IO Interactive (2023), *Freelancer Difficulty and The Persistency Rules of Freelancer Tools*: https://ioi.dk/hitman/blogs/2023/freelancer-difficulty-and-the-persistency-rules-of-freelancer-tools
- Anthony Giovannetti (2019), *'Slay the Spire': Metrics Driven Design and Balance*, GDC 2019 Vault: https://www.gdcvault.com/play/1025731/-Slay-the-Spire-Metrics
- Justin Carter / LocalThunk (2024), *Balatro creator unveils a few slick signposting strategies*, Game Developer: https://www.gamedeveloper.com/design/balatro-creator-unveils-a-few-slick-signposting-strategies
- Game Developer (2014), *Road to the IGF: Lucas Pope's Papers, Please*: https://www.gamedeveloper.com/design/road-to-the-igf-lucas-pope-s-i-papers-please-i-
- Chris Kerr (2023), *Trawling in the deep: How Black Salt Games made spooky fishing RPG, Dredge*, Game Developer: https://www.gamedeveloper.com/design/trawling-in-the-deep-how-black-salt-games-made-spooky-fishing-rpg-i-dredge-i-
- Landfall Games, *Content Warning Official Press Kit*: https://landfall.se/content-warning-press-kit
