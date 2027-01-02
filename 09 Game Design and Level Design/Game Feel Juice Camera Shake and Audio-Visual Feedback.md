---
title: Game Feel Juice Camera Shake and Audio-Visual Feedback
tags: [game-feel, juice, hitstop, camera-shake, cinemachine, litmotion, srp-batcher, polish, xkoster, unity6]
status: verified
---

<!-- tldr:start -->
- Missing feedback, juice, audio, or animation is the #1 indie failure mode (`69%`, `18/26` builds in Xkoster's 18-Games stream `cZh5YN0qjx8`); treat input-to-outcome confirmation as clarity first and decoration second.
- Scope hitstop (`33-100 ms`) and squash-and-stretch (`8%-20%`) to stylized action/arcade genres - dial them down or omit them in grounded PSX horror, tactical sims, or quiet narrative/puzzle titles.
- **Never use `MaterialPropertyBlock` for URP hit-flashes**: it BREAKS SRP Batcher and GPU Resident Drawer batching. Swap to a shared pre-warmed flash `Material`, use pooled per-enemy material instances (disposed on destroy), or use GPU instancing instead.
- Budget polish (`полишинг`) honestly by genre: heavier in real-time action/physics/crowd games (where practitioner estimates cite up to **80% of dev time** and **110%-150%** past the perceived finish line) than in turn-based/card games; cap polish strictly on rapid validation prototypes so feel work never blocks proving the core loop.
<!-- tldr:end -->

# Game Feel Juice Camera Shake and Audio-Visual Feedback

A mechanically accurate prototype still feels weightless if inputs lack physical confirmation. "Juice" (*Juice It or Lose It*) and micro-detail craft turn "wooden boxes" into responsive, believable game worlds (`геймфил` / `сочность`; see [[Xkoster Game Design Vocabulary and Mental Models]]). All Unity notes target **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. Numeric Feedback Budgets (Stylized Action Baseline - Scale by Genre)

Use these ranges as **starting targets for stylized action, platformer, and arcade games**. For grounded PSX horror, tactical shooters, or quiet puzzle/narrative titles, restrain or disable hitstop and squash-and-stretch so the tone stays believable:

| Feedback Channel | Action / Arcade Starting Range | Design Purpose | Overuse / Genre-Mismatch Failure |
| --- | --- | --- | --- |
| Input-to-first-frame feedback | `<= 16 - 33 ms` (1 - 2 f at 60 fps) | Proves input registered immediately | Game feels laggy or spongy |
| Light hitstop / hitpause | `33 - 50 ms` (2 - 3 f) | Crisp melee/gun impact confirmation | Stutters fast combos; jarring in tactical sims |
| Heavy / critical hitstop | `67 - 100 ms` (4 - 6 f) | Sells heavy blow, parry, or kill shot | Feels like frame drop if `> 120 ms` |
| Hit-flash (emissive/white tint) | `50 - 85 ms` (3 - 5 f) | Spatial confirmation of target struck | Photosensitivity risk if full-screen |
| Squash-and-stretch impulse | `8% - 20%` volume-preserving, `80 - 150 ms` | Sells jump takeoff, landing, recoil | Distorts colliders if on physics root; silly in realistic horror |
| Camera trauma decay | `1.5 - 3.0` trauma/sec | Smooth return to steady framing | Persistent nausea if shake lingers between fights |

Keep every visual scale, recoil, and flash transform strictly on a **visual child mesh/rig**, never on the physics `Collider` or `CharacterController` root.

## 2. Cheap vs Expensive Polish and Micro-Detail Craft (Xkoster Field Notes)

- **Cheap vs expensive polish (`LJI3nwCEWpo`, `[00:00]`-`[08:00]`; `qFPWvL5Rbh8`, `[03:01]`)**: Static, turn-based, and card games have relatively **cheap polish** (fewer physics collisions, discrete states). Continuous-physics action games, shooters, platformers, and crowds have **expensive polish** (subjective feel, hard-to-trace edge cases). Polishing often consumes up to **80% of dev time**, and the brain draws a false finish line - aim **110%-150%** past where you *think* polish ends.
- **Audio sells physical weight**: In *Dark Souls* (`alaKPvWM9lM`), heavy armor weight is communicated primarily through metallic plate clanks + sluggish animation cadence, not stat tooltips.
- **Non-core experiential micro-details**: Small reactive world beats (a bell tower scattering crows in *Prygunets*, `2WEPJV0AIYA` `[79:02]`; Trail Renderer tire tracks and vibrating harvester blades on pickups in LD52, `cQIXAOPGdV4` `[08:01]`, `[17:01]`) build tangible game-reality feel without bloating core mechanics.
- **Missing feedback = #1 indie failure (`69%`, `18/26` builds in `cZh5YN0qjx8`)**: Always ship directional damage arcs + red edge flash + audio (`RsQLBjA3Ljw`) so players immediately know when and from where they took damage. Add **SFX playback cooldowns** (`cQIXAOPGdV4`, `[17:01]`) so 50 simultaneous pickups never clip audio. See [[Playtesting Critique and 18-Games Failure Taxonomy]].

## 3. Hitstop (Hitpause) Without Breaking Input or Audio

Naive `Time.timeScale = 0f` freezes everything, drops buffered inputs, and stalls UI/audio timers. Build scoped hitstop safely in Unity 6:
1. Pause only the attacker/target `Animator.speed = 0f` and combat simulation timers for `33 - 100 ms` (in action/arcade games), letting impact particles, audio one-shots, and camera micro-shake continue.
2. If you briefly modulate `Time.timeScale` (e.g., `0.05f`), drive duration with `Time.unscaledDeltaTime`, sample input buffers on unscaled time, and never drop queued follow-up presses during hitstop.
3. Add a subtle `1-2 px / 2-4 cm` local mesh jitter on the struck defender during hitstop so the freeze reads as kinetic impact rather than a CPU hitch.

## 4. Mathematical Camera Shake (Squirrel Eiserloh Trauma Model)

Random `Random.insideUnitSphere` jitter looks noisy and treats grazes identically to explosions. Use Squirrel Eiserloh's GDC 2016 trauma curve:

```csharp
// Trauma stays clamped in [0, 1]; square or cube it for non-linear impact scaling.
trauma = Mathf.Clamp01(trauma - decayRate * Time.unscaledDeltaTime);
float shake = trauma * trauma; // Use trauma * trauma * trauma for heavier contrast

float t = Time.unscaledTime * noiseFrequency;
float yaw   = maxAngleDeg * shake * (Mathf.PerlinNoise(seedYaw,   t) * 2f - 1f);
float pitch = maxAngleDeg * shake * (Mathf.PerlinNoise(seedPitch, t) * 2f - 1f);
float roll  = maxRollDeg  * shake * (Mathf.PerlinNoise(seedRoll,  t) * 2f - 1f);
// Multiply by userAccessibilityShakeScale (0.0f = Off, 0.5f = Reduced, 1.0f = Full)
```

- **Prefer rotational shake (pitch/yaw/roll) over large XY translation** in 3D cameras to preserve world anchoring and cut motion sickness.
- In Unity 6.7 LTS / 6.3 LTS, wire impact trauma into **Cinemachine 3 `CinemachineImpulseSource` + `CinemachineImpulseListener`** (see [[Cinemachine 3 Camera Architecture and 2x Migration]]).
- Expose a player-facing `CameraShakeScale` (`0% - 100%`) and fall back to crisp visual/audio cues when disabled (see [[Game Accessibility WCAG XAG and Unity Accessibility Module]]).

## 5. Zero-GC Micro-Animation and URP-Safe Hit-Flashes

Avoid allocating coroutines or heap tween objects during rapid combat hits:
- Use **`annulusgames/LitMotion`** (MIT license, C# Jobs + Burst zero-allocation design) for punch-scale, material pulses, recoil springs, and HUD motion. Audit licenses before bundling proprietary tween plugins.
- **CRITICAL URP Batching Fix (Do NOT use `MaterialPropertyBlock`)**: Setting per-renderer overrides with **`MaterialPropertyBlock` BREAKS SRP Batcher and GPU Resident Drawer batching in URP** (see [[Unity 6 URP Render Graph and Custom Shaders]] and [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]]). `Shader.PropertyToID` is only an integer property-name hash helper, not a replacement for `MaterialPropertyBlock`. To implement SRP-Batcher-safe hit-flashes, use one of three clean options:
  1. **Shared pre-warmed flash `Material` swap**: Temporarily swap `renderer.sharedMaterial` to a shared unlit/emissive white `hitFlashMaterial` for `50-85 ms`, then restore the original `sharedMaterial` (zero material allocation, full SRP Batcher compatibility).
  2. **Pooled per-enemy material instances**: Pre-allocate a bounded pool of unique `Material` instances (cached `Shader.PropertyToID("_FlashAmount")`), reuse them across active flashing actors, and explicitly `Destroy` them on teardown.
  3. **GPU Instancing (`UNITY_INSTANCING_BUFFER_START`)**: Only when deliberately using non-SRP-Batched instanced rendering for large homogeneous crowds.

## 6. Audio-Visual Confirmation Stack

Layer three synchronized channels on every key action:
1. **Anticipation (windup)**: silhouette pull-back, directional glint, rising pitch whoosh (see [[Combat and Movement Tuning Frame Data and Jump Curves]]).
2. **Impact frame**: directional spark/dust burst (within overdraw budgets in [[VFX Particle Budgets and Diegetic Effects]]), transient real-recorded SFX with slight pitch variance (`+/- 5%-8%`) and cooldown gating via Unity 6 Audio Random Container (see [[Real Recorded Audio Pipeline and Licensing]]), hit-flash, and scoped hitstop (where genre-appropriate).
3. **Follow-through**: secondary settle motion, weapon recoil spring-back, shell casings / tracks, and brief decay tail.

## Common Mistakes

- **Using `MaterialPropertyBlock` in URP expecting SRP Batcher compatibility**: Silently disqualifies every modified renderer from SRP Batcher and GPU Resident Drawer.
- **Leaving juice/audio to "after mechanics are done"**: 69% of indie builds submitted to Xkoster's 18-Games stream shipped flat/silent feedback; basic audio + visual confirmation must land alongside core verbs.
- **Applying arcade hitstop or rubbery squash-and-stretch to grounded horror/tactical sims**: Breaks tone and immersion immediately.
- **No SFX cooldowns on clustered pickups**: 50 coins firing simultaneously clips audio harshly into painful distortion.
- **Scaling or shaking physics colliders**: Distorting parent `Rigidbody`/`CharacterController` causes floor clipping and phantom hits.
- **Masking broken mechanics or GC spikes with juice**: Heavy shake cannot rescue bad hitboxes or `WaitForSeconds` allocations.

## Checklist

- [ ] Core mechanic readable with juice toggled OFF, AND baseline audio/visual confirmation added early (not deferred forever).
- [ ] Primary actions confirm within 1-2 frames (`16-33 ms` at 60 fps); directional damage indicators + audio ship for shooter/action combat.
- [ ] Hitstop (`33-100 ms`) and squash-and-stretch (`8%-20%`) tuned to genre tone (omitted/restrained in realistic/horror sims) and run strictly on visual child transforms.
- [ ] Hit-flashes preserve URP SRP Batcher (shared pre-warmed flash `Material` swap or pooled instances; ZERO `MaterialPropertyBlock` on SRP-Batched renderers).
- [ ] Camera shake uses `trauma^2`/`trauma^3` + Perlin noise (or Cinemachine 3 Impulse) with `0%-100%` accessibility scaling and Reduce Screen Flash support.
- [ ] High-frequency tweens/VFX are pooled/zero-alloc (`LitMotion`), and clustered SFX enforce playback cooldowns.
- [ ] Production schedule budgets polish honestly by genre (heavier in real-time action/crowds than turn-based/card games; tightly capped during rapid validation prototypes) and delivers baseline hit confirmation alongside core mechanics.

## Verified Primary References

- Martin Jonasson and Petri Purho (GDC Europe 2012), *Juice It or Lose It*: https://gdcvault.com/play/1016789/Juice-It-or-Lose
- Squirrel Eiserloh (GDC 2016), *Math for Game Programmers: Juicing Your Cameras With Math*: https://gdcvault.com/play/1023146/Math-for-Game-Programmers-Juicing
- Annulus Games, *LitMotion* (MIT License): https://github.com/annulusgames/LitMotion
- Unity URP SRP Batcher & `MaterialPropertyBlock` limitations: https://docs.unity3d.com/6000.7/Documentation/Manual/SRPBatcher.html
- Xkoster (2025-2026), *18 Игр за 180 Минут №198* (`69%` missing feedback/juice): https://youtu.be/cZh5YN0qjx8 (`[00:50:00]`-`[05:00:01]`)
- Xkoster (2023-2024), *Как не застрять в разработке* (cheap vs expensive polish, 110%-150% horizon): https://youtu.be/LJI3nwCEWpo (`[00:00]`-`[08:00]`)
- Xkoster (2023-2024), *11 слов, которые используют гейм дизайнеры* (`полишинг` 80% time): https://youtu.be/qFPWvL5Rbh8 (`[03:01]`-`[04:00]`)
- Xkoster (2023), *15 часов в день* (tire tracks, blade vibration, SFX cooldowns): https://youtu.be/cQIXAOPGdV4 (`[08:01]`, `[17:01]`)
- Xkoster Shorts: *Dark Souls* armor audio weight (https://youtu.be/alaKPvWM9lM) and directional damage indicators (https://youtu.be/RsQLBjA3Ljw)
- Xkoster (2024), *ПУТЬ ИНДИ* (bell tower + scattering crows micro-detail): https://youtu.be/2WEPJV0AIYA (`[79:02]`-`[85:01]`)
