---
title: High-to-Low Cage Baking and MikkTSpace Sync
tags: [baking, normal-map, cage, mikktspace, cycles, pbr, blender, unity6, urp]
status: verified
---

<!-- tldr:start -->
- Lock tangent-basis parity between Blender Cycles (5.2 LTS / 5.3; also 4.5 LTS) and Unity 6.7 LTS / 6.3 LTS by triangulating the low-poly export mesh before baking (`Triangulate` with `Keep Normals = ON`) and importing with `Tangents = Calculate Mikktspace`.
- Always bake OpenGL (`+Y` green channel) tangent-space normal maps into 16-bit images before dithering down to 8-bit PNG, and split UV seams with 8-16 px island padding on every hard shading edge (`Mark Sharp`).
- Use an explicit duplicated/inflated Cage mesh (`Selected to Active` + `Cage`) instead of bare `Extrusion` whenever hard edges exist, because averaged cage normals prevent ray-split seams across corners.
- Isolate overlapping prop parts by exploded offsets or bake-by-name groups (`_high` / `_low`) and pack baked Metallic (R) + Smoothness (`1 - Roughness`, A) into a non-sRGB Unity URP mask map.
<!-- tldr:end -->

# High-to-Low Cage Baking and MikkTSpace Sync

Most blurry silhouettes, dark corner seams, skewed bolt heads, and X-shaped shading twists in Unity 6 URP happen during the high-to-low baking handoff rather than inside the shader. A synced MikkTSpace workflow guarantees that what bakes clean in Blender shades identically in Unity 6.7 LTS (`6000.7`) and Unity 6.3 LTS (`6000.3`) (note: `6000.0` LTS reached EOL `2026-10-16`).

## 1. MikkTSpace Tangent Basis Sync Rules

Both Blender Cycles and Unity 6 URP compute tangent frames with Morten Mikkelsen's MikkTSpace algorithm, but tangent vectors depend directly on exact triangle diagonal splits and vertex normals.

1. Lock low-poly shading first: finalize `Shade Smooth`, `Mark Sharp`, or [[Hard-Surface Modeling Weighted Normals and Smooth by Angle]] before baking. Never edit normals after a bake without rebaking.
2. Add a `Triangulate` modifier at the bottom of the low-poly stack (`Quad Method = Fixed` or `Beauty`, `Keep Normals = ON`).
3. Bake against that exact triangulated mesh, and export that exact triangulated topology to Unity (FBX `Apply Modifiers = ON` or manual triangulation before GLB export).
4. In Unity Model Importer (`Model` tab):
   - `Normals`: `Import` (preserves Blender custom/weighted normals and hard edge splits).
   - `Tangents`: `Calculate Mikktspace` (matches Blender Cycles' native tangent frame; or `Import` only when FBX exported `Tangent Space = ON` from the identical triangulated mesh).
5. Normal map orientation: Unity expects OpenGL (`+X, +Y, +Z`). In Blender Cycles `Bake -> Normal`, keep `Swizzle = +X, +Y, +Z` and `Space = Tangent`. Never import a DirectX (`-Y`) normal map without inverting the green channel.

## 2. Hard Edges, UV Seams, and Mipmap Padding

Hard edges split vertex normals along an edge. Without a matching UV seam and margin padding, the two sides of the split edge sample each other's opposite normal vectors across mip levels, producing a bright or dark hairline seam along every 90-degree corner.

- **Hard-edge law**: Every hard edge (`Mark Sharp` or sharp angle split) MUST be a UV seam. The inverse is not required: UV seams can sit cleanly on smooth surfaces without creating hard edges.
- **Smooth-only exception**: Fully organic meshes (characters, rocks) or chamfered bevels using [[Hard-Surface Modeling Weighted Normals and Smooth by Angle]] can use a single smooth shading group if the baked normal map encodes the subtle gradient cleanly in 16-bit and stays synced via MikkTSpace.

| Target Bake / Final Resolution | Minimum UV Island Margin (px) | Cycles Bake `Margin` Size (px) | Typical Asset Class |
| --- | --- | --- | --- |
| `512 x 512` | `4 - 6 px` | `8 px` | Small props, trim details |
| `1024 x 1024` | `8 - 12 px` | `16 px` | Standard urban props, modular pieces |
| `2048 x 2048` | `16 - 24 px` | `32 px` | Hero props, weapons, character gear |
| `4096 x 4096` | `32 px` | `64 px` | Bake supersampling source (downsample to 2K) |

## 3. Cage vs Ray Distance and Eliminating Bake Artifacts

Bare `Selected to Active` with `Extrusion` alone shoots rays along each vertex's *unaveraged* split normal. On a hard-edged cube, rays diverge at corners and leave missed-ray gaps on the high-poly bevel. An explicit Cage mesh shoots rays along *averaged* smooth normals so coverage stays watertight across corners.

### Step-by-Step Cycles Cage Setup (Blender 5.2 LTS / 5.3 / 4.5 LTS)

1. Duplicate the triangulated low-poly mesh and rename it `<Asset>_cage`.
2. Remove all sharp edges on the cage (`Shade Smooth`, clear `Mark Sharp`, remove Weighted Normal / Smooth by Angle modifiers) so cage normals are fully averaged.
3. In Edit Mode, select all vertices and push outward along normals (`Alt+S` Shrink/Fatten, `Offset Even = ON`) just enough (`0.005 - 0.025 m` depending on prop size) to completely enclose every high-poly protrusion without self-intersecting into neighboring panels.
4. Keep vertex count and vertex order identical between low-poly and cage (never add, delete, or merge vertices on the cage).
5. In `Render Properties -> Render Engine = Cycles -> Bake`:
   - `Selected to Active`: ON.
   - `Cage`: ON, select `<Asset>_cage`, leave `Extrusion = 0.0` (the cage geometry defines the offset) and `Max Ray Distance = 0.0` (unlimited within cage-to-low ray; set a tight finite distance only if baking without a cage).
6. Create an active Image Texture node inside the low-poly material with `32-bit Float` checked (`Color Space = Non-Color` for Normal, AO, Roughness, Metallic, Curvature) and keep it selected before clicking `Bake`.

### Fixing Skewing, Waviness, and Inter-Part Ghosting

| Artifact | Root Cause | Clean Fix |
| --- | --- | --- |
| **Skewed bolts / vents** on flat panels | Averaged cage normals tilt obliquely near 90-degree corners | Add 1 tight support loop around the flat panel perimeter on the low-poly mesh (or bake a second flat-projected normal pass and mask the bolts in 2D) |
| **Wavy edges** on low-poly cylinders | Too few radial segments mismatching a curved high-poly rim | Increase cylinder sides (12-16 for foreground barrels/pipes) or add a slight chamfer loop near the cap |
| **Black ghost silhouettes** between adjacent parts | Rays from a door hit a nearby handle or hinge | Explode matching high/low/cage pairs by an exact keyframed offset (for example, `+1.0 m` on frame 2) or bake each sub-mesh pair separately and composite |
| **Banding / stair-stepping** on glossy metal | Baking directly to 8-bit integer PNG | Bake into `32-bit Float` in Blender, save as 16-bit PNG, then dither down to 8-bit PNG (or keep 16-bit source for Unity BC7 compression) |

## 4. Baking Auxiliary Masks and Unity 6 URP Channel Packing

Unity 6 URP Lit does not read standalone Roughness or ORM textures natively unless using glTFast conversion (see [[FBX vs GLB Export Settings for Unity 6]]). Pack baked maps cleanly according to [[Unity 6 URP PBR Channel Packing and Mask Maps]]:

- **Tangent Normal (`_N`)**: Cycles `Bake Type = Normal` (`Space = Tangent`, `+X/+Y/+Z`), `Non-Color` in Blender, Unity Texture Type = `Normal map` (`sRGB = OFF`).
- **Ambient Occlusion (`_AO`)**: Cycles `Bake Type = Ambient Occlusion` (world background white `1.0`, clamp ray distance via `Shader -> Ambient Occlusion` node `Distance = 0.15 - 0.35 m` routed into Emission for controllable local crevices without pitch-black interiors). Import with `sRGB = OFF`.
- **Curvature / Edge Wear Mask**: Route `Geometry -> Pointiness` (on dense high-poly) or `Shader -> Bevel` dot product (`dot(Normal, BevelNormal)`) into an `Emission` shader on the high-poly mesh and bake `Bake Type = Emit` (`Non-Color`) to drive procedural edge wear during texturing.
- **MetallicSmoothness (`_MS`)**: Pack `Metallic` into Red (`R`) and `Smoothness = 1.0 - Roughness` into Alpha (`A`). Stock Unity 6 `Universal Render Pipeline/Lit` (`LitInput.hlsl` `SampleOcclusion`) **already reads `_OcclusionMap` from the Green (`G`) channel**, so you can optionally pack `AO` into `G` (`R=Metallic, G=AO, A=Smoothness`, leaving `B` zeroed) and assign that single non-sRGB texture to both `Metallic Map` and `Occlusion Map` natively with zero custom shader. Set `sRGB = OFF` in Unity Texture Importer and enable BC7 (`High Quality`) on PC/Console or ASTC `6x6` on mobile.
- **Supersampling**: Bake at 2x target resolution (for example, bake `2048` for a `1024` final map) with `Samples = 16 - 32` for Normal/Emit and `64 - 128` for AO, then downsample cleanly to eliminate aliased pixel steps along diagonal bevels.

## Common Mistakes

- **Changing smoothing or triangulation after baking**: Re-running `Weighted Normal`, toggling `Shade Flat`, or letting Unity auto-triangulate quads differently than Cycles breaks tangent parity and creates X-shaped reflections across flat faces.
- **Using `sRGB` color space on data images**: Flat tangent-space normal `(0, 0, 1)` is `(0.5, 0.5, 1.0)` (`#8080FF`) - the `0.5` channels are **Red (X) and Green (Y)**, not Blue (`1.0`). Baking into an `sRGB` image (`Linear -> sRGB` encode) shifts `0.5` **UP to `~0.735`** (`188/255`), whereas importing/sampling with `sRGB = ON` (`sRGB -> Linear` decode) shifts `0.5` **DOWN to `~0.214`**; either error tilts every surface normal and destroys lighting accuracy in Unity URP.
- **Over-inflating the cage until parts self-intersect**: Rays enter from behind neighboring geometry and project inverted interior backfaces onto outer panels.
- **Baking full-scene shadows into Base Color**: Baking `Combined` lighting locks sun direction into albedo; always bake pure `Diffuse (Color only)` and keep local crevices in `_AO` (`Occlusion Strength = 0.5 - 0.8` in URP Lit).
- **Skipping padding on UV seams**: Leaves dark background bleed lines visible at `LOD1` / `LOD2` mip distances.

## Checklist

- [ ] Low-poly shading (`Mark Sharp` / weighted normals) finalized and matched to UV seams with 8-32 px margin.
- [ ] `Triangulate` modifier (`Keep Normals = ON`) applied identically to baked mesh and exported Unity mesh.
- [ ] Smooth averaged Cage mesh encloses high-poly cleanly with zero self-intersection; overlapping sub-parts exploded or isolated.
- [ ] Normal map baked as OpenGL (`+X, +Y, +Z`) into `32-bit Float` / 16-bit PNG (`Non-Color`).
- [ ] Auxiliary `_AO` and Curvature masks baked cleanly without scene shadow contamination.
- [ ] Unity Texture Importer verified: `_N` set to `Normal map`, `_MS` and `_AO` set to `sRGB = OFF`, Model Importer `Normals = Import` and `Tangents = Calculate Mikktspace`.
- [ ] Final prop inspected under rotating grazing point light in Unity 6 URP to confirm zero corner seams or X-shading.

## Verified Primary References

- Blender Manual (5.3 latest) - Cycles Render Baking: https://docs.blender.org/manual/en/latest/render/cycles/baking.html
- MikkTSpace Canonical Reference Standard (Morten S. Mikkelsen): https://github.com/mmikk/MikkTSpace
- Marmoset - The Toolbag Baking Tutorial (cage offset, skewing, waviness, match-by-name principles): https://marmoset.co/posts/toolbag-baking-tutorial/
- Polycount Wiki - Normal Map Technical Reference: https://wiki.polycount.com/wiki/Normal_map
- Polycount Wiki - Texture Baking and Padding Reference: https://wiki.polycount.com/wiki/Texture_Baking
- Unity 6.7 LTS & 6.3 LTS Manual - Model Tab Import Settings (Normals and MikkTSpace Tangents): https://docs.unity.com/en-us/engine/6000.7/manual/assets-and-media/asset-types/models/importing/fbximporter-model and https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
