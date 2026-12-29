---
title: UV Unwrapping SLIM Packing and UDIMs vs Atlases
tags: [uv, slim, unwrapping, packing, texel-density, udim, atlas, trim-sheets, blender, unity6]
status: verified
---

<!-- tldr:start -->
- Use Blender's `Minimum Stretch` (SLIM) unwrapper (available in Blender 4.5 LTS, 5.2 LTS, and 5.3) for organic shells and curved surfaces to eliminate fold-overs and cut area/angle distortion, while using `Angle Based` / `Conformal` + straightened strips for hard-surface props and trim sheets.
- Pack UV islands with `Pack Islands -> Shape Method = Exact Shape`, `Scale = ON`, and explicit margin ratios matching target mipmap bleed (8-16 px at 1K-2K) to reach 70-82% UV coverage without overlap.
- Do NOT export raw multi-tile UDIMs (`1001`, `1002`, `1003`) for standard Unity 6.7 LTS / 6.3 LTS URP Lit shaders: standard URP Lit does not natively sample multi-tile UDIM sets without custom shaders or virtual texturing; use material slots, shared texture atlases, or trim sheets instead.
- Separate `UVMap` (`UV0` for PBR albedo/normal/trim, overlapping/mirrored allowed) from `LightmapUV` (`UV1` in Unity C# / `UV2` in docs, strictly non-overlapping `0..1` with generous margin) on every baked static mesh.
<!-- tldr:end -->

# UV Unwrapping SLIM Packing and UDIMs vs Atlases

Clean UV layout controls texel density consistency, normal-bake seam hygiene, texture memory efficiency, and lightmap integrity inside Unity 6.7 LTS (`6000.7`) and Unity 6.3 LTS (`6000.3`). Modern Blender (4.5 LTS, 5.2 LTS, 5.3) adds `Minimum Stretch` (SLIM) unwrapping and Exact Shape packing natively, removing the need for bloated third-party unwrap plugins on most assets.

## 1. Choosing the Right Blender Unwrap Method

| Method (`U` Menu in UV / Edit Mode) | Algorithm Behavior | Best Asset Type | Settings to Lock |
| --- | --- | --- | --- |
| `Unwrap -> Minimum Stretch` (SLIM) | Scalable Locally Injective Mappings; iteratively minimizes area + angle stretch and prevents island fold-overs | Characters, heads, clothing, rocks, organic props, curved armor | `Iterations = 10 - 25`, `Subsurf = OFF` for game low-poly, inspect with UV Stretch overlay (`Area` mode) |
| `Unwrap -> Angle Based` (ABF++) | Fast conformal-biased unwrap minimizing angle distortion | General props, mechanical housings, flat-plus-curved panels | `Fill Holes = ON`, `Correct Aspect = ON` |
| `Unwrap -> Conformal` (LSCM) | Preserves local angles strictly on planar hard-surface cuts | Flat architectural panels, angular sci-fi plates, crates | Pair with `Follow Active Quads` to rectify curved strips straight along U/V |
| `Follow Active Quads` | Maps quad strip into exact rectilinear grid | Pipes, cables, trim-sheet moldings, road ribbons, beveled curbs | Straighten one active quad first; aligns cleanly to horizontal trim bands (see [[Texel Density Trim Sheets and Modular Kits]]) |
| `Smart UV Project` | Automatic angle-based island slicing | Quick blockouts or secondary `LightmapUV` (`UV2`) prototypes ONLY | Never ship hero characters or baked normal-mapped props with raw Smart UV Project (creates dozens of chaotic visible seams) |

## 2. Seam Placement, Rectification, and Mirrored UVs

1. **Hide seams along natural breaks**: Place UV seams along clothing stitches, undersides of arms, recessed panel grooves, and EVERY `Mark Sharp` hard edge (mandatory for baked normal maps; see [[High-to-Low Cage Baking and MikkTSpace Sync]]).
2. **Straighten rectangular shells**: Curved thin strips waste 20-35% of pack space and create stair-stepped aliasing on horizontal/vertical panel lines and trim textures. Rectify belt, pipe, and border islands parallel to U or V.
3. **Orient directional textures consistently**: Keep wood grain, rain streaks, brickwork, and vertical dirt gradients pointing upright (`+V`) across all islands of a prop so directional wear never runs sideways.
4. **Mirroring and stacking symmetry**:
   - Mirror symmetrical left/right halves (boots, symmetrical crate sides, duplicated bolts) to double effective texel density at zero VRAM cost.
   - **Critical baking rule**: Offset overlapped duplicate UV islands by exactly `+1.0` in `U` (`G -> X -> 1`) before baking in Cycles so rays do not collide and overwrite each other. Leave the offset island at `U = 1..2` (Unity tiles UV0 seamlessly back into `0..1` at runtime!).
   - Never overlap or offset islands outside `0..1` on the dedicated Lightmap UV channel (`UV2`).

## 3. Packing Math and Texel Density Targets

In Blender's UV Editor (`UV -> Pack Islands` in Blender 4.5 LTS / 5.2 LTS / 5.3):
- `Shape Method`: `Exact Shape (Concave)` (packs small bolts/caps inside hollow frame loops instead of wasting bounding-box rectangles).
- `Rotation`: `ON` (`Rotation Method = Cardinal` for anisotropic wood/brick/brushed metal, or `Any` for isotropic concrete/skin).
- `Scale`: `ON` (or run `UV -> Average Islands Scale` first, then lock explicit hero priority: give character heads/faces 1.25x-1.5x density vs boots/undersides, and hide backfaces/bottoms at 0.5x).
- `Margin Method`: **`Fraction`** (Blender defaults to `Scaled`, which scales margins by existing island size and ignores UV-square pixel ratios!).
- `Margin`: Set as a fraction of texture width (`pixels / resolution`).

| Texture Resolution | Desired Padding (px) | Blender `Pack Islands` Margin Value | Target Packing Efficiency |
| --- | --- | --- | --- |
| `512 x 512` | `6 px` | `0.012` | `68% - 76%` |
| `1024 x 1024` | `10 px` | `0.010` | `72% - 80%` |
| `2048 x 2048` | `16 px` | `0.008` | `75% - 84%` |

Note: Verify uniform texel density visually with a built-in Blender `Color Grid` image (`Image -> New -> Generated Type = Color Grid`) before export; all squares on the same camera class should match physical size (`512 px/m` PC semi-realistic environment, `1024 px/m` first-person prop; see [[Texel Density Trim Sheets and Modular Kits]]).

## 4. UDIMs vs Texture Atlases vs Trim Sheets in Unity 6 URP

Artists moving from film/VFX (Blender/Mari/Substance Painter) often author multi-tile UDIMs (`1001`, `1002`, `1003` spanning `U = 0..1, 1..2, 2..3`). **Unity 6.7 LTS and 6.3 LTS standard `Universal Render Pipeline/Lit` shaders do NOT natively support multi-tile UDIM texture arrays.**

| UV Strategy | Unity 6 URP Support | Best Use Case | Tradeoff |
| --- | --- | --- | --- |
| **Single Unique Sheet (`0..1`)** | Native URP Lit (1 material, 1 draw call) | Hero props, weapons, creatures, unique landmarks | Fixed texel density cap; high VRAM if overused across small props |
| **Texture Atlas (Shared `0..1`)** | Native URP Lit (1 material shared across 5-20 props) | Street clutter (bins, cones, signs, benches), foliage cards, PSX props | Huge draw-call savings via SRP Batcher; harder to swap one prop's textures alone |
| **Trim Sheet (Tiling U, Stacked V Bands)** | Native URP Lit (UVs intentionally extend outside `0..1` along U) | Modular walls, corridors, pipes, doors, vehicles, architecture | Massive VRAM savings and consistent `512-1024 px/m`; requires disciplined modular modeling |
| **Multiple Material Slots (UDIM Replacement)** | Native URP Lit (1 material slot per region, each mapped inside `0..1`) | Hero characters (`M_Head`, `M_Body`, `M_Gear`), mega-vehicles | Replaces film UDIMs cleanly in Unity 6; limit to 2-4 material slots per hero asset to keep draw calls low |
| **Raw Multi-Tile UDIMs (`1001..100N`)** | **NOT native in URP Lit** (requires custom Shader Graph tile-routing or Streaming Virtual Texturing) | Offline renders, high-poly sculpting source before rebaking to material slots | Breaks standard URP Lit materials on import (tiles outside `0..1` wrap back onto tile `1001`!) |

## 5. Dual UV Channels: `UV0` (Material) vs `UV1`/`UV2` (Lightmaps)

- **Channel 0 (`UVMap` in Blender / `UV0` in Unity)**: Albedo, Normal, MetallicSmoothness, AO. Overlapping mirrored islands and tiling trim coordinates outside `0..1` are completely legal here.
- **Channel 1 (`LightmapUV` in Blender / `UV1` in Unity C# / `UV2` in Unity Lightmapper UI)**: Required for static baked meshes when using Unity Progressive Lightmapper (see [[LODs Lightmaps and Reflection Probes in URP]]). Every face MUST stay strictly inside `0..1` with zero overlaps and `4-8 px` lightmap atlas margin.
- **Unity 6.7 LTS note**: If your project uses Unity 6.7 LTS real-time **Surface Cache GI** instead of baked lightmaps, heavy manual `UV2` authoring is no longer required for dynamic GI surfaces, though baked-lightmap scenes on `6000.3` LTS and `6000.7` LTS still rely on clean `UV2` packing.

## Common Mistakes

- **Authoring UDIM tiles `1001-1004` in Blender and exporting straight to Unity URP Lit**: Unity wraps every tile back onto `1001`, overlapping head, torso, and armor textures into garbage. Split into 2-3 clean material slots mapped to `0..1` instead.
- **Forgetting to offset mirrored/stacked UV islands by `+1.0 U` before baking**: Overlapping faces compete during Cycles ray projection and create mottled black/purple normal corruption.
- **Leaving non-uniform Object Scale unapplied before unwrapping**: `Unwrap` reads raw local mesh dimensions, causing stretched rectangular checkers on stretched walls; always run `Ctrl+A -> Scale` BEFORE unwrapping!
- **Packing with `Margin = 0.001` on a 1024 px texture**: Leaves only 1 pixel between islands, guaranteeing seam bleeding at Mip 2-3 (`256 px` / `128 px`).
- **Overwriting `UV0` with Unity's `Generate Lightmap UVs` confusion**: `Generate Lightmap UVs` writes into `UV2` (second channel), but if Blender already exported a broken second UV map, inspect which channel is active before baking.

## Checklist

- [ ] Object Scale applied (`1, 1, 1`) BEFORE running UV unwrap.
- [ ] `Minimum Stretch` (SLIM) used for organic shells; straightened strips used for pipes/trims.
- [ ] Every `Mark Sharp` edge sits on a UV seam; mirrored duplicates offset `+1.0 U` prior to baking.
- [ ] `Pack Islands` uses `Exact Shape` with mipmap-safe margin (`0.008 - 0.012`) and `>= 70%` utilization.
- [ ] Uniform texel density verified visually with Blender `Color Grid` overlay.
- [ ] Zero raw multi-tile UDIMs exported to standard Unity 6 URP Lit materials (converted to material slots, atlases, or trim sheets).
- [ ] Static lightmapped meshes include clean non-overlapping `LightmapUV` (`UV2`) inside `0..1`.

## Verified Primary References

- Blender Manual (5.3 latest) - UV Unwrapping (including Minimum Stretch / SLIM and Packing): https://docs.blender.org/manual/en/latest/modeling/meshes/uv/unwrapping/index.html
- Blender 4.5 LTS Release Notes: https://developer.blender.org/docs/release_notes/4.5/
- Polycount Wiki - Texture Baking and UV Padding Standards: https://wiki.polycount.com/wiki/Texture_Baking
- GDC Vault - The Ultimate Trim: Texturing Techniques of Sunset Overdrive (Morten Olsen, Insomniac Games): https://www.gdcvault.com/play/1022324/The-Ultimate-Trim-Texturing-Techniques
- Unity 6.7 LTS Manual - Progressive Lightmapper (`UV2` lightmap prerequisites): https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/configure/progressive-lightmapper
- Unity 6.7 LTS Manual - Surface Cache GI Introduction: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/surface-cache-gi-introduction
