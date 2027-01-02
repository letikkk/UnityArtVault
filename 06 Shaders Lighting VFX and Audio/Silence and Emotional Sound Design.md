---
title: Silence and Emotional Sound Design
tags: [silence, tension, sound-design, тишина, пауза, саунд-дизайн]
status: local-guidance
---

<!-- tldr:start -->
- Silence lands only after the player internalizes a familiar baseline sound; define which layer drops out and what triggers its return.
- Preserve critical cues, player agency, and a non-audio indicator when a missing sound communicates world state.
<!-- tldr:end -->

# Silence and Emotional Sound Design

## Episode Cue Sheet

Map sequences by event state rather than rigid timestamps so players can move at their own pace. Record what starts, ends, and interrupts each sound. When music is used, state its role and exit condition clearly.

| Phase | What Changes | What Remains |
| --- | --- | --- |
| Baseline | Ventilation hums consistently on each floor | Footsteps and button responses |
| Disruption | On one floor, the fan abruptly cuts out | Shoe scuffs, faint breathing |
| Anticipation | A single isolated cue sounds behind the shaft | Freedom to approach or retreat |
| Resolution | Flipping the breaker restores the hum | Power confirmation cue |

## Interruptions and Replay Safety

Never mute global game audio to stage a dramatic pause. Account for dialogue, pause menus, music ducking, leaving the zone early, returning, and mid-episode save/load. One-shot drops must not re-fire every time a player steps back and forth over a trigger edge. Avoid cheap volume spikes after silence. When a silent fan affects puzzle progression, pair it with stopped blades or a status indicator.

## Unity 6 Implementation (Audio Mixer Hooks)

- Route `Ambience`, `SFX`, `Voice`, and `Music` into separate `AudioMixer` groups so quiet beats duck only the intended bed rather than zeroing `AudioListener.volume`.
- Use smooth `TransitionTo` snapshots or controlled fades (tens to hundreds of milliseconds) to prevent waveform clicks or false "audio crashed" impressions.
- Persist active mixer snapshot and one-shot trigger flags in save data so mid-tension reloads restore the exact audio state cleanly.

## Common Failure Modes

- Total unanchored silence: players assume audio broke and open Settings instead of feeling tension.
- Trigger spam on zone borders: stepping back and forth replays a one-shot cutout and ruins pacing.
- Cheap ear-piercing jump-scare spikes after silence: harms comfort and accessibility while masking weak staging.

## Listening Variants Comparison

On one test route, compare ambience without music, ambience with cleared music, and ambience with the planned silence beat. Ask testers when they paused, what disappeared, and where they looked. If testers mistake the pause for an audio bug, leave a quiet room-tone anchor and re-test. See [[Environmental Audio and Soundscapes]] and [[Psychological Horror and Tension Design]].

**XKoster Examples** · [Повторяющийся фон, 4:44:16](https://youtu.be/cZh5YN0qjx8?t=17056) · [Влияние звука на сцену, 1:24:27](https://youtu.be/2WEPJV0AIYA?t=5067)

The workflow and checks above are adapted for UnityArtVault. Links point to author observations rather than Unity specifications.
