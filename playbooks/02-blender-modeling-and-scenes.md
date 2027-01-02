# Playbook 02: Blender Modeling, Asset Sourcing, and Scene Cohesion

Read this playbook before sourcing 3D assets, authoring blockouts or props, assembling scenes, rigging, or exporting to Unity 6. Load matching skills (`unity-blender-rig-export`, `unity-pbr-environment`, or `unity-psx-environment`) as needed.


For actual prop/mesh construction or geometry correction, start with `skills/unity-blender-modeling/SKILL.md`. Its specification, staged modeling and measured geometry checks complement this scene-assembly and export playbook; skip the specialist when only choosing an existing asset or reviewing art direction.

## Before scene layout

For environments, read "First frame" in [[Blender Scene Benchmarks and Visual Decisions]] and optionally open one matching comparative pair (`C` stairs/passages, `B` approaches/entrances, `W` workstations/storage). Example: `python3 "$VAULT/_tools/vault.py" --read "Blender Scene Benchmarks" "W03"`. Keep one visual strength, identify a likely failure mode and its visible test, and preserve the current brief and references. In a blind evaluation, read cases only after the independent pass.

## 1. Asset Sourcing vs Bespoke Authoring (Art Bible Always Wins)

Choose between reusing cleared packs and authoring bespoke assets based on originality needs, schedule, and project cohesion:

1. **Current project assets** that already match the project Art Bible and benchmark asset.
2. **Optional external reference library**: inspect `UNITY_STYLE_LIBRARY` only if explicitly supplied by the user (never assume a hardcoded local directory).
3. **Free/licensed external sources** (e.g., CC0 Poly Haven or `itch.io` free 3D assets) when they accelerate prototypes, jams, or background filler and harmonize cleanly with the Art Bible. Download via normal flow (skip optional donations, never pay or bypass access controls), verify commercial/edit rights, log author/source/credits, unpack outside `Assets/`, and never run bundled scripts or installers. Run the Asset Harmonization Pass in [[Blender Scene Assembly Style Harmonization and Spatial QA]] before import.
4. **Bespoke authoring (first-class choice)** for hero assets, original stylized IP, cohesive modular trim-sheet kits, or whenever adapting a mismatched free pack would take longer than building cleanly. Briefly record what was reused, adapted, or rejected.

## 2. Modeling Tooling Choice (Blender, Sculta, ProBuilder)

Pick the tool that matches the asset's geometry class and pipeline stage:

- **Unity `ProBuilder` / greyboxing**: rapid in-engine level blockouts, room metrics, and sightline iteration (aligned with Pillar 09).
- **`Sculta`**: watertight parametric/CSG hard-surface and mechanical parts (enclosures, brackets, gears, threads, pipes, lofts, fast prototypes), exporting `.glb`/`.obj`/`.blend` to Blender when custom UVs, shading, or rigging are needed.
- **`Blender`** (including structured `bpy` scripts and Geometry Nodes): architecture, organic sculpting/retopo, custom UVs, high-to-low baking, rigging, animation, and multi-asset scene assembly.
- **Anti-slop gate**: judge shipped production meshes on silhouette clarity, real structural parts, clean topology/normals, scale (`1 BU = 1 m`), UVs, and Play Mode visual integration - avoid shipping raw unstyled engine primitives as final art unless deliberately minimalist/abstract.

## 3. Visual Asset Sheet and Low-Poly Discipline

- For hero assets, interactive mechanisms, and multi-asset environment kits, use or create a readable visual asset sheet before detailed modeling (a text list is only a brief). Formal turnaround sheets are optional for minor secondary props, jam prototypes, or quick blockouts. See [[Concept Art, Asset Sheets and Reference-Driven Modeling]].
- Low-poly still requires designed silhouettes, clean joins, and intentional materials - never equate "low-poly" with flat untextured cubes or random noise. See [[From Blockout to Production-Ready Assets]].

## 4. Universal Scene Cohesion and Spatial QA Gates

Before exporting or presenting any assembled scene, verify these 6 universal gates from [[Blender Scene Assembly Style Harmonization and Spatial QA]]:

1. **Detail-tier parity**: pick the strongest approved asset in frame as the benchmark. Keep architecture, stairs, portals, pipes, cables, and focal props at a consistent silhouette, bevel, and texel tier (no primitive slabs beside detailed hero models). Omit unrequested venue text/signs or avatars during pure environment look-dev tests; include signage or NPCs when the brief calls for them.
2. **Watertight structural joinery and grounding**: compute prop support `Z` from real surface geometry (no floating gaps unless intentionally zero-G/fantasy). Seat stair balusters against the actual handrail segment with socket overlap, inset treads cleanly inside stringers, cut real door/window wall openings with readable interior depth behind ajar portals, route pipes/cables with bends and real anchors/sag, match cylindrical hoops to stave phase with outward clearance, and sink terrain foundations/posts slightly below sloped ground so edges never float.
3. **Unified material, shading, and texel language**: keep roughness/specular response, filtering (`Point` vs `Bilinear`), outline choice, and voxel pitch (if voxel-styled) consistent with the project's Art Bible. Reject accidental default-shader plastic sheen inside matte sets, unharmonized mixed store packs, or isolated photoreal textures on flat stylized walls.
4. **Motivated lighting hierarchy (pre-FX)**: confirm clear dominant key vs subordinate fill on a clean render before adding grain, VHS softness, CRT shaders, or heavy fog. Dark interiors benefit from a visible practical bulb/pane driving the primary cone; daylight exteriors use sun + sky fill; multi-zone hubs may use multiple local pools if luminance priority guides the eye clearly. Frame outdoor horizons with biome-appropriate depth layers (woodland, dunes, skyline, ridges, or mist) matching ground brightness.
5. **Blender / glTF / FBX engine hygiene**: never call `bpy.ops.wm.read_factory_settings()` in live Blender MCP; switch glTF roots to `XYZ` before editing `rotation_euler`; split multi-variant glTF showcase sheets into `(0,0,0)`-centered prototypes with baked scale before instancing; assign parented child offsets in local space; set both world `ColorRamp` endpoints before inserting middle stops; relink missing FBX external textures before packing; override opaque glass imports; use `use_bbox_top=True` on slatted supports; offset coplanar modular/voxel faces to avoid black z-fighting; duplicate single-`MESH` prototypes explicitly in hierarchy instancers; strip helper collider cubes (`UCX_`, `COL_`); verify real meter scale against a `1.8 m` reference.
6. **Multi-angle and relational layout QA**: build coarse-to-fine using relational edges (`against_wall`, `on_top_of`, `clearance_zone`) per [[Environment Set Dressing Cluttering and Relational Scene Layout]] (`70/30` rest ratio and `<= 20-25%` generic boxes are starting heuristics; allow exceptions for warehouses, minimalist puzzles, or tight horror passages). Inspect 4-5 views (main camera checking parallax tangents, low side/contact view, closest structural joint/contact close-up, focal prop close-up, grayscale thumbnail). Pack textures into `.blend` and verify zero missing paths.

## 5. Export Parity

Follow [[Blender Scene Setup Scale Axis and Pivots]] (`Metric 1.0`, front `-Y`, blue Face Orientation, `Ctrl+A -> Apply Rotation & Scale`, `Bake Axis Conversion` for static FBX, `COL_` collision proxies, `Normals = Import` for custom/weighted normals) and [[FBX vs GLB Export Settings for Unity 6]].
