---
title: Interaction Depth and Systemic Object Design
tags: [interaction-depth, affordances, systemic, state, feedback, buttons, взаимодействие, переключатель, мини-игры, мини-миссии, minigames, minigame, интерактивные механики, Scawy Game, Fears to Fathom]
status: local-guidance
---

<!-- tldr:start -->
- Match object interaction depth (background prop -> reactive prop -> working tool -> interconnected system) to its role in the game rather than decorating every prop identically.
- Store authoritative state outside transient UI, handle refusals and interruptions explicitly, and design short tasks/minigames around a distinct verb, contact cue, and clear success/failure state.
<!-- tldr:end -->

# Interaction Depth and Systemic Object Design

## Interaction Depth | Interaction depth

For each prominent object, name the player's verb, expectation, and consequence. Scale implementation depth to narrative/mechanical role, distance, and reuse frequency:

| Role | Example | Sufficient Depth |
| --- | --- | --- |
| Background | Distant locked cabinet | Clean silhouette and material, zero false interact prompt |
| Reactive prop | Out-of-order vending button | Button travel plus audible/visual explanation of failure |
| Working tool | Wall switch | Toggles light, world behavior, and physical lever state |
| System | Dual-circuit breaker panel | Diverts limited power between two live subsystems with readable tradeoff and reset |

Do not confuse a shared input binding with a shared mechanism. A latched press may finish after release; a continuously held physical action should stop or enter a defined interrupted state when contact is lost. A positioning gesture may require alignment, while inspecting an object may not need a hold at all. Make the contact point and the resulting change perceptible from outside the active prompt; an indicator must not freeze just because the player looks away. As examples of differentiated manipulation rather than interchangeable progress bars, see [Max Inferno's description of *A Little to the Left: Seeing Stars*](https://www.maxinferno.com/press/) (different ways to manipulate and arrange objects).

Deepen an interaction when it creates a new prediction or meaningful choice. Stop deepening when extra steps merely repeat a decision already made (unless the user explicitly requested multi-stage physical manipulation).

## State Transition Table | State transitions

Hold authoritative state in one place; let indicators, doors, and terminals observe outcomes of a single command. Define valid states before wiring button handlers (illustrated with a two-circuit power switch):

| Before | Event | After | Player Feedback |
| --- | --- | --- | --- |
| Cameras powered | Flip breaker to lift | Cameras offline, lift active | Monitor loses feed; lift panel illuminates |
| Lift moving | Flip back to cameras | Locked until stop | Latch click + "Transit active" indicator |
| Lift parked | Flip back to cameras | Cameras restored | Live feed resumes at current world time |
| Already active | Repeat same command | No-op | Confirms current state without duplicating rewards |

## Dependency & Recovery Checks | Recovery

Play out of order: cut power before reading the hint, walk out mid-animation, save, and reload. Rebuild UI/diegetic indicators from authoritative state on load. For mid-transition saves, either resume cleanly or revert to a safe parked state. Ensure accessing a recovery lever never depends on the power circuit it restores. If a chain behaves identically to one button with zero new discovery, simplify to one crisp action. For terminal OS flows see [[Diegetic Computers, Operating Systems and Interactive Devices]].

### Playable starting state | Authored fixture

A system diagram is not a playable situation. For a mechanic that needs authored objects, rules or levels, deliver the smallest actual starting dataset and its scene/presenter bindings alongside the rules. Start a test through the same command path as the player, not by manually setting the outcome.

Illustrative patchwork puzzle (a proposed design, not an existing game feature): a `3 x 2` board with cells `x=0..2, y=0..1`. Stock two straight strips and two corner pieces. The strip mask is `[(0,0),(1,0),(2,0)]`; the corner mask is `[(0,0),(1,0),(0,1)]`. The latter can rotate 180 degrees.

- From the empty board, preview a strip at (0,0), commit and place the second at (0,1). The board fills with two bands.
- From the same empty board, commit a corner at (0,0). Trying the other corner at (0,0) shows blocked cells, changes nothing and retains the selection. Rotate it 180 degrees, anchor at (2,1), and commit. The same board fills with an interlocking motif.
- Undo the last commit and repeat it. The exact piece returns to stock, the board and preview agree, and no completion reward is duplicated. Show which cells will change before consumption. Use shape and position to communicate the mask, so preview works without color or sound.

Both completions are valid expressive choices. If the brief promises a mechanical tradeoff, change a real rule or resource and test its later effect from both outcomes, rather than assigning a different score with no consumer. For an implementation, supply these masks or their equivalent as actual scene data (or deterministic construction code) and verify that player-generated actions produce the trace.

## Minigames and Short Tasks | Minigames and short tasks

Define the verb more precisely than "interact": locate, mark, time, balance, cross-check, or decide when to stop. Two one-button tasks can feel wildly different, while two multi-button tasks can collapse into waiting for a progress bar.

These concise attributed observations summarize visible footage from walkthroughs (original internal implementations cannot be verified from video alone):

### *Scawy Game* | Action as Comedy and Tactile Feedback

| Mechanic | Observed Footage Cue | Transferable Unity Principle |
| --- | --- | --- |
| [Feeding, 06:40](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=400s) | Highlighted target + prompt, food arcs into mouth, post-fed heart state separates neighbors | Differentiate available, accepted, and completed cues per recipient ID |
| [Sketching, 18:28](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=1108s) / [Letter, 1:19:17](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=4757s) | Freehand stroke persists on desk prop and reappears much later on a letter | Store strokes in normalized sheet coordinates so player authorship carries across scenes |
| [Soup, 45:14](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=2714s) | Count over pot (`5/6`), steam cue, serving three seats changes NPC posture | Shift the task phase (ingredient -> recipient); keep VFX from hiding targets |
| [Desktop maze, 1:00:10](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=3610s) | Point navigates narrowing path inside OS window leading to punchline | Lock one simple rule, tighten one parameter, widen tolerance on mandatory beats |
| [Panic squeaker, 1:02:33](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=3753s) | Off-center hand squeezes toy chicken while movement/flashlight stay free ([store page](https://store.steampowered.com/app/4992660/Scawy_Game/)) | Keep movement/look unlocked for repeatable tools; animate peripheral to sightline |
| [Camera install, 1:17:10](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=4630s) / [Archive, 1:45:41](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=6341s) | Ghost silhouette swaps to live cam, separated later from timestamped night recordings | Clearly label live vs archive feeds with timestamps, pause, and scrub |

### *Fears to Fathom* | Splitting Attention and Diegetic Verification

| Mechanic | Observed Footage Cue | Transferable Unity Principle |
| --- | --- | --- |
| [Woodbury fishing, 43:13](https://www.youtube.com/watch?v=E9PE-h95ED0&t=2593s) | Calm wait -> strike prompt -> A/D zone control + distance -> keep/release choice | Keep idle watch calm, isolate one crisp fight control, defer binary choice until bars stop |
| [Woodbury tower, 48:46](https://www.youtube.com/watch?v=E9PE-h95ED0&t=2926s) | Lean to inspect block, trace star contour (green/red feedback), partner visible behind | Separate spatial choice from dexterity gesture; match gesture realism to visual tone |
| [Woodbury hiding, 54:50](https://www.youtube.com/watch?v=E9PE-h95ED0&t=3290s) | Narrow slot view + mic meter as NPC passes, pauses, and returns | Route patroller so silhouette passes and pauses read clearly; support non-mic fallback |
| [Ironbark weather log, 30:35](https://www.youtube.com/watch?v=LRUYJoK9zkA&t=1835s) | Step away from draft form to inspect actual sky, return to saved draft, flagged field | Let players leave to verify facts in-world while preserving form drafts |
| [Ironbark photo, 1:14:56](https://www.youtube.com/watch?v=LRUYJoK9zkA&t=4496s) | Flash reveals clearing inside viewfinder, returns to tower for binocular check | Keep orientation landmark across flashes; preserve capture confirmation with reduced-flash ON |

**Success-criterion contrast**: Freehand sketching gains charm from allowing messy strokes (rejecting similarity checks). Precision tracing requires checking segment-by-segment interpolation between cursor samples (not just end points) so fast swipes cannot cut corners, marking slip points clearly, and offering a wider accessibility track.

### Compact Worked Exercise | Night-Counter Stamp

Player positions a rubber stamp over an envelope box (shadow preview -> handle drop -> ink imprint on contact -> spring return). On a repeat visit the envelope returns carrying the player's own stamp imprint plus a counter-note on the back inviting inspection before stamping again. Compare free stamp positioning vs one-click confirm: if one-click preserves recognition and curiosity equally, positioning can remain optional; if players miss "that is my mark," keep free placement.

**Related production guides** · [[Systemic Content and Mechanics Matrices]] · [[Secondary Motion and Reactive Objects]]
