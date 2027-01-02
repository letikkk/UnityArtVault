---
name: unity-psx-environment
description: "Build and refine PSX / retro low-poly environments (horror, adventure, daylight stylized, urban, or atmospheric) in Blender and Unity 6 URP (3-4 m tessellation, Col vertex shading/AO, 64-256 px POT and non-square trim Bayer-dithered atlases, HDR/SDR low-res RenderTexture, skybox-matched fog). Use for PS1-style scenes, visual asset sheets, and production art beyond blockout."
---

# Unity PSX Environment Workflow

Follow the budgets and recipes in `02 PSX and Retro Low-Poly/`. Separate universal **PSX technical craft** from any specific genre lighting mood (horror night, bright daylight platformer, cozy retro town, or arcade racer).

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/playbooks/02-blender-modeling-and-scenes.md` (and `rules/AGENTS.md` router) before substantive work. Apply its creative production rules, Asset Harmonization Pass, and Art Bible cohesion checks at the requested stage.

Bespoke low-poly modeling in Blender (or Sculta for clean hard-surface primitives) is a first-class workflow alongside reusing cleared project or itch.io kits harmonized to the Art Bible. Follow [[From Blockout to Production-Ready Assets]]. For hero assets and multi-asset kits, group the set on a visual asset sheet and validate one representative prop at target low resolution before scaling production. Compare against the sheet in Play Mode, fix, and recapture.

Relevant guides: [[Blender Scene Assembly Style Harmonization and Spatial QA]], [[Visual Research and Reference Gathering]], [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[From Blockout to Production-Ready Assets]], [[Visual Fidelity and Reference Comparison]].

Keep the reference-driven palette distinct from habitual tinting. Match lighting, fog, and vertex shading to the project's biome and time of day (daylight and colorful PS1 worlds are equally first-class).

[[Visual Identity and Aesthetic Boards]] · [[Color Psychology and Palette Design]] · [[Visual Storytelling and Composition QA]]

## Workflow

1. Pull the reference guide (swap query for daylight/stylized PS1 notes as needed):
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --read "PSX Architecture and Tessellation Rules" "Vertex-Color"`
2. Pick the technical profile that fits the reference and renderer. These example budgets are not style requirements:
   - Consistent metric scale (`1 BU = 1 m`); hero buildings `400-1,800 tris`, shells `40-250 tris`, street props `30-300 tris` (starting heuristics). Use `COL_` collision proxies (never Unreal `UCX_`).
   - If affine mapping or sparse vertex lighting visibly stretches a wall, try subdividing the affected span (e.g. every `3.0-4.0 m` in the urban profile). Compare during motion. Do not add cuts when perspective-correct UVs and the intended vertex lighting already read.
   - Paint biome-matched grounding, alcove AO, and tint gradients into Blender `Col` vertex colors (`sRGB` byte color for albedo multiply vs `Linear` for shader masks).
   - Remove conflicting baked sun shadows before downscaling photos when dynamic lights drive mood (bright/unlit PS1 games may preserve vibrant saturation and gentle ambient gradients). Target POT sizes (`64/128/256 px` square defaults, plus non-square POT trim strips such as `256x64`, `128x64`, `128x256`) with optional Bayer 4x4 dithering (`o4x4,4` for 64 colors or `o4x4,4,4,2` for 32 colors). Use `Point` + uncompressed (or `Bilinear` + mipmaps `512` only for distant shimmering panel packs), and restrain over-pixelation when it hurts gameplay readability (*KLETKA* lesson).
   - Keep `_AffineBlend = 0.0` on horizontal ground roads and `0.25-0.40` on architecture.
   - Render into `480x270` or `320x240` `Point` RenderTexture (`R16G16B16A16_SFloat` + URP `HDR = ON` when using Tonemapping or `Bloom Threshold >= 1.0`, or SDR `ARGB32` for pure SDR retro shading), `AA = None`, 24-bit depth, 5-6 bit Bayer pass at low resolution before upscale, fog color matched tightly to skybox horizon (zero silhouette popping), Far Clip past full fog opacity, and crisp native-res canvas for gameplay UI/subtitles.
3. **Optional Example - Rainy Night Urban Profile** (use ONLY when the project brief asks for rainy-night urban/horror):
   - Capillary plinth dampness `(0.38, 0.42, 0.38)` and cold alcove AO `(0.45, 0.48, 0.55)` in `Col`; `Exp2` fog `#090e18` (`density ~0.045`), Far Clip `75 m`; cool LED (`5500K`) vs warm sodium (`2200K`) vs flickering tungsten focal bulb; player-box rain particles; recorded spatial audio.
   - Daylight/colorful PS1 alternative: warm-top/cool-base `Col` gradients, blue/pastel distance haze matching bright skybox, directional sun key + hemisphere fill.
4. Also query `_upstream/blender-skills` when exploring extra retro look-dev cues, and verify with `unity-asset-qa`.


## Resolve a retro reference mismatch

Lock the gameplay camera; inspect the actual low-resolution render *before* upscale and UI composition. If a silhouette feature falls below one internal pixel and winks out as the camera moves, spend screen area on that feature or change its placement before painting more texels. If the outline stays put while the pattern crawls, test one material's filtering/mips and UV projection independently of the shape. If the whole frame pulses, isolate quantization/dither from camera jitter or exposure. Compare an actual short pan at target resolution; a still cannot validate temporal stability. A crunchy shimmer can be intentional: retain it on incidental scenery only when the brief allows it and the required symbol still reads. Use [[Visual Fidelity and Reference Comparison]] to tell camera blockage from grade.
