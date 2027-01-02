---
title: Modular Foliage and Alpha Cards
tags: [foliage, trees, blender, unity6, urp, alpha-cutout, normals]
status: verified
---

<!-- tldr:start -->
- For realistic/semi-realistic and PSX dense foliage, build trees and shrubs from low-poly faceted trunks + crossed/bent alpha-cutout branch cards rather than leaf-by-leaf geometry. Stylized low-poly, cozy, toon, and voxel games may instead use solid faceted/blob/voxel canopy meshes with zero alpha cards to eliminate cutout overdraw.
- Bend or transfer foliage card vertex normals outward from a bounding sphere (Data Transfer modifier in Blender) so trees shade like soft fluffy volumes instead of dark sharp X-planes.
- Use Alpha Clipping (Cutout) instead of Alpha Blending for opaque leaf clusters so depth sorting, shadows, and overdraw behave cleanly in URP.
- Dilate RGB color pixels into transparent alpha background margins before export to eliminate ugly white or black halos around leaves.
<!-- tldr:end -->

# Modular Foliage and Alpha Cards

Foliage exposes weak art faster than walls do. Harsh black cross-planes, white edge fringes, and flickering shadows instantly ruin outdoor scenes in both PSX and PBR styles.

## Foliage Geometry Budgets

| Asset | PSX / Retro | Stylized Indie | Semi-Realistic PBR |
| --- | --- | --- | --- |
| Tall tree (cypress, pine, oak) | 40 - 300 tris | 500 - 2,500 tris | 2,500 - 10,000 tris |
| Low shrub / bush | 16 - 80 tris | 150 - 600 tris | 400 - 1,800 tris |
| Ground grass / wet leaf clump | 2 - 12 tris (cross quad) | 8 - 40 tris | 20 - 120 tris |

All counts above are starting production heuristics aligned with [[Asset Budgets by Genre and Platform]] (high-end PC hero trees can reach `8,000 - 30,000 tris`).

## Fixing Flat Plastic Shading: Transferred Normals

Standard crossed quads point normals straight off the flat plane, so one side faces bright sunlight while the intersecting plane drops pure black - creating an obvious harsh "X" seam.

Fix in Blender (5 steps):
1. Place an invisible UV Sphere around the canopy volume (just slightly larger than the foliage cards).
2. Add a `Data Transfer` modifier onto the foliage cards mesh.
3. Source = helper sphere; enable `Face Corner Data -> Custom Normals`; Mapping = `Projected Face Interpolated` or `Nearest Face Interpolated`.
4. Apply the modifier and delete/hide the helper sphere.
5. Export FBX with `Smoothing = Normals Only` (`mesh_smooth_type='OFF'` in Python - never pass `import_scene.fbx`'s `use_custom_normals` kwarg to `bpy.ops.export_scene.fbx`, which raises `TypeError` because Blender exports custom split normals automatically when present) and set Unity Model Importer `Normals = Import`!

Result: light wraps smoothly around the entire canopy like a lush cohesive volume, even with only 60-180 triangles.

## Alpha Bleed (Zero Halo Fringes)

When a GPU samples mipmaps on a transparent leaf PNG whose empty background pixels are pure white `(255,255,255,0)` or pure black `(0,0,0,0)`, bilinear filtering bleeds that wrong color onto every leaf edge!

Fix:
- Fill transparent background pixels with the **exact dominant leaf RGB** (for example, dark olive green `#2e3b24` or wet autumn ochre `#6b4c24`) while keeping Alpha `0`. Use GIMP/Photoshop/Substance alpha dilation or ImageMagick dilation.
- Set Unity Texture Importer: `Wrap Mode = Clamp` (prevents top-edge seam lines!), `Alpha Is Transparency = ON`, `Mip Maps = ON` (for distant anti-shimmer).
- URP Material: `Surface Type = Opaque`, `Alpha Clipping = ON`, `Threshold = 0.45 - 0.55`, `Render Face = Both` (double-sided).

## Subtle Wind Sway via Vertex Color

Paint a Linear vertex color mask on foliage before export:
- `R = 0.0` at trunk base / root contact (zero sway, stays planted).
- `R = 1.0` at outer leaf tips / canopy top (maximum gentle breeze sway).
- Drive small vertex offset in URP HLSL/Shader Graph using `sin(_Time.y * speed + (worldPos.x + worldPos.z) * 0.4) * R` (or add a per-instance pivot phase to prevent Z-aligned lockstep sway). Zero Animator overhead! Note: custom vertex displacement needs matching previous-frame displacement written in the `MotionVectors` pass to prevent TAA, Motion Blur, or Unity 6.7 URP SSR ghosting.

## Worked Example: Rainy Night Urban Cypress & Whitewashed Trunk

- Faceted trunk: 6-sided tapered cylinder, `0.0-1.2 m` lower band textured with chalky whitewashed bark (common Eastern European/coastal urban detail), sunk `0.10 m` into ground.
- Canopy: 4 vertically stacked crossed cones/cards with slightly bent normals and `128x128` wet dark-olive cutout branch atlas (`Alpha Clip = 0.45`, dilated green background).
- Total cost: ~140 tris, 1 material (shared across all street cypresses), casts soft cutout shadow or crisp fog silhouette with zero harsh X-seams.

## Common Mistakes

- Using `Surface Type = Transparent` (Alpha Blend) on tree canopies: causes broken Z-sorting (back leaves draw in front of front leaves!), no shadows, and massive GPU overdraw spikes. Note: if targeting cozy, toon, or voxel styles (*A Short Hike*, *Firewatch*, *Breath of the Wild*, *Unturned*), solid opaque blob/faceted/voxel canopy meshes are a valid zero-overdraw alternative to alpha cards.
- Letting Unity recalculate normals on imported foliage (`Normals = Calculate`): overwrites carefully transferred canopy sphere normals and brings back flat black X-planes!
- Drawing massive empty transparent margins around leaf clusters in the UV card: wastes GPU fill rate evaluating discarded transparent pixels. Trim cards tightly around the alpha silhouette.

## Checklist

- [ ] For alpha-card foliage: transparent leaf backgrounds dilated with matching leaf RGB (zero white/black halo), `Wrap Mode = Clamp`, `Alpha Clipping = ON` (`Threshold ~0.5`), double-sided enabled, and cards tightly cropped. (For solid stylized/voxel canopies, confirm zero cutout overdraw and matching Art Bible shading.)
- [ ] Canopy vertex normals transferred outward and imported (`Normals = Import`) in Unity.
- [ ] Cards tightly cropped around leaf silhouette to minimize overdraw.
- [ ] Root/base vertices locked (`R = 0`) if shader wind sway is enabled.

## Verified Primary References

- Blender Manual (5.3 latest) - Data Transfer Modifier and FBX Export (`mesh_smooth_type='OFF'`): https://docs.blender.org/manual/en/latest/modeling/modifiers/modify/data_transfer.html and https://docs.blender.org/manual/en/latest/files/import_export/fbx.html
- Blender `io_scene_fbx` API Reference (`export_scene.fbx`): https://docs.blender.org/api/current/bpy.ops.export_scene.html
- Unity 6.7 LTS Manual - URP Motion Vectors & TAA/SSR Ghosting Prevention: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/features/motion-vectors-landing.html
