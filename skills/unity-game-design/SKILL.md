---
name: unity-game-design
description: "Apply practical game design, game feel, combat and movement tuning, level design, and encounter pacing in Unity 6: closed systemic core loops, anti-cargo-cult upgrades, eDPS/eHP and pity RNG, 2-hour refund front-loading, Combat Director, hitstop and trauma-squared camera shake, metric jump curves, genre-conditional greyboxing vs look-dev slices, and Build-Peak-Fade-Relax pacing. Covers agency, minigames, мини-игры, мини-миссии, анимация взаимодействия, cutscenes, elevators, traversal and travel compression. Include storytelling, meaningful choices and curiosity."
---

# Unity Game Design and Level Design

Use Pillar 09 guides (and cross-reference Pillar 12 via `unity-indie-production`) when designing gameplay loops, progression systems, combat feel, movement controllers, blockouts, or combat arenas.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its creative production rules at the requested stage.

Before scripting each significant beat compare player control, short animation, cinematic staging and omission. Keep meaningful choices, movement, curiosity and deliberate horror tension. Let the player call, enter, select a floor and exit. Give visible affordances a response. Design cancellation, failure, repeat and world state. Compare first and repeat travel. Compress empty stretches while preserving landmarks and discoveries. Test full and skipped playback, input handoff and arrival. Never cut interaction for implementation convenience alone.

For minigames and short missions, choose what the player controls and show the prompt for the current phase. Use the "Minigames and short tasks" examples in [[Interaction Depth and Systemic Object Design]]. For hand and prop contact read "First-person interaction animation" in [[Secondary Motion and Reactive Objects]]. For NPC reactions and control handoff read "Interactive staging" in [[Gameplay Pacing, Dead Time and Cinematic Transitions]]. Review a successful and interrupted attempt in motion from the gameplay camera. Keep observations from reference footage separate from proposed Unity techniques.

Relevant guides: [[Player Agency, Embodiment and Environmental Interactivity]], [[Interaction Depth and Systemic Object Design]], [[Gameplay Pacing, Dead Time and Cinematic Transitions]], [[Meaningful Traversal and Travel Compression]].

Use `unity-narrative-design` for playable revelations, secrets and consequences, `unity-horror-design` for space, tension and sound, and `unity-art-direction` for coherent visual decisions and UI review. Check character attention, secondary motion and sound against world state. Let players learn by doing. Tie hints to observed difficulty. Keep origin, local adaptation and observed playtest results distinct.

[[Narrative Through Gameplay]] · [[Meaningful Choices and Consequences]] · [[Curiosity, Secrets and Discovery]] · [[Psychological Horror and Tension Design]] · [[Sensory Storytelling and Immersion]] · [[Invisible Tutorials and Adaptive Hints]] · [[Systemic Content and Mechanics Matrices]]

## New game

Before new game production, run the detailed GDD interview in [[Living Game Design Documents]] using the local GDD.ru.md template from the vault rules. Record the answers in project documents, confirm the scope and one primary Style ID, and keep source folders separate per [[Visual Identity and Aesthetic Boards]]. When resuming, ask only about relevant gaps and changes.

## Workflow

1. Query relevant guides:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<design topic>"`
   Core notes:
   - `Core Loops Systems and Risk-Reward Tuning`
   - `Game Feel Juice Camera Shake and Audio-Visual Feedback`
   - `Combat and Movement Tuning Frame Data and Jump Curves`
   - `Level Design Metrics ProBuilder Greyboxing and Spatial Flow` (workstation override: author blockouts in Blender, or Sculta for simple solids, instead of ProBuilder)
   - `Encounter Pacing Enemy Roles and Arena Geometry`
   - Cross-reference Pillar 12: `Idea Validation Hooks and Rapid Prototyping`, `Playtesting Critique and 18-Games Failure Taxonomy`, `Xkoster Game Design Vocabulary and Mental Models`
2. Build real systemic loops, not cargo-cult upgrades:
   - Design closed feedback loops (`A -> B -> C -> A`) and intersecting build tracks rather than flat `+5 HP / +5 dmg` pick-1-of-3 menus.
   - Balance with `eDPS`/`eHP` spreadsheets and Monte Carlo simulation; prefer entropy ramping, bag draws, or pity timers over raw true RNG for player-facing odds when streaks feel unfair.
   - Front-load core weapons, twists, and upgrades in bursts inside Steam's 2-hour refund window rather than flat even pacing.
3. Derive physics and feel values as genre-conditional heuristics (starting points, not rigid laws):
   - Jump height and time to apex, coyote time (`~80-130 ms` for snappy platformers), input buffer (`~100-150 ms`), hitstop (`~33-100 ms` on heavy impact genres; lighter or zero where responsiveness or RTS pacing prefers it).
   - Budget polish realistically: cheap polish (turn-based/cards) vs expensive polish (action/platformers/crowds), where polish can absorb up to 80% of dev time.
4. Combine character-metrics gyms imported from Blender or Sculta with an early 1-room look-dev / playable GIF slice instead of forcing full-game untextured greyboxing when combat feel or visual hook drives validation.
5. Coordinate multi-enemy readability via a Combat Director (attack tickets), pair every intensity peak with flanking/cover options, telegraphs, recovery beats, and motion-comfort toggles (reduce shake/flash).
