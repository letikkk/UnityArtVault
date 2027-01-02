---
title: Combat and Movement Tuning Frame Data and Jump Curves
tags: [combat, movement, frame-data, jump-curves, coyote-time, input-buffer, tuning, xkoster, unity6]
status: verified
---

<!-- tldr:start -->
- Scope 60 fps frame-data budgets, `1.3x-2.0x` asymmetric fall gravity, and `500-1,000 ms` post-hit i-frames explicitly to **real-time action, platformer, and fighting games** (tactical sims, horror, stealth, and deckbuilders intentionally diverge).
- Derive jump velocity and gravity from designer metrics (`h`, `t_h`) using Kyle Pittman's equations; treat the snippet below as **constant-acceleration kinematic displacement** for custom/`CharacterController` movers only (PhysX `Rigidbody.linearVelocity` uses symplectic Euler).
- Keep Unity 6.7 LTS package naming accurate: MonoBehaviour `UnityEngine.CharacterController` stays built-in (`UnityEngine.PhysicsModule`) on both 6.3 and 6.7 LTS; `com.unity.charactercontroller` is the **DOTS/ECS** Entities core package.
- Responsiveness means clear input-to-screen causality (not raw speed): use bisection (`x2` / `/2`) tuning, derived projectile speeds, generous hidden-mercy grace windows in single-player action, genre-fit projectile origin (eye-ray convergence or muzzle-origin with barrel-block cues), and GD-owned combat timing.
<!-- tldr:end -->

# Combat and Movement Tuning Frame Data and Jump Curves

Responsive movement and readable combat combine crisp math with player-perceived causality. Scope the frame-data and jump-curve budgets below to **real-time action, platformer, and fighting games** - realistic/tactical shooters, physics sandboxes, stealth sims, roguelike deckbuilders, and quiet narrative games deliberately reject mandatory `1.3x-2.0x` fall gravity or long post-hit invulnerability. All Unity APIs align with **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. Action Combat Frame-Data Budgets (60 fps Reference = 16.67 ms / Frame)

For real-time melee/action games, structure swings, projectiles, dodges, and enemy attacks into four explicit phases (see `телеграфирование` in [[Xkoster Game Design Vocabulary and Mental Models]]):

| Action Class | Startup (Windup) | Active (Hitbox On) | Recovery (Endlag) | Key Tuning Rule |
| --- | --- | --- | --- | --- |
| Player light attack | 4 - 8 f (67 - 133 ms) | 2 - 4 f (33 - 67 ms) | 8 - 14 f (133 - 233 ms) | Fast feedback; allow dodge-cancel on late recovery |
| Player heavy attack | 14 - 24 f (233 - 400 ms) | 3 - 6 f (50 - 100 ms) | 18 - 30 f (300 - 500 ms) | High knockback/stagger reward for commitment risk |
| Player dodge / roll | 0 - 2 f (0 - 33 ms) | I-frames: 8 - 14 f (133 - 233 ms) | 6 - 12 f (100 - 200 ms) | Near-instant i-frame onset so reaction dodges feel fair |
| Standard enemy melee | 18 - 30 f (300 - 500 ms) | 3 - 6 f (50 - 100 ms) | 20 - 36 f (333 - 600 ms) | Distinct silhouette + audio telegraph before active frame |
| Heavy / unblockable enemy | 36 - 60 f (600 - 1000 ms) | 4 - 8 f (67 - 133 ms) | 30 - 48 f (500 - 800 ms) | Unique audio stinger + color/shape cue; clear punish gap |

### Telegraphing, Hitboxes, and Animation Authority
- **Human reaction floor**: Visual reaction under gameplay load sits around `220 - 280 ms` (plus `30 - 60 ms` latency). Attacks expected to be parried or dodged on reaction should telegraph `>= 300 - 450 ms` (`18 - 27` frames) before active frames, with a 3-5 frame windup pause/anticipation cue (GDC 2007 *First Person Melee Combat*).
- **Tip-scaled hitboxes**: Reward range mastery with distance-scaled damage zones, as in Sephiroth's blade in *Super Smash Bros* (illustrative contrast: weaker near hilt vs stronger sweet-spot tip; `CKMvVJWQPmY`).
- **Shooter projectile origin (genre-fit)**: Choose ballistic origin to match player expectation (`cZh5YN0qjx8`, `[01:30:00]`). Use **camera eye-ray aim convergence with muzzle-origin visual tracers** for crisp arcade/competitive FPS (avoiding frustrating waist-high cover self-hits), or **true muzzle-origin ballistics with clear barrel-obstruction indicators** for tactical/realistic sims and top-down shooters. Point-blank shotguns should feel decisive rather than wispy.
- **GD owns timing, Art owns style**: During *REPLACED*'s 7 combat iterations (`P43KvvisBp0`, `[00:20:02]`, `[02:15:01]`, `[02:50:01]`), Sasha notes game design must retain authority over startup/active/recovery/telegraph timing and redo animations "to the ground" whenever pretty visuals break combat feel.
- **Never bind hitboxes solely to blended `Animator` transitions**: Drive active windows via normalized time or authoritative state machines so short 2-frame windows are never skipped at low FPS.

### Knockback, Hitstun, and Hidden Mercy I-Frames
- **Hitstun vs recovery**: For combos to connect, `Hitstun >= Attacker Remaining Recovery + Next Startup`; cap stun-locks so neither player nor boss gets trapped infinitely.
- **Action/platformer post-damage i-frames**: Grant `500 - 1,000 ms` of immunity after taking a hit in arcade/action/platformer games so overlapping hitboxes do not instant-kill in two frames.
- **Hidden-mercy i-frames (single-player action; e.g., Xkoster's LD52 blue-ring example `cQIXAOPGdV4`, `[16:00]`-`[18:00]`)**: Keep actual protective grace frames **slightly more generous than visual warning cutoffs**, and add `~2 s` of post-cutscene grace when narrative takes control away. Analogous mercy tricks from Sasha (`P43KvvisBp0`, `[01:10:01]`, `[02:50:01]`): *Assassin's Creed* fattened the final HP pip, and *Uncharted* drains a hidden "luck" bar before bullets land. Exempt competitive PvP, tactical milsims, and strict precision games where symmetric, transparent hitboxes matter.

## 2. Designer-Metric Jump Arcs (Kyle Pittman Kinematics)

Author platformer jumps from **two physical level-design metrics**: apex height `h` (meters) and time to apex `t_h` (seconds):

```csharp
// Derived exact metrics for custom / CharacterController kinematic movers (FixedUpdate).
// Given: jumpHeight (m), timeToApex (s), fallGravityMultiplier (1.3f - 2.0f for action/platformers)
float gravityUp   = -(2f * jumpHeight) / (timeToApex * timeToApex);
float jumpVel     =  (2f * jumpHeight) / timeToApex;
float gravityDown = gravityUp * fallGravityMultiplier;

// Constant-acceleration kinematic displacement step (NOT true Velocity Verlet across
// the apex step where gravity flips sign; for custom movers only, NOT PhysX Rigidbody).
float dt = Time.fixedDeltaTime;
float g  = (velY > 0f) ? gravityUp : gravityDown;
posY += velY * dt + 0.5f * g * dt * dt;
velY += g * dt;
```

- **Important integration caveat**: When `velY` crosses `0` mid-step, switching `g` from `gravityUp` to `gravityDown` introduces small apex discretization error (not exact Velocity Verlet across the sign flip). For PhysX `Rigidbody` movers, PhysX runs its own internal symplectic Euler step - apply gravity forces/velocities in `FixedUpdate` via `Rigidbody.linearVelocity` instead of manually integrating `posY`.
- **Asymmetric gravity (`1.3x - 2.0x` descent)**, **variable jump height** (`velY *= 0.5f` or `2x-3x` cut gravity on release), and **apex hang modifiers** (`0.5x-0.75x` gravity + slight horizontal boost when `|velY| < apexThreshold`) tighten action/platformer arcs (`Ultimate-2D-Controller`, `Celeste`). Skip these in realistic/heavy physics sandboxes where natural parabolic fall is desired.

## 3. Responsiveness, Bisection Tuning, and Input Forgiveness

- **Responsiveness = clear causality, NOT raw speed (`cQIXAOPGdV4`, `[08:01]`-`[10:00]`)**: Xkoster's slow combine harvester in LD52 still felt responsive because input-to-screen feedback (tire tracks, turning torque, audio) was crisp. Custom box/pixel physics often deliver crisper, zero-ambiguity states than poorly tuned floaty Box2D (`i8PN2jC2Uls`).
- **Bisection (`x2` / `/2`) tuning & derived parameters**: Instead of nudging values by `+0.1`, double (`x2`) if too slow or halve (`/2`) if too fast to bracket the feel zone quickly, then fine-tune inside the bracket. Derive secondary speeds directly from primary metrics (for example, bullet speed derived from player movement speed so slow vehicles never dodge instant unplayable lasers; `cQIXAOPGdV4`, `[08:01]`-`[10:00]`).

| Forgiveness / Curve Lever (Action/Platformer) | Starting Range | Implementation Note |
| --- | --- | --- |
| Coyote time (ledge grace) | `80 - 130 ms` (5 - 8 f) | Allow jump if `timeSinceGrounded <= coyoteTime` and not already jumped |
| Jump / attack input buffer | `100 - 150 ms` (6 - 9 f) | Timestamp input; fire strictly while `Time.time < expiresAtTime` (see [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]]) |
| Corner / head-bonk nudge | `0.15 - 0.35 m` | Nudge around outer ledge/ceiling corner instead of killing jump momentum |
| Ground accel / decel time | `60 - 120 ms` / `50 - 100 ms` | Faster braking prevents icy overshoots; slower (`200-350 ms`) for heavy inertia |
| Turnaround / air control | `1.5x - 2.5x` ground / `50%-85%` air | Sharp reversals without jitter |

## 4. Unity 6 Physics Alignment

- On Unity 6.3 LTS (`6000.3`) and Unity 6.7 LTS (`6000.7`), use `Rigidbody.linearVelocity` / `Rigidbody2D.linearVelocity` (replacing deprecated `.velocity`).
- **Exact `CharacterController` distinction**: The MonoBehaviour **`UnityEngine.CharacterController`** stays a built-in component inside **`UnityEngine.PhysicsModule`** on both Unity 6.3 LTS and Unity 6.7 LTS. What became a core package in Unity 6.7 LTS is the separate **DOTS/ECS Character Controller (`com.unity.charactercontroller`)** for Unity Entities (see [[Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps]]).
- Expose a dev-only HUD overlay (state, frame count, speed m/s, apex height, horizontal reach) so designers tune directly in a metrics gym.

## Common Mistakes

- **Forcing platformer jump curves or 1 s i-frames onto tactical/realistic games**: Destroys genre credibility.
- **Conflating MonoBehaviour `CharacterController` with DOTS/ECS `com.unity.charactercontroller`**: Breaks package setup and API assumptions on Unity 6.7 LTS.
- **Calling `posY += velY * dt + 0.5f * g * dt * dt` true Velocity Verlet on `Rigidbody`**: Mislabels kinematic displacement and fights PhysX integration.
- **Unreactable enemy attacks or camera-origin bullets**: `< 150 ms` startup forces trial-by-death memorization; bullets spawning below/behind cover clip walls or whiff point-blank shotgun shots.
- **Frame-rate dependent `Update()` movement or zero input buffering**: Produces inconsistent jump heights across 30/60/144 Hz and eats ledge/recovery inputs.

## Checklist

- [ ] Genre scope confirmed (real-time action/platformer/fighting vs tactical/sim/narrative exemptions).
- [ ] Every action-combat move records explicit 60 fps Startup, Active, Recovery, and Cancel/I-frame windows (with GD timing authority).
- [ ] Reactable enemy attacks telegraph `>= 300 - 450 ms` with distinct audio + silhouette cues; projectile origin matches genre expectation (eye-ray convergence with muzzle tracers for arcade FPS, or true muzzle-origin with barrel-block cue for tactical/top-down) and verified from waist-high cover.
- [ ] Action/platformer jumps derive `v0` and `g` from `h` and `t_h`, bracketed via `x2` / `/2` bisection tuning, with derived projectile speeds.
- [ ] Single-player action hidden mercy verified: protective grace windows slightly outlast visual warning cutoffs (plus `~2 s` post-cutscene grace); symmetric transparent rules kept for PvP/milsims.
- [ ] Physics runs in `FixedUpdate` via `linearVelocity` (or custom kinematic displacement), using the right `CharacterController` module (`UnityEngine.PhysicsModule` vs ECS `com.unity.charactercontroller`).

## Verified Primary References

- Kyle Pittman (GDC 2016), *Math for Game Programmers: Building A Better Jump*: https://gdcvault.com/play/1023559/Math-for-Game-Programmers-Building
- GDC 2007 Slides, *The Challenges of Designing a First Person Melee Combat Game*: https://media.gdcvault.com/gdc07/slides/S3736i1.pdf
- Matthew J. Spencer, *Ultimate-2D-Controller* (MIT License): https://github.com/Matthew-J-Spencer/Ultimate-2D-Controller
- Noel Berry / Maddy Makes Games, *Celeste* Source Excerpts (MIT License): https://github.com/NoelFB/Celeste
- Unity 6.7 LTS `com.unity.charactercontroller` (ECS) vs `UnityEngine.CharacterController` (`PhysicsModule`): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity Input System Manual (`6.7` core / `1.20` on 6.3): https://docs.unity3d.com/Packages/com.unity.inputsystem@6.7/manual/index.html
- Xkoster (2023), *15 часов в день* (causality responsiveness, bisection tuning, derived bullet speed, blue-ring i-frame & cutscene mercy): https://youtu.be/cQIXAOPGdV4 (`[08:01]`-`[10:00]`, `[16:00]`-`[18:00]`)
- Xkoster Shorts: custom box physics vs floaty Box2D (https://youtu.be/i8PN2jC2Uls) and tip-scaled hitboxes (https://youtu.be/CKMvVJWQPmY)
- Xkoster & Sasha Barabanov (2026), *REPLACED* interview (7 combat iterations, GD animation authority, hidden mercy): https://youtu.be/P43KvvisBp0 (`[00:20:02]`, `[01:10:01]`, `[02:15:01]`, `[02:50:01]`)
- Xkoster (2025-2026), *18 Игр за 180 Минут №198* (muzzle spawn & point-blank shotgun etiquette): https://youtu.be/cZh5YN0qjx8 (`[01:30:00]`)
