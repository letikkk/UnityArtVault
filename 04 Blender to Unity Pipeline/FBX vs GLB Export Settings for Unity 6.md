---
title: FBX vs GLB Export Settings for Unity 6
tags: [blender, fbx, glb, gltf, unity6, export, python]
status: verified
---

<!-- tldr:start -->
- Target **Blender 5.2 LTS / 5.3** (with **4.5 LTS** fallback; `5.0`/`5.1` are EOL) and **Unity 6.7 LTS (`6000.7`) / 6.3 LTS (`6000.3`)** (`6000.0` LTS reached EOL `2026-10-16`).
- Use FBX for rigged characters, multi-clip Humanoid animations, `_LOD0`/`_LOD1`/`_LOD2` auto-`LODGroup` hierarchies, and custom split normals (Blender 5.1+ / 5.2 LTS / 5.3 also export FBX shapekey normals cleanly).
- Use GLB (`glTF 2.0` via bundled `KhronosGroup/glTF-Blender-IO` + Unity's Apache-2.0 `com.unity.cloud.gltfast` 6.x) for compact watertight static props, embedded PBR ORM textures, meshopt compression (`5.2+`), and KTX2 textures (`5.3`).
- Never rely on removed COLLADA (`.dae` removed in Blender 5.0) or raw `.blend` drag-and-drop; automate deterministic exports with a small Blender Python (`bpy`) script so artists never miss a checkbox.
<!-- tldr:end -->

# FBX vs GLB Export Settings for Unity 6

Manual export clicking guarantees inconsistent results across dozens of assets. Lock one deterministic preset for static FBX, one for rigged FBX, and decide clearly when GLB is better.

## Blender 4.5 LTS -> 5.2 LTS / 5.3 Pipeline Deltas

Keep export scripts aligned with active Blender LTS releases (as of late 2026, active supported lines are **Blender 4.5 LTS**, **Blender 5.2 LTS**, and **Blender 5.3**; `5.0` and `5.1` are EOL):

| Version Milestone | Pipeline / I/O Shift | Action Required for Unity 6.7 LTS / 6.3 LTS |
| --- | --- | --- |
| **Blender 4.5 LTS** | Experimental C++ `ufbx` FBX importer (3x-15x faster); final release with COLLADA (`.dae`); glTF named Vertex Color & Scene-as-Collection import | Safe LTS baseline if studio tools still rely on 4.x; prefer FBX/GLB over `.dae` |
| **Blender 5.0** (EOL milestone) | **COLLADA (`.dae`) completely removed**; **C++ `ufbx` FBX importer is now default** (`bpy.ops.wm.fbx_import` replaces legacy Python `bpy.ops.import_scene.fbx`) | Migrate any legacy `.dae` or `import_scene.fbx` import scripts to `wm.fbx_import` or glTF 2.0 |
| **Blender 5.1** (EOL milestone) | **FBX exporter now writes shapekey normals** when mesh normals are enabled | Fixes distorted lighting on imported corrective BlendShapes in Unity when `BlendShape Normals = Import` |
| **Blender 5.2 LTS** | glTF 2.0 adds `EXT_meshopt_compression` / `KHR_meshopt_compression`, `KHR_materials_iridescence`, `KHR_materials_dispersion`, and abortable export hooks | Recommended LTS target for production Blender -> Unity 6 pipelines; enables compact meshopt GLB exports for `glTFast` |
| **Blender 5.3** | glTF 2.0 adds **KTX2 texture support**, Gaussian Splats, and **animation pointers for custom properties**; USD Collection Importer | Use KTX2 + meshopt GLBs with `glTFast` 6.x for GPU-compressed streaming props |

## FBX vs GLB Decision Table

| Criterion | FBX | GLB (`glTF 2.0` + Unity `glTFast` 6.x) |
| --- | --- | --- |
| Unity 6.7 / 6.3 LTS built-in support | Native (zero extra packages) | Official Apache-2.0 UPM package `com.unity.cloud.gltfast` (6.15+ / 6.20-pre) |
| Humanoid rigs & animations | Best / industry standard (Mecanim Avatar + Root Motion) | Supported via `glTFast`, fewer legacy Mecanim retargeting edge-case tools |
| BlendShapes & normals | Full support (shapekey normals fixed in Blender 5.1+ / 5.2 LTS / 5.3) | Full morph-target support (`Apply Modifiers = ON` skips shape keys on modified meshes - apply static modifiers manually first!) |
| Custom vertex colors (`Col`) | Supported (verify `sRGB` vs `Linear`) | Supported natively (`COLOR_0`, named vertex colors in Blender 4.5 LTS+) |
| Embedded PBR textures | Partial (often drops Roughness/ORM wiring) | Native Metallic/Roughness + AO (`glTF Material Output` node) auto-mapped to URP Lit by `glTFast` |
| Compression & file size | Medium / binary FBX | Compact binary + `meshopt` (`5.2+`) + KTX2 (`5.3`) |
| Best use | Characters, animations, hero buildings, `_LOD0` groups | Hard-surface props, parametric exports, runtime-loaded web/streaming assets |

## Exact Blender GLB (`glTF 2.0`) Export Preset for Unity `glTFast`

Bundled in Blender via `KhronosGroup/glTF-Blender-IO` (Apache-2.0):
- `Format`: `glTF Binary (.glb)` (single self-contained file) or `glTF Separate` (keeps textures editable in Unity Assets).
- `Include -> Limit to`: `Selected Objects` (or Active Collection); exclude `Cameras` and `Punctual Lights`.
- `Transform -> +Y Up`: **ON** (glTF is natively `+Y` up; `glTFast` converts right-handed glTF to left-handed Unity cleanly).
- `Data -> Mesh`: `Apply Modifiers = ON` (static props ONLY; leave OFF or manually apply non-Armature modifiers on meshes with Shape Keys!), `UVs = ON`, `Normals = ON`, `Tangents = ON` (when baking normal maps), `Attributes / Vertex Colors = Active` if using `Col`.
- `Data -> Material`: Export `Materials = Export`; use `Principled BSDF` (`Base Color`, `Metallic`, `Roughness`, `Normal Map`) plus Blender's `glTF Material Output` node group for Occlusion (`AO`) so `glTFast` wires URP Lit automatically.
- `Data -> Compression` (Blender 5.2 LTS / 5.3): Enable Mesh Compression (`meshopt` / Draco only when matching `glTFast` decoder packages are installed in Unity!).
- `Animation`: Choose `Actions` / `NLA Tracks` (`Always Sample Animations = ON` for constrained/IK rigs).

Optional third-party FBX reference: `EdyJ/blender-to-unity-fbx-exporter` (MIT) documents a coordinate-baking approach that avoids `-90 X` object rotations in Unity without Blender's experimental `Apply Transform`. Note that its repository README documents Blender `3.2+` and has NOT been runtime-verified against Blender 5.x here - audit any third-party script manually before adopting it in production.

## Exact Blender FBX Export Settings (Unity 6)

### Static Mesh Preset
- `Include -> Limit to`: `Selected Objects` (or `Visible Objects` in clean export collection)
- `Include -> Object Types`: `Mesh` (disable `Camera`, `Light`, `Empty` unless using socket empties)
- `Transform -> Scale`: `1.00`
- `Transform -> Apply Scalings`: `FBX All` (forces Unity `Scale = 1,1,1` cleanly!)
- `Transform -> Forward / Up`: `-Z Forward`, `Y Up`
- `Transform -> Apply Transform`: Experimental option - test first on static props; **leave OFF for rigged/animated meshes**!
- `Geometry -> Smoothing`: `Normals Only` (`mesh_smooth_type="OFF"` in Python - required for custom split, weighted, or transferred foliage normals) or `Face` (`mesh_smooth_type="FACE"` for face smoothing groups only)
- `Geometry -> Apply Modifiers`: ON
- `Geometry -> Triangulate Faces`: ON when baking normal maps (matches baked tangents)
- `Geometry -> Vertex Colors`: `sRGB` (for painted visual colors like PSX dampness/AO) or `Linear` (for shader masks like wind sway weights!)
- `Armature -> Add Leaf Bones`: OFF
- `Bake Animation`: OFF for static props

### Rigged Character Preset
- `Include -> Object Types`: `Armature`, `Mesh`
- `Transform -> Apply Scalings`: `FBX All`, `Apply Transform`: **OFF**
- `Geometry -> Apply Modifiers`: **OFF** if modifiers sit below Armature (or apply non-Armature modifiers manually first while keeping Armature intact!)
- `Armature -> Only Deform Bones`: ON (strips Rigify control/mechanism bones!)
- `Armature -> Add Leaf Bones`: OFF (prevents useless `_end` tip bones inflating bone count)
- `Bake Animation`: ON only when exporting animation actions

## Minimal Repeatable Blender Python Export Snippet

```python
import bpy

def export_static_fbx(filepath: str):
    bpy.ops.export_scene.fbx(
        filepath=filepath,
        use_selection=True,
        object_types={"MESH"},
        global_scale=1.0,
        apply_unit_scale=True,
        apply_scale_options="FBX_SCALE_ALL",
        axis_forward="-Z",
        axis_up="Y",
        use_mesh_modifiers=True,
        use_triangles=True,  # Mandatory with use_tspace=True: n-gons skip/fail tangent export
        mesh_smooth_type="OFF",  # "OFF" = UI Normals Only (preserves custom/weighted normals); use "FACE" for face smoothing groups
        use_tspace=True,
        add_leaf_bones=False,
        bake_anim=False,
        colors_type="SRGB",
    )
```

## Unity Model Importer Hygiene (`AssetPostprocessor` / Inspector)

- `Scale Factor`: `1`, `Convert Units`: ON (default).
- `Bake Axis Conversion`: **ON** for static FBX exports (first-party Unity 6 solution that bakes Blender's axis conversion into mesh vertices for a clean `(0, 0, 0)` root rotation without Blender's experimental `Apply Transform` or third-party add-ons).
- `Import Visibility`, `Import Cameras`, `Import Lights`: OFF.
- `Read/Write`: OFF (unless CPU mesh slicing/physics baking requires it).
- `Normals`: `Import` (preserves Blender custom/weighted normals); `Tangents`: `Calculate Mikktspace`.
- `BlendShape Normals`: `Import` (when exporting from Blender 5.2 LTS / 5.3 with fixed FBX shapekey normals) or `Calculate` (fallback for 4.5 LTS meshes lacking clean shapekey normals).
- `Animation Type`: `None` for static props (saves runtime Animator overhead).
- **LODs & Collisions**: Name sibling LOD meshes `AssetName_LOD0`, `AssetName_LOD1`, `AssetName_LOD2` so Unity natively generates an `LODGroup` component on import. Unity does **NOT** natively convert Unreal `UCX_` collision meshes into colliders - handle proxy colliders via primitive Unity colliders, manual `MeshCollider` setup, or a project `AssetPostprocessor` (see [[Worked Build - Semi-Realistic Urban Prop and Facade]]).

## Common Mistakes

- Exporting with `Apply Transform = ON` on a rigged armature: scrambles bone axes and breaks Unity Humanoid mapping completely.
- Leaving `Add Leaf Bones = ON`: adds dozens of dead end bones on every finger, toe, and hair strand.
- Forgetting `use_tspace=True` (Tangent Space) or pairing `use_tspace=True` without `use_triangles=True`: Blender skips/fails tangent export on any n-gon mesh, causing visible seams on normal-mapped beveled boxes (see [[High-to-Low Cage Baking and MikkTSpace Sync]]).
- Leaving `colors_type="LINEAR"` when exporting PSX dampness vertex colors meant for direct albedo multiply (or vice versa for shader wind masks): shifts values sharply via gamma!
- Enabling `Apply Modifiers = ON` during GLB export on a mesh with Shape Keys: silently drops all Shape Keys from the exported GLB. Apply static modifiers before authoring Shape Keys, or keep `Apply Modifiers = OFF` on morph-target meshes.
- Relying on `.dae` (COLLADA) in automated pipelines: removed entirely in Blender 5.0; migrate every pipeline to FBX or GLB.

## Checklist

- [ ] Format chosen explicitly (`FBX` vs `GLB` + `com.unity.cloud.gltfast`).
- [ ] Active LTS versions matched (Blender 5.2 LTS / 5.3 or 4.5 LTS -> Unity 6.7 LTS / 6.3 LTS).
- [ ] Cameras, lights, and helper empties excluded.
- [ ] `FBX_SCALE_ALL` applied; Unity Transform reads `(1, 1, 1)` (or glTF `+Y Up` verified).
- [ ] `Add Leaf Bones = OFF` and `Only Deform Bones = ON` for characters.
- [ ] `_LOD0`/`_LOD1`/`_LOD2` siblings verified in Unity `LODGroup`; collision proxies handled explicitly (not left as visible meshes).
- [ ] Vertex color space (`sRGB` visual vs `Linear` mask) matched to shader.
- [ ] Export script saved under `Blender/Scripts/` so rebuilds stay reproducible.

## Verified Primary References

- Blender Manual (5.3 latest) - FBX Import/Export: https://docs.blender.org/manual/en/latest/files/import_export/fbx.html
- Blender Manual (5.2 LTS & 5.3) - glTF 2.0 Import/Export: https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html and https://docs.blender.org/manual/en/5.3/addons/scene_gltf2.html
- Blender Pipeline & I/O Release Notes (4.5 LTS, 5.0, 5.1, 5.2 LTS, 5.3): https://developer.blender.org/docs/release_notes/4.5/pipeline_assets_io/ , https://developer.blender.org/docs/release_notes/5.0/pipeline_io/ , https://developer.blender.org/docs/release_notes/5.1/pipeline_io/ , https://developer.blender.org/docs/release_notes/5.2/pipeline_io/ , https://developer.blender.org/docs/release_notes/5.3/pipeline_io/
- Khronos glTF-Blender-IO Repository (Apache-2.0): https://github.com/KhronosGroup/glTF-Blender-IO
- Unity glTFast Repository (Apache-2.0) and Official Docs (6.15+ / latest): https://github.com/Unity-Technologies/com.unity.cloud.gltfast , https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.15/manual/index.html , https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@latest/
- Unity 6.3 LTS Manual - Model Tab Import Settings: https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
- Unity 6.7 LTS & 6.3 LTS Manual - LOD Group Component Reference: https://docs.unity.com/en-us/engine/6000.7/manual/analysis/graphics-performance-profiling/simplifying-distant-meshes-with-level-of-detail-lod/class-lodgroup and https://docs.unity.com/en-us/engine/6000.3/manual/analysis/graphics-performance-profiling/simplifying-distant-meshes-with-level-of-detail-lod/class-lodgroup
- Optional MIT FBX Exporter Reference (Blender 3.2+ documented; not runtime-verified on Blender 5.x): https://github.com/EdyJ/blender-to-unity-fbx-exporter
