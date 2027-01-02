---
title: From Blockout to Production-Ready Assets
tags: [blockout, greybox, production-ready, placeholder, low-poly, itch.io, asset-sourcing, free-assets, free-3d-models, textured-models, rigged-characters, скачать, бесплатные, модели, 3d-модели, персонажи, ассеты, текстуры, риги, заглушки, кубы, блоки, грейбокс]
status: local-guidance
---

<!-- tldr:start -->
- Choose between evaluating/downloading cleared free 3D textured models, rigged characters, and animations (e.g., Poly Haven, `itch.io`) and authoring bespoke assets in Blender or Sculta based on originality needs, schedule, and Art Bible cohesion - never force scavenging over native modeling.
- Validate any reused third-party pack for license rights, credits, scale, channel packing, and Art Bible harmony before integrating.
- Use blockouts (Unity ProBuilder or Blender) to prove scale and flow; track placeholders explicitly and replace visible greybox forms before calling a scene finished.
<!-- tldr:end -->

# From Blockout to Production-Ready Assets

## Asset Sourcing (Free 3D Models, Textures, Rigged Characters on itch.io/CC0) vs Bespoke Authoring

Decide per asset family whether reusing a cleared pack or modeling from scratch serves the game better:

1. **Define what the asset must do**: for background decor, prioritize silhouette, scale, and material parity from gameplay distance. For doors or interactive props, verify moving parts and pivots. For characters, confirm skeleton, deformation, and clip compatibility.
2. **Evaluate reuse vs bespoke authoring**:
   - Check existing project assets first so you do not duplicate approved kits.
   - Reuse CC0 or free commercial-safe packs (for example Poly Haven or [itch.io free 3D assets](https://itch.io/game-assets/free/tag-3d)) when they save time on prototypes, jams, or background filler AND match or harmonize cleanly with the project Art Bible (see [[Blender Scene Assembly Style Harmonization and Spatial QA]]). Consult an external `UNITY_STYLE_LIBRARY` only if explicitly supplied by the user.
   - Author bespoke assets natively in Blender or Sculta when building hero assets, original stylized IP, cohesive modular trim-sheet kits, or when harmonizing a mismatched free pack would take longer than modeling cleanly.
3. **Verify rights on the exact file**: check whether textures, materials, rigs, and animations are included in the free tier. Confirm commercial/modification permissions and record author, URL, license, and required credits inside project documentation. Skip ambiguous rights.
4. **Inspect outside `Assets/` before import**: unpack archives outside Unity `Assets/`, run no embedded scripts or installers, verify meter scale against a `1 m` cube and `1.8 m` human reference, strip helper collider cubes, verify UVs and channel packing (`ARM`, etc.), and test rig deformations before committing to the project.
5. **Adapt or reject mismatches**: harmonize minor palette/roughness/scale differences in Blender, or reject any pack that fights the project Art Bible and build the asset natively. Log source choices and why candidates were adapted or rejected.

## Production Stages

| Stage | What to Verify | Exit Gate |
| --- | --- | --- |
| Blockout | Footprint, route clearance, sightlines, interaction heights | Walkable flow and actions work; placeholders listed |
| Benchmark Sample | Shape language, key joints, material/texel scale | Visual reference and one asset verified under gameplay lighting |
| Production Series | Consistent variants, UVs, materials, supports, moving parts | Visible placeholders replaced within task scope |
| Integration | Pivot, scale, collisions, lighting, interactive states, LODs | Screenshots compared, interactions and budgets verified |

For a prototype milestone, exit at the agreed stage. For production scenes, track each asset ID, placement, target look, current status, and remaining defect. Hidden collision proxies are not visual defects.

## Replacing Placeholders and Tooling Choice

A blockout desk sets height and aisle width. Its production replacement defines tabletop overhang, edge thickness, side supports, crossbar, and floor feet. Check its silhouette against a bright background: if parts merge visually, separate values or widen negative space. For PSX, keep crisp facets and broad color masses; for close-up PBR, verify edge chamfers, roughness response, and specular breaks under target lighting. Surface noise never rescues a weak silhouette.

Pick the authoring tool by workflow fit:
- **Blender** (including structured `bpy` scripts and Geometry Nodes): architecture, organic modeling, custom UVs, high-to-low baking, rigging, animation, and scene assembly.
- **Sculta**: watertight CAD/CSG hard-surface and mechanical parts (enclosures, brackets, gears, threads, pipes, lofts, fast prototypes), exporting to Blender when custom UVs, shading, or rigging are needed.
- **Unity `ProBuilder`**: rapid in-engine level greyboxing, room metrics, and modular brushwork during layout iteration.
- **Quality gate**: judge shipped meshes by silhouette clarity, clean topology/normals, scale, UVs, and Play Mode visual integration - do not ship raw untextured engine primitives as finished art unless deliberately minimalist/abstract.

## Integration Without Breaking the Scene

1. Record exact dimensions, pivot, and movement bounds before export; capture a baseline gameplay frame.
2. Swap the visual mesh while keeping references, interaction anchors, colliders, and prefab overrides intact.
3. Inspect up close, at normal gameplay distance, and under the harshest valid lighting angle. Test floor contact, traversal, door swing, and button travel in Play Mode.
4. Compare the follow-up capture against the sheet/Art Bible, fix gaps, and explicitly log any remaining placeholders or unverified behaviors.

See [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[Automated Unity Asset Verification Checklist]], and [[Visual Fidelity and Reference Comparison]].
