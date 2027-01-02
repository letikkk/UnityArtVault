---
title: Invisible Tutorials and Adaptive Hints
tags: [tutorials, adaptive-hints, подсказки, обучение, пазл, туториал]
status: local-guidance
---

<!-- tldr:start -->
- Demonstrate a simple case first, then let the player apply the rule independently. Tailor hints to the specific friction observed.
- Distinguish repeated input errors, reading, exploration, and idle pauses. Let players request, dismiss, and revisit help at any time.
<!-- tldr:end -->

# Invisible Tutorials and Adaptive Hints

## Teach by Doing

In XKoster's REANIMAL breakdown, the first wheel placed beside the cart demonstrates the task rule visually. In your own scene, give the player one safe, low-friction encounter first, then change a single parameter. For example, at a security station, leave the archive open with a camera already selected so the player scrubs the timeline and notices the timestamp. Later, the player chooses both the camera and the time window independently.

## Hint Ladder

| Observed Behavior | Hypothesis | Response |
| --- | --- | --- |
| Reading logs or switching cameras | Actively exploring | Do not interrupt; keep help discoverable on demand |
| Pressing repeatedly instead of holding | Input-verb mismatch | Show the current device glyph next to the target |
| Checking unrelated tabs, skipping the timeline | Missing visual landmark | Highlight the timeline header without giving away the answer |
| Explicitly requests the next step | Wants direct guidance | Show a concrete example with dismiss and replay options |
| Target action completed | Hint is stale | Clear it immediately and reset the cooldown timer |

Tune hint timers from live playtests of the specific task. Pause timers during pause menus, lost window focus, dialogue, and active reading. Never stack multiple hint popups. If a player knows the solution but execution is blocked by awkward controls or geometry, fix the mechanic instead of adding another prompt.

## Hint Verification

Playtest three passes: a fast confident run, a slow reading run, and a sequence of repeated mistakes. Swap input devices (mouse/keyboard to gamepad) while a hint is visible. Verify enlarged text scaling, save/load resume, and that stale hints never reappear. If most testers trigger the same hint, redesign the object's placement, silhouette, or affordance first. See [[Player Onboarding FTUE Diegetic Feedback and HUD Clarity]].

**XKoster examples** · [REANIMAL example](https://www.youtube.com/shorts/_En7jz29fa8) · [Automatic hint](https://www.youtube.com/shorts/2bLLjHDkHYQ) · [Input-error hint, 34:59](https://youtu.be/Ggm2MeNvxzU?t=2099)

The method and checks above are adapted for UnityArtVault. Links point to author observations, not Unity specifications.
