---
title: Blender Rigify and Mixamo to Unity Humanoid
tags: [blender, rigify, mixamo, humanoid, rigging, unity6, fbx]
status: verified
---

<!-- tldr:start -->
- Do NOT rely blindly on `Only Deform Bones` on raw Rigify rigs: Rigify `DEF-*` bones parent to `ORG-*`/`MCH-*` mechanism bones, creating disconnected hierarchies in Unity unless you reparent the `DEF-*` chain cleanly or bake onto a dedicated clean deform-only export armature.
- In Blender 4.x / 5.2 LTS / 5.3, isolate deform bones via **Bone Collections** (`DEF` collection, replacing legacy 32-slot bone layers), normalize weights, and limit every vertex to `4` bone influences (`Limit Total -> 4`).
- Export corrective **Shape Keys** (`BlendShapes`) from Blender 5.2 LTS / 5.3 (which includes the Blender 5.1+ FBX shapekey normals fix) with `Apply Modifiers = OFF` on skinned/morph meshes and configure Unity `BlendShape Normals = Import` (or `Calculate` fallback on 4.5 LTS).
- Verify Unity 6.7 LTS / 6.3 LTS Humanoid Avatar mapping in solid green and test extreme Muscle sliders immediately after import.
<!-- tldr:end -->

# Blender Rigify and Mixamo to Unity Humanoid

A Unity Humanoid Avatar unlocks animation retargeting across hundreds of locomotion, idle, and interaction clips, but Rigify's raw control rig contains 400+ helper bones that choke Unity if exported wrongly.

## Humanoid Required vs Optional Bones

| Required Bone (Unity Avatar) | Recommended Rigify / Standard Name | Notes |
| --- | --- | --- |
| `Hips` | `DEF-spine` (pelvis) | Root of body hierarchy; never rotate wildly away from up |
| `Spine` / `Chest` / `UpperChest` | `DEF-spine.001..003` | Avoid collapsing spine to 0 bones |
| `Neck` / `Head` | `DEF-spine.004` (lower neck) -> `DEF-spine.005` (upper neck) -> `DEF-spine.006` (head) | Keeps full neck chain intact and look-at IK natural |
| `Left/Right Shoulder` | `DEF-shoulder.L/R` | Crucial for raising arms cleanly |
| `UpperArm`, `LowerArm`, `Hand` | `DEF-upper_arm`, `DEF-forearm`, `DEF-hand` | Keep twist helpers separate if not using Generic |
| `UpperLeg`, `LowerLeg`, `Foot`, `Toes` | `DEF-thigh`, `DEF-shin`, `DEF-foot`, `DEF-toe` | Ensure knees face forward (`+Z` in Unity) |

Optional tip: never stop at the `Only Deform Bones` checkbox alone on a raw Rigify rig - see Section 2 below for fixing Rigify's disconnected `DEF-*` / `ORG-*` parent chain cleanly.

## 2. Fixing Rigify Disconnected `DEF-` Hierarchies and Bone Collections (Blender 4.5 LTS / 5.2 LTS / 5.3)

By default, Rigify generates `DEF-*` deform bones parented to hidden `ORG-*` (original) and `MCH-*` (mechanism) helper bones rather than to each other. Exporting with `Only Deform Bones = ON` strips `ORG-*` and `MCH-*`, which causes `DEF-upper_arm.L`, `DEF-thigh.L`, or `DEF-spine.001` to lose their true parent relationships or pick up broken root chains in Unity's Humanoid Avatar mapper!

### Reliable Game-Rig Extraction Workflow (Zero Broken Parents)

1. **Use Blender 4.x / 5.x Bone Collections** (`Armature Properties -> Bone Collections`, replacing legacy 32-layer grids):
   - Toggle ONLY the `DEF` bone collection visible (plus `root` if using root motion) so you inspect the exact deforming skeleton without 400+ control widgets (`WGT-*`, `MCH-*`, `ORG-*`).
2. **Option A (Two-Rig Production Pattern - Best for Ongoing Animation)**:
   - Keep the full Rigify control rig (`RIG_Hero_Control`) for animators.
   - Duplicate ONLY the `DEF-*` bones (plus `root` at `(0,0,0)`) into a second clean armature (`SK_Hero_Export`).
   - Reparent every `DEF-*` bone directly to its anatomical parent (`root -> DEF-spine -> DEF-spine.001..003 -> DEF-spine.004 -> DEF-spine.005 -> DEF-spine.006` so `DEF-spine.006` is never orphaned; `DEF-spine.003 -> DEF-shoulder.L -> DEF-upper_arm.L -> DEF-forearm.L -> DEF-hand.L`; `DEF-spine -> DEF-thigh.L -> DEF-shin.L -> DEF-foot.L -> DEF-toe.L`).
   - Add `Copy Transforms` (World Space) bone constraints on every bone in `SK_Hero_Export` targeting its matching `DEF-*` bone on `RIG_Hero_Control`.
   - Bind the character mesh exclusively to `SK_Hero_Export`. When exporting an animation clip, run `Pose -> Animation -> Bake Action` (`Visual Keying = ON`, `Clear Constraints = ON`) onto `SK_Hero_Export` (see [[Animation Clip Compression Retargeting and State Machines]]).
3. **Option B (Single-Rig Static Conversion)**:
   - On a duplicate `.blend` export copy, delete all `ORG-*`/`MCH-*` bones after reparenting `DEF-*` directly to each other (only practical if you do not need to re-animate with Rigify IK controls afterward).
4. **Twist Bones (`DEF-upper_arm.L.001`, `DEF-forearm.L.001`)**:
   - Unity Humanoid maps `UpperArm` and `LowerArm` to single bones per segment. If you keep split Rigify twist segments (`2` segments per limb), either set Rigify Metarig `Limb Segments = 1` before generating (cleanest for Unity Humanoid) OR bind the main limb bone in Humanoid Avatar and let secondary twist helpers export as extra non-mapped child bones driven by animation curves / `Animation Rigging`.

## 3. Corrective BlendShapes (Shape Keys) Pipeline

Linear Blend Skinning (LBS) collapses volume on extreme shoulder raises, deep elbow/knee bends, and hip squats. Corrective **Shape Keys** (Blender) exported as **BlendShapes** (Unity `SkinnedMeshRenderer`) restore clean anatomy without adding extra helper bones.

1. **Author Corrective Shapes in Deformed Pose**:
   - Pose the rig into the problem bend (for example, `elbow_L` bent `110 deg` or `shoulder_L` raised `100 deg`).
   - Add a new Shape Key (`corr_elbow_L_110`) on the mesh, set its value to `1.0`, and enable the Armature modifier's `Edit Mode` + `On Cage` triangles so you sculpt the exact silhouette fix directly over the bent mesh.
2. **Drive in Blender and Bake for Export**:
   - Attach a Blender **Driver** (`Rotational Difference` or local bone axis `X`/`Z` rotation via `Mapped Range` `0..1`) to the Shape Key value so it fires automatically while animating.
   - **Critical Unity Export Rule**: Unity does NOT import Blender Python/expression Drivers! You have two clean runtime options:
     - **Option 1 (Baked Curves - Zero C# overhead)**: Bake the driven Shape Key weights directly into the animation clip during export (Blender 4.4+/4.5 LTS/5.2 LTS/5.3 **Action Slots** let one Action store both Armature bone curves and Mesh Shape Key curves cleanly!).
     - **Option 2 (Runtime Unity Driver Script - Required for Procedural/Retargeted Clips)**: Export the named BlendShapes (`0..100` in Unity) and drive `SkinnedMeshRenderer.SetBlendShapeWeight(index, weight)` in `LateUpdate()` from the live local Euler/quaternion angle of the target bone so corrective shapes fire even on retargeted Mixamo or IK-driven clips!
3. **BlendShape Normals in Blender 5.2 LTS / 5.3 vs 4.5 LTS**:
   - Keep `Apply Modifiers = OFF` on skinned meshes with Shape Keys (both FBX and GLB discard Shape Keys if modifiers are applied at export!).
   - **Blender 5.2 LTS / 5.3** (carrying the Blender 5.1 FBX fix) exports **shapekey normals** when mesh normals are enabled -> set Unity Model Importer `Import BlendShapes = ON` and `BlendShape Normals = Import` for distortion-free speculars across sculpted folds.
   - **Blender 4.5 LTS** lacks FBX shapekey normal export -> set Unity `BlendShape Normals = Calculate` (with `Smoothing Angle` matching the mesh) so deformed folds recalculate smooth normals cleanly on import.

## 4. Weight Painting Hygiene (Zero Spikes / Infinity Stretches)

1. In Blender Weight Paint mode, run:
   - `Weights -> Limit Total` -> `Limit = 4`, `Deform Pose Bones`.
   - `Weights -> Normalize All` (locks sum of weights per vertex to exact `1.0`).
   - `Weights -> Clean` -> `Limit = 0.01` (strips tiny garbage dust weights from distant feet/ears).
2. Test extreme pose frames inside Blender BEFORE exporting:
   - Raise arm 120 deg overhead.
   - Deep squat (knees bent 115 deg).
   - Full forward sprint stride.
   - Twist head +/- 75 deg.
   - Twist forearm +/- 90 deg.

Any stray vertex shooting off toward the origin immediately exposes an unweighted or wrong-bone vertex!

## 5. Exact FBX Export Rules for Rigged Characters

- `Object Types`: `Armature` + `Mesh` only.
- `Apply Scalings`: `FBX_SCALE_ALL`.
- `Apply Transform`: **OFF** (turning this on breaks bone rest orientations in Unity!).
- `Forward / Up`: `-Z Forward`, `Y Up`.
- `Armature -> Only Deform Bones`: **ON** (still use a clean reparented `DEF-*` hierarchy per Section 2!).
- `Armature -> Add Leaf Bones`: **OFF**.
- `Geometry -> Apply Modifiers`: **OFF** for skinned meshes and meshes with Shape Keys (apply static Mirror/Solidify modifiers manually BEFORE skinning/Shape Keys).

## 6. Unity 6.7 LTS / 6.3 LTS Import & Avatar Setup Checklist

1. `Model` tab -> `Import BlendShapes = ON`, `BlendShape Normals = Import` (Blender 5.2 LTS / 5.3) or `Calculate` (Blender 4.5 LTS), `Normals = Import`, `Tangents = Calculate Mikktspace`.
2. `Rig` tab -> `Animation Type = Humanoid`, `Avatar Definition = Create From This Model`, click `Apply`.
3. Open `Configure...`:
   - Confirm all required slots turn **solid green**.
   - Check `Pose -> Enforce T-Pose` if Mixamo/Rigify came in at A-pose and imported clips show hunched shoulders.
   - Inspect `Muscles & Settings`: drag Shoulder Up-Down, Arm Front-Back, Forearm Twist, Knee Bend sliders to verify zero pretzel twisting or exploded mesh seams!
4. Set `Skin Weights` (`Project Settings -> Quality -> Skin Weights`) to `4 Bones` (match Blender `Limit Total = 4`).

## 7. Humanoid vs Generic: When to Choose Which

| Choose `Humanoid` | Choose `Generic` |
| --- | --- |
| Bipedal humans/humanoid monsters sharing locomotion packs | Quadrupeds, spiders, doors, weapons, first-person viewmodel hands |
| Need Foot IK, retargeting, or Mirror animations | Need exact custom bone curves, squash-and-stretch, or non-human extra limbs |
| Memory savings with compressed muscle curves | First-person viewmodels where exact camera/gun alignment must not shift |

## Common Mistakes

- Exporting a raw Rigify `rig` with `Only Deform Bones = ON` without fixing `DEF-*` parenting: orphans limb chains that were parented to stripped `ORG-*` bones and breaks Unity Humanoid hierarchy validation.
- Exporting Rigify's `rig` object with `Only Deform Bones = OFF`: dumps 500+ widgets/MCH bones into Unity and slows skinning dramatically.
- Expecting Blender Shape Key Drivers to execute automatically in Unity: Unity ignores Blender expression drivers; either bake keyframed shape-key curves into the clip (via Action Slots) or drive `SkinnedMeshRenderer.SetBlendShapeWeight` from bone rotations in C#.
- Enabling `Apply Modifiers = ON` on a mesh with corrective Shape Keys: silently drops all BlendShapes during export.
- Using `Humanoid` for first-person arms holding a smartphone or flashlight: muscle retargeting subtly bends wrists away from the UI screen! Use `Generic` for precision viewmodels.
- Non-uniform scale on armature or parent empty (`1.0, 1.2, 1.0`): skews bone rotations during animation playback.
- Unnormalized vertex weights on clothing layers: causes shirts to lag behind the spine or shrink toward `(0,0,0)`.

## Checklist

- [ ] `DEF-*` deform skeleton isolated via Bone Collections and reparented into one clean anatomical hierarchy (zero `ORG-`/`MCH-`/`WGT-` dependencies).
- [ ] `Only Deform Bones = ON`, `Add Leaf Bones = OFF`, `Apply Transform = OFF`, and `Apply Modifiers = OFF` on skinned/morph exports.
- [ ] `Limit Total = 4`, `Normalize All`, and `Clean (0.01)` executed on all meshes.
- [ ] Corrective Shape Keys tested in extreme poses; BlendShape curves baked (or Unity C# driver wired) and `BlendShape Normals` set to `Import` (5.2 LTS / 5.3) or `Calculate` (4.5 LTS).
- [ ] Unity 6.7 LTS / 6.3 LTS Avatar shows all green slots and passes Muscle Slider checks.
- [ ] `Generic` used for non-bipeds and precision first-person hand viewmodels.

## Verified Primary References

- Blender Manual (5.2 LTS & 5.3) - Rigify Documentation: https://docs.blender.org/manual/en/5.2/addons/rigging/rigify/index.html and https://docs.blender.org/manual/en/5.3/addons/rigging/rigify/index.html
- Blender 5.1 Pipeline & I/O Release Notes (FBX shapekey normals export fix carried into 5.2 LTS / 5.3): https://developer.blender.org/docs/release_notes/5.1/pipeline_io/
- Blender Manual (5.3 latest) - FBX Import/Export: https://docs.blender.org/manual/en/latest/files/import_export/fbx.html
- Unity 6.3 LTS Manual - Model Tab Import Settings (`Import BlendShapes` and `BlendShape Normals`): https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
- Unity 6.7 LTS & 6.3 LTS Manual - Humanoid Avatar Creation and Setup: https://docs.unity.com/en-us/engine/6000.7/manual/animation-section/animation-mecanim/avatar-creationand-setup and https://docs.unity.com/en-us/engine/6000.3/manual/animation-section/animation-mecanim/avatar-creationand-setup
- Unity 6.7 LTS & 6.3 LTS Manual - Work With Blend Shapes: https://docs.unity.com/en-us/engine/6000.7/manual/animation-section/animation-mecanim/animation-clips/animation-editor-guide/blend-shapes and https://docs.unity.com/en-us/engine/6000.3/manual/animation-section/animation-mecanim/animation-clips/animation-editor-guide/blend-shapes
