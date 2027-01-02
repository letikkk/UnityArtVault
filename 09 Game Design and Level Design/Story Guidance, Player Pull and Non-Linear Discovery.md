---
title: Story Guidance, Player Pull and Non-Linear Discovery
tags: [story-guidance, player-pull, non-linear, curiosity, discovery, exploration, diegetic-ui, waypoints, rumor-graph, storylet, outer-wilds, breath-of-the-wild, botw, portal, half-life-2, valve, hades, tunic, hollow-knight, subnautica, hitman, firewatch, amnesia, soma, alien-isolation, edith-finch, inscryption, iron-lung, papers-please, dredge, hardspace-shipbreaker, powerwash-simulator, deep-rock-galactic, phasmophobia, lethal-company, content-warning, overcooked, unity6, ведение-по-сюжету, любопытство, нелинейное-исследование, открытия, квестовые-маркеры, диегетический-интерфейс, сюжетное-направление]
status: verified
---

<!-- tldr:start -->
- Replace mandatory quest arrows and exposition dumps with a layered Pull-Based Curiosity Stack: high-contrast physical hooks or landmark silhouettes draw attention, diegetic affordances let players pull context at their own pace, and deep answers reward comprehension rather than stat checks.
- Decide who makes the inference. If deduction is the challenge, keep observations separate from conclusions. If interpretation drives the story, let the player commit to a reading and see what follows. Optional interpretation help need not replace the original evidence.
- Scaffold player autonomy dynamically rather than permanently toggling guidance on or off: use opt-in tracks, radio breadcrumbs, or rough cartography to prevent early-game paralysis, then taper them off once tools and mental models mature.
- Match guidance strategy strictly to genre and camera grammar: sterile single-verb test chambers, zero-gating knowledge mysteries, silent mapless biomes, and timed walk-and-talk radio prompts each fail hard when copied blindly into mismatched genres or teams without sufficient authoring budgets.
<!-- tldr:end -->

# Story Guidance, Player Pull and Non-Linear Discovery

Players rarely hate following a story; they hate feeling herded by UI arrows that rob them of curiosity and deduction. Across acclaimed AAA, metroidvania, narrative indie, simulator, and co-op games, designers guide players reliably without heavy-handed waypoints by pairing **environmental curiosity**, **pull-based information delivery**, **mental-model alignment**, and **progressive autonomy handoffs**.

All engineering examples target **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**. For sibling design pillars, see [[Sustainable Content Stretching and Escalation Design]], [[Boredom Breakers, Tonal Contrast and Social Pacing]], [[Curiosity, Secrets and Discovery]], [[Narrative Through Gameplay]], and [[Invisible Tutorials and Adaptive Hints]].

## 1. Transferable Design Frameworks

Distilled across 26 cross-genre and indie systems, four transferable frameworks replace forced quest markers without stranding players.

### Framework A: The Pull-Based Curiosity and Affordance Stack
Synthesized from *Outer Wilds*, *Breath of the Wild*, Valve's *Portal* and *Half-Life 2*, *Tunic*, and *Hollow Knight*.

1. **Macro Hook (Attention)**: Grab the eye with a dramatic physical event, high-contrast silhouette, or horizon anomaly rather than a popup objective banner.
2. **Spatial Framing (Navigation)**: Use sightline occlusion, leading lines, warm-vs-cool luminance separation, and sound beacons so players voluntarily choose routes and spot detours.
3. **Pull-Based Context (Comprehension)**: Keep exposition optional and physically anchored in the world (translated logs, manual pages, radio prompts, eavesdropping). Players consume lore when curiosity peaks rather than clicking through walls of forced dialogue.
4. **Comprehension Gating (Payoff)**: Lock deep secrets and breakthroughs behind *understanding a rule or pattern that was already present* rather than arbitrary level thresholds or keycard inflation.

A deduction need not share one truth-checking structure. In [inkle's *Heaven's Vault*](https://www.inklestudios.com/heavensvault/), choosing a wrong translation can send the investigation in a different direction. Decide whether an incorrect reading should be tested against further evidence, become an interesting branch, or be corrected immediately. Walk the wrong path once: can the player tell what changed, and is their next action still meaningful?

### Framework B: Dual-Layer Information and Mental-Model Alignment
Synthesized from Frictional Games (*Amnesia: The Dark Descent*, *SOMA*), *Alien: Isolation*, *Iron Lung*, and *PowerWash Simulator*.

Thomas Grip's **4-Layers** model and **SSM Framework** separate the backend **System** (rules and simulation), **Story** (audiovisual surface), and **Mental Model** (what the player infers and imagines). Guidance improves immediately when every scene aligns gameplay verb, immediate diegetic goal, background context, and inferred mental model. Where information is deliberately partial (distant vent drool, grainy low-res snapshots, ambiguous audio hints), the player actively interrogates the environment instead of passively reading HUD text.

### Framework C: Progressive Guidance Scaffolding and Autonomy Handoff
Synthesized from *Subnautica*, *Hitman: World of Assassination*, *Hollow Knight*, *Hades*, and *Firewatch*.

Guidance is rarely binary (always-on GPS versus zero help). Strong games **scaffold early, then hand off ownership**:
- Start players inside readable, low-friction signposts (radio distress beacons, opt-in Mission Stories, rough bought maps, early single-variable test rooms).
- Embed every early signpost directly next to an intriguing deeper anomaly, mechanic, or rule violation.
- Taper or silence explicit prompts mid-campaign so players transition smoothly from guided onboarding to self-directed mastery.

### Readable affordances before added symbols | Design grammar

Make the natural geometry and action legible first: a broad reachable platform, a fitted handle or a matching opening can establish intent without a universal painted permission mark. Where the situation is genuinely ambiguous, add a world-appropriate cue or optional high-legibility overlay. Do not mistakenly turn absence of a decorative cue into an invisible gameplay prohibition; if a marker really is a rule (for example a puzzle about symbols), teach that rule through its consequences. Compare a clear and ambiguous case from the actual camera with markers disabled, hue removed and audio muted.

If labels or instructions grow, provide space to read them without reducing necessary type size. In a menu, reflow the actual controls and their navigation order, keep the same logical selection as they move, scroll focused controls into view and retain a reachable Back or Cancel even when no choice is currently eligible. For a physical prop, offer supported close inspection or an equivalent presentation drawn from the actual world state. Verify the alternate view still exposes the same choice or observation, not a simplified replacement rule.

### Guidance Channel Selection Matrix

| Guidance Channel | Best Player Feeling | Core Prerequisite | Key Failure Mode |
| --- | --- | --- | --- |
| Physical world-hook (exploding cannon, distant tower) | Intrinsic wonder, self-set goal | Distinct silhouette and readable contrast from spawn | Cluttered skybox hides the focal anomaly |
| Spatial sightlines and value contrast | Seamless, zero-UI navigation | Clear architectural hierarchy and lighting separation | Homogeneous corridors produce pure frustration |
| Non-inferential rumor / evidence log | Cognitive ownership ("I solved it") | Verified reachability graph with multiple clue paths | Log auto-writes conclusions, turning mystery into checklist |
| Progressive diegetic manual / lore fragments | Transgressive discovery, "aha" lens | Core mechanics remain readable; safe recall notes | "Lost thread" churn when returning after a break |
| Dynamic radio / storylet queue | Character intimacy, reactivity | Deep writing/audio pool or disciplined fallback rules | Repetitive barks or uncancellable walk-and-talk stalls |
| Social laser ping / shared workspace | Fast non-verbal co-op clarity | Shared team incentives and readable environmental cues | Individual loot greed or noisy uncalibrated voice comms |

## 2. Cross-Genre Case Studies: AAA, Metroidvania, Roguelike and Sandbox Pull

### Outer Wilds: World-Hook Questions and the Non-Inferential Rumor Log
At GDC 2021, Kelsey Beachum showed how Mobius Digital replaced quest chains with four root questions anchored to dramatic physical events rather than text dumps:
- **What is the Eye of the universe?** Nomai ruins on Timber Hearth's nearby moon, Attlerock.
- **What happened to the Nomai?** The Orbital Probe Cannon visibly firing and exploding overhead on wake-up.
- **Why are we in a time loop?** The Nomai statue activating inside the museum.
- **What is happening to the universe?** The sun going supernova after 22 minutes (originally 20 minutes in the 2015 IGF prototype).

Forced exposition occurs only at the very start and end; the average time until players investigate Nomai text ranges from 30 minutes to 2-3 hours. Every found Nomai spiral follows strict structural signifiers: unread spirals visually contrast with read text, the longest spiral branch generally holds the central insight, branch endpoints hold actionable clues, and nearly every node (all except 1-3 instances) simultaneously delivers a clue, world lore, and an individual character voice ("I" instead of monolithic "We").

Content spans three accessibility tiers: **Surface-level** (sparks questions), **Mid-level** (develops threads reached through clues or thorough exploration), and **Hidden** (requires specific prior knowledge and always houses answers). Each clue embeds "Previously / Story / Next" backward and forward links so players can enter the mystery web from any angle. Most importantly, the Ship Computer's Rumor Mode enforces a strict rule: **record only facts Mobius is 100% certain the player directly read, with zero deductive leaps**. Recall moves to UI; deduction stays in the player's mind. Mobius prototyped the entire mystery as a 2D Java Processing text adventure first to confirm zero dead ends before locking 3D levels, and used the 22-minute loop to stabilize irreversible planetary simulations (such as crumbling Brittle Hollow and Hourglass Twins sand transfer).

### Half-Life 2 and Portal: Chamber Pedagogy and Directional Form Language
Valve's *Portal* Developer Commentary (2007) and GDC 2008 post-mortem document an explicit isolation-to-mastery guidance pipeline:
- **Single-variable ramp**: Players master weighted buttons and cubes before receiving the portal gun. Early rooms enforce single-solution gates (glass barriers and a five-consecutive-portal sequence) so players cannot stumble forward without internalizing the verb. When testers felt overwhelmed combining energy-ball redirection with new movement ideas ("Overwhelmed players tend not to digest new information"), Valve inserted two ramp-up chambers and stripped energy balls out of the first double-fling room. In the final test chamber, Valve strips training cues ("take the training wheels off") before shifting to freeform escape spaces where earlier chambers can be bypassed by "cheating the system."
- **Spatial grounding and gaze coaxing**: Because testers initially thought portals entered another dimension, Valve placed a playing radio in the start room for audio continuity and aligned the first portal so players see their own orange-jumpsuit avatar. To make players look upward, Valve placed early exit portals on eye-level moving pistons that rise into position, and built a climbable-looking ladder that breaks after pulling gaze skyward. Where testers ran past the portal gun firing, Valve added a brief pause gate paired with particles and loud audio.
- **Shape grammar and value contrast**: Test chambers strip Half-Life 2 clutter so sharp angular geometry reads as inert architecture while round shapes (doors, cubes, buttons) denote interactables. Warm-vs-cool lighting (horizontal observation-room shadows pointing toward a warm-lit cube) and reflectivity contrast separate portalable from non-portalable walls at range. At GDC Lyon 2007, Viktor Antonov highlighted Half-Life 2's equivalent macro grammar: black-and-white value balance, everyday grounding (double cold-weather windows) to sell sci-fi contrast, and directional form ("horizontal is very normal, while there is something frightening about the vertical," anchored by City 17's looming Citadel).
- **Narrative-mechanics fusion**: Testers repeatedly abandoned the shield cube until GLaDOS voiced attachment to the Weighted Companion Cube; its forced incineration then taught the incinerator mechanic used later against GLaDOS. In the *Half-Life 2* 20th Anniversary Documentary (2024), Valve noted holding Ravenholm back until players had already mastered the Gravity Gun (originally an internal physics debug tool).

### Breath of the Wild: The Three-Scale Triangle Rule and Landmark Gravity
In CEDEC 2017 (summarized in Game Developer, 2023) and GDC 2017, Nintendo detailed replacing linear Sheikah Tower progression gates with elevated observation decks. Players climb high, spot horizon anomalies through their own scope, manually drop colored pins, and glide off into chains of self-selected detours.

Hyrule's terrain organizes visual pull through three functional triangle scales:
- **Large Triangles**: Distant peaks and major landmarks anchoring orientation across the horizon.
- **Medium Triangles**: Sightline occluders creating a deliberate navigation choice (climb over or go around) while hiding surprises behind the ridge.
- **Small Triangles**: Micro-tempo modulators altering immediate button inputs and concealing compact puzzles or camps every 30-60 seconds.

Universal climbing plus an early paraglider eliminate invisible walls and cushion impulsive curiosity against punitive fall deaths.

### Tunic: Knowledge-Locked Verbs and the Three-Phase Secret Lifecycle
In his GDC 2023 design session and interview, Andrew Shouldice frames secret discovery across three stages: **Ignorance** (unaware a thing exists), **Knowledge** (holding puzzle pieces and knowing something lurks), and **Understanding** (closure). *Tunic* intentionally stretches Phase 2 via a fragmented, illustrated diegetic instruction manual (complete with folds, coffee stains, and handwritten notes) printed in a mostly untranslated glyphic language that evokes reading a forbidden artifact ("transgression") while keeping basic icons, numbers, and select English signposts readable.

Crucially, core late-game verbs - notably the Holy Cross directional input sequences hidden in wall patterns and manual diagrams - operate from frame 1. Realizing a secret door or mechanic was accessible all along ("This Was Here the Whole Time") triggers a powerful perceptual level-up. Shouldice began with strict Directed Acyclic Graphs (DAGs) before softening them into a "mushy soup" full of alternate bypasses while maintaining a "semi-critical path" through orthographic camera framing, color contrast, and visual eye-pulling.

### Hollow Knight: Earned Cartography and Spatial Coherence
Team Cherry rejected auto-filling maps because "you can't feel like an explorer if you always know where you're going." Entering a new biome starts blind, relying on silhouettes, lighting, and Cornifer's trail of scattered parchment and distance-attenuated humming (deliberately silenced inside Deepnest to amplify horror). Buying Cornifer's rough sketch shows only major contours; rooms ink in only when resting at a bench with the Quill; player position requires equipping the Wayward Compass charm, trading combat notches for orientation until mental mapping matures.

Team Cherry abandoned an early procedural shuffling prototype ("it was a headache... wasn't fun from a storytelling perspective") in favor of a roughly 98% geometrically coherent map wrapped around Forgotten Crossroads (e.g., Blue Lake physically sits above City of Tears, explaining its constant rain). High uniqueness density replaces filler ("discovery, for us, doesn't just mean finding 500 flags or something. 500 coins. It means actually coming upon unique sights, unique characters, unique systems..."), and Team Cherry cut Boneforest while shrinking Deepnest specifically to respect players' cognitive map-retention limits ("Too long in Deepnest isn't good for anyone").

### Subnautica: Vertical Depth Chart and Radio-to-Silence Handoff
Charlie Cleveland audited every feature against one north-star pillar: "Thrill of the Unknown." Early prototyping mapped progression onto a vertical ocean cross-section (sunlit shallows -> kelp/mushroom zones -> dark caves -> volcanic alien sites), turning depth-pressure limits and oxygen capacity into a self-evident progression ruler.

To cure early open-world aimlessness without permanent quest arrows, *Subnautica* uses a player-triggered Radio system. Repairing the Lifepod radio feeds distress signals (and arcs like the Sunbeam rescue countdown and Degasi habitats) on the player's own schedule, each beacon dropping beside a deeper biome boundary or cave mouth. Mid-game, the radio falls silent: by then, PDA depth clues and upgraded vehicles hand full navigational ownership back to the player. Jonas Boetel's GDC 2019 postmortem notes that Early Access plus an in-client F8 feedback button (capturing coordinates, screenshot, and smiley-face sentiment) helped tune blueprint placement and validate environmental pulls like players' urge to repair the Aurora radiation leak.

### Hades: Run-Coupled Storylets and Mythic Signposting
Facing the lesson that *Pyre*'s branching story felt like a one-playthrough experience, Supergiant embedded story progression directly into *Hades*' roguelike loop. Rather than authoring linear dialogue trees across 21,000+ voiced lines (305,000+ words, roughly 30 voiced characters), every interaction acts as a conditional **storylet** tagged with world-state predicates (specific killer, equipped weapon/keepsake, low HP encounters, caught fish, serialized subplot flags), priority tiers, one-shot flags, and cooldowns. Culturally shared Greek god archetypes (Zeus = lightning, Poseidon = water/knockback, Hermes = speed, Artemis = ranged crits, Demeter = chill, Dionysus = hangover DoT) replace dense mechanical onboarding.

### Hitman: World of Assassination: Opt-In Stories and Sociological Space Grammar
At GDC Europe 2016 and GDC 2019, IO Interactive showed how **opt-in Mission Stories** act as theatrical training wheels teaching clockwork AI routines, while remaining toggleable (Minimal/Off) for mastery runs. Mette Poedenphant Andersen's six-tier **sociological space taxonomy** (drawing on Pierre Bourdieu's social capital/disguises and Erving Goffman's front-stage/back-stage model) lets architecture telegraph rules without floating icons:
- **Basic Public** (town square): zero enforcers, zero tension; safe observation pocket.
- **Public Purpose** (alleyways): zero enforcers; subtle quiet-action affordance.
- **Public Rule** (church): implied real-world norms and enforcers teaching trespassing safely.
- **Basic Private** (private alleys): low-danger trespassing breather space.
- **Private Professional** (kitchens): clear staff dress codes telegraph disguise rules visually.
- **Private Personal** (target bedroom/lab): rare intimate spaces revealing target psychology ("You shouldn't have too many of these, it should feel special").

## 3. Indie Horror, Atmospheric Narrative, Simulator and Co-op Pull

- **Amnesia: The Dark Descent and SOMA (Frictional Games)**: Every scene binds 4 layers - Gameplay verb, Narrative Goal, Narrative Background, and Mental Modeling. Feeding ambiguous audio/environmental traces recruits player imagination rather than exposing literal rules behind glowing hints.
- **Alien: Isolation (Creative Assembly)**: Diegetic motion-tracker pings and overhead ceiling vent drool communicate off-screen threat position honestly, teaching players to inspect ceilings and respect vents without floating threat chevrons.
- **What Remains of Edith Finch (Giant Sparrow)**: 13 self-contained family vignettes rely on one-off tactile gestures (swinging, snapping photos, chopping fish) that communicate emotion through muscle memory with zero tutorial walls. In Lewis's cannery scene, dual-stick splitting (repetitive fish chopping on one stick, expanding isometric fantasy maze on the other) physically enacts dissociation.
- **Firewatch (Campo Santo)**: With zero combat or fail states ("nothing in the woods can kill you or send you back to a checkpoint"), holding a diegetic paper map and compass keeps hands busy during hiking stretches. A data-driven, fact-scored dialogue system (inspired by Valve's fuzzy pattern matching) converts static barks into long, interruptible, resumable walk-and-talk conversations that pause cleanly when climbing. Live response timers explicitly author and track silence ("...Still there, Hen?") as an active relationship signal.
- **Inscryption (Daniel Mullins Games)**: Act 1 replaces floating UI with physical cabin props (brass tooth scale, turn-end desk bell, rule binder, intuitive sigil icons like a skunk for "stinky"). Sentient talking cards whisper escape-room nudges, inviting players to stand up from the table and discover that the true ruleset extends into the surrounding cabin.
- **Iron Lung (David Szymanski)**: Trapping players inside one welded, windowless submarine forces cross-referencing of X/Y coordinates, heading degrees, proximity pings, a static paper map, and slow, grainy rear camera snapshots. Spatial separation between front steering console and rear camera turns navigation itself into active suspenseful deduction.
- **Papers, Please (Lucas Pope)**: Day 1 teaches one rule (valid Arstotzkan passport). Subsequent daily bulletins add requirements (permits, matching issuing cities, weight discrepancies, vaccinations, contraband scans) that narrate geopolitical crises directly through paperwork instead of exposition cutscenes.
- **Dredge (Black Salt Games)**: When shrinking island travel distances for crisp pacing, Black Salt intentionally placed towering mountains to block sightlines toward late-game biomes, applying "what players can't see, players can't want" to keep curiosity focused on the current archipelago.
- **Hardspace: Shipbreaker (Blackbird Interactive)** and **PowerWash Simulator (FuturLab)**: *Shipbreaker* pairs a diegetic helmet HUD with readable modular ship hulls (Processor, Furnace, Barge destinations) to guide extraction order without paused manuals. *PowerWash* authors up to three layered dirt types (grime, mold, rust) and brightens base surfaces so high-contrast grime guides pathing organically across large levels, backed by a pulsing dirt-highlight scan.
- **Co-op Pull (Deep Rock Galactic, Phasmophobia, Lethal Company, Content Warning, Overcooked)**: *DRG* binds a universal contextual laser pointer to one input (scanning minerals, hazards, objectives, and jokes with matching voice callouts) so silent teams navigate pitch-black caves. *Phasmophobia* frames 3-of-7 evidence gathering inside a deductive journal, turning small houses into investigative puzzles. *Lethal Company* routes ship-terminal radar dots and radio banter into team exploration pull. *Content Warning*'s single diegetic video camera forces cameramen toward danger to frame monsters, teammates, and chaos for quota views. *Overcooked* leverages the universal cooking mental model plus scrolling ticket queues to explain objectives instantly.

### Forensic Clue-Graph Closure, Diegetic Error Read-Back, and Repeat-Visit Instrument Evolution

*The Case of the Golden Idol* developers traced the steps behind a deduction and used playtests to find accidental shortcuts. *Return of the Obra Dinn* gives players records and scenes they can cross-reference. *Outer Wilds* invites players to revisit a place with new knowledge, and *Her Story* lets a word heard in one clip become the next search. Treat those as different ways of exposing evidence. A notebook can preserve what a player saw while leaving contradictory testimony open to interpretation. [Color Gray Games interview](https://www.gamedeveloper.com/business/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving), [Lucas Pope's development log](https://dukope.com/devlogs/obra-dinn/), [Alex Beachum interview](https://www.gamedeveloper.com/design/road-to-the-igf-alex-beachum-s-i-outer-wilds-i-) and [Sam Barlow interview](https://www.gamedeveloper.com/audio/road-to-the-igf-sam-barlow-s-i-her-story-i-)

Draw each required conclusion back to evidence a player can actually reach in a permitted visit order. Walk the graph in reverse and forward. For every clue, name the inference it supports, a competing explanation it rules out, or the later observation that makes its significance clear. Label optional atmosphere separately. Check timestamps, access, units and locations against the world's physical history. Preserve deliberate ambiguity and valid alternate deductions. Repair orphaned evidence, circular prerequisites and accidental physical contradictions.

*Papers, Please* builds fluency through repeat inspections and introduces changing rules through the booth. In an original instrument puzzle, let the player repeat one normal measurement, recognize a broken assumption and recover with the equipment at hand. For example, an empty balance once settled at zero. On return it settles two divisions high. The old pencil witness mark and a known check weight still give independent evidence of an offset. Let the player inspect the pan, re-zero it and reweigh the disputed sample. The log retains their earlier readings and marks which ones they repeated. A player who missed the change can return to the sample with fresh evidence and keep the rest of the investigation. [Lucas Pope's inspection-game development log](https://dukope.com/devlogs/papers-please/tig-01/)

Make the error read-back available at the instrument. A stable offset at both zero and the check weight distinguishes a displaced zero from a changing load. Show the observed marks and the player's comparison, leaving the diagnosis and corrective action to them. On the next visit preserve the repaired zero and the pencil mark, or show who serviced the balance. Check first visit, changed visit, recovery, leave/return and save/reload from the player's side. Wear should change a decision while the original evidence remains legible.

## 4. Unity 6 Implementation Patterns and Data Structures

### Pattern 1: Non-Inferential Rumor Graph (Outer Wilds / Phasmophobia Style)
Decouple authored world facts from UI node state. Derive every visual marker exclusively from `HashSet<string> unlockedFactIds` so logs never infer un-observed conclusions.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

public enum ClueTier { Surface, Mid, Hidden }
public enum RumorNodeState { Hidden, RumorQuestionMark, ExploredMoreRemaining, Complete }

[Serializable]
public struct FactEntry
{
    public string factId;
    [TextArea(2, 4)] public string rawObservationText; // Directly observed fact only; zero deduced leaps.
}

[Serializable]
public struct RumorEdge
{
    public string targetNodeId;
    public string unlockFactId; // Edge appears only once this exact fact ID is logged.
    public string edgeSummary;
}

[CreateAssetMenu(menuName = "Design/KnowledgeNode")]
public class KnowledgeNodeSO : ScriptableObject
{
    public string nodeId;
    public ClueTier tier;
    public Vector3 worldPosition;
    public List<FactEntry> facts = new();
    public List<RumorEdge> outgoingEdges = new();
}

public sealed class RumorGraphRuntime
{
    private readonly Dictionary<string, KnowledgeNodeSO> _nodes = new();
    private readonly HashSet<string> _unlockedFactIds = new();

    public RumorGraphRuntime(IEnumerable<KnowledgeNodeSO> database)
    {
        foreach (var node in database) _nodes[node.nodeId] = node;
    }

    public bool RecordFact(string factId) => _unlockedFactIds.Add(factId); // Idempotent across reloads.

    public RumorNodeState GetNodeState(KnowledgeNodeSO node)
    {
        int localUnlocked = 0;
        foreach (var f in node.facts)
            if (_unlockedFactIds.Contains(f.factId)) localUnlocked++;

        if (node.facts.Count > 0 && localUnlocked >= node.facts.Count)
            return RumorNodeState.Complete;
        if (localUnlocked > 0)
            return RumorNodeState.ExploredMoreRemaining;

        foreach (var other in _nodes.Values)
            foreach (var edge in other.outgoingEdges)
                if (edge.targetNodeId == node.nodeId && _unlockedFactIds.Contains(edge.unlockFactId))
                    return RumorNodeState.RumorQuestionMark;

        return RumorNodeState.Hidden;
    }
}
```

Pair this runtime with a Unity Editor validator (`[MenuItem("Tools/Validate Knowledge Graph")]`) that runs BFS from `ClueTier.Surface` nodes to verify every `ClueTier.Hidden` answer node has at least two independent clue paths and zero orphaned `factId` strings. Attach an `UnreadVisualSignifier` component to diegetic lore meshes that swaps emissive `MaterialPropertyBlock` state once all local facts are recorded.

### Pattern 2: Conditional Storylet Priority Queue (Hades / Firewatch Style)
Split lifetime state from single-run snapshots (or active conversation history) so dialogue selects the highest-priority valid storylet without brittle branching trees.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

public enum DialogueTier { Evergreen = 10, RunReactive = 50, SubplotChain = 75, CriticalPlot = 100 }
public enum ComparisonOp { Equal, GreaterOrEqual, LessOrEqual }

[Serializable]
public struct StatePredicate
{
    public string key;
    public ComparisonOp op;
    public int value;
}

[CreateAssetMenu(menuName = "Design/DialogueStorylet")]
public class DialogueStoryletSO : ScriptableObject
{
    public string id;
    public string speakerId;
    public DialogueTier tier = DialogueTier.RunReactive;
    public int priorityWeight;
    public bool oneShot = true;
    public int runCooldown;
    public string silenceFallbackNodeId; // Supports live-timer silence tracking (Firewatch).
    public List<StatePredicate> predicates = new();
}

public sealed class StoryletSelector
{
    public DialogueStoryletSO PickNext(
        IReadOnlyList<DialogueStoryletSO> pool,
        IReadOnlyDictionary<string, int> persistentState,
        IReadOnlyDictionary<string, int> lastRunSnapshot,
        HashSet<string> playedOneShots,
        IReadOnlyDictionary<string, int> cooldownRemaining)
    {
        DialogueStoryletSO best = null;
        int bestTier = int.MinValue;
        int bestWeight = int.MinValue;

        foreach (var item in pool)
        {
            if (item.oneShot && playedOneShots.Contains(item.id)) continue;
            if (cooldownRemaining.TryGetValue(item.id, out int cd) && cd > 0) continue;
            if (!MatchesAll(item.predicates, persistentState, lastRunSnapshot)) continue;

            int tierVal = (int)item.tier;
            if (tierVal > bestTier || (tierVal == bestTier && item.priorityWeight > bestWeight))
            {
                best = item;
                bestTier = tierVal;
                bestWeight = item.priorityWeight;
            }
        }
        return best;
    }

    private static bool MatchesAll(
        List<StatePredicate> predicates,
        IReadOnlyDictionary<string, int> persistent,
        IReadOnlyDictionary<string, int> snapshot)
    {
        foreach (var p in predicates)
        {
            if (!snapshot.TryGetValue(p.key, out int actual) &&
                !persistent.TryGetValue(p.key, out actual))
                return false;

            bool ok = p.op switch
            {
                ComparisonOp.Equal => actual == p.value,
                ComparisonOp.GreaterOrEqual => actual >= p.value,
                ComparisonOp.LessOrEqual => actual <= p.value,
                _ => false
            };
            if (!ok) return false;
        }
        return true;
    }
}
```

For walk-and-talk radio pacing (*Firewatch*), wrap playback in a `RadioDialogueRunner` state machine with states `ActiveLine`, `AwaitingResponseWindow` (live timer routing to `silenceFallbackNodeId`), `SuspendedByTraversal`, and `ResumingBridgeLine` ("Anyway, as I was saying..."), triggered by trail distance volumes rather than elapsed wall-clock seconds. Build an Editor matrix showing unplayed storylets per run count so writers spot evergreen fallback exhaustion early.

### Additional Unity 6 Guidance Building Blocks

| Mechanism | Unity 6 Pattern | Reference Anchor |
| --- | --- | --- |
| Grayscale value and affordance audit | URP custom Debug Grayscale fullscreen pass ensuring `> 35%` luminance separation between interactive and inert materials | Portal, Half-Life 2 (see [[URP Atmospheric Lighting Post-Processing and Readability]]) |
| Vertical gaze coaxing | Reusable `AttentionMover` MonoBehaviour starting moving objectives inside horizontal `+/- 15 deg` FOV before rising | Portal rising pistons |
| Terrain sightline validation | Scene-view raycast tool checking `Landmark_Macro` visibility within `15-45 deg` FOV and flagging open flat runs `> 40 s` without occluders | Breath of the Wild |
| Knowledge-locked input listener | `DirectionalSequenceRecognizer` ring buffer (`Queue<CardinalDir>`, ~1.8s timeout) active from frame 1 against `SequencePuzzleTriggerSO` | Tunic Holy Cross |
| Diegetic manual with sticky pins | UI Toolkit `ManualBookController` + `ManualPageSO` with player-placeable pin overlays preventing post-break thread loss | Tunic, Outer Wilds |
| Two-tier bench-inked cartography | `MapState` flags (`PurchasedRoughOutline`, `VisitedUninked`, `InkedAtCheckpoint`) promoted only on rest checkpoints + spatialized audio humming | Hollow Knight |
| Milestone-gated radio breadcrumbs | `RadioDirector` queue unlocking `RadioMessageSO` via biome/craft milestones (not raw timers), spawning `SignalBeacon` near the next deeper rim | Subnautica |
| Social space disguise volumes | `SocialZoneSO` trigger volumes (6-tier category, `AllowedDisguiseMask` bitflags, `IsBreatherZone`) checked against NPC enforcer bitflags | Hitman |
| Contextual laser ping | NGO Server-RPC raycast against `IPingable` returning category, 3D icon, and contextual bark ID (see [[Unity 6 Multiplayer Netcode Authority and Replication]]) | Deep Rock Galactic |
| 4-Layer scene authoring card | `SceneLayerProfile` ScriptableObject listing primary verb, diegetic cue, lore payload, and mental-model sensory triggers | Amnesia / SOMA |
| Blind interior-exterior split | Stationary cabin at origin paired with abstract `Vector2` heading simulation rendering `ExternalProbeCamera` to a low-res `256x192` dithered `RenderTexture` | Iron Lung |
| Contrast grime highlight | `DirtHighlightPulse` shader global tinting pixels where `dirtMask > 0.05f` | PowerWash Simulator |

See [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]] and [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]] for serialization and Assembly Definition isolation.

## 5. Genre and Context Boundaries (Anti-Patterns)

Every pull-based guidance mechanism shines in one context and breaks another when applied as dogma.

| Pattern | Excels In | Breaks / Anti-Pattern | Deliberate Exception / Mitigation |
| --- | --- | --- | --- |
| Zero-gating knowledge mystery (*Outer Wilds*) | Compact authored detective sandboxes | RPGs and combat loops where players expect mechanical upgrades; Beachum warns pure knowledge rewards alienate Bartle Achiever/Killer players | Pair knowledge clues with optional tool unlocks or keep mystery arcs secondary |
| Auto-solving rumor corkboards | Accessibility assist modes | Destroys the epiphany when logs print deduced answers instead of observed facts | Keep optional progressive hint tiers separated inside [[Invisible Tutorials and Adaptive Hints]] |
| Unmarked manual / glyph puzzles (*Tunic*) | Curiosity-driven secret hunters | Basic combat controls or accessibility menus behind unreadable glyphs; causes Shouldice's warned "lost thread" cliff after breaks | Keep core UI readable; add player sticky notes/pins or rumor recall logs |
| Sterile single-verb test chambers (*Portal*) | Precision mechanic onboarding | Open-world RPGs or atmospheric sims needing lived-in texture | Reserve visual stripping strictly for onboarding pockets; contrast against cluttered world guts |
| Over-policing player bypasses (*Portal*) | Hard competitive exploits | One-hit-kill electrified rails frustrating skilled testers | Remove physical rails or swap to immaterial beams; preserve clever non-softlocking skips |
| Removing auto-maps (*Hollow Knight*) | Hand-authored biomes with distinct palettes and landmarks | Homogeneous gray 3D sci-fi corridors; charging a combat slot for location without accessibility options | Ensure distinct room silhouettes/audio first; expose an optional compass accessibility toggle |
| Permanent or premature radio waypoints (*Subnautica*, *Hitman*) | Early-game onboarding | Permanent arrows turn sandboxes into icon-chasing; cutting breadcrumbs before crafting literacy leaves players stranded | Gate autonomy handoff on verified mastery milestones and keep Mission Stories toggleable |
| Massive reactive storylet hubs (*Hades*) | Narratively staffed roguelikes with deep VO budgets | Small teams copying the pattern with 200 lines repeat barks by run 3; 1-talk-per-run bottlenecks delay resolved quests | Scope line pools realistically; allow urgent quest turn-ins to bypass single-talk caps |
| Live timed radio choices (*Firewatch*) | Conversational hiking sims without lethal pressure | Lore-dense RPGs wanting calm inspection or high-speed action splitting visual focus | Pause or defer non-critical radio beats during combat spikes |
| Uncluttered diegetic minimalism (*Inscryption*, *Iron Lung*) | Focused intimate tabletop/cockpit stories | Moon-logic puzzles lacking whisper/audio nudges, or hiding critical safety metrics behind unreadable props | Pair diegetic props with readable inspect zoom, captions, and gentle audible hints |
| High-contrast dirt guidance (*PowerWash*) | Meditative entropy-reduction sims | Dark-brown grime on dark-brown wood without a highlight scan pulse causes eyestrain | Enforce albedo separation and expose a high-contrast scan pulse |
| Spatial voice / proximity reliance (*Lethal Company*) | Friend-group social co-op | Always-on global voice chat destroys corridor isolation and mid-sentence death pull | Keep global radio channels gated to scarce walkie-talkie slots; add non-verbal pings for silent squads |

## 6. Anti-Slop Verification Checklist

- [ ] **Blind First-Minute Pull Test**: Playtesters watching the opening 60 seconds with UI markers hidden can name at least one physical anomaly or question they want to investigate next.
- [ ] **Zero Deductive Spoilers**. In a mode that promises unassisted deduction, audit entries for conclusions the game supplies before the player reaches them. In hint or accessibility modes, check that the requested level of assistance appears and observations stay identifiable.
- [ ] **Graph Reachability Proof**: Run automated BFS across the clue graph from entry-tier nodes; confirm every mandatory solution has `>= 2` independent discovery paths and zero permanently missable clues.
- [ ] **Grayscale Affordance Audit**: Toggle a grayscale debug pass over onboarding and critical-path scenes; confirm interactive focal points separate cleanly from inert walls (`> 35%` luminance delta heuristic) with zero misleading identical silhouettes.
- [ ] **Autonomy Handoff Test**: Verify explicit early breadcrumbs/Mission Stories fade or toggle off cleanly once players pass core crafting/navigation milestones, without stranding testers.
- [ ] **Session-Resume ("Lost Thread") Check**: Have a tester stop playing, wait 24-48 hours, and resume; confirm they can reconstruct their active goals inside 60 seconds via log, map, or player pins.
- [ ] **Walk-and-Talk Sync Check**: Sprint past and dawdle along triggered dialogue trails; verify lines never freeze players at locked doors waiting for audio to finish and resume gracefully after interruptions.
- [ ] **Authoring Pool Exhaustion Check**: Simulate 10-20 consecutive runs against the storylet selector and report when evergreen fallback dialogue spikes above target thresholds.
- [ ] **Accessibility Mirror Check**: Confirm tiny diegetic text, glyphic clues, and audio-only humming cues have inspect zoom, captions, or visual equivalents (see [[Game Accessibility WCAG XAG and Unity Accessibility Module]]).

## 7. Developer sources, interviews and analysis

Use developer talks, manuals and first-person accounts for claims about intent or implementation. An interview supports what its speaker says; a reporter's reconstruction is an interpretation, not a specification. For example, the Valve developer material below is firsthand, while a press summary of a design talk is secondary.

- Kelsey Beachum, "Sparking Curiosity-Driven Exploration Through Narrative in 'Outer Wilds'" (GDC 2021 YouTube): https://www.youtube.com/watch?v=QaGu9tGCNbI
- Kelsey Beachum, GDC 2021 Official Slide Deck PDF (GDC Vault): https://media.gdcvault.com/GDC+2021/beachum_gdc_2021(1).pdf
- Alex Beachum and Sarah Scialli, "Road to the IGF: Alex Beachum's Outer Wilds" (Game Developer, Jan 27, 2015): https://www.gamedeveloper.com/design/road-to-the-igf-alex-beachum-s-i-outer-wilds-i-
- Alex Beachum, "Weaving the Open World Mystery of Outer Wilds" (Game Camp France 2024): https://www.youtube.com/watch?v=z_wFM7eDvd0
- Alex Beachum and Loan Verneau, "The Making of Outer Wilds - Documentary" (Noclip, 2020): https://www.youtube.com/watch?v=LbY0mBXKKT0
- Alex Beachum and Loan Verneau, "Outer Wilds Developers Break Down Echoes of the Eye | Noclip Podcast #49" (Noclip Podcasts): https://www.youtube.com/watch?v=tz8Sw6X-knM
- Valve Development Team, "Portal Developer Commentary" (2007, Portal Wiki transcript): https://theportalwiki.com/wiki/Portal_developer_commentary
- Kim Swift and Erik Wolpaw, "A PORTAL Post-Mortem: Integrating Writing and Design" (GDC 2008 Vault): https://gdcvault.com/play/197/A-PORTAL-Post-Mortem-Integrating
- Kim Swift and Erik Wolpaw, "Integrating Narrative into Game Design: A Portal Post-Mortem" (GDC 2008 YouTube): https://www.youtube.com/watch?v=c2YRVWZupwo
- Viktor Antonov, "GDC Lyon: Antonov Talks Visual Design, Half Life 2" (Game Developer, Dec 3, 2007): https://www.gamedeveloper.com/game-platforms/gdc-lyon-antonov-talks-visual-design-i-half-life-2-i-
- Valve, "Half-Life 2: 20th Anniversary Documentary" (Valve Official YouTube, Nov 2024): https://www.youtube.com/watch?v=YCjNT9qGjh4
- Greg Kasavin and Darren Korb, "Breathing Life into Greek Myth: The Dialogue of 'Hades'" (GDC 2021 Vault): https://www.gdcvault.com/play/1026975/Breathing-Life-into-Greek-Myth
- Greg Kasavin and Darren Korb, "Breathing Life into Greek Myth: The Dialogue of 'Hades'" (GDC 2021 YouTube): https://www.youtube.com/watch?v=m5KJSAj4afg
- Greg Kasavin interview, "How Hades plays with Greek myths" (Rock Paper Shotgun, Feb 12, 2020): https://www.rockpapershotgun.com/how-hades-plays-with-greek-myths
- Hidemaro Fujibayashi, Satoru Takizawa, and Takuhiro Dohta, "Change and Constant: Breaking Conventions with 'The Legend of Zelda: Breath of the Wild'" (GDC 2017 Vault): https://www.gdcvault.com/play/1024562/Change-and-Constant-Breaking-Conventions
- Hidemaro Fujibayashi, Satoru Takizawa, and Takuhiro Dohta, "Breaking Conventions with The Legend of Zelda: Breath of the Wild" (GDC 2017 YouTube): https://www.youtube.com/watch?v=QyMsF31NdNc
- Hidemaro Fujibayashi and Makoto Yonezu CEDEC 2017 summary by Holly Green, "5 design lessons learned from Breath of the Wild" (Game Developer, May 11, 2023): https://www.gamedeveloper.com/design/5-design-lessons-learned-from-i-the-legend-of-zelda-breath-of-the-wild-i-
- Andrew Shouldice, "'TUNIC': This Was Here the Whole Time" (GDC 2023 session announcement): https://gdconf.com/article/unlock-the-secrets-of-tunic-in-this-gdc-2023-design-session/
- Andrew Shouldice, "Andrew Shouldice: This was here the whole time!?" (Draknek & Friends Dev Community Talk): https://www.youtube.com/watch?v=tVWdjBsGc1E
- Andrew Shouldice interview, "How Tunic was born from a lifelong obsession with Zelda, secrets and hidden object games" (Rock Paper Shotgun, May 12, 2023): https://www.rockpapershotgun.com/how-tunic-was-born-from-a-lifelong-obsession-with-zelda-secrets-and-hidden-object-games
- Ari Gibson and William Pellen interview by Wes Fenlon, "How to design a great Metroidvania map" (PC Gamer, Aug 3, 2017): https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/
- Ari Gibson and William Pellen, "How the Hollow Knight devs mapped out their 'Metroidvania'" (Game Developer, Aug 4, 2017): https://www.gamedeveloper.com/design/how-the-i-hollow-knight-i-devs-mapped-out-their-metroidvania-
- Ari Gibson and William Pellen interview, "The Making Of Hollow Knight" (Game Informer, Oct 15, 2018): https://gameinformer.com/2018/10/15/the-making-of-hollow-knight
- Charlie Cleveland, "The Design of Subnautica" (GDC 2019 YouTube): https://www.youtube.com/watch?v=7R-x9NSBS2Y
- Jonas Boetel, "'Subnautica' Postmortem" (GDC 2019 Vault): https://gdcvault.com/play/1026255/-Subnautica
- Mette Poedenphant Andersen and Jacob Mikkelsen, "Level Design in Hitman: Guiding Players in a Non-Linear Sandbox" (GDC Europe 2016 Vault): https://www.gdcvault.com/play/1023872/Level-Design-in-HITMAN-Guiding
- Mette Poedenphant Andersen, "Level Design Workshop: 'Hitman' Levels as Social Spaces" (GDC 2019 Vault): https://www.gdcvault.com/play/1025879/Level-Design-Workshop-Hitman-Levels
- Secondary analysis: Alissa McAloon, "Mapping out the subtle social cues throughout Hitman's level design" (Game Developer, Mar 19, 2019): https://www.gamedeveloper.com/design/mapping-out-the-subtle-social-cues-throughout-i-hitman-i-s-level-design
- Thomas Grip, "Making Storytelling a Fundamental Part of the Gameplay Experience" (GDC 2014 Vault): https://www.gdcvault.com/play/1020484/Making-Storytelling-a-Fundamental-Part
- Thomas Grip, "4-Layers, A Narrative Design Approach" (Frictional Games Blog, April 2014): https://frictionalgames.com/2014-04-4-layers-a-narrative-design-approach/
- Thomas Grip, "Mental Models" (Game Developer, April 2017): https://www.gamedeveloper.com/design/mental-models
- Thomas Grip, "The SSM Framework of Game Design" (Game Developer, May 2017): https://www.gamedeveloper.com/design/the-ssm-framework-of-game-design
- Secondary analysis: Tommy Thompson, "The Perfect Organism: The AI of Alien: Isolation" (Game Developer, October 2017): https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
- Ian Dallas, "Weaving 13 Prototypes into 1 Game: Lessons from Edith Finch" (GDC 2018 Vault): https://gdcvault.com/play/1025556/Weaving-13-Prototypes-into-1
- Nels Anderson and Jake Rodkin, "Designing for Exploration and Choice in Firewatch" (GDC 2016 Vault): https://gdcvault.com/play/1022409/Designing-for-Exploration-and-Choice
- William Armstrong and Patrick Ewing, "Do You Copy? Dialog System and Tools in Firewatch" (GDC 2017 YouTube): https://www.youtube.com/watch?v=wj-2vbiyHnI
- Chris Remo, "Interactive Story Without Challenge Mechanics: The Design of Firewatch" (GDC 2019 Vault): https://www.gdcvault.com/play/1026087/Interactive-Story-Without-Challenge-Mechanics
- Abhishek Iyer, "How Firewatch's UI Enhances Player Immersion" (Game Developer, May 2018): https://www.gamedeveloper.com/design/how-firewatch-s-ui-enhances-player-immersion
- Daniel Mullins, "Independent Games Summit: Sacrifices Were Made: The Inscryption Post-Mortem" (GDC 2022 Vault): https://gdcvault.com/play/1027609/Independent-Games-Summit-Sacrifices-Were
- David Szymanski interview on Gaming Sandbox, "IRON LUNG 1 YEAR LATER | Featuring @duskdev" (YouTube, March 2023): https://www.youtube.com/watch?v=Y8KRzZBdCD0
- Leigh Alexander (interview with Lucas Pope), "Designing the bleak genius of Papers, Please" (Game Developer, September 2013): https://www.gamedeveloper.com/design/designing-the-bleak-genius-of-i-papers-please-i-
- Chris Kerr (interview with Joel Mason, Alex Ritchie, and Mikey Bastiaens), "Trawling in the deep: How Black Salt Games made spooky fishing RPG, Dredge" (Game Developer, April 2023): https://www.gamedeveloper.com/design/trawling-in-the-deep-how-black-salt-games-made-spooky-fishing-rpg-i-dredge-i-
- Vidhi Shah, "Cutting Apart The Diegetic Interface of 'Hardspace: Shipbreaker'" (GDC 2021 Vault): https://gdcvault.com/play/1027036/Cutting-Apart-The-Diegetic-Interface
- 80.lv (interview with Dan Chequer), "Level Design of PowerWash Simulator" (80.lv, January 2024): https://80.lv/articles/level-design-of-powerwash-simulator
- Unreal Engine Spotlight (interview with Mikkel Martin Pedersen), "How Ghost Ship Games found success with Deep Rock Galactic" (Unreal Engine, January 2019): https://www.unrealengine.com/spotlights/how-ghost-ship-games-found-success-with-deep-rock-galactic
- Eurogamer (interview with Daniel Knight), "The story of Phasmophobia: How The Witcher 3 inadvertently saved the ghost-hunting game that sold 25 million copies" (July 2025): https://www.eurogamer.net/the-story-of-phasmophobia-how-the-witcher-3-inadvertently-saved-the-ghost-hunting-game-that-sold-25-million-copies
- Zeekerss, Public Patreon Development Logs (weighted spawn probability and dynamic difficulty): https://www.patreon.com/zeekerss/posts/so-many-new-70340393
- Landfall Games, "Content Warning Official Press Kit": https://landfall.se/content-warning-press-kit
- Phil Duncan, "Game Design Deep Dive: Building truly cooperative play in Overcooked" (Game Developer, August 2016): https://www.gamedeveloper.com/design/game-design-deep-dive-building-truly-cooperative-play-in-i-overcooked-i-
