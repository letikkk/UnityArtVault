---
title: Worked Build - PSX Rainy Urban Block
tags: [worked-build, psx, blender, unity6, urp, urban, horror]
status: verified
---

<!-- tldr:start -->
- Complete 7-stage walkthrough turning clean street references into a playable PSX rainy night urban block in Unity 6 URP.
- Target metrics: 1:1 scale (1 BU = 1 m), 3-4 m quad tessellation, 64-256 px textures, baked `Col` vertex weathering, wet puddle shader reflections, and fog culling at 75 m.
- Finish every build with a surface-tagged footstep + rain audio pass and a 10-point blind QA capture before calling the block done.
<!-- tldr:end -->

# Worked Build - PSX Rainy Urban Block

Use this end-to-end blueprint whenever building a retro low-poly rainy night environment (for example, an urban thriller or PS1-era horror street corridor).

## Stage 1: Lock References and Budgets

- Separate references: street footprint / elevations (geometry), overcast facade photos marked `CLEAN_ATLAS` (surface), and lighting color key (mood).
- Pick target budgets from [[Asset Budgets by Genre and Platform]]:
  - Hero building (for example, school entrance or corner shop): 800-1,500 tris.
  - Background apartment shells: 80-220 tris each.
  - Modular sidewalk + road ribbon: edge loop every 3.5 m.
  - Texture budget: 128x128 asphalt/stucco/pavers, 256x256 hero facade/window atlas, 64x64 bench slats and fallen wet leaves.

## Stage 2: Blender 1:1 Blockout and Tessellation

1. Set Scene Units to `Metric`, Scale `1.0`. Build along real elevations (`0.15 m` curbs, `2.1 m` doorways as a tight 1:1 / horror override vs Pillar 09's `2.4 m` comfortable 1P baseline, `3.0 m` floor heights).
2. Model hero building recesses (`0.4-1.0 m` porches, protruding balconies, triangular pediment or roof cornice).
3. Cut loop subdivisions every `3.0-4.0 m` across roads, retaining walls, and long facades.
4. Add `Col` vertex color layer:
   - Lower `0.0-0.8 m` plinth vertices darkened to `(0.38, 0.42, 0.38)`.
   - Under eaves and doorway alcoves darkened to `(0.45, 0.48, 0.55)`.
5. Place low-poly props with ground-bottom pivots: concrete poles (`8.5 m` tapered octagonal), benches, trash bins, guardrails (`2.0 m` bay), and roadwork barriers with amber warning beacons.

## Stage 3: Texture Atlases and Import Presets

1. Neutralize daylight shadows on each photo patch and downscale (`Box` filter, optional 4x4 Bayer dithering).
2. Build a `128x128` tileable puddle mask (grayscale: `0.0` damp stone, `1.0` standing water puddle) and a simple 4-frame low-res ripple normal map.
3. Apply Rotation & Scale in Blender viewport (`Ctrl+A`), then export FBX with `Apply Scalings = FBX All`, `Apply Transform = OFF`, `-Z Forward`, `Y Up`, and no cameras/lights. Keep collision proxies simple (`COL_*` - note Unity does NOT auto-convert `UCX_` or `COL_` prefixes; replace with primitive colliders, manual `MeshCollider` swap, or an `AssetPostprocessor` that strips `MeshRenderer`/`MeshFilter`).
4. Configure Unity importer: `Point` filter, `Compression = None`, `Read/Write = Off`, `Clamp` on alpha signs/foliage, `Repeat` on tiling ground/walls.

## Stage 4: Unity PS1 Wet-Surface Shader Setup

Assign a single shared URP HLSL material family (`SH_PS1_RainyNight`) with exposed per-material properties (see [[Unity 6 URP Render Graph and Custom Shaders]]):
- `_VertexSnapRes`: `200` (buildings/props) or `240` (gentle jitter).
- `_AffineBlend`: `0.0` on horizontal roads/sidewalks (prevents motion sickness), `0.30` on vertical walls/props.
- `_VertexColorStrength`: `1.0` (multiplies Blender `Col` damp/AO).
- `_Wetness` / `_PuddleMask`: raises smoothness from `0.38` on damp asphalt to `0.85` in puddles so `2200K` sodium lamps and `5500K` signs streak brightly down the wet road.

## Stage 5: Lighting, Fog, Rain, and Ground Clutter

1. Add a `480x270` `Point` RenderTexture camera + 5-bit/6-bit Bayer post-process blit.
2. Set `Exp2` fog `#090e18`, density `0.045`, Far Clip `75 m`, matching skybox horizon.
3. Place warm `2200K` sodium streetlamps (`#ff9633`, Range `18 m`, Intensity `2.0`) every `35-45 m` with lightweight additive cone sprites (avoid heavy volumetric fog passes on retro targets).
4. Attach a player-local Rain ParticleSystem (`18x12x18 m` emitter box, 300 stretched slate drops `#7f94b5` at 18% alpha falling `-14 m/s`) plus sparse low-altitude ground splash emitters.
5. Scatter `64x64` alpha-cutout wet autumn leaf cluster decals along curbs, stairs, and blocker perimeters to break up straight geometric edges.

## Stage 6: Real Recorded Audio Layering

Respect project audio policy (when project policy bans procedural audio synthesis, use zero `AudioClip.Create` procedural synth):
- Stereo ambient bed: steady rain loop + muted urban wind (`Streaming` load type).
- Surface-tagged footsteps: `WetAsphalt`, `PuddleSplash`, `ConcretePlitka`, `WetLeaves`, `GravelMud` (`Compressed In Memory`, Mono).
- 3D spatial loops: 50 Hz sodium ballast hum under lamps, distant traffic bed, metal gate creak at focal landmark, soft relay click at blinking hazard beacons.
- Log every clip author, URL, license (CC0 / CC BY / CC BY-SA) in `AudioCredits.txt`.

## Stage 7: Blind Play-Mode QA Scorecard

Capture 6 views at actual gameplay resolution (`480x270` upscaled): spawn corridor, hero landmark approach, wet puddle lamp reflection, retaining wall seam close-up, blocker readability, and interior-to-exterior doorway. Score with [[Asset Quality Rubric and Blind Critique]] (target >= 8.5/10).

## Common Mistakes

- Testing the wet asphalt shader only under bright directional sun: it looks completely different at night under low grazing point lights.
- Forgetting to verify doorway collision heights and stair step angles in Play Mode: low-poly retaining walls look right visually but snag `CharacterController` step offsets (`stepOffset >= 0.30 m`).
- Stacking oversized additive rain quads across the whole street: burns fill rate and washes out fog contrast. Always attach a tight emitter box to the player rig.

## Checklist

- [ ] 1:1 scale verified against player capsule traversal, doorway (`2.1 m` tight 1:1 horror override; use `2.4 m` baseline for standard 1P/3P action), and eye height (`1.7 m`).
- [ ] All walls and road ribbons subdivided every `3-4 m`.
- [ ] Damp plinth and alcove AO baked in Blender `Col` layer.
- [ ] Zero affine warp on ground roads; `0.25-0.40` on architecture.
- [ ] Wet puddles visibly reflect streetlamps from grazing eye height.
- [ ] Fog hides far-clip plane completely; zero skybox seams or pops.
- [ ] Zero `AudioClip.Create` synthesis (when project policy bans procedural audio synthesis); all audio credited and mixer-routed.
- [ ] Play-mode walk test passes stairs, curbs, and blockers with zero stuck spots.

## Verified Primary References

- Unity 6.7 LTS Manual - Model Import Settings & `AssetPostprocessor`: https://docs.unity3d.com/6000.7/Documentation/Manual/FBXImporter-Model.html and https://docs.unity3d.com/6000.7/Documentation/ScriptReference/AssetPostprocessor.html
- Unity 6.7 LTS Manual - URP Lighting and Fog: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/urp-introduction.html
- Blender Manual (5.3 latest) - FBX Import/Export: https://docs.blender.org/manual/en/latest/files/import_export/fbx.html
