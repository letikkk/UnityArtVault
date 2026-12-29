---
title: Geometry Nodes for Game Assets and Destructive Baking
tags: [geometry-nodes, procedural, splines, scattering, baking, blender, unity6, fbx, glb]
status: verified
---

<!-- tldr:start -->
- Unity 6.7 LTS / 6.3 LTS cannot execute live Blender Geometry Nodes graphs at runtime; every procedural prop, spline cable, fence, or architectural kit must be baked cleanly to static realized mesh geometry (or exported as lightweight instanced transforms) before FBX/GLB export.
- Insert `Realize Instances` before exporting merged static props, and explicitly store procedural UVs and vertex colors with `Store Named Attribute` (`Face Corner` + `2D Vector` for UVs, `Face Corner` / `Point` + `Byte Color` or `Color` for vertex colors), then convert or verify attribute domain parity after `Apply`.
- Never blindly call `Realize Instances` on 5,000 scattered grass blades or rocks into one giant 2M-triangle mesh: export single modular hero meshes from Blender and scatter instances inside Unity (GPU Resident Drawer / Terrain / Prefab scatter) to preserve culling and memory budgets.
- Author procedural splines (`Curve to Mesh`) with adaptive resampling, explicit `Set Material`, and `Spline Factor` + profile `Factor` UV coordinates so cables, pipes, ropes, and roads land in Unity with distortion-free trim-sheet UVs.
<!-- tldr:end -->

# Geometry Nodes for Game Assets and Destructive Baking

Geometry Nodes in Blender 5.2 LTS, Blender 5.3, and Blender 4.5 LTS accelerate modular buildings, cable/pipe routing, fences, stairs, trim moldings, and kitbashed rubble. The pipeline breaks only when artists forget how Blender's procedural instances, generic attributes, and curve primitives translate across FBX and glTF 2.0 into Unity 6.7 LTS (`6000.7`) and Unity 6.3 LTS (`6000.3`).

## 1. When to Bake to Mesh vs When to Instance in Unity

| Procedural Use Case | Correct Pipeline Strategy | Why |
| --- | --- | --- |
| **Cables, hoses, pipes, guardrails, curbs** | Build in Blender via `Curve to Mesh`, realize & bake to static mesh, export FBX/GLB | Low triangle count (`200 - 2,000 tris`), custom spline flow along walls, zero runtime overhead |
| **Modular building facades, fences, stairs, shelving** | Build parametric GN asset in Blender, bake modular kit variants (`4 m`, `2 m`, `Corner`), export cleanly | Lets one node group generate 6 architectural variants + `LOD0`/`LOD1` while keeping Unity grid-snappable prefabs |
| **Rubble piles, ivy clusters, debris clumps** | Scatter a small localized cluster (`<= 3,000 tris`, 1 shared atlas material), `Realize Instances`, bake to 1 prop mesh | Turns 40 tiny pebbles into 1 batched static prop instead of 40 tiny GameObjects |
| **Forests, grass fields, 500+ street lamps / rocks** | **DO NOT realize into one mesh!** Export 3-5 base assets (with LODs) and scatter inside Unity (Terrain Details / GPU Instancing / GPU Resident Drawer) | Realizing 500 trees explodes vertex memory and breaks frustum culling, LOD switching, and lightmap packing |

## 2. Preserving UVs, Materials, and Vertex Colors Through `Realize Instances`

The single most common Geometry Nodes export disaster is a blank white mesh in Unity with missing UVs or black materials because procedural curves and attributes were not assigned explicitly before realizing.

### Mandatory Node Graph Output Checklist

1. **Assign Materials Explicitly**: Procedural primitives (`Curve to Mesh`, `Grid`, `Cube`) have no material slot by default. Always append a `Set Material` node pointing to a named material slot matching Unity naming (`M_Trim_Utility`, `M_Cable_Black`).
2. **Author Procedural UVs as `Face Corner` `2D Vector`**:
   - For `Curve to Mesh` splines (pipes, cables, ropes, roads): capture `Spline Factor` (or `Spline Parameter -> Length` divided by real-world tile meters for uniform texel density!) on the main curve, and capture `Spline Parameter -> Factor` on the profile circle/strip BEFORE `Curve to Mesh`.
   - Combine `(U = profile_factor, V = length_in_meters / tile_meters)` using `Combine XYZ` and write it with `Store Named Attribute` (`Domain = Face Corner`, `Data Type = 2D Vector`, `Name = UVMap`).
   - **Cyclic-profile UV seam fix**: capturing `Spline Parameter -> Factor` on a closed `Curve Circle` smears the closing quad UV backwards from `(N-1)/N` to `0.0`. Use a non-cyclic `N+1` open arc (`Set Spline Cyclic = False` with coincident start/end vertices) OR run `Split Edges` + Face Corner seam assignment before `Curve to Mesh` so `U` runs cleanly from `0.0` to `1.0`.
   - Note: Realizing instances from existing UV-mapped meshes keeps their existing `UVMap` attribute intact in Blender 4.5 LTS / 5.2 LTS / 5.3, provided all realized meshes share the exact same UV attribute name (`UVMap`).
3. **Author Vertex Colors Explicitly (`Color` / `Byte Color`)**:
   - Store procedural AO, height-based dampness, or wind-sway weights via `Store Named Attribute` (`Domain = Face Corner` or `Point`, `Data Type = Byte Color` or `Color`, `Name = Col`).
   - Match export color space carefully: `sRGB` for visual vertex tinting vs `Linear` for wind/blend shader masks (see [[FBX vs GLB Export Settings for Unity 6]]).
4. **Control Shading and Normals**:
   - Append `Set Shade Smooth` (`Shade Smooth = True` or driven by `Edge Angle` threshold) inside the node graph, or stack a `Weighted Normal` / `Smooth by Angle` modifier AFTER the Geometry Nodes modifier (see [[Hard-Surface Modeling Weighted Normals and Smooth by Angle]]).
5. **Realize Instances Last (Only for Merged Export Parts)**:
   - Place `Realize Instances` immediately before `Group Output` on static merged props.
   - Keep `Realize Instances` switched by a Boolean group input (`Realize for Export`) so viewport editing stays fast and only flips ON for export or baking!

## 3. Destructive Baking to Game-Ready Mesh (Non-Destructive Source Preserved)

Never apply and destroy your master parametric node graph. Keep a clean two-collection workflow:

1. Store live parametric generators in an excluded collection (`GN_Generators_Source`).
2. Duplicate the generator object into an export collection (`Export_Unity`), or run a repeatable `bpy` bake helper on a copy:
   - Flip `Realize for Export = True`.
   - Run `Object -> Convert -> Mesh` (evaluates the full modifier stack including Geometry Nodes, `Bevel`, and `Weighted Normal` into real mesh geometry while preserving original generator untouched in `GN_Generators_Source`).
3. **Verify UV & Attribute Conversion (Critical Post-Convert Audit)**:
   - Open `Object Data Properties -> UV Maps` and verify `UVMap` appears in the **UV Maps** list (NOT only as a generic `Attributes` entry!). If a `2D Vector` `Face Corner` attribute stayed under `Attributes` instead of `UV Maps`, click the Attributes dropdown -> `Convert Attribute -> Mode = UV Map` (or check that the name matches an existing UV map before FBX export!).
   - Open `Color Attributes` and confirm `Col` exists in the expected domain (`Face Corner` `Byte Color` for FBX/GLB vertex color compatibility).
4. **Clean Up & Optimize Before Export**:
   - Inspect `Viewport Overlays -> Statistics` to confirm triangle count fits asset budgets (for example, `150 - 800 tris` for a 10 m cable run: use `Curve Circle Resolution = 6 - 8`, `Resample Curve` adaptive/evaluated instead of 64 subdivisions on straight segments!).
   - Run `Object -> Apply -> Rotation & Scale` (`1, 1, 1`), verify `Face Orientation` is solid blue, and generate `LOD1` / `LOD2` directly by duplicating the live GN object with lower `Curve Resolution` / `Density` inputs before converting!
   - Optional: Use Blender's **Bake Node** inside Geometry Nodes during heavy procedural iteration to cache expensive geometry evaluations to disk (`.blend` cache) without freezing the node graph; still run `Convert -> Mesh` (or `Apply Modifiers = ON`) for Unity FBX/GLB export.

## 4. Generating Parametric LODs and Collision Proxies from One Graph

Geometry Nodes excels at generating matching `LOD0`, `LOD1`, `LOD2`, and collision shells from a single spline or building seed:

| Output Variant | Node Group Input Overrides | Unity Export Name |
| --- | --- | --- |
| `LOD0` | `Profile Resolution = 12`, `Bevel = ON`, `Detail Props = ON` | `SM_PipeRun_01_LOD0` |
| `LOD1` | `Profile Resolution = 8`, `Bevel = OFF`, `Detail Props = OFF` | `SM_PipeRun_01_LOD1` |
| `LOD2` | `Profile Resolution = 5`, `Resample Length = 1.5 m` | `SM_PipeRun_01_LOD2` |
| Collision Proxy | `Convex Hull` or simplified bounding-box tube (12-40 tris) | `COL_SM_PipeRun_01` (converted via Unity `AssetPostprocessor` or manual `MeshCollider`) |

## Common Mistakes

- **Exporting Geometry Nodes instances without `Realize Instances`**: FBX and glTF export an empty mesh or missing child instances unless instances are realized (or explicitly exported via glTF instancing extension supported by your target pipeline).
- **Leaving high curve resolution (`Resolution U = 12`, `Profile = 32`) on thin ceiling cables**: Silently dumps `45,000` triangles into a single 3 cm power cord. Lock `Profile = 6 - 8` and `Resample Curve` (`Length = 0.25 - 0.50 m` or angle-adaptive) inside the node group.
- **Writing UVs into `Point` domain instead of `Face Corner`**: Causes smeared texture wrapping across UV seam boundaries where a single vertex needs two different UV coordinates (`U = 0.0` and `U = 1.0`). Always store UVs on `Face Corner`.
- **Forgetting `Set Material` inside procedural graphs**: Mesh exports with zero material assignments and renders default grey/magenta in Unity 6 URP.
- **Realizing an entire scattered forest into one mesh**: Destroys frustum culling, breaks per-tree LOD switching, and blows up GPU vertex buffers; scatter large environments inside Unity instead.

## Checklist

- [ ] Master parametric node graph preserved untouched inside an excluded `GN_Generators_Source` collection.
- [ ] `Set Material` assigned explicitly to all procedural meshes inside the node graph.
- [ ] Procedural UVs written to `Face Corner` `2D Vector` (`UVMap`) and verified inside `Object Data -> UV Maps` after `Convert -> Mesh`.
- [ ] Curve profile resolution and resampling tuned to game triangle budgets (`6 - 8` sides for thin pipes/cables).
- [ ] `Realize Instances` applied only to bounded static props/clusters (never giant landscape scatters).
- [ ] Matching `LOD0`/`LOD1`/`LOD2` variants generated from lower node-group detail parameters and verified in `Face Orientation` (all blue) with `Scale = (1, 1, 1)`.

## Verified Primary References

- Blender Manual (5.3 latest) - Geometry Nodes Documentation: https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/index.html
- Blender 4.5 LTS Release Notes (Geometry Nodes and Pipeline I/O): https://developer.blender.org/docs/release_notes/4.5/
- Blender 5.0 Release Notes (Geometry Nodes updates): https://developer.blender.org/docs/release_notes/5.0/
- Blender 5.2 LTS Pipeline and I/O Release Notes: https://developer.blender.org/docs/release_notes/5.2/pipeline_io/
- Blender 5.3 Pipeline and I/O Release Notes: https://developer.blender.org/docs/release_notes/5.3/pipeline_io/
- Unity 6.7 LTS & 6.3 LTS Manual - Model Tab Import Settings: https://docs.unity.com/en-us/engine/6000.7/manual/assets-and-media/asset-types/models/importing/fbximporter-model and https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
