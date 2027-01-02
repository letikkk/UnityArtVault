---
title: Curiosity, Secrets and Discovery
tags: [secrets, curiosity, discovery, загадка, секреты, любопытство, тайник]
status: local-guidance
---

<!-- tldr:start -->
- Structure discovery as readable anomaly -> player hypothesis -> verifiable experiment -> substantive reward (shortcut, insight, or new tool).
- Keep optional secrets cleanly decoupled from the critical path, and provide recovery paths for mandatory information.
<!-- tldr:end -->

# Curiosity, Secrets and Discovery

## Secret Card | Discovery design

Document the visible anomaly, plausible player hypothesis, accessible experiment, world response, and reward before placing hidden content. Confirm even a disproved hypothesis teaches something about the world. Avoid stamping bright solution markers over puzzles players are meant to deduce themselves.

**Boundary / Exception**: Tight linear arcade or wave-action games may omit optional exploration secrets without penalty when pacing relies strictly on combat or mastery flow.

## Worked Pattern | Hidden Level Access

Example pattern (applicable to locked wings, unlisted basement floors, sealed hatches, or secret biomes): blueprints show five floors, an old maintenance log references a sixth, wall scuffs mark a removed plate, a breaker box reveals an extra power circuit, and an archive map explains why staff went there. Players can assemble clues in any order.

If optional, the reward delivers a useful shortcut, tool, or narrative revelation. If it becomes mandatory to exit, escalate to [[Invisible Tutorials and Adaptive Hints]] with a fallback cue before players can permanently lose access to a key clue.

## Unity 6 Implementation Hooks | Implementation Hooks

- Separate **world facts** from **player discoveries** in serializable save state (`HashSet<string>` clue/flag IDs rather than scene `GameObject` references).
- Make inspection triggers idempotent so revisiting a breaker or logbook never double-counts discoveries across reloads.
- Verify `NavMesh`, colliders, and exit routes inside hidden rooms so state changes (power cut, closed door) never trap players.
- Mirror tiny diegetic wall/device text with readable inspect zoom, captions, or accessible `TMP_Text` overlays.

## Failure Modes | Failure Modes

- **Pixel-hunting**: the sole clue hides in unreadable darkness with zero contrast, sound, or shape break.
- **Hollow payoff**: a locked secret room contains nothing that alters understanding, route, or capability.
- **Critical-path lock**: a mandatory clue can be permanently skipped, destroyed, or overwritten before save.

## Discovery Playtest | Discovery test

Run three passes: walk past naturally, stumble across it accidentally, and hunt deliberately. Reload and toggle related world states to test return routes. Ask testers which detail sparked their hypothesis and what they want to investigate next. If they resort to spamming interact on every wall, sharpen the pattern; if the payoff answers nothing, strengthen the revelation or reward.

## Pull-Based Discovery Frameworks | Discovery frameworks

Blend these cross-genre patterns selectively based on camera framing, visual density, and player-type goals:

- **Three-phase secret lifecycle (Andrew Shouldice, *Tunic*, GDC 2023)**: distinguish `Ignorance -> Knowledge -> Understanding`, lingering inside Phase 2 via loose ends and frame-1 knowledge-locked verbs ("This Was Here the Whole Time") ([Rock Paper Shotgun, 2023](https://www.rockpapershotgun.com/how-tunic-was-born-from-a-lifelong-obsession-with-zelda-secrets-and-hidden-object-games)). Mitigate the "lost thread" drop-off after player breaks with lightweight annotations or non-spoiling clue logs.
- **Three-scale Triangle Rule (Hidemaro Fujibayashi and Makoto Yonezu, *Breath of the Wild*, CEDEC 2017 summary)**: anchor orientation with Large horizon landmarks, occlude sightlines with Medium ridges to spark over-or-around choices, and vary micro-tempo via Small features while letting players place their own map pins ([Game Developer, 2023](https://www.gamedeveloper.com/design/5-design-lessons-learned-from-i-the-legend-of-zelda-breath-of-the-wild-i-)).
- **Earned cartography and uniqueness density (Ari Gibson and William Pellen, *Hollow Knight*, 2017)**: pair unmapped initial entry, diegetic audio-visual trails, and checkpoint-inked parchment with unique sights, characters, and systems rather than filler counts ("500 flags" or "500 coins", [PC Gamer, 2017](https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/)). *Boundary*: do not hide auto-maps inside visually repetitive corridors where landmarks blur together.
- **Fading breadcrumbs into autonomy (Charlie Cleveland, *Subnautica*, GDC 2019)**: use player-triggered radio beacons early to prevent open-world paralysis, drop beacons beside deeper biome thresholds, then taper radio signals off mid-game once tools and curiosity pull players onward ([GDC 2019 talk](https://www.youtube.com/watch?v=7R-x9NSBS2Y)).

Deep dives: [[Story Guidance, Player Pull and Non-Linear Discovery]], [[Sustainable Content Stretching and Escalation Design]], and [[Boredom Breakers, Tonal Contrast and Social Pacing]].

**Xkoster examples** · [Hidden content](https://www.youtube.com/shorts/Lr0VyKUC8mg) · [Mystery and curiosity](https://www.youtube.com/shorts/gXex3yo2TQA)

Methodology and checks adapted for UnityArtVault; external links point to attributed observations rather than Unity specifications.
