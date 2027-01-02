---
title: Indie Production Discipline Warmup and Finishing Games
tags: [indie, production, scope, warmup, progrev, finishing, burnout, xkoster]
status: verified
---

<!-- tldr:start -->
- Run `ПРОГРЕВ` (Warmup) before coding: actively play current hits in your target genre until hooked and log every UI element, choice, and feature in a journal to calibrate real scope instead of building "cold."
- Calibrate scope to team maturity: treat `20-30%` of intuitive estimate as a solo/beginner de-risking heuristic (experienced teams calibrate from empirical 2-month velocity plus `50-100%` buffer), budget polish honestly by genre, and schedule a Point of No Return (`точка невозврата`) to defeat `"нужно подумать"` paralysis.
- Recognize the 3-Phase Drop Rubicon (many devs quit in Phase 1 architecture or Phase 2 art before reaching Phase 3 real game design), keep lightweight living docs instead of Waterfall GDDs, and formalize written roles/ownership/equity before commercial collaboration (especially with friends).
<!-- tldr:end -->

# Indie Production Discipline Warmup and Finishing Games

Starting strong is easy; finishing a commercial indie game without collapsing into scope creep, architecture rewrites, or burnout is rare. This guide distills Xkoster's production discipline frameworks alongside hard-won studio lessons from Hypnohead (*The King Is Watching*), Nice Play Games (*Potion Craft*), *KLETKA*, *Dead Weight*, and *Dicewood*. Speaker estimates and personal models reflect 2024-2026 indie practice; adapt team sizing and jam cadence to your own constraints.

## 1. The ПРОГРЕВ (Warmup) Framework vs Cold Development

Most experienced developers build **`на холодную` ("cold")**: as veterans grow older and distance "me" from "my games," they stop actively playing hits inside their target genre and try to re-learn genre conventions *during* production ([DvXKYO1SutE](https://youtu.be/DvXKYO1SutE) `[00:00]-[04:00]`). Cold development produces poor mid-production judgment, blind scope guesses, and low motivation.

Run the **4-step `ПРОГРЕВ` (Warmup) protocol** before opening Unity:
1. **Play current hits in your target genre right now** - not vague memories from five years ago.
2. **Push past initial resistance until the hook clicks**: preparing for *Harvest 2* `[ASR: H 2]`, Xkoster hated survival games even after reading *The Art of Game Design* five times. He forced himself to play *Forager* until the conversion hook clicked emotionally and structurally.
3. **Journal every UI element, choice, and location**: log concrete features across 1-2 playthroughs to trigger a "cold sweat" reality check on real production scope ([BywoulwFSnk](https://youtu.be/BywoulwFSnk)).
4. **Harvest two outputs (or abort early)**: concrete **reference grounding (`насмотренность`)** and an **emotional spark** to carry you through hard months. If playing the genre leaves you cold, abort before wasting half a year.

Treat gamedev as craft work first: sometimes professionals must study genres they do not instinctively crave so ideas spark organically rather than theoretically.

---

## 2. Scope Math: 20-30% Rule, 4 Jam Postulates, and Empirical Scheduling

### The 20-30% Scope Heuristic (Uncalibrated Solo / Debut Teams)
Beginners often budget 100% of perceived capacity assuming zero friction, ignoring illness, harder bugs, hidden coupling, and motivation decay; in practice, **100% expands toward 300%** (echoing `pi = 3.14x` and Parkinson's Law). For first-time or uncalibrated solo teams, Xkoster recommends planning a scope you believe you could finish **2-3 times over** ([un09YfxH51Q](https://youtu.be/un09YfxH51Q) `[02:01]-[04:01]`). Experienced teams with historical sprint/milestone velocity should calibrate directly from measured throughput plus explicit risk buffers instead of applying a flat percentage.

### Ludum Dare 52 Postmortem and 4 Jam Postulates
In a 15h/day LD52 sprint placing **3rd / 424 qualified games** (`>= 20` ratings), Xkoster formalized four postulates from earlier jam failures ([cQIXAOPGdV4](https://youtu.be/cQIXAOPGdV4) `[01:02]-[19:01]`):
1. **Single-screen minimalism**: constrains visual and level-design sprawl immediately.
2. **Proven, low-cost base system with twist potential**: prevents building a "dead system" and burning half the sprint.
3. **Playable core in `<= 3` hours**: leaves ~27 working hours for balance, feel, and polish.
4. **Strict theme fit**: earns instant readability with voters.

Execution tactics that carried LD52 across the line:
- **Pre-jam warmup**: run a mini-jam beforehand to enter peak speed on Hour 1.
- **Close the loop early**: add the 1,000-resource quota bar and a simple Victory screen *before* adding the boss so the build is always shippable.
- **Day-2 playtest triage**: play for 20 minutes taking written notes *before* coding so caffeine fatigue does not distort priorities.
- **Playtest till nausea**: run tight tweak-and-play loops until sick of playing, because each player gives only one first impression.

### Commercial Debut Timelines and Solo Velocity Math
- **First commercial target** (Pavel, *Dead Weight* retrospective, 2024): target **6 months (max 1 year, playable core in 2 months)** - not 2 years ([z_mz3VvpIsg](https://youtu.be/z_mz3VvpIsg) `[01:45:00]`).
- **Realistic solo daily hours** (Xkoster, 2025): `24h - 12h sleep/eat - 8h day job = ~4h/day` before fatigue. Solo timelines stretch quickly without teammates ([0gM6ukYYTOI](https://youtu.be/0gM6ukYYTOI) `[02:00:02]`; [PWAOlEbDFQo](https://youtu.be/PWAOlEbDFQo) `[00:05:05]`, `[01:50:02]`).
- **Empirical velocity formula**: measure actual content units completed over **~2 months**, sum remaining units, and add a **+50% to +100% buffer**. Example: *Dicewood*'s Steam demo was planned as 1-2 months and shipped in **3 months** (`+50%` to `+100%` over original estimate).
- **Practitioner split on game jams**: Semyon (20-25 jams), Mikhail (*Potion Craft*), Kirill (*Force Reboot* / *KLETKA*), and Xkoster (36-50 jams) praise jams as perfectionism vaccines and calibration drills ([2rZOLxqtkvU](https://youtu.be/2rZOLxqtkvU) `[01:00:00]`). By contrast, Oleg (*KLETKA*) dislikes jams and prefers shipping commercial titles directly ([YhdpZ66Ijo4](https://youtu.be/YhdpZ66Ijo4) `[00:55:00]`). Pick the cadence that builds finished builds rather than endless half-starts.

---

## 3. Cheap vs Expensive Polish, Moving Horizon, and Point of No Return

### Cheap vs Expensive Polish (Up to 80% of Dev Time)
Despite sounding like final touches, **polishing (`полишинг`) can consume up to 80% of total development time** ([qFPWvL5Rbh8](https://youtu.be/qFPWvL5Rbh8) `[03:01]-[04:00]`). Budget differently by genre ([LJI3nwCEWpo](https://youtu.be/LJI3nwCEWpo) `[00:00]-[08:00]`):

| Polish Bucket | Genre Examples | Why Cost Differs |
| --- | --- | --- |
| **Cheap polish** (`дешевый полишинг`) | Turn-based tactics, deckbuilders, static/card games, compact retro | Fewer collision edge cases, easier balance verification, predictable UI states. |
| **Expensive polish** (`дорогой полишинг`) | Action, shooters, platformers, *Vampire Survivors*-style crowds | Continuous physics bugs, subjective game feel, animation transitions, camera tuning (bullet hell sits mid-to-expensive). |

Two mental traps sabotage polish completion:
- **Moving horizon**: your brain draws a false finish line on the progress bar. What looks like 80% done often sits much farther out; budget **110-150% of perceived polish** (minimum 80-90%) so game feel actually lands (see [[Game Feel Juice Camera Shake and Audio-Visual Feedback]]).
- **Diagnostic excuses**: blaming "it was only 2 days" or "I have a day job" blocks honest skill diagnosis. Push fully to your perceived finish line so failures reveal your real craft ceiling.

### Point of No Return (`точка невозврата`) and Why Projects Die
Two-day jams finish because Day 2 enforces an automatic **Point of No Return**: feature work locks, and only polish remains. Multi-month projects drift in free fall with no scheduled lock-in line, tempting developers to rewrite everything indefinitely ([9OE7e9-UXD4](https://youtu.be/9OE7e9-UXD4) `[00:00]-[03:02]`).

- **#1 Red Flag Phrase**: **`"нужно подумать"` ("I need to think")** spoken mid-production signals immediate danger - unresolved design debt collided with growing asset mass.
- **Illustrative exponential cost of change**: changing a core decision in Month 1 costs **`1`** unit, Month 2 costs **`4`**, and late production costs **`8`** (context recall, tightly coupled scenes, prefab regressions).
- **Preparation creates discipline**: write task lists, cut lines, and exit criteria *before* crossing the Point of No Return. On *Prygunets* (*Прыгунец*), Xkoster crossed it unconsciously before micro-design was solved.

---

## 4. The Drop Rubicon, 4 Pivot Options, and Indie Dev Ladder (0-5)

### The 3-Phase Drop Rubicon
Tracking real indie mortality reveals why veterans and beginners alike accumulate nested `Archive/Archive` folders of dead prototypes ([2WEPJV0AIYA](https://youtu.be/2WEPJV0AIYA) `[25:00]-[38:01]`):
- **Phase 1 - Architecture obsession**: "my code sucks, let me restart cleanly!" (See pragmatic C# balance in [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]].)
- **Phase 2 - Art / VFX sink**: months tweaking shaders or sprites without closing a playable loop.
- **Phase 3 - Real Game Design** (~6-12 months in): almost nobody reaches this stage. Real game design happens behind closed doors when strangers tear the build apart and you must diagnose root causes without lying to yourself.

### 4 Decision Options After Major Quality Failure
When *Prygunets* failed early scrutiny after 5-6 months, Xkoster laid out four explicit choices ([2WEPJV0AIYA](https://youtu.be/2WEPJV0AIYA) `[04:00]-[13:01]`):
1. **Ship broken as-is**: guarantees a bad product.
2. **Total redesign**: risks repeating the same failure at a new scale after losing momentum and hype wave.
3. **Keep structure + execute micro-design + cut dead sections**: preserves learned assets and active momentum (chosen on *Prygunets*).
4. **Drop completely**: valid when market validation fails cleanly (check for a hidden 5th option outside narrow analysis blinders).

Respect sunk-cost cuts: *Potion Craft* threw away physical ingredient bags sitting on the shop table to eliminate legacy maintenance debt, reusing only the sprites in a clean barter UI ([eUIA3dBx160](https://youtu.be/eUIA3dBx160) `[02:45:02]`).

### 6-Stage Indie Developer Ladder (Levels 0-5)
Xkoster's candid progression map ([2WEPJV0AIYA](https://youtu.be/2WEPJV0AIYA) `[92:03]-[95:01]`):
- **Level 0**: drops everything; ships nothing.
- **Level 1**: ships constrained builds; never reaches real game design.
- **Level 2**: reaches game design without understanding why systems work.
- **Level 3**: reaches game design plus halfway marketing; ships playable secondary titles (where Xkoster rated himself in *ПУТЬ ИНДИ*).
- **Level 4**: executes full product cycles, finding a sustainable niche that supports the developer.
- **Level 5** (meme tier): capable of shipping anything, chooses not to.

Pair this with **Dream Game vs Dream Process**: Xkoster calls the "dream game" myth a lie beginners tell themselves; what sustains careers is enjoying a repeatable **dream process** ([h1xl0lxzE4s](https://youtu.be/h1xl0lxzE4s) `[00:05:10]`) with honest role clarity upfront ([Q2pRuE4V6jc](https://youtu.be/Q2pRuE4V6jc)).

---

## 5. Micro-Teams, Hiring Red Flags, Burnout Tells, and Living Docs

### Micro-Team Sizing and the Hypnohead Model
- **Micro-team cap (indie heuristic)**: many lean indie studios stay at **3-5 core developers** to avoid middle-management overhead (*KLETKA*, [YhdpZ66Ijo4](https://youtu.be/YhdpZ66Ijo4) `[02:10:01]`; Pavel manages ~3 personally, [z_mz3VvpIsg](https://youtu.be/z_mz3VvpIsg) `[01:05:00]`); funded AA/larger teams scale beyond 5 with explicit production management.
- **Hypnohead multi-team model** (Semyon, 2024; [asJzla_IXyY](https://youtu.be/asJzla_IXyY) `[00:05:01]-[01:10:00]`): 4 micro-teams (~15 total: 1 funded, 1 pitching, 2 paused), **one creative decider** breaking ties, ~1-in-20 interview pass rate (50-100 people cycled over 4 years), jams as stress tests, and 1-4 months of taste-sync before `"make it cool"` works.
- **Top PM interview question**: `"во что ты играешь?"` ("what are you actively playing?") to verify real `насмотренность`.
- **Hybrid compensation and written agreements**: combine modest pay with small rev-share rather than pure "enthusiasm" promises. **Never build commercial games *informally* with friends** without written roles, ownership, equity vesting, and decision authority - clear contracts let friend-founded studios succeed (*Supergiant*, *Team Cherry*, *Playdead*) without destroying friendships or ship dates.

### Hiring, Equity, and Volunteer Morale Rules
- **Instant coding red flag**: reject hires demanding *"2 weeks upfront to comb and refactor your code"* (*The King Is Watching*, [2rZOLxqtkvU](https://youtu.be/2rZOLxqtkvU) `[01:10:01]`).
- **Unreviewed volunteer rewrites**: an unpaid coder rewrote a core system unreviewed in *Dead Weight*, breaking the production build for **2-3 months** ([z_mz3VvpIsg](https://youtu.be/z_mz3VvpIsg) `[00:45:01]`). Require code review regardless of pay status.
- **Equity follows responsibility**: avoid lazy 50/50 defaults; align shares with decision ownership and sustained delivery ([PWAOlEbDFQo](https://youtu.be/PWAOlEbDFQo) `[01:55:02]`).
- **Motivate small/unpaid teams with real players**: nothing kills morale faster than building for zero audience. Show the team live playtesters reacting, waiting, and even criticizing ([wH87aodZl9A](https://youtu.be/wH87aodZl9A) `[01:50:00]`).

### Burnout Tells, Safety Nets, and Lightweight Documentation
- **Do not romanticize poverty**: quitting your day job into financial ruin backfires catastrophically if a game misses (heating off, food stress; [jEFzuT2wx4A](https://youtu.be/jEFzuT2wx4A) `[01:20:02]-[01:25:01]`). Keep a safety net or freelance ("multiclass"). Note AAA job security offers little shelter either: skeleton crew pre-prod -> hire ~60 for 1-3 years -> post-launch layoffs ([LAb_G1m0d0U](https://youtu.be/LAb_G1m0d0U)).
- **Poker "tells" of burnout** (citing *Do Hard Things*; [0gM6ukYYTOI](https://youtu.be/0gM6ukYYTOI) `[02:05:02]`, [PWAOlEbDFQo](https://youtu.be/PWAOlEbDFQo) `[01:25:00]`): watch irritability, waking 7x/night, and harsher critiques of others *before* conscious exhaustion hits. Schedule 30-minute zero-work "albatross" breaks.
- **Lightweight living docs beat Waterfall GDDs**: *Potion Craft* runs on Nuclino wiki + Google Sheets ([eUIA3dBx160](https://youtu.be/eUIA3dBx160) `[03:30:01]`); *KLETKA* uses daily tasks + shared mental goals ([YhdpZ66Ijo4](https://youtu.be/YhdpZ66Ijo4) `[01:50:03]`); Sasha (*REPLACED*) pairs light design notes with spreadsheets ([P43KvvisBp0](https://youtu.be/P43KvvisBp0) `[02:00:00]`); *The King Is Watching* dropped Notion only due to Android tablet lag ([2rZOLxqtkvU](https://youtu.be/2rZOLxqtkvU) `[02:15:03]`).

Cross-link your pre-production scope with [[Idea Validation Hooks and Rapid Prototyping]], loop rigor in [[Core Loops Systems and Risk-Reward Tuning]], and external testing discipline in [[Playtesting Critique and 18-Games Failure Taxonomy]].

## Common Mistakes

- Entering production "cold" without playing and journaling active genre hits until the core hook clicks.
- Planning 100% capacity, skipping buffer math, or treating polish as a tiny 10-20% trailing phase on action games.
- Letting multi-month projects float past an unscheduled Point of No Return while rationalizing `"нужно подумать"`.
- Restarting Phase 1 architecture or hoarding broken systems out of sunk-cost attachment instead of cutting dead scope.
- Building casually with friends, splitting equity 50/50 by default, allowing unreviewed volunteer rewrites, or hiring "refactor-first" programmers.
- Quitting day-job income prematurely and ignoring early physiological burnout tells.

## Checklist

- [ ] Completed `ПРОГРЕВ`: played current genre hits past friction and logged UI/features/locations in a scope journal.
- [ ] Calibrated scope to team maturity (`20-30%` heuristic for uncalibrated solo debuts, or empirical 2-month velocity plus `+50% to +100%` buffer for experienced teams) with a scheduled `точка невозврата` feature-lock date.
- [ ] Classified polish tier (cheap turn-based/card vs expensive action/crowd) and budgeted polish realistically for target stage.
- [ ] Closed the playable loop end-to-end early (goal, win/fail, restart) before adding secondary content or bosses.
- [ ] Defined team structure matching scope (often 3-5 core for lean indies, with clear creative decider, code reviews for all contributors, written agreements/vesting even among friends, and responsibility-linked equity).
- [ ] Set up lightweight living docs (Sheets + wiki/daily board) and exposed builds to real players to sustain team momentum.

## Verified Primary References

All URLs verified `status == "ok"` in `download_manifest.json` (Russian auto-captions; speaker-cited figures noted inline):

- [DvXKYO1SutE](https://youtu.be/DvXKYO1SutE) - Xkoster, *ПРОГРЕВ: Ключевой шаг для успешной разработки игры* (`[00:00]-[04:00]` warmup protocol).
- [BywoulwFSnk](https://youtu.be/BywoulwFSnk) - Xkoster Short (pre-production scope journaling).
- [un09YfxH51Q](https://youtu.be/un09YfxH51Q) - Xkoster, *3 Совета Для Начинающих Инди Разработчиков* (`[02:01]-[04:01]` 20-30% scope rule).
- [cQIXAOPGdV4](https://youtu.be/cQIXAOPGdV4) - Xkoster, *15 часов в день чтобы сделать лучшую игру* (LD52 postmortem, 4 postulates).
- [qFPWvL5Rbh8](https://youtu.be/qFPWvL5Rbh8) - Xkoster, *11 слов, которые используют гейм дизайнеры* (`[03:01]-[04:00]` 80% polish).
- [LJI3nwCEWpo](https://youtu.be/LJI3nwCEWpo) - Xkoster, *Как не застрять в разработке* (`[00:00]-[08:00]` cheap vs expensive polish, 110-150% horizon).
- [9OE7e9-UXD4](https://youtu.be/9OE7e9-UXD4) - Xkoster, *Почему мы бросаем проекты* (`точка невозврата`, `"нужно подумать"`, `1->4->8` change cost).
- [2WEPJV0AIYA](https://youtu.be/2WEPJV0AIYA) - Xkoster, *ПУТЬ ИНДИ* (`[04:00]-[38:01]`, `[92:03]-[95:01]` Drop Rubicon, 4 options, 0-5 ladder).
- [asJzla_IXyY](https://youtu.be/asJzla_IXyY) - Xkoster & Semyon, *Игра с джема до паблишера! Интервью с основателем Hypnohead* (2024; micro-teams, hiring, no friends).
- [2rZOLxqtkvU](https://youtu.be/2rZOLxqtkvU) - Xkoster & Semyon, *Стрим с автором The King Is Watching* (`[01:00:00]`, `[01:10:01]`, `[02:15:03]` jams, refactor-first red flag).
- [YhdpZ66Ijo4](https://youtu.be/YhdpZ66Ijo4) - Xkoster, Oleg & Kirill, *Интервью с разработчиками игры КЛЕТЬ* (`[00:55:00]`, `[01:50:03]`, `[02:10:01]` skipping jams, core team 3-5).
- [eUIA3dBx160](https://youtu.be/eUIA3dBx160) - Xkoster & Mikhail Cheprakov, *Potioncraft!* (`[02:45:02]`, `[03:30:01]` sunk-cost cuts, Nuclino + Sheets).
- [P43KvvisBp0](https://youtu.be/P43KvvisBp0) - Xkoster & Sasha Barabanov, *REPLACED* (`[02:00:00]` lightweight docs).
- [0gM6ukYYTOI](https://youtu.be/0gM6ukYYTOI) - Xkoster, *Геймдев бизнес $* (Jun 2025; `[02:00:02]-[02:05:02]` solo hours, burnout tells).
- [PWAOlEbDFQo](https://youtu.be/PWAOlEbDFQo) - Xkoster, *Демо моей игры теперь в steam!* (May 2025; `[00:05:05]`, `[01:25:00]`, `[01:50:02]-[01:55:02]` velocity buffer, equity).
- [z_mz3VvpIsg](https://youtu.be/z_mz3VvpIsg) - Xkoster & Pavel, *Продвижение своей игры* (2024; `[00:45:01]`, `[01:05:00]`, `[01:45:00]` debut timeline, volunteer rewrite).
- [jEFzuT2wx4A](https://youtu.be/jEFzuT2wx4A) - Xkoster & panel, *Прожариваем 10 игр N121* (`[01:20:02]-[01:25:01]` financial safety net).
- [h1xl0lxzE4s](https://youtu.be/h1xl0lxzE4s) - Xkoster, *Код ревью стрим - Slay The Spire 2 N145* (`[00:05:10]` dream process).
- [wH87aodZl9A](https://youtu.be/wH87aodZl9A) - Xkoster, *Steam Next Fest убит N195* (late 2026; `[01:50:00]` motivating small teams).
- [Q2pRuE4V6jc](https://youtu.be/Q2pRuE4V6jc), [LAb_G1m0d0U](https://youtu.be/LAb_G1m0d0U) - Xkoster Shorts (role clarity, AAA layoff cycle).
