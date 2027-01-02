---
name: unity-pbr-environment
description: "Build realistic and semi-realistic PBR environments, trim sheets, modular kits, baked props, LODs, Lightmap UV2, Adaptive Probe Volumes, Surface Cache GI, Forward+/Deferred+ GRD, and Box Reflection Probes in Blender and Unity 6 URP. Use for PBR props, interiors, exterior environments, visual asset sheets, and production art beyond blockout."
---

# Unity PBR Environment Workflow

Follow `03 PBR Realistic and Semi-Realistic/` for accurate URP channel packing, modular grids, baking, and GI setup.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/playbooks/02-blender-modeling-and-scenes.md` (and `rules/AGENTS.md` router) before substantive work. Apply its creative production rules, Asset Harmonization Pass, and Art Bible cohesion checks at the requested stage.

Choose between reusing cleared packs (existing project assets, CC0 Poly Haven, or licensed itch.io kits) and authoring bespoke assets natively in Blender or Sculta based on schedule, originality needs, and Art Bible cohesion. Follow [[From Blockout to Production-Ready Assets]]. For hero assets and multi-asset kits, group the set on a visual asset sheet and validate one representative prop under gameplay lighting before scaling production. Check edge highlights, construction, roughness, texel scale, and ground contacts against the sheet in Play Mode, then fix and recapture.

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
   - Enforce consistent texel density matched to platform/camera tier (PC semi-realistic starting targets: `512 px/m` env, `1024 px/m` close hero prop, shared `2048x2048` trim sheets; scale to `256-512 px/m` for strategy/mobile or `1024-2048 px/m` for AA).
   - Author modular kits on `0.25/0.5/1.0/2.0/4.0 m` grids with bottom-corner pivots, real wall thickness (`>= 0.20 m`), camera-appropriate doorways (`2.4 m` comfortable 1P baseline or documented `2.1 m` tight 1:1/horror override), and `COL_` collision prefixes (never Unreal `UCX_`; exclude `COL_` from `LODGroup`).
   - Place UV seams on every sharp shading edge prior to baking, triangulate export meshes to match baked tangents, and inspect exploded/cage bakes.
   - Ship `LOD0/LOD1/LOD2`, non-overlapping `UV2` lightmap packing, APV/Light Probes, and tight `Box Projection` Reflection Probes per room. For Unity 6.7 Surface Cache GI (URP-only, diffuse-only, replaces baked lightmaps), complete all 4 setup steps (`Static Batching OFF`, `Default Mesh Buffer Target = Raw`, Renderer Feature, Volume override) and provide Light Probe/APV fallback for `SkinnedMeshRenderer`. Both `Forward+` and `Deferred+` support GPU Resident Drawer and GPU Occlusion Culling (Unity 6.1+/6.3/6.7 LTS).
3. Verify finished props under both overcast daylight and grazing night lights, then score with `unity-asset-qa`.


## A render looks like plastic, but the maps seem right

Use the same asset, camera, tone transform and crop in two lighting conditions: a neutral inspection set with a broad reflection shape, and the intended game space. A rough/smooth difference visible only on the inspection set may be a missing reflected shape in the level, not a map to repaint. If both fail, inspect smoothness/roughness convention, channel packing, non-color import and the material assigned to the actual renderer/LOD. Then move a *single* reflected light/card across the curved face: a highlight fixed to the painted texels implicates baked lighting/base color; a lobe that moves but is too broad implicates the lighting size or roughness. Test each independently. In a painterly project a painted highlight may be the protected trait; the physics model is a diagnostic control, not the art director. Recapture the game camera after undoing inspection overrides. See [[Visual Fidelity and Reference Comparison]] for matched passes.
