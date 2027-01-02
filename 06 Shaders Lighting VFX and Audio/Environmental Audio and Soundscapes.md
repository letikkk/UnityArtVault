---
title: Environmental Audio and Soundscapes
tags: [soundscape, ambience, spatial-audio, room-tone, окружение, эмбиент, звуковая-среда]
status: local-guidance
---

<!-- tldr:start -->
- Map your soundscape by physical source, distance, and room state; verify space readability with music muted.
- Separate continuous bed, rare one-shots, player actions, avatar feedback, and critical alerts; justify every transition across doorways and zones.
<!-- tldr:end -->

# Environmental Audio and Soundscapes

## Sound Map

Document what sells the sense of place, what guides spatial orientation, and what demands immediate action. For each layer, record source, audible radius, start/stop triggers, behavior behind closed doors, and an accessible visual/caption equivalent for critical cues.

| Illustrative School Layer | Source and Behavior | Verification |
| --- | --- | --- |
| Continuous bed | Ventilation drops off when power cuts | Hum never persists beside a dead motor |
| Spatialized source | Rain against windows; muted shaft rumble through wall | Turning the camera keeps sources locked in world space |
| Rare one-shots | Cooling pipes creak; window rattles in wind gust | No obvious loop period or false threat cue |
| Interactions | Key, button, door closer | Synced to contact frame; blocked action has audible feedback |
| Avatar | Surface-tagged footsteps; breath after sprint | Floor material change registers at thresholds |
| Critical event | Elevator arrival | Cuts cleanly through ambience; paired with floor indicator |

## Doorway and Zone Transitions

Walk and sprint through corridor, threshold, and room; compare open vs closed doors. Separate global room tone from localized emitters so crossing zone triggers never doubles the same hum. Test rapid back-and-forth movement across trigger edges and save/load right on the threshold. Active device audio restores from world state, not stale playback flags.

## Listening Test

Mute music first. Ask a tester to identify location and direction of an approaching cue. Re-enable music and confirm critical signals still cut through. Compare speakers, headphones, and muted play with visual cues/captions. Report strictly what was actually listened to - a silent screen recording never verifies audio quality.

Follow [[Real Recorded Audio Pipeline and Licensing]] and project audio policy. For deliberate quiet beats, see [[Silence and Emotional Sound Design]].

**XKoster Examples** · [Лес и повтор музыки, 4:44:16](https://youtu.be/cZh5YN0qjx8?t=17056) · [Колокола и окружение, 41:36](https://youtu.be/2WEPJV0AIYA?t=2496)

The workflow and checks above are adapted for UnityArtVault. Links point to author observations rather than Unity specifications.
