---
name: unity-blender-rig-export
description: "Prepare, rig, weight-paint, animate, and export characters, foliage, and props from Blender 5.2 LTS / 5.3 (and 4.5 LTS) to Unity 6 (FBX vs GLB, metric 1.0 scale, pivots, Bake Axis Conversion, Boolean Manifold/Float, UV Fraction packing, transferred foliage normals, Rigify DEF chain warning, Mixamo Humanoid mapping, Animator compression and blend trees). Use for Blender/Sculta-to-Unity modeling, rigging, asset sheets, and blockout replacement."
---

# Unity Blender Rig and Export Workflow

Follow `04 Blender to Unity Pipeline/` and `05 Characters Rigging and Animation/` alongside upstream Blender skills in `_upstream/blender-skills`.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/playbooks/02-blender-modeling-and-scenes.md` (and `rules/AGENTS.md` router) before substantive work. Apply its creative production rules, Asset Harmonization Pass, and Art Bible / style cohesion checks at the requested stage.

Choose between reusing cleared project/external packs (e.g., CC0 Poly Haven, licensed itch.io kits) and bespoke modeling/rigging based on project goals, originality needs, and Art Bible cohesion. Follow [[From Blockout to Production-Ready Assets]]. Check licensing, material maps, bone mapping, and deformation; document what was reused, adapted, or authored natively.

For hero assets, interactive mechanisms, and multi-asset kits, inspect references and build or reuse a visual asset sheet (optional for quick single props or blockouts). Pick the authoring tool by workflow fit: `Blender` (primary for architecture, organic sculpting, custom UVs, baking, rigging, animation, and scene assembly), `Sculta` (watertight CAD/CSG hard-surface and mechanical parts, exporting into Blender for custom UVs/rigging when needed), Unity `ProBuilder` (rapid in-engine level greyboxing), or verified procedural scripts. Judge every shipped mesh on clean topology, scale, UVs, and Play Mode visual integration.

Relevant guides: [[Blender Scene Assembly Style Harmonization and Spatial QA]], [[Visual Research and Reference Gathering]], [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[From Blockout to Production-Ready Assets]], [[Visual Fidelity and Reference Comparison]].

Plan gaze limits, anchors, weight transfer, and secondary motion with the intended camera. Test interrupted and looping actions after import.

[[Character Presence and Microanimations]] · [[Secondary Motion and Reactive Objects]]

## Workflow

1. Query relevant notes and upstream Blender craft skills:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" -k 5 "<rig, topology, foliage, or export task>"`
2. Static, hard-surface, and foliage export rules:
   - Metric units, Scale `1.0`, front faces `-Y` in Blender (`+Z` in Unity), zero negative scale, pure blue Face Orientation, `Ctrl+A -> Apply Rotation & Scale`.
   - Deliberate pivots (bottom-center prop, hinge line door, grid corner modular wall, floor between feet character). Use `COL_` collision proxies (Unity does NOT auto-convert Unreal `UCX_`).
   - Hard-surface modeling: Blender 4.5+ Boolean solvers are `Manifold` (fast watertight cuts), `Float` (renamed from removed `Fast`), and `Exact` (coplanar/non-manifold). Set UV Pack Islands `Margin Method = Fraction`.
   - FBX export: `Apply Scalings = FBX All` (`FBX_SCALE_ALL`), `Apply Transform = OFF`, `-Z Forward`, `Y Up`, exclude helper cameras/lights. Enable Unity Model Importer `Bake Axis Conversion` for clean `(0,0,0)` static prefab roots. Always pass `use_triangles=True` whenever `use_tspace=True` (n-gons break tangent export). Prefer GLB (`glTFast`) for watertight hard-surface static props.
   - Foliage: transferred bounding-sphere vertex normals (`Normals = Import` in Unity), export with `mesh_smooth_type='OFF'` (UI `Smoothing = Normals Only`; never pass nonexistent `use_custom_normals` to `export_scene.fbx`), dilated RGB alpha margins, `Wrap = Clamp`, `Alpha Clipping` (`~0.5`) - or solid faceted/voxel canopy meshes for cozy/toon/voxel styles.
3. Character and animation export rules:
   - 3 clean quad loops across elbows, knees, shoulders for mid/high-poly (collapsible diamond/triangle joints allowed for PSX low-poly); delete hidden inner skin under clothing; slight pre-bend in rest pose.
   - `Limit Total = 4` weights/vertex, `Normalize All`, `Clean (0.01)`.
   - Export `Only Deform Bones = ON`, `Add Leaf Bones = OFF`, `Apply Transform = OFF`. Warning for Rigify: do NOT rely blindly on `Only Deform Bones` on raw Rigify rigs because `DEF-*` bones parent to `ORG-*`/`MCH-*` bones; reparent the `DEF` chain cleanly (including `DEF-spine.004` -> `DEF-spine.005` upper neck -> `DEF-spine.006` head so head is never orphaned) or bake to a clean deform armature first.
   - Choose `Humanoid` for retargeted bipeds and `Generic` for non-bipeds or precision first-person hand viewmodels.
   - Verify green Loop Match dots, appropriate `Bake Into Pose`, `Keyframe Reduction` (`0.5` error) baseline default or `Optimal` (`Generic`/`Humanoid` only, not `Legacy`) for large clip libraries, Blend Trees, cached `Animator.StringToHash`, and Animation Event footsteps.

For new or visibly inaccurate mesh shapes, begin with [[Measured Blender Modeling from Profiles to Play Camera]] and the `unity-blender-modeling` skill; return here for export or deformation.
