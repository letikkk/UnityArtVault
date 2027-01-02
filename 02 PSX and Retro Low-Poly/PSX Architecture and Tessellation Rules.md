---
title: PSX Architecture and Tessellation Rules
tags: [psx, retro, architecture, low-poly, tessellation, vertex-colors, blender]
status: verified
---

<!-- tldr:start -->
- Subdivide long flat walls, depot strips, and road ribbons so no quad edge exceeds 3.0-4.0 m; long triangles ruin PS1 vertex lighting and cause severe affine warping.
- Build real silhouette depth (cornices, recessed porches, retaining walls, loggia boxes) instead of pasting windows on a bare box.
- Paint dampness, moss, and under-eave AO directly into a Blender vertex color layer (`Col`) and multiply it against albedo in Unity.
- Keep hero landmarks around 400-1,800 tris, repeating corridor shells at 40-250 tris, and street props at 30-300 tris.
<!-- tldr:end -->

# PSX Architecture and Tessellation Rules

Authentic PSX architecture looks intentional and atmospheric, not merely low-detail. Three technical rules separate a haunting retro city block from a broken primitive test.

## 1. The 3-4 Meter Tessellation Rule

PSX-style shaders snap vertices to a low-resolution grid, interpolate UVs partially without perspective correction (affine mapping), and often attenuate lights per vertex. On a single 40 m x 12 m wall made of 2 triangles:
- Diagonal texture swimming bends window grids into zigzags.
- A point light placed 5 m from the middle of the wall barely illuminates the surface because all 4 corners are 20 m away.
- Fix: cut edge loops every 3.0 to 4.0 m horizontally and vertically on walls, sidewalks, and roads before exporting.

## 2. Geometry Budgets by Architecture Tier

| Tier | Typical Structures | Tri Budget | Detail Focus |
| --- | --- | --- | --- |
| Tier A Hero | Landmarks, main entrance facades, school/storefronts | 400 - 1,800 tris | Recessed porches, pilasters, triangular pediments, protruding loggias, roof cornices, steps |
| Tier B Corridor Shell | Repeating apartment blocks, side houses | 40 - 250 tris | Clean footprint box, roof overhang, subtle parapet lip, subdivided facade faces |
| Modular Retaining / Fence | Walls, concrete stairs, curbs, railings | 20 - 120 tris/bay | 2.0-3.0 m repeating bay with snapped end pivots |
| Street Props | Benches, lamps, bins, barriers, boxy cars | 30 - 300 tris | Chunky readable silhouettes, alpha cutouts only where thickness hurts |

## 3. Vertex-Color Grounding and Tint (Zero-VRAM Shading)

In Blender, add a vertex color attribute (`Col`, Face Corner / Byte Color) and multiply it onto the albedo in your Unity PS1 shader. This gives zero-VRAM grounding, AO, and atmospheric tinting matched to your biome and time of day.

**Rainy Night Urban Example** (cool/damp palette):

| Surface Zone | Height / Location | Example Vertex RGB (sRGB 0-1) | Visual Effect |
| --- | --- | --- | --- |
| Capillary damp plinth | 0.0 - 0.8 m above ground | `(0.38, 0.42, 0.38)` | Dark wet moss splash anchoring walls to pavement |
| Under eaves / doorway alcoves | Top overhang, porch ceiling | `(0.45, 0.48, 0.55)` | Cold night ambient occlusion |
| Retaining wall corners | Inside concave corners | `(0.42, 0.44, 0.50)` | Eliminates glowing seams in dark fog |
| Open mid-wall | Dry exposed plaster | `(0.90, 0.90, 0.92)` | Preserves full contrast under streetlamps |
| Roof / parapet sky catch | Upper edges | `(0.95, 0.97, 1.00)` | Subtle cold sky separation against dark indigo fog |

**Daylight / Colorful PS1 Equivalent**: For bright platformers, cozy towns, or sunny adventures, substitute warm sunlit upper edges (e.g., `(1.00, 0.97, 0.90)`), cool sky-bounced shadow bases (`(0.62, 0.68, 0.82)`), and vibrant local tint modulation rather than damp moss or dark indigo.

Verify export color space (`sRGB` byte color for albedo multiply vs `Linear` for shader masks) and confirm vertex shading adds depth without muddying the target palette.

Tip: automate base-rim darkening in Blender Python (`bpy`) by computing vertex height above the local road mesh or `obj.bound_box` bottom Z.

## Do vs Do Not

| Do | Do Not |
| --- | --- |
| Model sloped road + sidewalk ribbons following route elevations | Use one giant flat plane or a noisy high-res heightmap for city streets |
| Give doorways 0.35-1.2 m real recess depth | Paint every doorway flush onto the wall face |
| Subdivide roads every 3-4 m and disable affine warp on horizontal ground | Leave 60 m road segments with affine mapping ON |
| Use separate low-poly collision proxies (`COL_`) converted to Unity colliders (note: Unity does NOT auto-convert Unreal's `UCX_` prefix - it imports as a visible child mesh unless stripped via `AssetPostprocessor` or replaced with primitive colliders) | Collide player controllers against decorative alpha fence cards |

## Common Mistakes

- Letting UV islands cross tiled brick repeats unpredictably during loop cuts: always use box/planar projection or check `Correct Face Attributes` when cutting loops in Blender.
- Exporting Blender vertex colors as Linear when the shader expects sRGB (causes washed-out gray buildings): verify export color space (`sRGB` byte color) and inspect vertex color RGB in Unity Mesh Inspector.
- Over-beveling PSX geometry: 3-segment bevels burn triangles and create soft shading gradients that fight the crisp PS1 silhouette. Use 0 bevels (hard split edges) or 1 single chamfer on hero props.

## Checklist

- [ ] No flat exterior wall, retaining wall, or road quad edge exceeds 3.0-4.0 m.
- [ ] Hero landmarks include recessed entrances, cornices, and silhouette breaks.
- [ ] `Col` vertex colors bake biome-appropriate grounding and alcove AO (e.g., damp plinth + cool eaves for rainy night, or warm-top/cool-base gradients for daylight PS1).
- [ ] Ground ribbon transitions match stairs/retaining walls without Z-fighting.
- [ ] Triangle budgets checked against Tier A / B / Prop targets.

## Verified Primary References

- Unity 6.7 LTS Manual - Model Import Settings (`Model` tab, normals, and meshes): https://docs.unity3d.com/6000.7/Documentation/Manual/FBXImporter-Model.html
- Unity 6.7 LTS Manual - URP Overview and Custom Shaders: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/urp-introduction.html
- Blender Manual (5.3 latest) - Color Attributes (Vertex Colors): https://docs.blender.org/manual/en/latest/modeling/meshes/properties/color_attributes.html
