---
title: Texel Density Trim Sheets and Modular Kits
tags: [pbr, texel-density, trim-sheets, modular, environments, blender, unity6]
status: verified
---

<!-- tldr:start -->
- Enforce one consistent texel density per camera class (512 px/m for semi-realistic PC environments, 1024 px/m for close-up first-person props); see [[UV Unwrapping SLIM Packing and UDIMs vs Atlases]] for Blender SLIM/Exact Shape packing and why URP Lit uses trim sheets/atlases instead of raw UDIMs.
- Build modular architectural kits on strict power-of-two/metric grid increments (0.25 m, 0.5 m, 1.0 m, 2.0 m, 4.0 m) with bottom-corner snapped pivots.
- Follow the Sunset Overdrive "Ultimate Trim" principle: standardize fixed V-band height ratios with baked 45-degree normal bevel strips so entire buildings hot-swap concrete, metal, or wood trim materials without re-unwrapping.
- Break visible tiling with vertex-color dirt blends, decals, and asymmetric prop placement rather than authoring unique 4K textures per wall.
<!-- tldr:end -->

# Texel Density Trim Sheets and Modular Kits

Environment quality comes from consistency. A room where a door frame is razor sharp at 2048 px/m beside a muddy 180 px/m wall reads as amateur immediately, even if the models are detailed.

## Standard Texel Density Targets (URP PC / Console)

| View Class | Density Target | Texture Size for 2 m Wall | Typical Use |
| --- | --- | --- | --- |
| Third-person / strategy | `256 - 512 px/m` (`2.56 - 5.12 px/cm`) | `512 - 1024 px` | Wide outdoor arenas, corridors, roofs |
| First-person / narrative PBR | `512 - 1024 px/m` (`5.12 - 10.24 px/cm`) | `1024 - 2048 px` | Playable interiors, facades, props |
| Close-up inspectable hero prop | `1024 - 2048 px/m` | `1024 - 2048 px` (unique) | Handheld items, weapons, smartphones, notes |
| PSX / retro low-poly | `64 - 128 px/m` | `128 - 256 px` | Stylized low-res crunchy streets |

## Trim Sheet Strip Layout (Example 2048x2048 Concrete/Industrial Sheet)

Divide U (horizontal) seamlessly `0..1` so strips tile forever, and stack bands along V (vertical):

| V Range (bottom to top) | Band Height | Surface Strip | Assigned Meshes |
| --- | --- | --- | --- |
| `0.00 - 0.18` | `368 px` | Heavy rust-stained plinth / baseboard | Ground contact strips, retaining caps |
| `0.18 - 0.36` | `368 px` | Ribbed metal / corrugated shutter | Roll-up doors, kiosk aprons, vents |
| `0.36 - 0.56` | `410 px` | Concrete bevel cornice + chamfered lip | Roof parapets, window sills, pillars |
| `0.56 - 0.72` | `328 px` | Dark painted steel frame + rivet line | Door frames, lamp brackets, railings |
| `0.72 - 0.88` | `328 px` | Weathered plaster band + subtle streak | Mid-wall bands, lintels, balcony rails |
| `0.88 - 1.00` | `246 px` | Thin pipes, cables, hazard yellow/black stripe | Utility conduit, curbs, blockers |

Rule: leave `4-8 px` gutter padding inside each strip border if mipmapping causes adjacent strip colors to bleed at distance.

## 45-Degree Beveled Normal Trims ("Ultimate Trim" Standardization)

Popularized by Insomniac Games (*Sunset Overdrive*, GDC 2015), locking **one standardized strip-height layout** across every trim sheet in your project unlocks zero-rework material hot-swapping across an entire city:

1. **Standardize V-band power-of-two heights**: Every trim sheet (concrete, painted steel, wood molding, industrial trim) uses the exact same V splits (for example, `1/4`, `1/4`, `1/8`, `1/8`, `1/8`, `1/16`, `1/16` of the `2048` height). Swapping `M_Trim_Concrete` for `M_Trim_PaintedSteel` on any modular facade works instantly with zero UV edits.
2. **Bake 45-degree bevel edges onto every strip border**: Author high-poly trim slabs with crisp 45-degree chamfers (`6-12 mm` visual bevel width at `512 px/m`) along the top and bottom borders of each band, then bake them flat onto a quad plane (OpenGL `+Y` tangent normal).
3. **Align low-poly bevels to the baked 45-degree edge**:
   - On simple boxy edges, mapping a 90-degree corner right onto the baked 45-degree normal lip fakes a clean rounded highlight at 0 extra geometry cost.
   - On hero close-up furniture or doorways, pair a real 1-segment chamfer + [[Hard-Surface Modeling Weighted Normals and Smooth by Angle]] with the trim strip interior so grazing speculars stay razor sharp.
4. **Rectify trim UVs strictly horizontally**: Use Blender's `Follow Active Quads` (see [[UV Unwrapping SLIM Packing and UDIMs vs Atlases]]) so every mapped strip runs perfectly parallel to `U` (`0..N` tiling seamlessly without stretching) and never wanders diagonally across neighboring bands.

## Modular Kit Grid and Pivot Discipline

1. Pick a base grid before modeling: `4.0 m x 3.0 m` (wide building bay, standard 3 m floor height), `2.0 m x 3.0 m` (half bay), `1.0 m` filler strip, `0.25 m` trim thickness.
2. Put every piece's pivot on the **exact bottom-left grid corner** `(0, 0, 0)` (not geometric center). Rotating by 90 degrees or snapping in Unity (`Hold V` vertex snap or Grid Snap `0.25 m`) aligns edges to zero-gap precision.
3. Model real outer corners and inner corners (L-pieces) instead of letting thin single-sided wall planes intersect awkwardly (prevents light leaks during Lightmap baking).
4. Include 3-4 modular variants per surface family (clean, water-streaked, patched/repaired, pipe-mounted) so long streets never expose obvious repeats.

## Worked Example: Building a 12-Piece Modular Corridor Kit

- `SM_Wall_4m_Clean`, `SM_Wall_4m_Pipe`, `SM_Wall_4m_Damaged`
- `SM_Wall_2m_Doorway` (`1.0 m x 2.1 m` realistic 1:1 / horror override; use `1.2-1.5 m W x 2.4 m H` for standard 1P/3P baseline per [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]])
- `SM_Wall_2m_Window` (recessed sill + glass slot)
- `SM_Corner_Outer`, `SM_Corner_Inner`, `SM_Pillar_05m`
- `SM_Floor_4x4m`, `SM_Ceiling_4x4m`, `SM_Trim_Baseboard_4m`, `SM_Trim_Cornice_4m`
- Shared materials: only 2 materials total (1 tileable wall/floor set + 1 trim sheet). One corridor built from 80 pieces batches effortlessly in Unity URP.

## Common Mistakes

- Stretching a `2 m` wall piece to `3.7 m` in Unity Transform Scale: destroys texel density and bends normal map grain. Always author a `2 m` and `1 m` modular filler or trim.
- Using single-plane zero-thickness walls for baked interiors: causes bright outdoor sky leaks around wall seams and breaks SSAO. Give exterior walls `0.20-0.30 m` real thickness.
- Putting unique high-res bakes on repeated background pipes and railings when a single trim sheet achieves equal visual sharpness at 1/10 the VRAM.

## Checklist

- [ ] Target texel density verified with a UV checker texture in Blender before exporting.
- [ ] All modular kit pieces share grid increments and bottom-corner snapped pivots.
- [ ] Exterior walls have real thickness (0.20 m+) to prevent lightmap leaks.
- [ ] Repeated details (cornices, curbs, frames, cables) mapped to a shared trim sheet with locked V-band ratios and rectified horizontal UVs.
- [ ] Zero stretched Transform Scale overrides on UV-mapped PBR props (non-uniform scale allowed only on untextured colliders or triplanar/world-space greybox).

## Verified Primary References

- GDC Vault - The Ultimate Trim: Texturing Techniques of Sunset Overdrive (Morten Olsen, Insomniac Games): https://www.gdcvault.com/play/1022324/The-Ultimate-Trim-Texturing-Techniques
- Blender Manual (5.3 latest) - UV Unwrapping and Follow Active Quads: https://docs.blender.org/manual/en/latest/modeling/meshes/uv/unwrapping/index.html
- Polycount Wiki - Texture Baking and Mipmap Padding Reference: https://wiki.polycount.com/wiki/Texture_Baking
- Unity 6.7 LTS & 6.3 LTS Manual - Model Tab Import Settings: https://docs.unity.com/en-us/engine/6000.7/manual/assets-and-media/asset-types/models/importing/fbximporter-model and https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
