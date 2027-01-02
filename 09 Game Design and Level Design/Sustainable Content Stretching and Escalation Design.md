---
title: Sustainable Content Stretching and Escalation Design
tags: [content-stretching, escalation, replayability, roguelike, progression, rule-layering, systemic-design, economy, telemetry, slay-the-spire, balatro, hitman, freelancer, subnautica, botw, breath-of-the-wild, hollow-knight, hades, outer-wilds, inscryption, papers-please, dredge, hardspace-shipbreaker, powerwash-simulator, lethal-company, deep-rock-galactic, phasmophobia, content-warning, overcooked, edith-finch, iron-lung, unity6, контент, растяжение-контента, эскалация, реиграбельность, рогалик, прогрессия, наслаивание-правил, системный-дизайн, телеметрия]
status: verified
---

<!-- tldr:start -->
- Multiply the playtime yield of compact, handcrafted assets by layering three persistence horizons inside one reusable space: sharp run-reset loops force improvisation, mid-term unlocks recontextualize familiar routes, and slow persistent tracks reward failed attempts.
- Escalate through **discrete rule twists and spatial/time constraints** rather than flat `+10% HP` stat inflation or collectible filler: progressive daily verification rules, volatile hazards, multi-axis boss checks, and action-coupled clocks transform the same core verbs cleanly.
- Balance single-player and co-op systemic synergies for expressive combinations and delayed mechanical signposting (teach advanced concepts like card ordering via late encounters when players actually need them), supported by bracket-stratified telemetry as evidence rather than dogma.
- Respect scope and audience boundaries: keep reaction matrices tractable, add mitigation levers against early-run RNG walls, label resettable tool rules transparently, and avoid stretching minimal single-room premises past their novelty horizon or forcing genre twists onto players expecting an endless core loop.
<!-- tldr:end -->

# Sustainable Content Stretching and Escalation Design

Small teams cannot out-produce live-service giants in raw biome or cutscene count, and inflating runtime with identical corridors or "+500 coins" filler destroys retention. Acclaimed games stretch 2-to-5-hour asset footprints into dozens or hundreds of memorable hours by **recontextualizing compact spaces**, **layering composable constraints**, and **multiplying rule interactions**.

All Unity patterns target **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**. See companion guides [[Story Guidance, Player Pull and Non-Linear Discovery]], [[Boredom Breakers, Tonal Contrast and Social Pacing]], [[Core Loops Systems and Risk-Reward Tuning]], [[Systemic Content and Mechanics Matrices]], [[Interaction Depth and Systemic Object Design]], and [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]].

## 1. Transferable Frameworks for Zero-Filler Content Stretching

### Framework A: The Multi-Horizon Recontextualization and Compounding Engine
Synthesized from *Slay the Spire*, *Balatro*, *Hitman: World of Assassination* (*Freelancer*), and *Subnautica*.

Stretch engagement by overlapping three distinct progression horizons inside reusable spaces or rule systems:
1. **Run-Level Reset (Sharp "Zero to Hero" Ramp)**: Resetting consumables or deck state forces players to improvise with unfamiliar tools and neglected corners instead of repeating one solved loadout.
2. **Mid-Term Rule Recontextualization**: New starting vectors, rule-bending relics/Jokers, Escalation twists, or vehicle depth gates reframe familiar maps and cards as fresh optimization puzzles.
3. **Persistent Meta Growth (Soft Landing)**: Slow XP tracks, unlocked cosmetics, or permanent knowledge convert failed attempts into steady forward progress.

### Framework B: Tactile Constraint Escalation
Synthesized from *Papers, Please*, *Dredge*, *Hardspace: Shipbreaker*, and *PowerWash Simulator*.

Instead of building sprawling new worlds, turn **physical space, attention, and time** into interlocking constraints layered onto one compact workspace. Keep the core tactile verb immediately rewarding (crisp micro-completion chimes, clear surface feedback), then progressively inject new verification rules, overlapping clutter, time-as-currency push-your-luck choices, and systemic hazards.

### Framework C: Systemic Multiplication and Bounded Abstraction
Synthesized from *Breath of the Wild*, *Hollow Knight*, *Inscryption*, *Lethal Company*, *Phasmophobia*, *Content Warning*, and *Overcooked*.

Replace one-off scripted content ("additive gameplay") with compact systemic matrices where elements, rooms, anomalies, or team roles combine multiplicatively. Simultaneously enforce hard design boundaries (such as *BotW*'s Rule 3 preventing materials from mutating materials directly, or *PowerWash*'s selective 8/10-feel vs 4/10-simulation realism split) so combinatorial QA and production cost stay tractable.

### Content-Stretching Lever Matrix

| Stretch Lever | Primary Multiplier | Asset Cost | Primary Risk / Anti-Pattern |
| --- | --- | --- | --- |
| Combinatorial synergies (*Slay the Spire*, *Balatro*) | Card/item/relic cross-products | Low-medium | Filler dilutions weaken drafting coherence |
| Discrete escalation tiers (*Ascension*, *Stakes*, *Hazard 0-9*) | Rule changes invalidating lazy habits | Very low | Copying as raw `+10% HP/damage` slider inflation |
| 3-horizon persistence (e.g., *Hitman Freelancer*: permanent career progression, session-risk gear, disposable run supplies) | Resetting supply pools on master maps (always rename to world fiction) | Low | Generic labels or poorly labeled wipes feel like unfair bugs |
| Daily rule-layering (*Papers, Please*) | One booth mutated across shifts | Low | Dumping 10 rules on Day 1 overwhelms players |
| Action-time and risk cycles (*Dredge*) | Daylight safety flipping to night risk | Low | Tedious refueling/drift busywork competing with time |
| World-phase mutation (*Hollow Knight* Infected Crossroads) | Reusing hub with new threats/blocks | Medium | Blocking core utility NPCs during late-game mutation |
| Rare long-tail anomalies (*Lethal Company*) | ~1% veteran-surprise spawns early | Very low | Unfair instant-wipe RNG with zero telegraphing |
| Variety-weighted scoring (*Content Warning*) | Diminishing returns driving deeper risk | Low | Repeating identical low-risk actions farms quotas |

### Domain-Native Horizon Naming and Named Escalation Ladders
Never ship generic placeholder labels like `"Curve 1 / Curve 2 / Curve 3"` inside a GDD, design table, save schema, or UI. Always rename the three persistence horizons to your game's own fiction:

| Persistence Role | Reset Rule | Generic Concept (Rename Before Shipping) | Example Domain-Native Replacements |
| --- | --- | --- | --- |
| Permanent career progression | Kept even on run/campaign failure | Slow linear growth | *Mastery Rank*, *Service Record*, *Guild Standing*, *Workshop Blueprints* |
| Session-risk gear | Lost only if carried into a run and abandoned/failed | Steady, bumpy ride | *Gear Wall*, *Locker Loadout*, *Issued Kit*, *Heirloom Rig* |
| Disposable run supplies | Generous drops, wiped cleanly on campaign failure | Shark-fin reset | *Freelancer Tools*, *Field Consumables*, *Rationed Stock*, *Expedition Charges* |

Likewise, replace vague bullet lists like "later zones get harder" with a **concrete named stage, district, or shift escalation ladder** where every rung explicitly pairs **1 new mechanic + 1 systemic twist + 1 mastery hook**:

| Named Stage / District / Shift | New Mechanic (1) | Systemic Twist (1) | Mastery Hook (1) |
| --- | --- | --- | --- |
| Opening Shift / Starter District *(replace with world name)* | Core verb + forgiving feedback loop | Clean baseline rules (no stacked hazards) | Optional efficiency target or clean-finish bonus |
| Second Shift / Mid-Tier District *(replace with world name)* | One new verification rule, tool, or hazard family | Combines new rule with the opening verb under light time/space pressure | Alternate route or shortcut unlocked via system mastery |
| Third Shift / Restricted District *(replace with world name)* | Secondary resource trade-off or multi-step objective | Partial visibility, layout shift, or competing priority disrupts habit | High-risk optional wager carrying session-risk gear |
| Peak Tier / Final Contract *(replace with world name)* | Rule inversion or counter-constraint check | Tests fluency across earlier mechanics without inflating HP sliders | Clean no-error run, score threshold, or persistent unlock |

## 2. Cross-Genre Case Studies: Deckbuilders, Sandboxes, Open Worlds and Progression Curves

### Slay the Spire: Rube Goldberg Synergies and Stratified Telemetry
Co-founder Anthony Giovannetti (GDC 2019) emphasized a decisive single-player design edge: unlike competitive card games where broken combos ruin another human's session, single-player deckbuilders come alive when rare synergies (such as Ironclad's Corruption + Dead Branch relic) ignite an explosive engine. Across 250+ cards and 150+ relics/items, Mega Crit targeted situational niches ("every card has a distinct place") rather than flat parity, aggressively cutting brainstormed filler.

Combat clarity and replay tension interlock through four mechanisms:
- **Enemy intent transparency**: Showing exact upcoming damage and debuffs turns fights into crisp deterministic optimization puzzles.
- **Multi-axis counter-pressure**: Encounters test divergent axes (scaling checks, burst checks, multi-hit checks, status-card bloat) so one dominant archetype cannot solve every Act.
- **Four nested horizons (FTL-inspired)**: Current turn math -> branching map pathing (Elites vs Campfires/Shops) -> visible Act Boss silhouette -> 20 Ascension tiers + Act 4 Heart + Daily/Custom climbs.
- **Ascension 1-20 as stretch and telemetry stratifier**: Tiers layer discrete constraints (stronger elites, reduced healing, starting curse, double Act 3 bosses). Mega Crit paired stratified pick-rate/win-rate metrics with 18,000+ structured Discord Feedbackbot notes, guided by the rule: "data is evidence, not a conclusion."

### Balatro: Multiplicative Scoring, Cultural Onboarding and Delayed Teachers
Solo creator LocalThunk overlaid standard playing cards and poker hands atop a Cantonese Big Two / *Luck Be a Landlord*-inspired score-attack engine purely for zero-friction onboarding: players already recognize Flushes and Full Houses, freeing 100% of cognitive bandwidth for synergies.

Its compact core stretches cleanly across five interlocking vectors:
- **Two-variable core (`Chips x Mult`)**: Separating additive `+Mult` from multiplicative `xMult`, evaluated strictly left-to-right across played cards and Jokers, produces legible exponential scaling curves.
- **Orthogonal mutation tools**: 150 Jokers (expanded from 120 during 1.0 planning), Tarot deck sculpting, Planet hand scaling, high-risk Spectral mutations, run-wide Vouchers, Skip Tags, and counter-constraint Boss Blinds. Numeric levers allow rapid tuning by "hanging a picture on the wall by feel."
- **"Extended Low-Calorie Tutorial"**: Early Four Fingers Jokers (4-card Straights/Flushes) create an immediate "shock/understanding/excitement" epiphany that rules can bend. Meanwhile, LocalThunk withheld Joker-ordering lessons from the intro because teaching order upfront is "way too early" to retain; instead, the late Amber Acorn Boss Blind flips and shuffles Jokers face down, teaching order sensitivity exactly when it matters.
- **Stakes and Endless Mode**: Borrowing the Ascension checklist idea 18 months into development, Stakes layer constraints (such as unsellable Eternal Jokers) across 15 decks, with Endless Mode letting victorious engines chase scientific-notation scores.

### Hitman: World of Assassination: Swiss Cheese Maps and the 3-Curve Ecosystem
Christian Elverdam describes *Hitman*'s compact maps (like Sapienza) as "a volume filled with connections, and these connections mean that you will never get lost... You don't have to backtrack necessarily, if you don't want to." Pipes, ledges, basements, and adjacent balconies turn one handcrafted location into a 10x-30x remixable clockwork.

Escalation layers build cleanly on top:
- **Location Mastery**: Unlocks new starting disguises, infiltration vectors, and smuggle drops that reshape optimal routes.
- **Escalations**: Per Torben Ellert (E3 2016), strip away story fiction to stack mechanical constraints across stages, forcing players out of comfort routes.
- **Freelancer 3-Horizon Persistence Ecosystem (IOI Blog, 2023)**: Stretches 20+ campaign maps into a roguelike using three distinct persistence horizons. IOI named them directly inside *Hitman*'s fiction - never leave generic `"Curve 1 / Curve 2 / Curve 3"` placeholders in a real GDD:
  1. **Mastery** *(permanent career progression - slow linear growth)*: Kept *even on death*, unlocking safehouse cosmetics and gear capacity.
  2. **Gear Wall** *(session-risk gear - steady, bumpy ride)*: Rarity-tiered persistent weapons lost only when carried into a mission and abandoned/killed; prestige objectives tempt players to risk rare pieces.
  3. **Freelancer Tools** *(disposable run supplies - dramatic shark fin)*: High-agency poisons, explosives, and lockpicks drop generously via safehouse crates and cheap suppliers, then **wipe completely on campaign failure**, creating repeatable "From Zero to Hero" arcs. Playtest feedback prompted IOI to add persistent collector variants of iconic tools (lockpick, coins, dart gun) to soften pain without flattening the cycle.

### Breath of the Wild, Subnautica, Hollow Knight, Hades and Outer Wilds
- **Breath of the Wild (GDC 2017)**: Replaced isolated scripted puzzles with a multiplicative **Chemistry Engine** built on three rules: (1) an element (fire, water, electricity, ice, wind) changes a material's state; (2) an element changes another element; (3) **a material cannot directly change another material** without an element or physical force mediating it. Validated first in a 2D NES-style prototype, allowing "physics lies" whenever textbook realism hurt feel.
- **Subnautica (GDC 2019)**: Crush-depth upgrades (Seamoth, Prawn Suit, Cyclops) map continuous exploration directly onto vertical meters without bloating horizontal map area.
- **Hollow Knight**: Softened ability gates (preserving non-softlocking skips like mosquito pogo-bouncing) plus late-game hub transformation (Forgotten Crossroads mutating into Infected Crossroads) keep backtracking fresh without authoring duplicate biomes.
- **Hades**: Optional Pact of Punishment Heat modifiers let veterans escalate difficulty and boss twists without locking narrative endings behind peak roguelike skill.
- **Outer Wilds**: The 22-minute loop turns one compact solar system into a dynamic physics clockwork that only needs simulation stability for roughly 20 minutes per cycle.

## 3. Indie Simulators, Horror Framing and Co-op Replayability

- **Papers, Please (Lucas Pope)**: Progressive daily rule-layering transforms one static inspection booth across shifting geopolitical days. Pope intentionally sized the wooden desk too small to lay out every paper flat simultaneously, turning workspace clutter and rubber-stamp physicality into spatial-cognitive pressure. A forgiving daily warning buffer before wage fines links clerical errors to family rent, food, and heat.
- **Dredge (Black Salt Games)**: Cut fuel management (tedious busywork) and wave-pushing drift physics to make **Time** the primary resource: sailing, fishing, dredging, and upgrading tick the clock, while standing still pauses it. Spatial Tetris hull grids (with hull damage disabling cells) turn every catch and engine upgrade into a physical packing puzzle multiplied by day-night risk ("Go Out > Get Fish > Sell > Upgrade > Go Out > Get Caught At Night").
- **Hardspace: Shipbreaker (Blackbird Interactive)**: Modular ships built specifically to dismantle cleanly into Processor, Furnace, and Barge bays scale across **Hazard Levels 0 through 9**, layering pressurized compartments, volatile fuel/coolant lines, and Class I/II reactors onto familiar hull templates.
- **PowerWash Simulator (FuturLab)**: Design Director Dan Chequer's **8/10 vs 4/10 realism rule** preserves 8/10 tactile feel (nozzle angles, soap, spray distance) while stripping simulation down to 4/10 (no tangled hoses, cords, fatigue, or dirty backsplash). Multi-stage dirt layers (grime, mold, rust) plus granular sub-part breakdowns stretch jobs into long meditative arcs.
- **Inscryption (Daniel Mullins Games)**: Failed Act 1 runs forge a persistent custom **Deathcard** (combining stats, blood cost, and sigils from the previous deck) that enters future run pools. Beating Leshy triggers full genre/perspective shifts (Act 1 cabin tabletop -> Act 2 top-down pixel RPG -> Act 3 industrial sci-fi table), unified on an indie budget via a downscaled `960x540` posterized "haunted cartridge" look.
- **Iron Lung (David Szymanski)** and **What Remains of Edith Finch (Giant Sparrow)**: *Iron Lung* stages an entire campaign inside one tiny stationary room by abstracting exterior ocean navigation into X/Y coordinates and on-demand snapshots. *Edith Finch* packs 13 distinct prototype vignettes inside one compact house; Ian Dallas advises: "Start with a feeling, not a story. Feelings are flexible enough to survive... After we have the feeling, we focus on prototyping gameplay because it takes so many iterations. We focus on story last and rewrite it all at the end."
- **Lethal Company (Zeekerss)**: Escalating 3-day scrap profit quotas keep risk pushing upward, while Patreon devlog math describes long-tail weighted spawns giving even early moons a roughly **1%** chance of late-game horrors so veteran squads never grow complacent.
- **Deep Rock Galactic (Ghost Ship Games)**: Procedural destructible caves combine with interlocking 4-class traversal synergy (Scout flares/grapple, Engineer platforms, Driller tunnels, Gunner ziplines/shield). Shared resource pools eliminate hoarding and intra-team competition across replayable biomes.
- **Phasmophobia (Kinetic Games)**: 3-of-7 evidence deduction across 20+ randomized ghost archetypes and distinct sanity hunt thresholds (with outliers like Demons hunting early) turns compact suburban houses into endlessly replayable investigative puzzles.
- **Content Warning (Landfall Games)**: Event-variety scoring evaluates distinct hazards/reactions inside the live camera frustum with diminishing returns for filming the same event repeatedly, mapped through a day-scaled Unity `AnimationCurve` driving squads deeper each cycle.
- **Overcooked (Ghost Town Games)**: Rather than merely speeding up timers or piling on recipes, shifting geometry (splitting trucks, ice floes, conveyor belts, periodic fires) periodically breaks established assembly lines and forces verbal renegotiation over identical core cooking verbs.

## 4. Unity 6 Implementation Patterns and Data Structures

### Pattern 1: Composable Rule-Layering and Escalation Pipeline (Slay the Spire / Papers, Please Style)
Stack Ascension tiers, Heat modifiers, daily rules, or relics as decoupled `ScriptableObject` hooks rather than sprawling `if (day >= 5)` branches.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

public interface IRunRuleModifier
{
    int ExecutionOrder { get; }
    void ApplyToContext(RunContext ctx);
}

[Serializable]
public sealed class RunContext
{
    public float enemyHealthMultiplier = 1f;
    public int startingCurses;
    public int maxPotionSlots = 3;
    public float shopPriceMultiplier = 1f;
    public readonly List<string> activeValidatorIds = new();
}

[CreateAssetMenu(menuName = "Design/EscalationModifier")]
public abstract class EscalationModifierSO : ScriptableObject, IRunRuleModifier
{
    public string modifierId;
    public int tierIndex;
    public string playerFacingConstraint; // Describe the discrete rule twist, not just raw HP bloat.
    public int executionOrder = 100;

    public int ExecutionOrder => executionOrder;
    public abstract void ApplyToContext(RunContext ctx);
}

public sealed class RunModifierPipeline
{
    private readonly List<IRunRuleModifier> _active = new();

    public void Rebuild(IEnumerable<IRunRuleModifier> modifiers, RunContext ctx)
    {
        _active.Clear();
        _active.AddRange(modifiers);
        _active.Sort((a, b) => a.ExecutionOrder.CompareTo(b.ExecutionOrder));
        foreach (var mod in _active) mod.ApplyToContext(ctx);
    }
}
```

Use the same composable pattern for *Papers, Please*-style inspection stacks via `DayRuleSetSO` holding ordered `IRuleValidator` assets (`ExpiryValidator`, `IssuingCityValidator`, `WeightScanValidator`), plus a `HybridEntrantQueue` mixing seeded procedural entrants with scripted story interruptions.

### Pattern 2: Three-Horizon Persistence Save Schema (Domain-Native Naming)
Enforce three overlapping persistence horizons directly inside your versioned save file (see [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]]). Rename fields and comments to your game's own fiction (for example, *Mastery*, *Gear Wall*, *Freelancer Tools* in *Hitman*) rather than leaving generic numbered curve labels:

```csharp
using System;
using System.Collections.Generic;

// Rename these fields to your game's own world vocabulary (avoid generic "Curve 1/2/3" labels).
[Serializable]
public sealed class CampaignSaveData
{
    // Permanent career progression (slow linear): NEVER wiped on failure.
    public int careerRankXp;
    public List<string> unlockedCosmetics = new();
    public List<string> unlockedStartVectors = new();

    // Session-risk gear (steady/bumpy): loses ONLY items tagged equippedForRun on failure.
    public List<GearItemRecord> lockerGear = new();

    // Disposable run supplies (shark fin): generous supply, wiped entirely on campaign failure.
    public List<string> disposableRunSupplyIds = new();

    public void ApplyCampaignFailure()
    {
        lockerGear.RemoveAll(g => g.equippedForRun && !g.isPersistentCollectorVariant);
        disposableRunSupplyIds.Clear();
    }
}

[Serializable]
public struct GearItemRecord
{
    public string itemId;
    public int rarity;
    public bool equippedForRun;
    public bool isPersistentCollectorVariant; // Softens pain while preserving the disposable-supply reset.
}
```

### Pattern 3: Deterministic Left-to-Right Score Cascade (Balatro Style)
Evaluate the full mathematical cascade into a pure `ScoreStep` list *before* driving animated playback, so speed toggles (`1x`, `2x`, `4x`) and pitch escalation stay 100% deterministic.

```csharp
public enum ScoreStepType { AddChips, AddMult, MultiplyMult, Retrigger }

public readonly struct ScoreStep
{
    public readonly string sourceId;
    public readonly ScoreStepType type;
    public readonly double delta;
    public readonly double runningChips;
    public readonly double runningMult;

    public ScoreStep(string sourceId, ScoreStepType type, double delta, double chips, double mult)
    {
        this.sourceId = sourceId;
        this.type = type;
        this.delta = delta;
        runningChips = chips;
        runningMult = mult;
    }
}
```

Play back queued steps with `pitch = 1.0f + stepIndex * 0.05f` and trigger a flaming shader threshold once `runningChips * runningMult >= targetScore`.

### Additional Unity 6 Escalation Building Blocks

| Mechanism | Unity 6 Implementation Pattern | Reference Anchor |
| --- | --- | --- |
| Bounded Chemistry Engine | `ElementType` bitmask + `MaterialTag` lookup in `ChemistryMatrixSO` (enforcing Rule 3: no material-to-material direct mutation); `Physics.OverlapSphereNonAlloc` on active emitters only | Breath of the Wild |
| Swiss Cheese connectivity audit | Editor NavMesh/waypoint graph check verifying every restricted zone has `>= 3` ingress/egress edges and zero dead ends `> 15 m` without loop-backs | Hitman |
| Action-coupled world clock | `ActionTimeClock` ticking only when `BoatVelocity > 0.05f` or active harvesting/dredging states run; feeds URP fog and `PanicAccumulationCurve` | Dredge |
| Polyomino hull grid | 2D cell bitmask `HullGridInventory` supporting `Vector2Int[]` footprints, slot tags (`Engine`, `Rod`, `Light`, `Cargo`), and `DamagedSlot` lockouts | Dredge |
| Modular ship dismantling | `StructuralConnectivityGraph` running connected-components splits on laser cuts to spawn independent zero-G `Rigidbody` chunks with recalculated mass | Hardspace: Shipbreaker |
| GPU dirt mask + forgiving snap | Per-part `R8`/`RGBA8` `RenderTexture` + `AsyncGPUReadback.Request` every `0.25s`; snap clean at `0.95f - 0.98f` | PowerWash Simulator |
| World-phase hub mutation | `WorldPhaseState` enum swapping Addressables additive sub-scenes or Prefab Variants (lighting, blocked doors, spawners) without duplicating scenes | Hollow Knight |
| Rare anomaly spawn table | Server-authoritative `WeightedEnemySpawner` using weighted `AnimationCurve` allowing ~1% late-game outlier rolls on early maps | Lethal Company |
| Frustum variety scoring | `ContentEventScorer` running `GeometryUtility.TestPlanesAABB` + occlusion raycast at `4 Hz`, multiplied by per-type `DiminishingReturnsCurve` and day `AnimationCurve` | Content Warning |
| Bracket-stratified telemetry | Local JSON run summary (`seed`, `tierLevel`, `offered[]`, `picked[]`, `relics[]`, `floorReached`, `killerId`, `victory`) computing `PickRate` and `WinRateDelta` | Slay the Spire |

## 5. Genre and Context Boundaries (Anti-Patterns)

- **Raw stat-slider "Ascensions"**: Scaling enemy HP/damage `+10%` per tier turns escalation into bullet-sponge tedium. Layer discrete systemic rules (AI shifts, economy friction, slot limits, starting hazards).
- **Treating raw win-rate telemetry as law**: Giovannetti warns high win rates often denote "win-more" picks drafted only by already-dominant decks. Pair telemetry with qualitative playtest notes ("data is evidence, not a conclusion").
- **Filler content bloat**: Adding mediocre cards, props, or "500 flags" dilutes synergy pools and flattens discovery density. Cut chaff aggressively.
- **Unmitigated early-run RNG walls**: On high-tier Stakes or quotas, dying before accessing meaningful economy or reroll decisions spikes frustration. Keep interest caps, rerolls, or reliable baseline scaling accessible.
- **Premature mastery tutorials**: Explaining Joker ordering or deep optimization tricks in minute 1 wastes working memory; embed delayed mechanical teachers mid/late run instead.
- **Opaque Shark-Fin wipes**: IOI's 2023 blog notes wiping safehouse tools broke immersion ("who burgled my safehouse?") when persistence rules felt unclear. Label reset vs persistent buckets explicitly and consider persistent collector variants of core utilities.
- **Escalating linear single-corridor levels**: Random targets and rule restrictions collapse immediately when a map lacks Swiss Cheese alternate routes, trapping players in unavoidable guard chokepoints.
- **Unbounded Chemistry matrices**: Ignoring Rule 3 (materials cannot directly mutate materials) triggers exponential QA blowups and softlocks.
- **Stretching minimal one-room premises past novelty**: *Iron Lung*-style blind coordinate navigation grows repetitive past roughly 1-2 hours unless paired with new mechanics or paradigm shifts.
- **Yanking endless-loop fans out of Act 1**: Mandatory genre switches frustrate players who bought a single aesthetic/loop (why *Inscryption* later shipped Kaycee's Mod). Signal paradigm scope or offer a pure endless mode post-launch.
- **Over-loading Day 1 onboarding**: Dumping all 10 verification rules on Shift 1 (*Papers, Please*) triggers immediate collapse; layer roughly one new rule per shift.
- **100.0% exact pixel clearance or refueling busywork**: Forcing players to hunt 2 invisible grime pixels shatters *PowerWash* flow, and stacking fuel/wave drift onto a Time currency clutters *Dredge* choices.
- **Un-telegraphed physics explosions**: Zero-G decompressions or reactor detonations without clear scanner/visual telegraphs read as engine bugs instead of player error.
- **Individualized co-op loot or silent-matchmaking interdependence**: Per-player mineral credit breeds griefing (*DRG*), while strict *Overcooked* interdependence stalls uncommunicative drop-in groups.
- **Pure-knowledge mystery replay limits**: Recognize that *Outer Wilds*-style zero-gating mysteries cannot be replayed blind once solved; plan scope and pricing around one unforgettable first playthrough.

## 6. Anti-Slop Verification Checklist

- [ ] **Discrete Escalation Ladder Audit**: Build a named stage/district/shift ladder where every rung introduces **1 new mechanic + 1 systemic twist + 1 mastery hook** (rather than abstract bullet lists or pure HP/damage sliders).
- [ ] **Domain-Native Persistence Naming**: Confirm GDDs, schemas, and stash UI replace generic `"Curve 1/2/3"` labels with the game's own fiction for permanent career progression, session-risk gear, and disposable run supplies.
- [ ] **Swiss Cheese Connectivity Test**: Verify restricted sandbox zones intended for replay/escalation expose `>= 3` ingress/egress vectors and zero dead ends `> 15 m` without loop-backs.
- [ ] **Closed Reaction Matrix Check**: Audit elemental/systemic matrices to confirm Rule-3-style bounds keep total state transitions enumerable and softlock-free.
- [ ] **Early-Run Survivability Simulation**: Run seeded playtests (or Monte Carlo checks) on top difficulty tiers to verify players reach meaningful economy/draft decisions before RNG can wipe them.
- [ ] **Persistence Label Clarity**: Show the save/stash UI to fresh testers; confirm they correctly predict which items survive death, which drop only if carried, and which wipe on campaign reset.
- [ ] **Bracket-Stratified Telemetry Review**: Segment pick rates and win rates by skill/difficulty tier before nerfing any card, tool, or weapon; flag potential "win-more" illusions.
- [ ] **Day-1 Rule-Load Check**: Verify the first shift, day, or match introduces at most 1-2 core rules before layering additional constraints.
- [ ] **Forgiving Completion Threshold**: For cleaning/collection/packing sims, confirm micro-completion auto-snaps cleanly (e.g., 95-98% heuristic) with unmistakable visual/audio confirmation.
- [ ] **Diminishing-Returns Exploit Check**: In scoring/quota games, try spamming one safe low-risk event repeatedly; confirm diminishing returns force escalation into fresher hazards.
- [ ] **Post-Launch Endless-Mode Question**: If your game mixes a curated campaign with a strong replayable core, document whether players can access an uninterrupted endless mode after completion.

## 7. Developer sources, interviews and analysis

Use the creator's own account or official material when attributing intent. Treat attributed interview answers as firsthand testimony; previews and reporting are context rather than a specification of the game's rules.

- Anthony Giovannetti, "'Slay the Spire': Metrics Driven Design and Balance" (GDC 2019 YouTube): https://www.youtube.com/watch?v=7rqfbvnO_H0
- Anthony Giovannetti, "'Slay the Spire': Metrics Driven Design and Balance" (GDC 2019 Vault): https://www.gdcvault.com/play/1025731/-Slay-the-Spire-Metrics
- Casey Yano, "'Slay the Spire': Success through Marketability" (GDC 2019 Vault): https://www.gdcvault.com/play/1025667/-Slay-the-Spire-Success
- Anthony Giovannetti interview, "Road to the IGF: Mega Crit Games' Slay the Spire" (Game Developer, Jan 22, 2020): https://www.gamedeveloper.com/game-platforms/road-to-the-igf-mega-crit-games-i-slay-the-spire-i-
- Anthony Giovannetti podcast, "#211 Slay The Spire - A Designers Deep Dive with Anthony Giovannetti" (The Game Design Roundtable): https://thegamedesignroundtable.com/211-slay-the-spire-a-designers-deep-dive-with-anthony-giovannetti/
- LocalThunk, "The Balatro Timeline" (Official Developer Blog, Mar 6, 2025): https://localthunk.com/blog/balatro-timeline-3aarh
- LocalThunk interview, "Balatro Interview - LocalThunk on an 'indie take on solitaire with a poker coat of paint'" (Rogueliker, Mar 7, 2024): https://rogueliker.com/balatro-interview/
- Secondary reporting: Justin Carter, "Balatro creator unveils a few slick signposting strategies" (Game Developer, Jul 17, 2024): https://www.gamedeveloper.com/design/balatro-creator-unveils-a-few-slick-signposting-strategies
- LocalThunk, "Balatro Creator LocalThunk Talks Inspirations and Jokers | Game Maker's Notebook Podcast" (AIAS): https://www.youtube.com/watch?v=b8CyE1svP2k
- LocalThunk, "The Making of Balatro (feat. LocalThunk) - Dear Dwyery #01" (Noclip Podcasts): https://www.youtube.com/watch?v=hIlL7QomlOk
- Christian Elverdam and Torbjorn Christensen interview by Phil Savage, "The making of Sapienza, Hitman's best level" (PC Gamer, Jan 3, 2017): https://www.pcgamer.com/the-making-of-sapienza-hitmans-best-level/
- IO Interactive, "Freelancer Difficulty and The Persistency Rules of Freelancer Tools" (Official IOI Blog, 2023): https://ioi.dk/hitman/blogs/2023/freelancer-difficulty-and-the-persistency-rules-of-freelancer-tools
- IO Interactive, "HITMAN 3 - Road to Freelancer" (Official IOI Blog, 2022): https://ioi.dk/hitman/blogs/2022/hitman-3-road-to-freelancer
- Torben Ellert interview, "Interview with Hitman's Torben Ellert - E3 2016 Stage Show" (GameSpot, 2016): https://www.youtube.com/watch?v=WjgFnE-IHLQ
- Hidemaro Fujibayashi, Satoru Takizawa, and Takuhiro Dohta, "Change and Constant: Breaking Conventions with 'The Legend of Zelda: Breath of the Wild'" (GDC 2017 Vault): https://www.gdcvault.com/play/1024562/Change-and-Constant-Breaking-Conventions
- Charlie Cleveland GDC 2019 preview, "Dive deep into the design of Subnautica at GDC 2019" (Game Developer, 2019): https://www.gamedeveloper.com/design/dive-deep-into-the-design-of-i-subnautica-i-at-gdc-2019-
- Jonas Boetel, "Subnautica Postmortem" (GDC 2019 YouTube): https://www.youtube.com/watch?v=fkjY_R7zQsM
- Ari Gibson and William Pellen interview, "The Making Of Hollow Knight" (Game Informer, Oct 15, 2018): https://gameinformer.com/2018/10/15/the-making-of-hollow-knight
- Greg Kasavin and Amir Rao interview by Bryant Francis, "Hades devs: accidentally inventing a subgenre was 'surreal'" (Game Developer, Feb 26, 2026): https://www.gamedeveloper.com/design/hades-devs-say-accidentally-inventing-a-subgenre-was-surreal-
- Alex Beachum and Sarah Scialli, "Road to the IGF: Alex Beachum's Outer Wilds" (Game Developer, Jan 27, 2015): https://www.gamedeveloper.com/design/road-to-the-igf-alex-beachum-s-i-outer-wilds-i-
- Daniel Mullins, "Sacrifices Were Made: The Inscryption Post-Mortem (Official Speaker Slides PDF)" (GDC 2022): https://media.gdcvault.com/GDC+2022/Speaker+Slides/GDC22_Inscryption_Post-Mortem.pdf
- Joel Couture (interview with Daniel Mullins), "How a game jam on 'sacrifices' became Inscryption" (Game Developer, March 2022): https://www.gamedeveloper.com/design/how-game-jam-sacrifices-became-inscryption
- Ian Dallas, "Weaving 13 Prototypes into 1 Game: Lessons from Edith Finch" (GDC 2018 YouTube): https://www.youtube.com/watch?v=0xVYVP0hxME
- David Szymanski interview on Back Log Banter, "The TRUE Story Behind Iron Lung | Dev Dive Interview with David Szymanski" (YouTube, December 2025): https://www.youtube.com/watch?v=-i6izWTD60w
- Lucas Pope, "Papers, Please Development Log" (TIGSource Forums, 2012-2013): https://forums.tigsource.com/index.php?topic=29750.0
- Lucas Pope, "Papers, Please Development Log #10" (dukope.com archive): https://dukope.com/devlogs/papers-please/tig-10/
- Game Developer (interview with Lucas Pope), "Road to the IGF: Lucas Pope's Papers, Please" (February 2014): https://www.gamedeveloper.com/design/road-to-the-igf-lucas-pope-s-i-papers-please-i-
- Chris Kerr (interview with Joel Mason, Alex Ritchie, and Mikey Bastiaens), "Trawling in the deep: How Black Salt Games made spooky fishing RPG, Dredge" (Game Developer, April 2023): https://www.gamedeveloper.com/design/trawling-in-the-deep-how-black-salt-games-made-spooky-fishing-rpg-i-dredge-i-
- Explosion Network (Nadia Thorne and Joel Mason retrospective), "How Dredge's Limitations Helped Shape One of its Biggest Strengths": https://explosionnetwork.com/how-dredge-limitations-helped-shape-one-of-its-biggest-strengths/
- Bryant Francis (interview with Trey Smith and Rory McGuire), "Integrating 'the nobility of work' into Hardspace: Shipbreaker" (Game Developer, July 2020): https://www.gamedeveloper.com/design/integrating-the-nobility-of-work-into-i-hardspace-shipbreaker-i-
- Elliot Hudson and Rory McGuire, "Forging Hardspace: Shipbreaker: Creating Processes for Original IPs" (GDC Summer 2020 YouTube): https://www.youtube.com/watch?v=MuScxiDIR5U
- FuturLab (featuring Kirsty Rigden), "World Intellectual Property Day - How did PowerWash Simulator come to be?" (FuturLab News, April 2023): https://www.futurlab.co.uk/news/world-intellectual-property-day-how-did-powerwash-simulator-come-to-be
- 80.lv (interview with Dan Chequer), "Level Design of PowerWash Simulator" (January 2024): https://80.lv/articles/level-design-of-powerwash-simulator
- FuturLab Developer Diary, "How PowerWash Simulator Levels Are Made" (YouTube): https://www.youtube.com/watch?v=mzD3-9o0Jpk
- Zeekerss, Public Patreon Development Logs (weighted spawn probability and dynamic difficulty math): https://www.patreon.com/zeekerss/posts/so-many-new-70340393
- Mikhail Akopyan, "Independent Games Summit: Developing a Live Game That Never Truly Left Early Access" (GDC 2023 Vault): https://gdcvault.com/play/1029177/Independent-Games-Summit-Developing-a
- Secondary reporting: Game Developer GDC 2023 coverage, "Developing a live game that never truly left early access with Deep Rock Galactic" (March 2023): https://www.gamedeveloper.com/marketing/developing-a-live-game-that-never-truly-left-early-access-with-deep-rock-galactic
- PC Gamer (interview with Daniel Knight), "'I don't actually play horror games': Phasmophobia's lead developer had no intention of making a horror game, but still kicked off a whole new genre" (June 2025): https://www.pcgamer.com/games/horror/i-dont-actually-play-horror-games-phasmophobias-lead-developer-had-no-intention-of-making-a-horror-game-but-still-kicked-off-a-whole-new-genre/
- Elie Gould, "Content Warning is giving you a chance to actually go viral by sending your best clips to the lost footage project" (PC Gamer, April 2024): https://www.pcgamer.com/games/horror/content-warning-is-giving-you-a-chance-to-actually-go-viral-by-sending-your-best-clips-to-the-lost-footage-project/
- Chris Kerr (interview with Ghost Town Games), "Road to the IGF: Ghost Town Games' Overcooked" (Game Developer, February 2017): https://www.gamedeveloper.com/design/road-to-the-igf-ghost-town-games-i-overcooked-i-
