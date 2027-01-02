---
title: Psychological Horror and Tension Design
tags: [psychological-horror, suspense, tension, страх, хоррор, напряжение, бекрумс]
status: local-guidance
---

<!-- tldr:start -->
- Establish baseline spatial and behavioral norms, introduce readable anomalies or escalating threats, and balance anticipation with release.
- Separate fear of the unknown from confusion about controls, and keep audio/visual horror cues accessible with captions, reduced flashes, and shake toggles.
<!-- tldr:end -->

# Psychological Horror and Tension Design

## Spatial Logic and Sub-Genre Fit | Unease

Define the ordinary purpose of a space, its human-scale reference, and the deliberate breach (for example, industrial spans sized for heavy machinery with no doors at human eye height). Match horror structure to the sub-genre:
- **Liminal / anomaly horror**: ordinary rule -> subtle breach -> safe investigation -> escalation.
- **Survival / resource horror**: scarcity pressure -> risk-reward routing -> retreat vs stand.
- **Stealth / chase horror**: vulnerable sightlines -> clear patrol/threat tells -> hiding and escape loops.
- **Psychological / uncanny**: reliable routines distorted gradually while keeping navigation legible.

Ensure intentional architectural strangeness never reads like a broken collision gap or level-design error.

## Tension Arc | Tension beats

Illustrative five-beat sequence (adaptable to corridors, cabins, transit shafts, or exterior woods):

| Phase | Scene Beat | Player Decision |
| --- | --- | --- |
| Baseline | Normal machine stops cleanly after a familiar brake click | Approach, inspect, operate normally |
| Breach | Indicator freezes while machinery keeps humming behind the wall | Cross-check readout and listen |
| Anticipation | Footsteps echo from the hall; character breath catches | Open the door, wait, or step into cover |
| Verification | Light through a gap reveals unexpected motion | Investigate closer or retreat/call help |
| Release | Familiar room tone returns in a safe zone | Process what happened and plan the next move |

Character body language shapes dread: an overly heroic stride kills vulnerability, so align posture, footsteps, and breath with danger vs safety. **Boundary / Exception**: Preserve player camera look and movement agency by default; diegetic temporary constraints (injury, heavy carry load, tight crawlspace, low light) are valid when clearly signaled and fair, never arbitrarily stripping look to force a scare.

## Horror Playtest | Horror playtest

Playtest once with jumpscares and music muted to verify spatial pacing, room tone, and silhouettes carry tension on their own. Ask testers what changed and when they hesitated. Strictly separate **fear of opening a door** from **confusion over how to open it**. Check post-death retry length (avoid punishing slow reloads that replace dread with boredom) and confirm cues stay legible with captions ON, camera shake OFF, and reduced flashes ON. See [[Silence and Emotional Sound Design]] and [[Character Presence and Microanimations]].

## Dual-Layer AI, Routine Violation and Tonal Relief | Horror pacing

Balance relentless dread against AI fairness and emotional fatigue using genre-fit levers:

- **Dual-brain macro/micro stalker AI (Tommy Thompson, *Alien: Isolation*, 2017)**: separate an omniscient Macro Director (tracking a hidden `Menace Gauge` weighted by proximity, line-of-sight, and room occlusion) from a locally blind Micro AI that hunts strictly via sight and sound. When menace peaks, order a `Backstage` retreat into vents for breathing room without letting the creature teleport or read exact player coordinates ([Game Developer, 2017](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)).
- **Routine conditioning and anti-trial-and-error**: repeat safe physical habits (such as *Iron Lung*'s turn from front steering console to rear snapshot camera, David Szymanski, 2023, [interview](https://www.youtube.com/watch?v=Y8KRzZBdCD0)) before violating one conditioned expectation. Soften repeat-death grinding (*Amnesia*, Thomas Grip, 2010, [Frictional Games](https://frictionalgames.com/2010-04-why-trial-and-error-will-doom-games/)) in atmospheric horror so repeated deaths do not reduce fear into predictable mechanical optimization.
- **Tonal contrast and asymmetric safe zones**: shift from calm daytime fishing into self-authored night panic (*Dredge*, [Game Developer, 2023](https://www.gamedeveloper.com/design/trawling-in-the-deep-how-black-salt-games-made-spooky-fishing-rpg-i-dredge-i-)), or pair vulnerable dark fieldwork with a safe monitoring truck and acoustic hunt rules (*Phasmophobia*, [Eurogamer, 2025](https://www.eurogamer.net/the-story-of-phasmophobia-how-the-witcher-3-inadvertently-saved-the-ghost-hunting-game-that-sold-25-million-copies)). *Boundary*: keep slapstick physics and comedic voice-cutoff relief out of solemn single-player psychological horror when it breaks mood.

Deep dives: [[Boredom Breakers, Tonal Contrast and Social Pacing]], [[Story Guidance, Player Pull and Non-Linear Discovery]], and [[Sustainable Content Stretching and Escalation Design]].

**Xkoster examples** · [Megastructure scale, 1:54:23](https://youtu.be/Ox75uRgWkps?t=6863) · [Player empathy, 1:57:35](https://youtu.be/Ox75uRgWkps?t=7055)

Methodology and checks adapted for UnityArtVault; external links point to attributed observations rather than Unity specifications.
