---
name: unity-game-design
description: "Design Unity 6 player decisions, self-paced sandboxes, rule puzzles, level flow, combat and movement: closed systemic core loops, anti-cargo-cult upgrades, eDPS/eHP and genre-fit RNG smoothing, early-session hook pacing, Combat Director, hitstop and trauma-squared camera shake, metric jump curves, blockout tooling choice (ProBuilder/Blender/Sculta), and Build-Peak-Fade-Relax pacing. Covers agency, minigames, мини-игры, мини-миссии, анимация взаимодействия, cutscenes, traversal, travel compression, storytelling, meaningful choices, and curiosity."
---

# Unity Game Design and Level Design

Use Pillar 09 guides (and cross-reference Pillar 12 via `unity-indie-production`) when designing gameplay loops, progression systems, combat feel, movement controllers, blockouts, or combat arenas.

## Fast lane: from an idea to something you can disprove

If the user asks for an original mechanic, a replayable decision, or help with a softlock (развилка, софтлок), start with **one** contested moment, not a GDD. Name what the player can observe without developer knowledge. Try two genuinely different ways to act on it: replace the information source, the affected object, or when the player commits. A new skin or damage multiplier is not a second design. For each, play the next two decisions on paper; keep the version that creates the requested experience and name one cheap observation that could overturn it.

For a short deterministic branch, run the bundled text greybox, then replace it with a small model of the user's actual slice:

```bash
R="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}"
python3 -B "$R/skills/unity-game-design/scripts/choice_probe.py"
python3 -B "$R/skills/unity-game-design/scripts/choice_probe.py" --replay bell back tow lash hand
```

Try `--compare at_bell at_skiff`: the same next action, `lash`, exposes different opportunities. Use this on two proposed variants to catch different labels hiding the same future play. The same `scripts/` folder is beside this installed skill. Use `--play` for direct input. See **Playable branch lab** in [[Meaningful Choices and Consequences]] for the JSON format, a minimal failure trace, and how to transfer the result to Unity. For a kinetic toy, skip the graph: build one controllable verb and observe its response at play speed instead. For a balance question pick competing player policies, not just average rewards: compare both on identical inputs/seeds and report sensitivity to one changed assumption. Never infer that a graph, expected value or prototype approval proves player enjoyment.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its routing rules at the requested stage.

Before scripting each significant beat compare player control, short animation, cinematic staging, and omission. For playable implementations, pair the described choices with real starting content, bindings and a walkthrough that starts from player input and ends with visible consequences. Re-run after interruption; for a timed loop, test early completion and the deadline boundary. Preserve player agency over meaningful decisions and physical interactions (entry, action, feedback, refusal, cancellation, and exit). Give visible affordances a clear response and check world-state parity. If a sequence claims freedom to defer or investigate, verify one legal out-of-order path and a reachable recovery. Prefer natural readable geometry and meaningful object behavior over making one visual marker or gesture universally mandatory. Compare first and repeat travel; compress empty stretches while preserving landmarks and discoveries. Test full and skipped playback, input handoff, and arrival. Never cut interaction for implementation convenience alone.

For minigames and short tasks, choose what the player controls and show the prompt for the current phase. Consult "Minigames and short tasks" in [[Interaction Depth and Systemic Object Design]], "First-person interaction animation" in [[Secondary Motion and Reactive Objects]], and "Interactive staging" in [[Gameplay Pacing, Dead Time and Cinematic Transitions]]. Review a successful and interrupted attempt in motion from the gameplay camera, keeping observations from attributed footage separate from proposed Unity techniques.

Relevant guides: [[Player Agency, Embodiment and Environmental Interactivity]], [[Interaction Depth and Systemic Object Design]], [[Gameplay Pacing, Dead Time and Cinematic Transitions]], [[Meaningful Traversal and Travel Compression]].

Use `unity-narrative-design` for playable revelations, secrets and consequences, `unity-horror-design` for space, tension and sound, and `unity-art-direction` for coherent visual decisions and UI review. Check character attention, secondary motion, and sound against world state. Let players learn by doing and tie hints to observed difficulty.

[[Narrative Through Gameplay]] · [[Meaningful Choices and Consequences]] · [[Curiosity, Secrets and Discovery]] · [[Psychological Horror and Tension Design]] · [[Sensory Storytelling and Immersion]] · [[Invisible Tutorials and Adaptive Hints]] · [[Systemic Content and Mechanics Matrices]] · [[Story Guidance, Player Pull and Non-Linear Discovery]] · [[Sustainable Content Stretching and Escalation Design]] · [[Boredom Breakers, Tonal Contrast and Social Pacing]]

## New game kickoff

Start with a concise 5-8 question Core Brief in [[Living Game Design Documents]] (or jump into prototyping with stated assumptions when requested). Use the 93-question Russian `GDD.ru.md` template only when explicitly requested for a full Russian production GDD. Establish a project-specific Art Direction Brief per [[Visual Identity and Aesthetic Boards]] (honor `UNITY_STYLE_LIBRARY` only if explicitly supplied).

## Workflow

1. Query relevant guides:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<design topic>"`
   Core notes:
   - `Core Loops Systems and Risk-Reward Tuning`
   - `Game Feel Juice Camera Shake and Audio-Visual Feedback`
   - `Combat and Movement Tuning Frame Data and Jump Curves`
   - `Level Design Metrics ProBuilder Greyboxing and Spatial Flow` (choose **ProBuilder**, **Blender**, or **Sculta** by workflow fit)
   - `Encounter Pacing Enemy Roles and Arena Geometry`
   - `Story Guidance, Player Pull and Non-Linear Discovery`
   - `Sustainable Content Stretching and Escalation Design`
   - `Boredom Breakers, Tonal Contrast and Social Pacing`
   - Cross-reference Pillar 12: `Idea Validation Hooks and Rapid Prototyping`, `Playtesting Critique and 18-Games Failure Taxonomy`, `Xkoster Game Design Vocabulary and Mental Models`
2. Start from the player's next decision. Choose the tools that fit:
   - If growth and builds drive play, design closed feedback loops (`A -> B -> C -> A`) and intersecting choices instead of flat stat menus. An expressive toy can offer discovery with no upgrades, economy or score. A finite puzzle can end when the player understands its rule.
   - Balance with `eDPS`/`eHP` spreadsheets and Monte Carlo simulation when entity/recipe complexity warrants it; smooth player-facing RNG (entropy ramping, bag draws, pity timers) where streaks feel unfair, while keeping transparent raw RNG for tabletop/probability sims and hardcore roguelikes that promise unrigged math.
   - Deliver the game's core hook and distinctive verbs early before typical churn windows; for progression-driven commercial Steam games, front-load major toys inside the 2-hour refund window (do not force weapon-upgrade bursts onto slow-burn narrative, cozy, or puzzle games).
3. Derive physics and feel values as genre-conditional heuristics (starting points, not rigid laws):
   - Jump height and time to apex, coyote time (`~80-130 ms` for snappy platformers), input buffer (`~100-150 ms` for real-time timing verbs), hitstop (`~33-100 ms` on heavy impact genres; lighter or zero where responsiveness or RTS pacing prefers it).
   - Budget polish realistically by genre (heavier in real-time action/platformers/crowds than turn-based/card games), capping polish tightly during rapid validation prototypes.
4. Combine a metrics gym (authored in ProBuilder, Blender, or Sculta by fit, scaled from the real player collider/camera) with an early 1-room look-dev or playable GIF slice when feel or visual hook drives validation.
5. When simultaneous attackers obscure a fight, compare attack tickets with simpler encounter placement. Test whether a player can read the threat and respond. For games without combat, skip this branch.
6. Match pacing architecture to topology and synthesize organically:
   - Never force `FlowDistance` or wave directors onto traversal platformers, cozy exploration, or backtracking maps. Distinguish (a) linear forward levels (`FlowDistance` + `maxPeakFadeSeconds` timeout guard), (b) non-linear/extraction co-op (telemetry-driven, decaying down-relief, zero `Relax` accumulation, crew-size scaling), (c) geography-driven traversal (geometry, sightlines, landmarks, vistas, rest pockets), and (d) compact rule-cadence simulators (shift clocks, mode alternation).
   - For a campaign with resets, make it clear which changes last and why. If a later scene uses the same verbs, show what the player would now do differently. One changed constraint can be enough; a new resource, rule or progression track is optional.
   - Synthesize without checklist overfitting. Use the world's vocabulary and cross-check design tables, palettes and tolerances against code. If solving a deduction is the intended challenge, consider a recall-only record of player observations. Fictional systems can teach their own consistent rules. Optional hints and accessibility modes can offer more guidance.
   - For HUD/overlay/co-op markers, separate salvage, caution, exit and hazard roles using Okabe-Ito or Paul Tol hues, distinct symbols and contrast against the final backdrop (XAG 102/103). On historical or realistic diegetic props, preserve the material's period pigments. Identify states with luminance, collar or silhouette shape, engraved marks and distinct foley at the player's actual viewing and listening distance.
