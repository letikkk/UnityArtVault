---
title: Cinemachine 3 Camera Architecture and 2x Migration
tags: [unity6, unity67, unity63, cinemachine, cinemachine3, camera, blends, impulse, deoccluder]
status: verified
---

<!-- tldr:start -->
- **Never copy Cinemachine 2.x code into Unity 6** (warning: `_upstream/cc-plugin-unity-gamedev` still uses legacy 2.x `CinemachineVirtualCamera` and `using Cinemachine;`). Cinemachine 3 (`3.1.8` on `6000.3` LTS; core package bundled with the Editor in `6000.6+` / `6000.7` LTS) uses `using Unity.Cinemachine;`, `CinemachineCamera`, and drops `m_` field prefixes.
- Use Cinemachine 3 (`CinemachineBrain` blend curves and `CinemachineCamera.Priority` or `Enabled` toggles) when managing multi-state 3D/2D camera blends, follow/aim damping, target groups, or collision deocclusion; direct lightweight controllers remain valid for simple 1P mouse look, strict pixel-snapped 2D ortho cameras, or custom RTS pan/zoom rigs.
- Use `CinemachineDeoccluder` (replaces `CinemachineCollider`) to preserve line-of-sight to the player target, and `CinemachineDecollider` when you only need to push a free camera out of intersecting walls.
- Trigger combat impact shake and recoil through `CinemachineImpulseSource` + `CinemachineImpulseListener` with a global accessibility scale multiplier rather than jerking `Camera.main.transform` directly.
<!-- tldr:end -->

# Cinemachine 3 Camera Architecture and 2x Migration

Cinemachine 3 overhauled namespaces, component names, input axes, and field conventions. Mixing outdated Cinemachine 2.x snippets into a Unity 6 project causes immediate compile errors and broken camera rigs. This guide covers clean **Cinemachine 3** architecture across **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. Unity 6.7 LTS vs Unity 6.3 LTS Packaging

| Detail | Unity 6.7 LTS (`6000.7`) | Unity 6.3 LTS (`6000.3`) |
| --- | --- | --- |
| Distribution | Core package integrated with the Editor (`6000.6+`) | UPM package `com.unity.cinemachine@3.1` (`3.1.8`) |
| Namespace | `Unity.Cinemachine` | `Unity.Cinemachine` |
| Input System wiring | `CinemachineInputAxisController` links directly to Input Action References | Same (replaces legacy `CinemachineInputProvider`) |

## 2. Cinemachine 2.x to 3.x Breaking Migration Table

Use this table to port legacy scripts or audit outdated references (including stale `2.x` community skills):

| Cinemachine 2.x (Legacy / Broken in 3.x) | Cinemachine 3.x (Unity 6 Standard) | Notes |
| --- | --- | --- |
| `using Cinemachine;` | `using Unity.Cinemachine;` | All types moved to `Unity.Cinemachine` |
| `CinemachineVirtualCamera` | `CinemachineCamera` | Single unified virtual camera component |
| `CinemachineFreeLook` | `CinemachineCamera` + `CinemachineOrbitalFollow` + `CinemachineRotationComposer` | Modular pipeline replaces monolithic FreeLook |
| `CinemachineFramingTransposer` | `CinemachinePositionComposer` | Cleaner screen-space framing and dead zones |
| `CinemachineComposer` | `CinemachineRotationComposer` | Aim damping and lookahead |
| `CinemachineCollider` | `CinemachineDeoccluder` (and `CinemachineDecollider`) | Split into LOS preservation vs raw geometry push-out |
| `CinemachineInputProvider` | `CinemachineInputAxisController` | Native Input System axis binding with gain/invert |
| `m_Lens`, `m_Priority`, `m_Follow`, `m_LookAt` | `Lens`, `Priority`, `Target.TrackingTarget`, `Target.LookAtTarget` | `m_` prefixes dropped; tracking targets unified under `CameraTarget` |
| `GetCinemachineComponent<T>()` | Standard `GetComponent<T>()` | Pipeline components sit directly on the `CinemachineCamera` GameObject |

## 3. Camera Rig Composition and Blends

Structure your camera hierarchy cleanly:
1. Place **one** `CinemachineBrain` on the scene's `Main Camera`. Set `Update Method` to `Smart Update` (matches `FixedUpdate` automatically when tracking a `Rigidbody` target, avoiding micro-jitter!).
2. Author one `CinemachineCamera` per gameplay state:
   - `CM_Exploration` (`Priority = 10`): `CinemachineOrbitalFollow` + `CinemachineRotationComposer` + `CinemachineInputAxisController`.
   - `CM_AimOverShoulder` (`Priority = 20`, disabled until aiming): `CinemachineThirdPersonFollow` with tighter `ShoulderOffset`, reduced `Lens.FieldOfView` (`45-50 deg`), and faster aim damping.
   - `CM_LockOn` (`Priority = 20`): `CinemachineTargetGroup` combining Player (`weight 1.0`) and Locked Enemy (`weight 0.45-0.65`) as `LookAtTarget`.
   - `CM_Dialogue` / `CM_Cutscene` (`Priority = 30`): static or dolly shot (`CinemachineSplineDolly`).
3. Configure a `CinemachineBlenderSettings` asset on `CinemachineBrain` for deliberate per-pair transition timing:

| Transition Pair | Recommended Blend Style | Duration | Rationale |
| --- | --- | --- | --- |
| Exploration -> Aim Over-Shoulder | `EaseOut` | `0.15 - 0.25 s` | Snappy ADS entry without nauseating whip |
| Aim -> Exploration | `EaseInOut` | `0.25 - 0.35 s` | Smooth widening back to situational awareness |
| Exploration -> Lock-On | `EaseInOut` | `0.25 - 0.40 s` | Preserves spatial orientation around target |
| Gameplay -> Cutscene / Dialogue | `Cut` or `EaseInOut` | `0.0 s` or `0.60 - 0.90 s` | Avoid 0.2 s awkward half-blends into framed shots |

### Clean Priority Switching in Cinemachine 3

```csharp
using Unity.Cinemachine;
using UnityEngine;

public sealed class AimCameraToggle : MonoBehaviour
{
    [SerializeField] private CinemachineCamera explorationCam;
    [SerializeField] private CinemachineCamera aimCam;

    private const int BasePriority = 10;
    private const int ActivePriority = 25;

    public void SetAiming(bool isAiming)
    {
        // Implicit int -> PrioritySettings conversion sets both Enabled = true and Value
        // (setting Priority.Value alone silently fails when Priority.Enabled defaults to false).
        aimCam.Priority = isAiming ? ActivePriority : BasePriority - 1;
        explorationCam.Priority = BasePriority;
    }
}
```

## 4. Collision Avoidance: CinemachineDeoccluder vs CinemachineDecollider

Camera clipping into interior walls breaks immersion and exposes backfaces immediately. Choose the right Cinemachine 3 extension:

| Extension | Behavior | Key Settings | Best For |
| --- | --- | --- | --- |
| `CinemachineDeoccluder` | Pulls camera forward along the sightline (or shifts to clear LOS) whenever geometry blocks view between camera and `LookAtTarget` | `CollideAgainst` (explicit `Environment` mask only!), `AvoidObstacles.Enabled`, `Strategy = PullCameraForward`, `DampingWhenOccluded = 0.05 - 0.15 s` (fast pull-in when obstructed), `Damping = 0.5 - 0.8 s` (gentle pull-back after occlusion clears) | Third-person exploration, action-adventure, tight interiors |
| `CinemachineDecollider` | Pushes the camera out of intersecting colliders using a collision radius without enforcing target LOS | `CollideAgainst`, `CameraRadius = 0.25 - 0.35 m`, `Damping` | First-person look rigs, free-fly / photo cameras, dolly tracks near walls |

Critical occlusion tuning rules:
- **Exclude `Player`, `Enemy`, `Projectile`, `TriggerVolume`, and thin props (`Foliage`, `LampPost`) from `CollideAgainst`**; otherwise passing behind a skinny pole violently slams the camera into the player's skull.
- Set `MinimumDistanceFromTarget = 0.4 - 0.6 m` and fade/hide the player mesh smoothly if camera distance drops below `0.7 m` so the camera never renders inside the character's head.
- Keep pull-in damping short (`0.05 - 0.15 s`) and pull-back damping longer (`0.5 - 0.9 s`) so the camera snaps clear of walls fast without ping-ponging in doorways.

## 5. Cinemachine Impulse for Camera Shake and Recoil

Never write ad-hoc `transform.localPosition += Random.insideUnitSphere` shake scripts that fight Cinemachine. Route all hit impacts, explosions, footsteps, and weapon recoil through `CinemachineImpulseSource` + `CinemachineImpulseListener` (paired with trauma-squared intensity tuning in [[Game Feel Juice Camera Shake and Audio-Visual Feedback]]):

1. Add `CinemachineImpulseListener` to each active `CinemachineCamera` (set `Gain` driven by the player's Accessibility Screen Shake slider `0.0 - 1.0`).
2. Put a `CinemachineImpulseSource` on impact/explosion/weapon prefabs using a 6D noise or bump impulse shape (`Duration = 0.12 - 0.35 s`), and call `impulseSource.GenerateImpulseWithForce(force)` scaled by distance and trauma.
3. Enable `Use2DDistance` or `DissipationDistance` (`15 - 30 m`) so distant explosions feel subtle while point-blank hits stay punchy.

```csharp
using Unity.Cinemachine;
using UnityEngine;

public sealed class ImpactImpulseTrigger : MonoBehaviour
{
    [SerializeField] private CinemachineImpulseSource impulseSource;
    [SerializeField] private float maxForce = 1.2f;

    public void TriggerImpact(float normalizedTrauma)
    {
        float clamped = Mathf.Clamp01(normalizedTrauma);
        // Quadratic curve keeps small hits subtle and heavy hits dramatic.
        float force = clamped * clamped * maxForce;
        impulseSource.GenerateImpulseWithForce(force);
    }
}
```

See also [[Game Feel Juice Camera Shake and Audio-Visual Feedback]], [[Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps]], and [[Multi-Genre Art Direction Profiles]].

## Common Mistakes

- Importing legacy Cinemachine 2.x scripts (`using Cinemachine;`, `CinemachineVirtualCamera`, `CinemachineCollider`, `m_Lens`) into Unity 6 projects: breaks compilation and bypasses Cinemachine 3's modular pipeline.
- Setting `CinemachineBrain.UpdateMethod` to `LateUpdate` while tracking an uninterpolated `FixedUpdate` `Rigidbody`: produces visible 50/60 Hz beat jitter on high-refresh monitors (`120-240 Hz`).
- Including `Everything` in `CinemachineDeoccluder.CollideAgainst`: camera violently snaps forward whenever the player crosses a trigger collider, shrub, or enemy capsule.
- Using identical fast pull-in and pull-back damping on `CinemachineDeoccluder`: causes nauseating camera pumping near pillars and doorways.
- Forgetting to wire `CinemachineImpulseListener.Gain` to a user-facing Reduce Camera Shake setting (breaks motion-sickness accessibility).

## Checklist

- [ ] All camera scripts use `using Unity.Cinemachine;` and Cinemachine 3 components (`CinemachineCamera`, `CinemachineDeoccluder`, `CinemachineInputAxisController`).
- [ ] Single `CinemachineBrain` uses `Smart Update` (or matches interpolated target update) with an explicit `CinemachineBlenderSettings` asset.
- [ ] `CinemachineDeoccluder.CollideAgainst` masks only solid environment geometry, uses fast pull-in / slow pull-back damping, and handles close-range player fade.
- [ ] Camera shake and recoil run through `CinemachineImpulseSource` + `CinemachineImpulseListener` scaled by an accessibility shake multiplier.
- [ ] Camera FOV, distance, and occlusion are tested in tight doorways and corners before final level sign-off.

## Verified Primary References

- Unity Cinemachine 3.1 Package Manual (`3.1.8`): https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/index.html
- Unity Cinemachine Upgrade Guide from 2.x to 3.x: https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineUpgradeFrom2.html
- Unity Cinemachine Deoccluder Manual (`3.1.8`): https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineDeoccluder.html
- Unity Cinemachine Impulse Manual (`3.1.8`): https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineImpulse.html
- Unity 6.6 What's New (Cinemachine promoted to core package): https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
