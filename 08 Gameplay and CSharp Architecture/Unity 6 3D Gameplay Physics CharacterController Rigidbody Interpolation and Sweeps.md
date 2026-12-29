---
title: Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps
tags: [unity6, unity67, unity63, physics, charactercontroller, rigidbody, fixedupdate, interpolation, raycast, sweeps]
status: verified
---

<!-- tldr:start -->
- In Unity 6 (`6000.3` and `6000.7` LTS), use `Rigidbody.linearVelocity` (replaces deprecated `Rigidbody.velocity`). MonoBehaviour `UnityEngine.CharacterController` stays built-in inside `UnityEngine.PhysicsModule` on both 6.3 and 6.7 LTS; what became a core package in **Unity 6.7 LTS (`6000.7`)** is the **DOTS/ECS Character Controller (`com.unity.charactercontroller`)** for Unity Entities.
- Choose `CharacterController` for crisp, non-inertial arcade/action locomotion with deterministic step-offset and slope limits; choose `Rigidbody` (with `Interpolate` enabled and forces/velocity set in `FixedUpdate`) when physics impulses, moving platforms, or ragdoll/vehicle coupling dominate.
- Isolate every physics query and collider pair with a deliberate Layer Collision Matrix, explicit `LayerMask` arguments, and `NonAlloc` (`RaycastNonAlloc`, `SphereCastNonAlloc`, `OverlapSphereNonAlloc`) or `RaycastCommand` jobs to eliminate per-frame GC spikes.
- For live collision, trigger, raycast-miss, or MeshCollider troubleshooting inside an open Unity project, route directly to the official `using-unity` skill `fix-3d-physics-collisions`.
<!-- tldr:end -->

# Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps

Jittery characters, wall-clipping dashes, and hidden per-frame GC spikes from `Physics.RaycastAll` ruin gameplay feel before a single enemy is tuned. This guide lays out production 3D gameplay physics architecture for **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. CharacterController vs Rigidbody Selection Matrix

Pick one primary locomotion model per character archetype and commit to it; mixing `CharacterController` with a non-kinematic `Rigidbody` on the same GameObject causes fighting transforms and solver jitter.

| Criterion | MonoBehaviour `CharacterController` (built-in `PhysicsModule`; ECS `com.unity.charactercontroller` is core in 6.7) | Dynamic `Rigidbody` (`PhysX`) | Kinematic `Rigidbody` + Custom Capsule Sweeps |
| --- | --- | --- | --- |
| Movement feel | Instant acceleration, zero unwanted sliding or bounciness | Physical inertia, momentum, friction, torque | Fully deterministic custom feel (gold standard for AA/AAA platformers & FPS) |
| Stairs & slopes | Built-in `stepOffset` and `slopeLimit` | Requires custom step-ray / slope-projection math | Custom `CapsuleCast` slide-and-step loop |
| Physics pushing / knockback | Does not receive forces; requires manual `OnControllerColliderHit` impulses | Native forces, explosions, joint/vehicle coupling | Scripted knockback impulses + explicit sweep collisions |
| Moving platforms | Must manually apply platform delta each tick | Native friction (often slippery without delta assistance) | Explicit platform parent/delta transfer |
| Update loop | `Update` (frame-delta `Move`) or `FixedUpdate` (for deterministic lockstep) | **Strictly `FixedUpdate`** (`linearVelocity` / `AddForce` / `MovePosition`) | `FixedUpdate` + visual interpolation |
| Best genre fit | First-person narrative, action-adventure, third-person combat | Physics sandboxes, rolling/vehicle games, knockback brawlers | Tight precision platformers, competitive shooters, wall-running |

Note on Unity 6 velocity APIs:
- `Rigidbody` uses `rb.linearVelocity` and `rb.angularVelocity` (Unity 6 standardized rename from legacy `rb.velocity`).
- `CharacterController` continues to expose read-only `controller.velocity` reflecting the actual resolved displacement from `.Move()`.

## 2. FixedUpdate Timestep and Visual Interpolation

PhysX steps at `Time.fixedDeltaTime` (default `0.02 s` = 50 Hz; set `0.0166667 s` = 60 Hz for tight action games, or `0.01 s` = 100 Hz for fast physics combat, keeping `Maximum Allowed Timestep` capped at `0.05 - 0.10 s` to prevent spiral-of-death frame stalls).

To prevent 60/120/144 Hz camera stutter when physics runs at 50-60 Hz:
1. Set `Rigidbody.interpolation = RigidbodyInterpolation.Interpolate` on player, camera targets, and fast foreground props (leave `None` on distant/sleeping props to save CPU).
2. Never use `Extrapolate` on player characters - extrapolation predicts past walls for one frame and causes visible snap-back on impacts.
3. Read raw input in `Update()` (storing movement axes and buffered button presses per [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]]), and apply physics velocity/forces strictly inside `FixedUpdate()`.
4. Never mutate `transform.position` directly on a dynamic `Rigidbody` during gameplay; use `rb.linearVelocity`, `rb.AddForce`, or `rb.MovePosition` (for kinematic bodies).

```csharp
using UnityEngine;

[RequireComponent(typeof(Rigidbody))]
public sealed class PhysicsMover : MonoBehaviour
{
    [SerializeField] private float maxSpeed = 7.5f;
    [SerializeField] private float acceleration = 45f;
    private Rigidbody rb;
    private Vector2 cachedMoveInput;

    private void Awake()
    {
        rb = GetComponent<Rigidbody>();
        rb.interpolation = RigidbodyInterpolation.Interpolate;
        rb.constraints = RigidbodyConstraints.FreezeRotation;
    }

    public void SetMoveInput(Vector2 moveInput) => cachedMoveInput = Vector2.ClampMagnitude(moveInput, 1f);

    private void FixedUpdate()
    {
        Vector3 desiredHorizontal = new Vector3(cachedMoveInput.x, 0f, cachedMoveInput.y) * maxSpeed;
        Vector3 current = rb.linearVelocity;
        Vector3 nextHorizontal = Vector3.MoveTowards(
            new Vector3(current.x, 0f, current.z),
            desiredHorizontal,
            acceleration * Time.fixedDeltaTime);

        rb.linearVelocity = new Vector3(nextHorizontal.x, current.y, nextHorizontal.z);
    }
}
```

## 3. Layer Collision Matrix and Collision Detection Budgets

A sloppy Layer Collision Matrix forces PhysX broadphase to evaluate thousands of useless pairs (ragdoll bones hitting debris, trigger zones hitting bullets, player hitbox hitting player hurtbox).

Recommended baseline layer layout (`Edit > Project Settings > Physics`):

| Layer | Collides With | Never Collides With |
| --- | --- | --- |
| `Environment` | `Player`, `Enemy`, `Projectile`, `Ragdoll`, `Interactable` | `TriggerVolume`, `CameraOcclusion` (optional separate mask) |
| `Player` | `Environment`, `Enemy`, `TriggerVolume` | `PlayerProjectile`, `Debris` |
| `Enemy` | `Environment`, `Player`, `PlayerProjectile`, `Enemy` | `EnemyProjectile`, `Debris` |
| `Projectile` | `Environment`, opposing hurtbox layer | `TriggerVolume`, `Projectile`, `Debris` |
| `TriggerVolume` | `Player` (or `Enemy` if AI sensor) | `Environment`, `Projectile`, `Debris` |

Collision detection mode rules:
- `Discrete`: default for walking characters, props, and slow bodies.
- `Continuous`: fast moving rigidbodies hitting static geometry (bullets, thrown grenades) when not raycast-driven.
- `Continuous Dynamic`: only for fast bodies that must not tunnel through other fast bodies (expensive - budget < 20 active bodies at once).
- `Continuous Speculative`: cheaper anti-tunneling alternative for kinematic sweep platforms and moderately fast rigidbodies; watch for rare ghost contacts at high angular velocity.
- Prefer **swept ray/sphere casts** over dynamic Rigidbodies for hitscan or high-speed projectiles (`> 40 m/s`).

## 4. Zero-GC Casts, Sweeps, and Ground Checks

Never use a single center-down `Physics.Raycast` for character grounding - standing with one foot on a ledge reports "airborne" and breaks jump responsiveness! Use a slightly inset `SphereCast` or `CapsuleCast` plus `NonAlloc` buffers:

| Query API | Use Case | Allocation |
| --- | --- | --- |
| `Physics.SphereCast` (single `out RaycastHit`) | Ground check (`radius = controller.radius * 0.9f`), ledge probes, thick melee line checks | `0 B` |
| `Physics.CapsuleCast` (single `out RaycastHit`) | Dash / teleport / slide collision prediction matching character volume | `0 B` |
| `Physics.RaycastNonAlloc` / `SphereCastNonAlloc` / `OverlapSphereNonAlloc` | Multi-target explosions, melee cleave arcs, AI proximity checks | `0 B` (pre-allocated array) |
| `RaycastCommand` / `SpherecastCommand` (`IJobParallelFor`) | 50+ AI vision probes or flock obstacle checks per frame | `0 B` (NativeArray + Burst) |
| `Physics.RaycastAll` / `OverlapSphere` | Prototype only - allocates a new managed array every call | Allocates GC heap every call |

```csharp
using UnityEngine;

public sealed class GroundProbe : MonoBehaviour
{
    [SerializeField] private LayerMask groundMask;
    [SerializeField] private float capsuleRadius = 0.35f;
    [SerializeField] private float probeDistance = 0.18f;

    public bool CheckGrounded(Vector3 feetPosition, out RaycastHit hit)
    {
        float radius = capsuleRadius * 0.9f;
        Vector3 origin = feetPosition + Vector3.up * (radius + 0.05f);
        return Physics.SphereCast(
            origin,
            radius,
            Vector3.down,
            out hit,
            probeDistance + 0.05f,
            groundMask,
            QueryTriggerInteraction.Ignore);
    }
}
```

### Routing Live Physics Diagnostics

When a live project exhibits broken `OnCollisionEnter` / `OnTriggerEnter` callbacks, tunneling, raycasts that miss, or exploding ragdolls/MeshColliders, invoke the official `using-unity` skill `fix-3d-physics-collisions` for automated Editor inspection and Collider/Layer Override triage rather than guessing.

See also [[Combat and Movement Tuning Frame Data and Jump Curves]], [[Animation Clip Compression Retargeting and State Machines]], and [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]].

## Common Mistakes

- Using deprecated `Rigidbody.velocity` snippets from Unity 2022 tutorials instead of `Rigidbody.linearVelocity` in Unity 6 (`6000.3` / `6000.7`).
- Omitting `LayerMask` and `QueryTriggerInteraction.Ignore` on gameplay raycasts/spherecasts: hits invisible trigger volumes, camera zones, or the character's own collider.
- Putting `Physics.OverlapSphere` or `Physics.RaycastAll` inside `Update` or `FixedUpdate` for enemy sensors: generates kilobytes of per-frame GC churn.
- Leaving `CharacterController.skinWidth` at `0` or larger than `radius * 0.25`: causes snagging on floor seams or floating characters (`skinWidth = ~10% of radius` is the safe baseline).
- Relying on `CharacterController.isGrounded` alone without a `SphereCast` or coyote-time grace window: `isGrounded` flickers false when walking downhill unless a downward stick-to-ground velocity (`-2 to -5 m/s`) is applied.
- Putting a non-convex `MeshCollider` on a moving dynamic `Rigidbody`: PhysX rejects concave dynamic MeshColliders; build compound primitive colliders (boxes/capsules) or mark convex (`<= 255` triangles).

## Checklist

- [ ] Locomotion architecture commits cleanly to either `CharacterController`, Dynamic `Rigidbody`, or Kinematic Sweep (never mixed on one object).
- [ ] All `Rigidbody` code uses `linearVelocity` inside `FixedUpdate`, with `RigidbodyInterpolation.Interpolate` enabled on player and camera targets.
- [ ] Layer Collision Matrix disables unneeded pairs (debris, triggers, friendly projectiles) and every cast passes an explicit `LayerMask` + `QueryTriggerInteraction`.
- [ ] Multi-hit queries use pre-allocated `*NonAlloc` arrays or Burst `RaycastCommand` jobs (zero `*All` allocations in hot paths).
- [ ] Ground checks use an inset `SphereCast` (`~90%` capsule radius) rather than a single center ray.
- [ ] Live collision/trigger/MeshCollider faults are triaged with `using-unity` `fix-3d-physics-collisions`.

## Verified Primary References

- Unity 6 Manual - Physics Section Overview: https://docs.unity.com/en-us/engine/6000.0/manual/physics-section
- Unity 6 Manual - Character Controller Component Reference: https://docs.unity.com/en-us/engine/6000.0/manual/physics-section/physics-overview/character-control-section/class-character-controller
- Unity 6 Manual - Rigidbody Component Reference (`linearVelocity`, interpolation, collision detection): https://docs.unity.com/en-us/engine/6000.0/manual/physics-section/physics-overview/rigidbody/class-rigidbody
- Unity 6.7 LTS What's New (DOTS/ECS `com.unity.charactercontroller` core package; MonoBehaviour `CharacterController` stays built-in `PhysicsModule`): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
