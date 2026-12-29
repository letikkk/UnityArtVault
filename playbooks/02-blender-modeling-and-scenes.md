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
  - Stairs: stringers, closed risers, treads inset inside stringers (`width - 2*stringer_thick - 8 mm`), real ceiling stairwell opening, handrail returns, fasteners, and tread-locked balusters interpolated strictly along handrail `p0 -> p1` (`+5-10 mm` socket overlap, ZERO air gap under handrail).
  - Pipes: bends/elbows, flanges, wall mounts, spoked valves/gauges, and routed paths around obstacles (never lazy floating straight cylinders).
  - Doors: real wall/wainscot/baseboard cutout, recessed stepped jambs, casing, threshold, single-side hinges, opposite handle, proper swing into real corridor depth (`tip_y > wall_y + 0.25`), and Z-braces stopped below windows.
  - Shelves & hoops: probe exact shelf-plate `Z` heights (`normal.z > 0.92`) instead of dummy boxes; build barrel hoops with identical generator segment count/phase and `+15-20 mm` radial clearance.
  - Cables: explicit wall/ceiling anchor points and natural sag.
  - Hero small props (e.g., VHS cassettes): readable casing, reels, windows, screws, and relief at camera distance.
- **Lighting & style cohesion**: place a visible glowing bulb/pane inside practical fixtures driving the main cone, and bolt hanging pendant rods with a ceiling flange up to the exact sloped roof underside; keep Cycles bounce tight (`diffuse_bounces=2-3`, `sample_clamp_indirect=4.0-5.0`) so contact shadows stay dark; keep one unified shading/material language (no smooth plastic blobs beside flat-shaded low-poly packs or lone realistic photo stone walls). For *How to Fish* / `02_Party_Toon` matte builds: lock `Roughness 0.88-0.96`, `Specular IOR <= 0.14`, ZERO plastic gloss on chairs/stools, ZERO forced black outlines, and controlled warm bounce over felt mats without tabletop blowout. For `06_Block_Voxel`: compile custom architecture, benches, and stocked stands via a uniform integer `VoxelGrid` (`0.0625 m` matching ZaddyFi `Biomes`) with plank-course rows instead of dirt speckles, and space modular fences `>= 2 cm` apart to avoid black Cycles z-fighting posts.
- **Outdoor structures & style separation**: sink foundations/posts `-0.18..-0.24 m` below terrain; seat porch knee braces with `+10-15 mm` overlap; keep workbenches strictly inside porch bays parallel to walls (all 4 legs visible on deck); build cut walls as unified non-overlapping `bmesh` shells with root-space UVs and flush roof-matched ridge caps; separate `01_Realistic` overcast blue-hour from `03_VHS_Domestic` deep violet-night sodium+cyan camcorder look. Populate exteriors with dense 3-tier instanced woodland, grass ribbons along fence bases and road shoulders (excluding gate slats, bare dirt tracks, doorway aprons, and hay faces), and secondary atmospheric ridges with gentle valley dips behind primary hills; avoid `shrub_01` linear strips, ensure `instance_hierarchy` duplicates single-`MESH` prototypes, keep voxel ridge `Y` bounds strictly disjoint, and match vertical tuft albedo to ground value (no charcoal stubs or clashing icy-mint/beige reeds).
- **Environment-test hygiene**: exclude decorative text/signs (for example, `LUCKY CLUB`, random door labels) and unrequested characters/avatars from environment tests unless the task asks for them.
- **Blender MCP / glTF / FBX hygiene & scale**: never call `bpy.ops.wm.read_factory_settings()` in live Blender MCP; switch glTF roots to `XYZ` before editing `rotation_euler`; split multi-variant Poly Haven glTF showcase sheets (`fir_tree_01`, `grass_medium_01`, `wooden_barrels_01`) into `(0,0,0)`-centered prototypes with baked scale before instancing; assign parented child offsets strictly in local space; set both world `ColorRamp` endpoints before inserting middle stops; relink missing FBX `Textures/` PNGs (stripping `.001`) with `Closest` filtering and apply PSX distance fog to dark interior materials; override opaque matte glass imports; flood-fill disconnected curved CRT islands with `bmesh`; use `use_bbox_top=True` on slatted/hollow crates; inset touching voxel faces `4-8 mm`; hide/remove imported white collider blocks (`UCX_`, `COL_`); check real meter height against a `1.8 m` mannequin and `1 m` cube immediately.
- **Physical grounding & intersections**: compute support `Z` directly from real surface-top geometry (`min_z == surface_top_z`, eliminating 3-10 mm floating gaps on tables/shelves). Run pairwise intersection checks across prop groups (checking suitcase/box vs table legs and crossbars, shelf contents vs uprights) and manually inspect architecture/fasteners.
- **Multi-angle & clean-render check**: verify 4-5 views (main camera checking parallax tangents, side/tabletop contact view, **architectural joinery close-up** inspecting baluster-to-handrail sockets/door depth/hoops, focal close-up without heavy post-FX/grain, shrunk thumbnail/grayscale value check). Pack textures into `.blend` and confirm zero missing paths.
- **Export parity**: follow [[Blender Scene Setup Scale Axis and Pivots]] (`Metric 1.0`, front `-Y`, blue Face Orientation, `Ctrl+A -> Apply Rotation & Scale`, `Bake Axis Conversion` for static FBX, `COL_` collision proxies, `Normals = Import` for custom/weighted normals) and [[FBX vs GLB Export Settings for Unity 6]].
