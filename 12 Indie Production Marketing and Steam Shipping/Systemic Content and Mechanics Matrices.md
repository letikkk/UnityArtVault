---
title: Systemic Content and Mechanics Matrices
tags: [mechanics-matrix, systemic-content, combinations, матрица, комбинации, контент]
status: local-guidance
---

<!-- tldr:start -->
- Model interconnected mechanics as entities, valid states, guarded events, conflict priorities, and recovery invariants rather than ad-hoc button scripts.
- Use lightweight matrices strictly when edge-case combinations warrant them; skip for simple linear triggers.
<!-- tldr:end -->

# Systemic Content and Mechanics Matrices

## From Rules to Valid Combinations | Mechanic matrix

For coupled subsystems (such as shared power circuits, status interactions, crafting tags, or multi-device objectives), list participating entities, valid states, and guarded events. Put tunable data into project assets and describe shared reactions once. For each event specify precondition, state delta, player-visible feedback, recovery path, and explicitly impossible states.

Illustrative shared-resource event matrix:

| Event | Precondition | State Change | Feedback and Recovery |
| --- | --- | --- | --- |
| Start archive transfer | Circuit A powered, target media ready | One active job per file ID | Progress indicator; cancel preserves source |
| Reroute power to Circuit B | Transfer active | Transfer pauses cleanly | Clear readout showing how to restore Circuit A |
| Repeat transfer command | File already copied | No-op (no duplicate entry) | Offer open-copy action |
| Load saved game mid-transit | Moving mechanism flag active | Resume transition or park safely | Indicator matches actual physical state |

## Exploring Meaningful Variants | Variants

Toggle one rule at a time to test real depth. Adding a short reserve battery lets players finish an active transfer after rerouting power, but blocks starting a new one - creating a real timing decision. Compare against free unlimited power: if player choices and behavior stay identical, do not build an extra subsystem. Verify every new rule reinforces the core fantasy.

## Regression Invariants | Regression

Test double activation, boundary values, cancellation, reverse order, and mid-transition save/load for every transition with player cost. Define explicit priority when two events collide in the same frame. Guarantee zero duplicate rewards and zero deadlocks where a recovery switch requires the very state it restores. See [[Interaction Depth and Systemic Object Design]] and [[Meaningful Choices and Consequences]].

## Multiplicative Rules and Rule-Layering Pipelines | Multiplicative matrices

Scale compact assets cleanly without combinatorial chaos by bounding which pairs may interact:

- **Constrained multiplicative matrix (*Breath of the Wild* Chemistry Engine, GDC 2017)**: let elements act on materials and other elements while forbidding materials from directly mutating other materials without an element or physical force mediating it ([GDC 2017 Vault](https://www.gdcvault.com/play/1024562/Change-and-Constant-Breaking-Conventions)). That single constraint unlocks emergent play while keeping the state matrix testable.
- **Multi-ingress spaces and social-zone tags (*Hitman*, IO Interactive)**: build "Swiss Cheese" connected room volumes with multiple loops ([PC Gamer, 2017](https://www.pcgamer.com/the-making-of-sapienza-hitmans-best-level/)) and classify zones on a six-tier social rule spectrum (`Basic Public` to `Private Personal`, [Game Developer, 2019](https://www.gamedeveloper.com/design/mapping-out-the-subtle-social-cues-throughout-i-hitman-i-s-level-design)) so one handcrafted map hosts many escalations and replay setups without dead-end chokepoints.
- **Composable rule stacks and selective realism**: stack daily validators cleanly via `ScriptableObject` pipelines (*Papers, Please*, [Game Developer, 2013](https://www.gamedeveloper.com/design/designing-the-bleak-genius-of-i-papers-please-i-)), and budget simulation fidelity selectively - e.g., 8/10 realism in tactile response feel vs 4/10 in simulated tedium (*PowerWash Simulator*, [80.lv, 2024](https://80.lv/articles/level-design-of-powerwash-simulator)).

Deep dives: [[Sustainable Content Stretching and Escalation Design]], [[Story Guidance, Player Pull and Non-Linear Discovery]], and [[Boredom Breakers, Tonal Contrast and Social Pacing]].

**Xkoster examples** · [Dicewood parameters and events, 40:43](https://youtu.be/PWAOlEbDFQo?t=2443) · [Systemic game design](https://www.youtube.com/shorts/E9g4vNiCeN4) · [Cost of a new mechanic](https://www.youtube.com/shorts/1OasTcGh8vk)

Methodology and checks adapted for UnityArtVault; external links point to attributed observations rather than Unity specifications.
