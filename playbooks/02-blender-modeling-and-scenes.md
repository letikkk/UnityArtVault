# Playbook 02: Blender Modeling, Asset Sourcing, and Scene Cohesion

Read this playbook before sourcing 3D assets, authoring blockouts or props in Blender, assembling scenes, rigging, or exporting to Unity 6. Load matching skills (`unity-blender-rig-export`, `unity-pbr-environment`, or `unity-psx-environment`) as needed.

## 1. Strict 4-Step Asset Priority Ladder (Style ID Always Wins)

Never mix mismatched free packs just to avoid modeling. Follow this order strictly:

1. **Current project assets** matching the locked `Style ID`.
2. **Selected style folder** under `${UNITY_STYLE_LIBRARY:-$HOME/Documents/Codex/2026-12-29/new-chat/outputs/UnityStyleLibrary}/<Style_ID>/` after reading its `STYLE.md` and `Границы подборки`.
3. **External free sources** starting with `itch.io` free 3D assets and CC0 libraries (such as Poly Haven). Prefer complete textured models, materials, rigged characters, skeletons, and animation clips. Download suitable free files directly via normal flow (skip optional donations, never pay or bypass access controls). Verify license for intended commercial use/edits, record author/source/credits, unpack outside `Assets/`, and never run bundled scripts or installers. **Accept an external pack ONLY if it matches the locked `Style ID` or passes the Asset Harmonization Pass in [[Blender Scene Assembly Style Harmonization and Spatial QA]].**
4. **Build missing or style-mismatched parts in Blender.** Reject any free pack whose silhouette, texel tier, or shading breaks the locked `Style ID` even after reasonable adaptation. Briefly record what was checked and why it was adapted or rejected.

## 2. Workstation Modeling Tooling (Blender vs Sculta vs ProBuilder)

- Model ALL production assets AND blockouts inside Blender on this workstation. Local rules supersede generic ProBuilder examples in Pillar 09.
- **Sculta boundary**: allowed ONLY for simple geometric solids and clean CSG mechanical primitives (boxes, brackets, simple gears, basic blockout volumes without complex bevels, organic curves, rigging, UVs, or material painting). Prefer Blender for bevels, complex shapes, structural detail, UVs, rigging, and any uncertainty.
- **Forbidden**: Unity engine primitives for production models and standalone external mesh-generator scripts.
- `bpy` scripts inside Blender MCP are allowed ONLY when constructing real structural detail (thicknesses, joints, mounts, bevels) and verified visually from multiple angles. Never ship blind primitive boxes.

## 3. Visual Asset Sheet and Low-Poly Discipline

- Use or create a real visual asset sheet before production modeling; a text list is only a brief. Group background props; give hero objects aligned views, meter dimensions, materials, and moving parts. See [[Concept Art, Asset Sheets and Reference-Driven Modeling]].
- Low-poly still requires designed silhouettes, clean joins, and intentional materials. Never equate "low-poly" with flat untextured cubes or unlit noise. See [[From Blockout to Production-Ready Assets]].

## 4. Mandatory Scene Cohesion and Anti-Mess Checks (Blender Cellars Postmortem)

Before exporting or presenting any assembled Blender scene, enforce every gate from [[Blender Scene Assembly Style Harmonization and Spatial QA]]:

- **Detail-tier parity**: pick the strongest imported asset in frame as the benchmark. Bring every focal prop AND major architectural element up to that tier:
  - Stairs: stringers, supports, treads, handrail returns, and fasteners (never raw flat boxes).
  - Pipes: bends/elbows, flanges, wall mounts, valves, and routed paths around obstacles (never lazy floating straight cylinders).
  - Doors: frame, threshold, hinges, handle, proper swing, and coherent finish.
  - Cables: explicit wall/ceiling anchor points and natural sag.
  - Hero small props (e.g., VHS cassettes): readable casing, reels, windows, screws, and relief at camera distance.
- **Environment-test hygiene**: exclude decorative text/signs (for example, `LUCKY CLUB`, random door labels) and unrequested characters/avatars from environment tests unless the task asks for them.
- **Strip imported helpers & check scale immediately**: hide or remove imported white collider/proxy blocks (`UCX_`, `COL_`). Check real meter height against a `1.8 m` mannequin and `1 m` cube immediately (some free character packs import at ~15 cm).
- **Physical grounding & intersections**: compute support `Z` directly from real surface-top geometry (`min_z == surface_top_z`, eliminating 3-10 mm floating gaps on tables/shelves). Run pairwise intersection checks across prop groups (checking suitcase/box vs table legs and crossbars, shelf contents vs uprights) and manually inspect architecture/fasteners.
- **Multi-angle & clean-render check**: verify at least 3-4 views (main camera, side/tabletop contact view, focal close-up without heavy post-FX/grain, shrunk thumbnail/grayscale value check). Pack textures into `.blend` and confirm zero missing paths.
- **Export parity**: follow [[Blender Scene Setup Scale Axis and Pivots]] (`Metric 1.0`, front `-Y`, blue Face Orientation, `Ctrl+A -> Apply Rotation & Scale`, `Bake Axis Conversion` for static FBX, `COL_` collision proxies, `Normals = Import` for custom/weighted normals) and [[FBX vs GLB Export Settings for Unity 6]].
