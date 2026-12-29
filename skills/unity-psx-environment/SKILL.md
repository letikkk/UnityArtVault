---
name: unity-psx-environment
description: "Build and refine PSX / retro low-poly rainy night urban or horror environments in Blender and Unity 6 URP (3-4 m tessellation, vertex color dampness/AO, 64-256 px POT and non-square trim Bayer-dithered atlases, HDR low-res RenderTexture, Exp2 fog, wet puddle reflections). Use for PS1-style scenes and retro atmospheric levels. Use for visual asset sheets and production art beyond blockout."
---

# Unity PSX Environment Workflow

Follow the concrete budgets and recipes stored in `02 PSX and Retro Low-Poly/`.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/playbooks/02-blender-modeling-and-scenes.md` (and `rules/AGENTS.md` router) before substantive work. Apply its creative production rules, Asset Harmonization Pass, and Style ID cohesion checks at the requested stage.

Check existing project assets, then free textured kits on itch.io and other sources. Follow `Asset sourcing` in [[From Blockout to Production-Ready Assets]]. Inspect references, group the set on a visual asset sheet and test one representative prop before extending the set. Only model missing parts in Blender when no licensed option fits even with adaptation. Replace blockouts within the requested finish scope. Check silhouettes, recognizable joints, palette and texture readability at the target low resolution. Low-poly still requires intentional shape design. Compare against the sheet in Play Mode, fix and recapture.

Relevant guides: [[Blender Scene Assembly Style Harmonization and Spatial QA]], [[Visual Research and Reference Gathering]], [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[From Blockout to Production-Ready Assets]], [[Visual Fidelity and Reference Comparison]].

Keep the reference-driven palette distinct from a generic warm tint. Treat the street lighting example as a scene-specific option.

[[Visual Identity and Aesthetic Boards]] · [[Color Psychology and Palette Design]] · [[Visual Storytelling and Composition QA]]

## Workflow

1. Pull the core worked build:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --read "Worked Build - PSX Rainy Urban Block" "Stage"`
2. Enforce non-negotiable PSX quality gates:
   - 1:1 metric scale (`1 BU = 1 m`); hero buildings `400-1,800 tris`, shells `40-250 tris`, street props `30-300 tris`. Use `COL_` collision proxies (never Unreal `UCX_`).
   - Subdivide long flat walls, retaining walls, and road strips every `3.0-4.0 m`.
   - Bake capillary plinth dampness `(0.38, 0.42, 0.38)` and cold alcove AO `(0.45, 0.48, 0.55)` into Blender `Col` vertex colors.
   - Flatten daylight shadows before downscaling photos to POT sizes (`64/128/256 px` square defaults, plus non-square POT trim strips such as `256x64`, `128x64`, `128x256`) with optional Bayer 4x4 dithering (`o4x4,4` for 64 colors or `o4x4,4,4,2` for 32 colors). Use `Point` + uncompressed (or `Bilinear` + mipmaps `512` only for distant shimmering panel packs), and restrain over-pixelation when it harms gameplay readability (*KLETKA* lesson).
   - Keep `_AffineBlend = 0.0` on ground roads and `0.25-0.40` on architecture.
   - Render into `480x270` or `320x240` `Point` RenderTexture using **`R16G16B16A16_SFloat` (HDR)** + `HDR = ON` on the URP Asset whenever pairing with Tonemapping (`AgX`/`ACES`) or `Bloom Threshold >= 1.0` (only use SDR `ARGB32` for pure SDR retro without HDR bloom), `AA = None`, 24-bit depth, 5-6 bit Bayer pass, `Exp2` fog `#090e18` matching skybox, Far Clip `75 m`.
   - Layer cool LED (`5500K`), warm sodium (`2200K`), flickering tungsten focal doors, player-box rain particles, and real recorded spatial audio.
3. Also query `_upstream/blender-skills` (e.g., `analog-found-footage-horror`) when exploring extra retro look-dev cues, and verify with `unity-asset-qa`.
