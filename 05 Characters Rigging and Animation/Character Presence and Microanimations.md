---
title: Character Presence and Microanimations
tags: [npc, gaze, idle, eyes, microanimation, взгляд, дыхание, моргание, персонажи]
status: local-guidance
---

<!-- tldr:start -->
- Tie gaze, posture, breathing, and small gestures to character intent; every reaction needs a trigger and a clear condition to end.
- Test awareness from all angles, mid-gesture interruption, and clean return to idle; offset cycles across crowds so NPCs never move in lockstep.
<!-- tldr:end -->

# Character Presence and Microanimations

## Acting Brief and Base Pose

Define the NPC's ongoing task, current focus of attention, and physical weight support. For example, a guard reads a logbook, elbow resting on the desk, one hand holding the page. Nail a readable silhouette and weight transfer first; add blinking and chest breathing only after the base pose reads from the gameplay camera.

## Gaze States and Hysteresis

| Moment | Reaction | Exit Condition |
| --- | --- | --- |
| Footsteps behind desk | Hand pauses, gaze snaps toward sound source | Noise stops or source is resolved |
| Visitor enters view cone | Eyes track first, then head, then torso if needed | Target occluded or NPC busy with higher priority |
| Player circles behind NPC | Clamp yaw turn, trigger foot pivot or drop interest | New facing settled |
| Visitor leaves | Gaze returns to task, hand resumes action | Base pose restored |

Rank priorities per role: a security guard may ignore passersby yet react instantly to a breaker box opening. Use distinct enter/exit thresholds (hysteresis) or a short target hold timer so heads do not jitter on cone boundaries. Avoid tracking the player through solid walls unless explicitly designed.

## Motion Review

Orbit the NPC, inspect from above, interrupt dialogue abruptly, restart it, and reload the scene. Verify planted feet, resting elbow contact, eye direction, head snaps, and robotic loop intervals. Watch a muted capture: can a viewer tell the exact instant the NPC noticed the player? For first-person games, shift presence onto hands, breath sway, and camera-safe reactions. See [[Secondary Motion and Reactive Objects]].

**XKoster Examples** · [Взгляд NPC](https://www.youtube.com/shorts/IyWQRj-obfI) · [Состояние персонажа, 1:57:35](https://youtu.be/Ox75uRgWkps?t=7055)

The workflow and checks above are adapted for UnityArtVault. Links point to author observations rather than Unity specifications.
