---
title: AI Pragmatism Craft and Avoiding AI Slop in Game Dev
tags: [indie, ai, ai-slop, craft, vibe-coding, steam-ai-tag, llm, xkoster]
status: verified
---

<!-- tldr:start -->
- Perceived AI slop IS real slop: audiences rarely boycott invisible coding assistance, yet visibly cheap AI capsules, melting upscales, default LLM UIs, and generic prose trigger instant value collapse and review-bombing.
- Craft is inseparable from art: as AI collapses the cost of code and average assets, elite human taste, art direction, authorial voice (`высказывание`), and gameplay feel become the decisive indie moat.
- Know what AI genuinely cannot do: original prose/dialogue (mean-averaging "Elias Thorn / lighthouse keeper" collapse), game balance/upgrade tuning, long-context D&D/stateful improvisation, and executive creative direction.
- Use AI pragmatically where it excels (coding, internal tooling, interactive algorithm visualizers, grammar cleanup, hand-redrawn proportion refs) under strict senior-engineer steering while avoiding sycophancy and long-thread drift.
<!-- tldr:end -->

Related local workflow: [[AI Agent Execution Discipline and Creative Quality Standards]].

# AI Pragmatism Craft and Avoiding AI Slop in Game Dev

By late 2026, arguing whether AI *should* exist in gamedev is obsolete; the real dividing line is **invisible human-steered tooling vs visible lazy slop**. This guide compiles Xkoster's late-2026 AI series, Alya Vilisova's publisher-scout audit, live vibe-coding experiments, and 18-Games teardown evidence. Keep in mind that platform policies, model behavior, and player sentiment shift quickly - treat percentages and anecdotes as late-2026 practitioner snapshots.

## 1. AI-Look Perception, Craft vs Slop, and Steam AI Disclosure Risk

### Core Perception Law & Craft Moat
Audiences do not punish AI itself nearly as harshly as outputs that *look* like contemptuously lazy AI slop ([xJ_qPsMG8r4](https://youtu.be/xJ_qPsMG8r4); [cUIiVmswEkQ](https://youtu.be/cUIiVmswEkQ)). Older bad games signaled amateur effort; modern **`ИИ слоп` (AI slop)** signals *"the dev cheapened out on us,"* collapsing `$15+` perceived value instantly ([w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[02:15:00]`). Craft is inseparable from art ([SfuAb5kF0_0](https://youtu.be/SfuAb5kF0_0)) - as code stops being a moat, human art direction, taste, and authorial voice (`высказывание`) determine survival.

### Steam AI Disclosure Risk & Review-Bombing
- **Chat poll caveat**: Xkoster's vibe-coded live poll showed ~**80%** (`82%` mid-poll) voting NO to auto-skipping the Steam AI tag ([w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[00:15:04]`). Flag sample bias explicitly: a loyalist tech-pragmatic audience pre-selected for nuance.
- **Harsh market reality for unknown indies**: in late Dec 2026, Xkoster warned that **putting the Steam AI tag on an unknown indie game is `"выстрел в ногу"` (shooting yourself in the foot)**, unlike heavily marketed AA/AAA releases (*Arc Raiders*; [wH87aodZl9A](https://youtu.be/wH87aodZl9A) `[01:00:01]`).
- **Documented backlash cases**:
  - Disclosing *temporary* AI placeholder cutscenes in a demo still triggered review-bombing ([w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[00:15:04]`).
  - *Total War: Shogun 2* AI-upscaled remaster (melting eyes/third hands) got review-bombed and pulled in 2 days (`[00:55:00]`).
  - *The Big Walk* faced PR backlash over ~10 lines of disclosed AI polish code (speaker-cited news; [ZbhBS_Ndq70](https://youtu.be/ZbhBS_Ndq70)).
  - **"AI police" false positives**: even human creators catch stray accusations (viewers accused Xkoster's own Shorts voice of being AI; [nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) `[00:15:02]`).

### Oct 2026 "Slop Fest" & itch.io Reality
- ~**1/3 of ~8,000 Oct 2026 Next Fest demos** disclosed AI ([w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[00:10:01]`). Yet live audits showed AI slop demos sitting at **`0-1` active players and `60-200` wishlists** (`[02:25:02]`; [wH87aodZl9A](https://youtu.be/wH87aodZl9A) `[00:35:02]`).
- itch.io purged terabytes of poorly optimized AI-generated spam under its quality guidelines ([Wsem2v2AII8](https://youtu.be/Wsem2v2AII8)).
- **Asset-pack reversal**: recognizable human-made Unity/itch packs (`Guns and Goblins`, *KLETKA* Sketchfab CC) now look *refreshing* beside AI slop, provided palette and lighting stay unified ([w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[02:30:00]`). See [[Reference Gathering and Style Bible]].

### Top Visual & UX AI-Slop Tells
- Over-saturated GPT Steam capsules (`нейрообложки`) - #1 instant skip tell (`w2q_gHAG4o8` `[00:25:00]`, `wH87aodZl9A` `[00:30:02]`).
- Extra fingers, melting hands, generic candle-hat enemies (*Odium 7*, [i4DFelpBalk](https://youtu.be/i4DFelpBalk) `[02:45:01]`).
- Default Claude loading screens (`#18`), identical green ping UIs, gender-swapping filler dialogue (`#10` in [cZh5YN0qjx8](https://youtu.be/cZh5YN0qjx8)).
- Flat polished sheen vs authentic human imperfection (*Undertale*'s 3-pixel hero paired with expressive hand art; [wH87aodZl9A](https://youtu.be/wH87aodZl9A) `[01:20:06]`).

---

## 2. What AI Genuinely Cannot Do (and Why)

> *"If you think AI can't write code, you have a problem with your head. If you think AI can make a game for you, you have an even bigger problem."* (Xkoster, [nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) `[00:50:00]`)

1. **Original prose, dialogue & brainstorming**: transformers output the *"mean voice of humanity"* - helpful for deterministic syntax, fatal for fiction. In Xkoster's live cross-model test, Gemini, ChatGPT, Claude, and DeepSeek repeatedly collapsed into **"Elias Thorn" / Arthur the lighthouse keeper** (and Russian DeepSeek repeated "Marina" + lighthouse 3x; [nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) `[00:25:10]-[00:35:01]`). Safety filters block dark/transgressive themes; raising temperature yields incoherence.
2. **Game balance & upgrade systems**: LLMs can write an upgrade menu, yet cannot balance even a simple Flash-game upgrade economy (`[00:20:02]`).
3. **Stateful long context & improvisation**: every model tested failed as a D&D Dungeon Master (`[00:25:10]`). Unlike humans who sharpen with practice, chat threads *degrade* over long sessions ([OKePTObk8vw](https://youtu.be/OKePTObk8vw)).
4. **Creative direction, distinctive 2D art & taste**: *"Ask Claude for unusual design, it draws average"* ([GKoqISBCPD4](https://youtu.be/GKoqISBCPD4) `[04:30:03]`). Cannot invent cohesive emotional cores (*Cowboy Bebop*) or unique visual identity ([nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) `[00:55:08]`; [w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[00:45:01]`).
5. **The Human Craft Barbell & Plateau Estimate**: average execution value collapsed while *elite* human creative craft rose in value ([nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) `[01:20:01]`). Xkoster cites diminishing model gains (`~5-20%` trending toward `5-6%`, speaker-cited estimate; `[00:10:01]`, [wH87aodZl9A](https://youtu.be/wH87aodZl9A) `[00:55:00]`).

---

## 3. Pragmatic Allowed Uses vs Hard No-Go Zones (Decision Matrix)

| Domain | Verdict | Practical Workflow / Guardrail |
| --- | --- | --- |
| C# / tooling / internal utilities | **USE (human-steered)** | Boilerplate, poll tools, Jira-to-test agentic flows; senior engineer owns architecture & code review ([DRgfii2j4S4](https://youtu.be/DRgfii2j4S4), [0AKgURfKyWw](https://youtu.be/0AKgURfKyWw), [nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) `[01:00:00]`). |
| Interactive algorithm visualizers | **USE** | Extract complex math/mapgen into step-by-step web visualizers with sliders to study code ([sb4-gwyams0](https://youtu.be/sb4-gwyams0), [h1xl0lxzE4s](https://youtu.be/h1xl0lxzE4s) `[00:40:03]`). |
| Open balance JSON analysis | **USE** | Feed public datasets (e.g., *Vampire Survivors* GitHub JSON) to study real curves ([_O1L9o4kfB4](https://youtu.be/_O1L9o4kfB4)). |
| Grammar & spelling check | **USE** | Proofread only; do *not* let LLMs rewrite voice or dialogue ([nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) `[00:35:01]`). |
| Proportion / sketch references | **USE internal only** | Fix rough paper sketches, then **redraw 100% by hand** so zero raw AI pixels ship ([w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[00:25:00]`). |
| Diegetic core gameplay AI | **USE (explicit premise)** | Voice/LLM interaction *is* the game (e.g., *Scam Simulator*; [w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) `[02:15:00]`). |
| Steam capsules, key art, UI, loading screens | **AVOID** | #1 instant slop tell and review-bomb magnet. Commission human artists or unify clean packs. |
| Writing, lore, dialogue, brainstorming | **AVOID** | Collapses into "Elias Thorn" cliches and erodes player trust in all text. |
| Economy balance, art direction, unsupervised QA | **AVOID** | Treat AI "like a junior" on tests; keep human judgment in command. |
| Strategic / objective advice | **AVOID blindly** | Run the **Sycophancy Test**: argue the opposite stance in the same chat and watch it flip ([fuw4VRhOM7I](https://youtu.be/fuw4VRhOM7I)). Keep executive decisions human ([7Ic4gDj1Y0U](https://youtu.be/7Ic4gDj1Y0U)). |

---

## 4. Vibe-Coding Reality Check & Senior Engineering Discipline

- **Vibe-coding convergence** ([Nv6AU1QBR0c](https://youtu.be/Nv6AU1QBR0c)): broad prompts inevitably collapse into module-level specs until serious vibe coders are practicing software engineering directly.
- **Junior-dev mirror** ([P-LNp_5fJmU](https://youtu.be/P-LNp_5fJmU); [h1xl0lxzE4s](https://youtu.be/h1xl0lxzE4s) `[01:10:01]`): prompting AI like a junior traps the project inside unrecoverable junior architecture. See [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]].
- **Live comparison lesson** ([cZh5YN0qjx8](https://youtu.be/cZh5YN0qjx8), [GKoqISBCPD4](https://youtu.be/GKoqISBCPD4)): Claude generated generic jam games in **1m 15s-1m 25s**, proving generic execution has zero moat left. Using `high effort` waits surrendered designer agency, while `low effort` iterations kept Xkoster steering core feel.
- **Post-AI custom-engine nuance** ([wH87aodZl9A](https://youtu.be/wH87aodZl9A) `[01:55:08]`; [GKoqISBCPD4](https://youtu.be/GKoqISBCPD4) `[01:05:00]`): Xkoster softened his strict anti-custom-engine stance for tiny focused games/tools where fighting heavy engine context costs more tokens than a minimal bespoke runtime - while still warning about cross-platform builds, UI tooling, and prefab ecosystems.

Audit shipped builds with [[Asset Quality Rubric and Blind Critique]], validate core hooks early in [[Idea Validation Hooks and Rapid Prototyping]], and reinforce store trust in [[Steam Store Page Capsules Next Fest and Indie Marketing]].

## Common Mistakes

- Shipping AI-generated Steam capsules, default Claude loading screens, melting AI upscales, or unedited LLM prose.
- Assuming "nobody minds AI placeholders" when disclosed demo placeholders have already triggered Steam review-bombing.
- Asking LLMs to invent core concepts, write game lore, balance roguelike upgrades, or run D&D-style stateful narrative without human rewrite.
- Accepting an LLM's first recommendation without running a sycophancy counter-argument or resetting long degraded threads.
- Delegating architecture and tests blindly ("junior-dev mirror") instead of steering structure like a senior engineer.
- Skipping a public demo out of AI-clone fear (code is no longer a moat; unique art and marketing are not cloned with code).

## Checklist

- [ ] Zero raw AI art, capsules (`нейрообложки`), melting upscales, extra fingers, or default LLM UI/loading screens anywhere in build or store page.
- [ ] All player-facing prose, lore, and dialogue written or fully rewritten by humans (zero Elias Thorn cliches or filler chatter).
- [ ] Economy/balance curves validated by human spreadsheets + Monte Carlo sims, not LLM guesses.
- [ ] Internal AI sketch references redrawn completely by hand before shipping.
- [ ] AI coding restricted to human-reviewed architecture, boilerplate, tooling, or algorithm visualizers; threads reset before drift.
- [ ] Sycophancy test applied before trusting AI on design/business trade-offs; human owns all executive decisions.
- [ ] Steam AI disclosure risk weighed honestly against current Valve policy and target audience expectations.

## Verified Primary References

All URLs verified `status == "ok"` in `download_manifest.json` (Russian auto-captions; late-2026 snapshots and speaker caveats noted inline):

- [xJ_qPsMG8r4](https://youtu.be/xJ_qPsMG8r4), [cUIiVmswEkQ](https://youtu.be/cUIiVmswEkQ), [SfuAb5kF0_0](https://youtu.be/SfuAb5kF0_0) - Xkoster Shorts (perceived slop rule, slop surge, craft = art).
- [w2q_gHAG4o8](https://youtu.be/w2q_gHAG4o8) - Xkoster & Alya Vilisova, *ИИ слоп и другие тренды стима 2026! N184* (Slop Fest, poll bias caveat, *Shogun 2*, `Guns and Goblins`, *Scam Simulator*).
- [nvCqoMoFdfc](https://youtu.be/nvCqoMoFdfc) - Xkoster, *Поговорим о том что ИИ не умеет делать N191* (Elias Thorn test, balance/D&D failure, craft barbell, plateau estimate).
- [wH87aodZl9A](https://youtu.be/wH87aodZl9A) - Xkoster, *Steam Next Fest убит N195* (late Dec 2026; `"выстрел в ногу"` AI tag, *Undertale* rawness, custom-engine reversal).
- [cZh5YN0qjx8](https://youtu.be/cZh5YN0qjx8) - Xkoster, *18 Игр за 180 Минут N198* (`#10`, `#18` Claude UI, 1m15s-1m25s vibe-coded comparisons).
- [GKoqISBCPD4](https://youtu.be/GKoqISBCPD4) - Xkoster, *5 игр за 150 минут N197* (`[01:05:00]`, `[04:30:03]` average design, `low effort` steering).
- [i4DFelpBalk](https://youtu.be/i4DFelpBalk) - Xkoster & panel, *Прожариваем 10 игр N200* (`[02:45:01]` *Odium 7* tells).
- [h1xl0lxzE4s](https://youtu.be/h1xl0lxzE4s) - Xkoster, *Slay The Spire 2 N145* (`[00:40:03]`, `[01:10:01]` visualizers, junior-dev steering).
- [fuw4VRhOM7I](https://youtu.be/fuw4VRhOM7I), [OKePTObk8vw](https://youtu.be/OKePTObk8vw), [Nv6AU1QBR0c](https://youtu.be/Nv6AU1QBR0c), [P-LNp_5fJmU](https://youtu.be/P-LNp_5fJmU), [sb4-gwyams0](https://youtu.be/sb4-gwyams0), [DRgfii2j4S4](https://youtu.be/DRgfii2j4S4), [0AKgURfKyWw](https://youtu.be/0AKgURfKyWw), [Wsem2v2AII8](https://youtu.be/Wsem2v2AII8), [ZbhBS_Ndq70](https://youtu.be/ZbhBS_Ndq70), [7Ic4gDj1Y0U](https://youtu.be/7Ic4gDj1Y0U), [_O1L9o4kfB4](https://youtu.be/_O1L9o4kfB4) - Xkoster Shorts (sycophancy, thread drift, vibe coding, junior mirror, Claude Code, itch purge, *The Big Walk*, JSON analysis).
