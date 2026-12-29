---
title: Animation Clip Compression Retargeting and State Machines
tags: [animation, unity6, animator, retargeting, compression, root-motion]
status: verified
---

<!-- tldr:start -->
- Author multi-clip Blender libraries cleanly using **NLA Strips** plus **Blender 4.4+ / 4.5 LTS / 5.2 LTS / 5.3 Action Slots** (combining armature bone curves and mesh Shape Key curves inside one Action), and run `Bake Action` (`Visual Keying = ON`, `Clear Constraints = ON`) whenever IK or control rigs drive deform bones.
- Lock `Loop Time`, `Loop Pose`, and `Bake Into Pose` (Rotation / Position Y / Position XZ) deliberately on every Unity 6.7 LTS / 6.3 LTS clip so characters never float, drift, or snap on loop seams.
- Use `Keyframe Reduction` (`Rotation/Position/Scale Error = 0.5`) as fast baseline default and `Optimal` (`Generic`/`Humanoid` only, not `Legacy`) on large animation libraries; pair clean Animator Blend Trees + `Animation Rigging` (`1.3` / Unity 6.6+ core package) IK constraints for dynamic foot/hand/head alignment.
- Cache `Animator.StringToHash` IDs statically in C#, sync NavMesh / locomotion speed cleanly (see [[AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP]]), and fire footsteps from Animation Events on exact heel-strike frames.
<!-- tldr:end -->

# Animation Clip Compression Retargeting and State Machines

Stiff characters usually come from unbaked Blender IK constraints, messy NLA/Action exports, broken Unity import settings, wrong Animator transitions, or footstep sounds firing out of sync with feet - not necessarily bad keyframing. This guide targets **Blender 5.2 LTS / 5.3** (with **4.5 LTS** notes) and **Unity 6.7 LTS (`6000.7`) / 6.3 LTS (`6000.3`)** (`6000.0` LTS reached EOL `2026-10-16`).

## 1. Blender Authoring: NLA Strips, Action Slots, and Visual Keying Bake

Clean multi-clip exports from Blender require separating control-rig authoring from baked game-clip export:

1. **Blender 4.4+ / 4.5 LTS / 5.2 LTS / 5.3 Action Slots**:
   - Modern Blender Actions hold multiple **Action Slots** inside a single Action data-block (for example, `Hero_Attack_01` stores one slot for the Armature bone transforms AND a second slot for Mesh corrective/facial Shape Keys simultaneously).
   - Assign descriptive Action names matching Unity clip names (`Anim_Hero_Idle`, `Anim_Hero_Walk`, `Anim_Hero_Sprint`, `Anim_Hero_Attack01`) so Unity imports predictable clip names instead of `Armature|Action.003`.
2. **Stashing Clips into NLA Tracks**:
   - After finishing each clip in the Action Editor, click **Push Down** (or **Stash**) to place it onto a named **NLA Track** in the Nonlinear Animation Editor.
   - Keep one clip per NLA track (muted/unmuted cleanly, zero accidental strip overlaps on the same track unless intentionally layering) and verify exact start/end frames (`End Frame = Loop Length - 1` or duplicate frame 0 cleanly for cyclic loops!).
   - In FBX Export (`Bake Animation = ON`): enable `NLA Strips = ON` and `All Actions = OFF` (prevents orphaned scratch actions from bloating the Unity `.fbx`!). In glTF/GLB Export, choose `Animation Mode = NLA Tracks` (or `Actions`) with `Always Sample Animations = ON`.
3. **Visual Keying Bake for IK / Constraints (Mandatory Before Deform-Only Export)**:
   - Unity does NOT read Blender IK solvers, `Copy Transforms`, or `Limit Rotation` constraints.
   - Before exporting a deform-only rig driven by a Rigify control rig (see [[Blender Rigify and Mixamo to Unity Humanoid]]), select all deform bones on `SK_Hero_Export` in Pose Mode and run `Pose -> Animation -> Bake Action`:
     - `Visual Keying = ON` (records the real world/local post-constraint transforms!).
     - `Clear Constraints = ON` (only on the baked export copy!).
     - `Only Selected Bones = ON`, `Bake Data = Pose`, `Frame Step = 1` (at project FPS, typically `30` or `60 fps`).
   - Verify playback on the constraint-free deform rig before exporting FBX/GLB.

## 2. Unity 6.7 LTS / 6.3 LTS Loop & Root Motion Import Settings

For every clip inside the Model Importer `Animation` tab:

| Clip Type | `Loop Time` | `Bake Into Pose (Root Rotation)` | `Bake Into Pose (Root Position Y)` | `Bake Into Pose (Root Position XZ)` |
| --- | --- | --- | --- | --- |
| In-place Idle / Walk / Run (`CharacterController` drives speed) | ON | ON (`Original`) | ON (`Feet` or `Original`) | ON (`Center of Mass`) |
| Root-motion Walk / Run / Vault | ON (walk) / OFF (vault) | OFF (if anim turns character) | ON (flat ground) / OFF (jump) | OFF (anim drives position) |
| One-shot Action (open door, pick up mug, attack) | OFF | ON | ON | ON (unless lunge) |

Always verify the little traffic-light dot next to `Loop Match` turns **green** before saving looping clips. A red/yellow dot guarantees a visible hitch/snap at the loop seam!

## 3. Animation Compression Guide

- `Keyframe Reduction`: fast baseline default (`Rotation Error 0.5`, `Position Error 0.5`).
- `Optimal`: recommended for large animation libraries (`Generic`/`Humanoid` only, not `Legacy`); auto-selects dense vs keyframe curves for the smallest runtime memory footprint.
- `Off`: use sparingly for first-person viewmodel hands holding UI phones/sights, delicate lip-sync, or jitter-sensitive cinematic cameras where 0.5 deg error makes objects vibrate!

## 4. Unity `Animation Rigging` (`1.3` / Unity 6.6+ & 6.7 LTS Core Package) for Runtime IK

In **Unity 6.6+ / 6.7 LTS (`6000.7`)**, `Animation Rigging` (`com.unity.animation.rigging`, `1.3.x` on `6000.3` LTS) is promoted to a **core package** version-matched to the Editor. Layer runtime procedural constraints cleanly on top of compressed Animator clips instead of authoring 20 bespoke aim/slope variants in Blender:

- **`RigBuilder` + `Rig` layer**: Attach to the character root (`Animator` GameObject) so constraints evaluate right after Animator pose evaluation in the Playables graph.
- **`Two Bone IK Constraint`**: Ground feet cleanly onto sloped stairs and lock hands onto weapon foregrips, door handles, or steering wheels.
- **`Multi-Aim Constraint`**: Smoothly turn head, eyes, and upper chest toward interactive props or enemies (`Weight` lerped `0 -> 1` in C#; never snap weights instantaneously).
- **`Override Transform` / `Multi-Parent Constraint`**: Attach held items cleanly to palm anchors without breaking Humanoid retargeting.
- **NavMesh / AI sync**: When driving NPC locomotion with AI pathing, feed normalized `NavMeshAgent.desiredVelocity` (or root-motion delta via `OnAnimatorMove`) into cached Animator blend parameters cleanly - see [[AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP]] for decoupled movement vs decision architecture.

## 5. Clean Animator Controller Hygiene

- Use a **1D/2D Blend Tree** (`Speed` or `MoveX / MoveZ`) for `Idle -> Walk -> Run` instead of 9 tangled transition arrows.
- Keep `Has Exit Time = OFF` on responsive gameplay transitions (`Start Run`, `Hit`, `Jump`, `Chase Start`), with snappy `Transition Duration = 0.08 - 0.15 s`.
- Use **Avatar Masks** on Upper Body layers (for example, holding a smartphone or flashlight while walking/running seamlessly on the Base Layer!).
- Always cache parameter hashes in C#:

```csharp
using UnityEngine;

public sealed class CharacterAnimDriver : MonoBehaviour
{
    private static readonly int SpeedHash = Animator.StringToHash("Speed");
    private static readonly int ChasingHash = Animator.StringToHash("IsChasing");
    [SerializeField] private Animator animator;

    public void SetLocomotion(float normalizedSpeed, bool chasing)
    {
        animator.SetFloat(SpeedHash, normalizedSpeed, 0.08f, Time.deltaTime);
        animator.SetBool(ChasingHash, chasing);
    }
}
```

## 6. Worked Example: Narrative Exploration + Horror Chase Locomotion

- Base Layer: 1D Blend Tree (`0.0 = Idle`, `0.35 = Walk`, `1.0 = Sprint`) driven by damped `SpeedHash`.
- Upper Body Layer (`Mask = Torso + Arms + Head`, `Weight` lerped `0 -> 1`): `HoldPhone_Idle` / `HoldPhone_Look` while walking smoothly on the street!
- Footstep sync: Animation Events placed on exact Heel-Strike frames fire a surface-raycast footstep dispatcher (`WetAsphalt`, `PuddleSplash`, `ConcretePlitka`, `WetLeaves`).
- Transition hygiene: `IsChasing` boosts speed multiplier smoothly (`1.0 -> 1.15`) and triggers breathing/heart-beat audio layer instead of instantly teleporting velocity.

## Common Mistakes

- Exporting an IK-constrained Rigify deform skeleton without `Bake Action (Visual Keying = ON)`: character stands frozen in rest pose or limbs detach in Unity because Blender constraints do not translate across FBX/GLB.
- Leaving `All Actions = ON` during FBX export: dumps 15 half-finished scratch actions (`Action.004`, `TestPose`) into Unity alongside final NLA clips.
- Leaving `Has Exit Time = ON` on sprint or hit reactions: player presses Shift and character finishes 0.8 seconds of idle before starting to run.
- Calling `animator.SetFloat("Speed", val)` with string literals every frame in hundreds of NPCs: unnecessary hashing overhead.
- Firing footsteps from a simple `time += Time.deltaTime` timer: sounds visibly slide off heel contact whenever speed blends between walk and crouch.
- Forgetting to clamp Animator `Culling Mode = Cull Update Transforms` on distant off-screen crowd NPCs (keep `Always Animate` only for gameplay-critical animated objects!).

## Checklist

- [ ] Blender clips named cleanly, stashed onto NLA tracks, and using Action Slots for paired armature + Shape Key animations.
- [ ] Constrained/IK rigs baked via `Visual Keying = ON` at target project FPS before export; `All Actions = OFF` on FBX export.
- [ ] Loop Match indicator is green on all looping clips in Unity 6.7 LTS / 6.3 LTS.
- [ ] `Bake Into Pose` matches `CharacterController` / `NavMeshAgent` vs Root Motion architecture.
- [ ] `Optimal` or `Keyframe Reduction` set everywhere except jitter-sensitive viewmodels.
- [ ] Animator uses `Blend Trees`, Avatar Masks for upper-body actions, cached hashes, and `Animation Rigging` IK where needed.
- [ ] Footsteps trigger on actual foot-plant frames via Animation Events.

## Verified Primary References

- Blender Manual (5.3 latest) - Nonlinear Animation (NLA): https://docs.blender.org/manual/en/latest/editors/nla/index.html
- Blender Manual (5.3 latest) - Actions and Action Slots: https://docs.blender.org/manual/en/latest/animation/actions.html
- Blender 4.5 LTS & 5.0 Release Notes (Action Slots and animation pipeline): https://developer.blender.org/docs/release_notes/4.5/ and https://developer.blender.org/docs/release_notes/5.0/
- Unity 6.6 / 6.7 LTS Manual - What's New (`Animation Rigging` core package consolidation): https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html and https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6.7 LTS & 6.3 LTS Manual - How Root Motion Works: https://docs.unity.com/en-us/engine/6000.7/manual/animation-section/animation-mecanim/avatar-creationand-setup/root-motion and https://docs.unity.com/en-us/engine/6000.3/manual/animation-section/animation-mecanim/avatar-creationand-setup/root-motion
- Unity 6.7 LTS & 6.3 LTS Manual - Animation Tab Import Settings and Compression: https://docs.unity.com/en-us/engine/6000.7/manual/assets-and-media/asset-types/models/importing/class-animation-clip and https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/class-animation-clip

**Related production guides** · [[Character Presence and Microanimations]] · [[Secondary Motion and Reactive Objects]]
