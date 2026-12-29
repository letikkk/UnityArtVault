---
name: unity-pbr-environment
description: "Build realistic and semi-realistic PBR environments, trim sheets, modular kits, baked props, LODs, Lightmap UV2, Adaptive Probe Volumes, Surface Cache GI, Forward+/Deferred+ GRD, and Box Reflection Probes in Blender and Unity 6 URP. Use for PBR props, interiors, and exterior environments. Use for visual asset sheets and production art beyond blockout."
---

# Unity PBR Environment Workflow

Follow `03 PBR Realistic and Semi-Realistic/` for accurate URP channel packing, modular grids, baking, and GI setup.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/playbooks/02-blender-modeling-and-scenes.md` (and `rules/AGENTS.md` router) before substantive work. Apply its creative production rules, Asset Harmonization Pass, and Style ID cohesion checks at the requested stage.

Check existing project assets, then free textured kits on itch.io and other sources. Follow `Asset sourcing` in [[From Blockout to Production-Ready Assets]]. Inspect references, group the set on a visual asset sheet and test one representative prop before extending the set. Only model missing parts in Blender when no licensed option fits even with adaptation. Replace blockouts within the requested finish scope. Check edge highlights, construction, roughness, texel scale and contacts under gameplay lighting. Compare against the sheet in Play Mode, fix and recapture.

Relevant guides: [[Blender Scene Assembly Style Harmonization and Spatial QA]], [[Visual Research and Reference Gathering]], [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[From Blockout to Production-Ready Assets]], [[Visual Fidelity and Reference Comparison]].

Check light and material responses with a neutral reference and match moving props to the surrounding light.

[[Visual Identity and Aesthetic Boards]] · [[Color Psychology and Palette Design]] · [[Visual Storytelling and Composition QA]]

## Workflow

1. Search targeted notes:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "pbr mask map trim sheet lod"`
2. Enforce URP PBR technical rules:
   - Invert Roughness into Smoothness (`1 - Roughness`) packed in Alpha alongside Metallic in Red (`_MS.png`, `sRGB OFF`). Optionally pack AO into Green (`R=Metallic, G=AO, A=Smoothness`) so one shared non-sRGB texture drives both stock URP Lit `Metallic Map` and `Occlusion Map` (`LitInput.hlsl` reads `.g` natively with zero custom shader). Never drop raw `ORM` directly into URP Lit `MetallicMap`.
   - Confirm tangent normal maps are OpenGL (+Y) with `Texture Type = Normal map`, `sRGB OFF` (maps to BC5 desktop / ASTC mobile automatically).
   - Bound dielectric albedo physically using matched sRGB/linear pairs: charcoal `#323232-#383838` (`50-56` sRGB / `0.032-0.040` linear), plaster `<= #dadada` (`218` sRGB / `0.70` linear), fresh snow `<= #f3f3f3` (`243` sRGB / `0.90` linear); paint/rust are dielectric (`Metallic = 0.0`).
   - Enforce consistent texel density (`512 px/m` PC env, `1024 px/m` close hero prop) using UV checkers and shared `2048x2048` trim sheets.
   - Author modular kits on `0.25/0.5/1.0/2.0/4.0 m` grids with bottom-corner pivots, real wall thickness (`>= 0.20 m`), and `COL_` collision prefixes (never Unreal `UCX_`; exclude `COL_` from `LODGroup`).
   - Place UV seams on every sharp shading edge prior to baking, triangulate export meshes to match baked tangents, and inspect exploded/cage bakes.
   - Ship `LOD0/LOD1/LOD2`, non-overlapping `UV2` lightmap packing, APV/Light Probes, and tight `Box Projection` Reflection Probes per room. For Unity 6.7 Surface Cache GI (URP-only, diffuse-only, replaces baked lightmaps), complete all 4 setup steps (`Static Batching OFF`, `Default Mesh Buffer Target = Raw`, Renderer Feature, Volume override) and provide Light Probe/APV fallback for `SkinnedMeshRenderer`. Both `Forward+` and `Deferred+` support GPU Resident Drawer and GPU Occlusion Culling (Unity 6.1+/6.3/6.7 LTS).
3. Verify finished props under both overcast daylight and grazing night lights, then score with `unity-asset-qa`.
