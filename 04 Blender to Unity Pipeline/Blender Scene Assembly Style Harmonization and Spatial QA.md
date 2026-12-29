---
title: Blender Scene Assembly Style Harmonization and Spatial QA
tags: [blender, scene-assembly, style-harmonization, low-poly, asset-harmonization, style-id, spatial-qa, intersections, levitation, stairs, pipes, doors, lighting, sculta, мешанина, блендер, сцена, стили, гармонизация, левитируют, пересечения, лестница, трубы, неон]
status: local-guidance
---

<!-- tldr:start -->
- Separate persistent style traits from single-room decor by inspecting at least two different locations of a reference game before building in Blender; never copy casino neon, decorative signs, or unrequested avatars into unrelated environment tests.
- Enforce detail-tier parity inside Blender using one locked Style ID (`01_Realistic_Parody` .. `06_Block_Voxel`), matching focal props and major architecture (stairs, pipes, doors, cables) to the strongest imported asset in frame rather than mixing raw boxes with 1K scans.
- Run the 6-step Asset Harmonization Pass on downloaded free packs (strip collider boxes, check real meter height, remap `ARM` channels, align albedo/roughness/texel density, harmonize geometry, apply scale/normals) and reject any pack that still clashes with the locked Style ID.
- Compute prop support Z from real surface geometry, run pairwise intersection checks across prop groups, lock one primary light BEFORE post-FX/grain, and inspect 3-4 views including a tabletop/contact angle and a clean close-up before exporting.
<!-- tldr:end -->

# Blender Scene Assembly Style Harmonization and Spatial QA

Technical export accuracy (scale, axes, normals, UVs) does not stop an AI agent from producing an ugly cross-style scene mess (`мешанина`). Local Blender scene tests (`Cellars` v1 -> v2 on this workstation: VHS `4/10`, Party Toon `1/10`, Realistic `5/10` before rework) showed that LLM agents fail consistently at five scene-assembly seams: taking one room's decor for a whole genre, mixing high-detail imported props with box-primitive stairs and straight pipes, letting tabletop props float or clip into legs/shelves, adding unrequested decorative text and characters, and lighting with competing lamps before checking the clean render.

This guide closes those gaps for all six profiles in `${UNITY_STYLE_LIBRARY:-$HOME/Documents/Codex/2026-12-29/new-chat/outputs/UnityStyleLibrary}`. Observations from `STYLE.md` reflect published game screenshots and local test renders, not reverse-engineered source specs of those commercial games.

For camera-level decisions before assembly see [[Blender Scene Benchmarks and Visual Decisions]]. Select one failure that this setup risks and one strength to preserve. After assembly verify that the intended connection, depth or action actually reads from the chosen camera.

## 1. Отделяй стиль от декора комнаты | Separate Style from Single-Room Decor

Before creating props or picking lights, inspect at least **two distinct locations** of the reference game and fill a two-column split:

| Reference Game | Persistent Style Traits (Keep Across Game) | Room-Specific Decor (Do NOT Copy Globally) |
| --- | --- | --- |
| *Gamble With Your Friends* (`02_Party_Toon`) | Rounded readable silhouettes, oversized shared interactive props, bold separated actor/floor color blocks, clear spaces around action | Pink/cyan casino neon, glowing arcade buttons, `LUCKY CLUB` wall signage (belongs only to the casino hall, not a home basement) |
| *Fears to Fathom* (`03_VHS_Domestic`) | Familiar domestic proportions, realistic materials/electronics, motivated local light pools (fridge/TV/lamp), dark windows/passages as tension zones | A specific tower desktop layout, a single motel wallpaper, heavy VHS noise before the clean frame reads clearly |
| *Scawy Game* (`01_Realistic_Parody`) | Everyday human scale (baseboard, switches, tiles, curtains), believable lighting, absurd comedy readable without subtitles | Red-washed hallway across the entire house, heavy rust/grime outside basements/garages |

Environment-test hygiene rule:
- Exclude decorative text/signs (`LUCKY CLUB`, random door labels) and unrequested characters/avatars when testing an environment look unless the task explicitly asks for signage or actors.
- Never extrapolate a single flashy screenshot into the default lighting or wall decoration of every room in the project.

## 2. Матрица Blender для всех 6 Style ID | 6-Style-ID Modeling and Material Matrix

The term `low-poly` covers completely different art languages. Never mix rules across columns without a user-approved Art Bible hybrid plan.

| Style ID (Anchor) | Silhouette & Bevels | Shading & Normals | Textures & Filtering | Lighting & Post-FX | Forbidden Mixes / Real Pack Caveats |
| --- | --- | --- | --- | --- | --- |
| `01_Realistic_Parody` (*Scawy Game*) | True-to-life 1:1 proportions, chamfered bevels (`4-12 mm` props, `15-30 mm` arch), believable fasteners/hinges/pipes | `Smooth by Angle` / `Weighted Normal` (`Keep Sharp = ON`) + baked normals where needed | `1K-2K` PBR (`512-1024 px/m` PC), `Bilinear`, dielectric albedo bounds `50-243` sRGB | Everyday motivated light first; shift one source/beam for disruption; never wash the whole house red | No raw box stairs or straight smooth cylinders beside Poly Haven 1K assets. `Survival/` pack is heavily rusted: keep it in garages/basements only (contains AI-assisted author notice). Poly Haven uses `ARM` (`R=AO, G=Rough, B=Metal`). |
| `02_Party_Toon` (*Gamble With Your Friends* / *How to Fish* matte variant) | Chunky rounded OR crisp faceted low-poly silhouettes, consistent edge radii matching the hero interactive prop, simplified minor fasteners while keeping real supports/joins | Smooth/rounded normals on curved forms or crisp flat-shaded facets (*How to Fish*); clean color separation; no micro-noise normal maps | Clean matte painted color blocks (`Roughness 0.88-0.96`, `Specular IOR <= 0.14`, ZERO glossy plastic sheen on chairs/stools/props), subtle plank grain only; `Bilinear`; **do not swap `Animals/Texture001.png` and `Gobkit/Texture001.png`** | Matte unlit-like daylight or cozy warm cabin bounce over dark-green felt mats; keep part of room/porch shadowed with controlled exposure (ZERO tabletop blowout); ZERO forced black outlines or neon unless justified | Zero photoreal grime/rust, zero glossy plastic furniture, zero casino neon by habit, zero `LUCKY CLUB`-style AI text in look-dev tests. Free `Casino/` pack has props only (no full game tables/mechanics). |
| `03_VHS_Domestic` (*Fears to Fathom*) | Grounded domestic proportions + **detailed electronics/hero clues** (cassette shell ribs, recessed reels, clear windows, screws). Tape grain pairs with detailed models! | Clean smooth/weighted hard-surface shading; detailed silhouettes on hero foreground props | `1K` wood/wallpaper/carpet/electronics (`Bilinear`); test `Tape/` (`256 px` texture) at actual closeup distance before accepting | One dominant action-motivated light (for example TV screen glow) + dimmer route hint (warm stair lamp); apply VHS grain/softness LAST | Do not confuse `03_VHS_Domestic` with jagged low-poly `04_PSX`. Do not put competing bright lamps beside the TV. Video cassette != audio cassette player. |
| `04_PSX` (*Paratopic*) | Deliberately faceted boxy silhouettes, restrained real recession (`3-4 m` wall tessellation), intentional angles | Flat/hard edges or simple face shading + vertex color AO/dampness; avoid ultra-smooth high-poly bevels | `64-128 px` small props, `256 px` walls/large items (`Point`, flattened daylight shadows, optional Bayer dither) | Distance merges into fog color; test `360p`/`480x270` `Point` parity; keep readable contrast on door handles & UI text on stable grid | Never place `1K-2K` glossy PBR props or smooth 20k-tri furniture next to `Kitchen/` PSX sets. `Kitchen/` zip contains FBX+PNG (no GLB). Check `NPC/` scale and deformation. |
| `05_Cozy_LowPoly` (*A Short Hike*) | Soft rounded or crisply faceted low-poly clusters, clear elevation ledges, recognizable single landmark prop per area | One unified shading language across EVERY prop and surface (all flat-shaded faceted or all soft-shaded); never mix glossy smooth plastic primitives beside flat-shaded packs (like `Cozy Sampler`) | Unified stylized painterly shading (`Object Noise + ColorRamp + Cycles AO + subtle Bump`) or consistent palette swatches; never put a lone realistic photo texture (`Stone_01.png`) beside untextured flat walls ("textures failed to load" look) | Intimate warm hearth lantern pool (`2600K` amber) balanced by soft cool twilight/indigo window and stairwell fill; avoid muddy flat washes | Zero PSX Bayer grime, zero rusted metal noise, zero harsh horror blacks, zero tall glossy pill-like jars next to faceted pumpkins. Model 3D fieldstone/planks or keep uniform painterly depth across the whole room. |
| `06_Block_Voxel` (*Unturned* / ZaddyFi `Biomes`) | Rigid blocky/stepped volumes locked strictly to ONE uniform voxel cell pitch (e.g., `0.0625 m` matching ZaddyFi `Biomes`); compile custom barns/benches/stands via an integer `VoxelGrid` emitting outer boundary faces only; never leave right-hand stands empty | Flat/crisp plane tonal separation; rigid segment animation joints; zero smooth non-voxel slabs beside stepped barrels/props | Shared matte swatch palette with directional horizontal plank-course rows (NOT dirt-camo isotropic speckle noise) + optional emissive mask; zero photoreal scratches or photo grime | Crisp 3-value face separation under sun, sky fill, and warm porch bounce; readable without textures; space modular fences `>= 2 cm` apart so end-posts never z-fight pure black in Cycles | Never mix micro-voxel barrels/produce beside plain smooth un-voxelized cuboids/shelves. Check `Biomes/` step sizes against `Blocky/` avatars. ZaddyFi license forbids redistributing sources or AI training on the kit. |

## 3. Контракт совместимости ассетов | Asset Compatibility Contract and Detail-Tier Parity

Before duplicating or exporting any asset inside a Blender scene, check every row against the **strongest imported benchmark asset in the same frame**:

| Dimension | Parity Check Rule | Reject / Fix Trigger |
| --- | --- | --- |
| Detail tier (architecture vs hero) | Stair stringers/treads, pipes/flanges, door frames/handles, and focal clues match the finish level of adjacent imported furniture/machines | Detailed 1K chair or TV sitting next to 3-cube stairs, bare slab door, or straight untextured pipe |
| Texel density & filtering | Keep nearby assets within roughly `0.5x-2.0x` of the scene target px/m and one filter mode (`Point` for `04_PSX`, `Bilinear` for `01`/`02`/`03`) | Crisp `2K` PBR wood touching blurry `64 px` stretched label or mixing `Point` + `Bilinear` at equal distance |
| Edge / bevel family | Lock one chamfer scale per Style ID (`0 mm` faceted PSX, `4-12 mm` realistic prop / `15-30 mm` arch, larger uniform rounding for `02_Party_Toon`) | Razor-sharp zero-bevel primitives beside softly rounded hero furniture |
| Roughness & surface wear | Match wear story to room context (dampness/rust in basement corners/industrial rooms, clean wear in living areas) | Mirror-gloss plastic (`roughness 0.05`) or heavy rust dropped randomly onto a clean domestic prop |
| Readability scale adjustment | Deliberate hero prop upscaling (for example `+32%` floor VHS cassettes for wide-shot legibility) must be recorded explicitly and checked against neighboring props | Unchecked 10x/0.15x import scale mismatches |

## 4. Адаптация чужого пака в Blender | 6-Step Asset Harmonization Pass

Execute this pass inside Blender BEFORE importing a third-party `itch.io` or Poly Haven pack into a Unity project. If a pack cannot match the locked `Style ID` after these steps, **reject it and model the missing piece in Blender** instead of mixing styles.

1. **Strip imported helper geometry**: hide or delete collider/proxy boxes (`UCX_`, `COL_`, opaque white trigger cubes that some packs ship inside FBX/GLB files).
2. **Verify real meter scale immediately**: place the asset beside a `1 m` cube and a `1.8 m` human mannequin. Fix centimeter/decimeter exports immediately (for example, `Gobkit` characters imported near `0.15 m` before rescaling).
3. **Fix material channel packing and texture collisions**:
   - Poly Haven `ARM` packs `R = AO`, `G = Roughness`, `B = Metallic`; do NOT plug `ARM` raw into Unity URP Lit `Metallic Map` (see [[Unity 6 URP PBR Channel Packing and Mask Maps]]).
   - Rename duplicate atlas filenames (for example `Gobkit/Texture001.png` vs `Animals/Texture001.png`) so Unity/Blender never silently overwrites one palette with another.
4. **Harmonize palette, saturation, and roughness**: pull albedo hues/value range inside the locked `STYLE.md` palette (avoid pure `#000000`/`#ffffff` in PBR) and unify matte vs glossy response across neighboring props.
5. **Match geometry tier**: add missing bevels/supports/handles/mounts on simplified hero parts, OR remove mismatched micro-clutter/noisy grime when adapting into `02_Party_Toon` / `05_Cozy_LowPoly`.
6. **Clean transforms, normals, and pack `.blend`**: verify pivots per [[Blender Scene Setup Scale Axis and Pivots]], blue Face Orientation, `Ctrl+A -> Apply Rotation & Scale`, and pack active textures into the `.blend` file so reopening shows zero pink/missing paths.

## 5. Калибровочная сцена и запрет слепого bpy-моделинга | Calibration Scene and Structural Checklist

**Sculta vs Blender boundary**:
- `Sculta` is allowed ONLY for simple geometric solids and clean CSG mechanical primitives (brackets, boxes, simple gears, basic blockout volumes).
- Use `Blender` for bevels, structural architecture, organic/curved profiles, UVs, textures, rigging, scene assembly, and whenever uncertain.
- Never ship Unity primitives or blind `bpy.ops.mesh.primitive_cube_add` boxes as finished furniture/architecture. Scripts inside Blender MCP (`bpy`) must construct real parts, thicknesses, and mounts, inspected visually before export.

**Calibration `.blend` anchor**: keep one reference collection containing a `1x1x1 m` scale cube, a `1.8 m` humanoid capsule/mannequin (`0.8 m` shoulder width), neutral matte gray/white check spheres, the best benchmark imported prop, and one wall/door module. Build every new hero prop beside that benchmark.

**Structural detail minimum checklist** (from `Cellars` v1 -> v2 and `SixStyleCellars` defects):
- **Stairs (CRITICAL JOINERY RULE)**: align balusters strictly per tread (`1:1` or `2:1` per step, never random `k/(n+1)` intervals), and interpolate every baluster's top `Z` directly along the actual handrail segment `p0 -> p1` (`t = (bx - p0.x) / (p1.x - p0.x); z_top = lerp(p0.z, p1.z, t)`) with `+5-10 mm` socket overlap into the handrail underside. Never compute baluster height from a separate `rise_at` formula that omits `step_dz` and leaves an unacceptable air gap below the handrail. Inset treads and risers strictly inside front/back stringers (`width - stringer_thick * 2 - 8 mm`) so tread edges never protrude or z-fight through the outer stringer face. Build closed risers, under-stair paneling where domestic or stylized, newel plinths/collars/finials, handrail wall returns, and a real ceiling `stairwell_opening` shaft (never slam stairs into a flat ceiling).
- **Pipes**: routed paths hugging/clearing obstacles, curved elbows/bends, flange collars at joints, wall brackets, spoked valves/gauges where functionally motivated.
- **Doors**: split the wall, wainscot, chair rail, and baseboard around a real `door_opening`. Build recessed stepped jambs, casing, plinth blocks, header/drip cap, threshold, and leaf thickness. Place strap hinges on ONE jamb only and latch/handle on the opposite stile (never symmetric double-side straps). Stop diagonal Z-braces strictly at a rail below any door window. For ajar doors, build a real dark corridor behind (`corridor_behind=True`) with subtle depth spill light and assert the rotated leaf tip world coordinate clears the wall (`tip_y > wall_y + 0.25`) so the swing sign never clips back into the wall.
- **Shelves and cylindrical hoops**: probe exact upward shelf-plate `Z` levels (`normal.z > 0.92`) from imported shelf meshes instead of guessing heights or filling shelves with plain dummy boxes. For barrel hoops/rings around faceted staves, use the exact same generator and radial segment count/angle phase with `+15-20 mm` outward radial clearance so hoops never clip into staves in dashed blocks.
- **Cables**: explicit origin and destination anchor points, natural gravity sag, logical routing (never tight parallel floating strips across a ceiling).
- **Tables, shelves, and small hero clues**: tabletop overhang, real leg thickness and lower crossbars, drawer/door reveals, and hero small clues (such as cassettes, tools, switches) modeled cleanly enough to survive a close-up shot.
- **Outdoor structures, porches, and fences (`SixStyleFields` lessons)**:
  - Sink barn foundations and fence posts `-0.18..-0.24 m` below terrain Z so slopes never leak air underneath.
  - Seat porch knee braces with `+10-15 mm` overlap into post inner faces and beam undersides; bolt hanging pendant lamp rods (with ceiling canopy flange) mathematically up to the exact sloped porch roof underside so bulbs never float detached.
  - Place workbenches strictly inside open porch bays parallel to the barn wall so ALL 4 legs sit visibly on the deck (never buried inside a rotated wall).
  - Build cut window/door walls as unified non-overlapping `bmesh` shells with parent/root-space UVs (zero mid-wall horizontal seams) and flush roof-matched ridge caps (no bright overhanging notch).
  - Differentiate `01_Realistic` overcast blue-hour twilight (cool steel-blue fill, readable weathered wood PBR) from `03_VHS_Domestic` deep violet-indigo nightfall (sodium-amber porch bulb, broad cool cyan electronics spill, lower handheld camcorder framing, dead-black doorway interior) so both styles never twin visually.
  - **Lush outdoor foliage and multi-ridge horizon depth (`SixStyleFields` R7-R9)**: build dense 3-tier instanced woodland around the clearing (flanks, hillside wall, upper crest) using species matching the locked style (for example, predominantly stepped spruce pines in `06_Block_Voxel` rather than sparse lollipop oaks), scatter dense grass/tuft ribbons along fence bases and road shoulders while excluding swinging gate slats, bare dirt track centers, ajar doorway aprons, crop-bed rails, and hay-bale faces, and place 2 overlapping atmospheric distant ridges (with subtle night-sky haze lift in dark scenes and gentle central valley dips) behind primary hills so worlds never end abruptly. Match vertical grass/bush tuft albedo to terrain brightness (never multiply dark tile textures into `#081403` charcoal stubs, and warm/shrink icy-mint or pale-beige reeds that clash against meadow grass).

## 6. Проверка физики, пересечений и света | Spatial QA and Clean-Render Lighting Gate

Do NOT trust a single pretty perspective render. One camera angle hides floating objects, clipping suitcases, and blown-out housings.

1. **Compute support Z from real geometry**: query world-space bounding boxes / raycasts against the actual tabletop or shelf top surface (`min_z == surface_top_z`, eliminating `3-10 mm` levitation gaps).
2. **Run automated pairwise intersection checks**: test prop groups against each other and against furniture (checking chairs/suitcases vs table legs and crossbars, boxes vs shelf uprights, cassettes vs TV/desk). Explicitly record what automated checks do NOT cover (for example, architectural trim and wall fasteners) and inspect those manually.
3. **Capture 4-5 required verification angles in Blender before Unity export**:
   - Main gameplay/framing camera (clean render without grain/CRT/post-FX).
   - Low side / tabletop contact view verifying leg seats, crossbars, floor contact, and small-prop gaps.
   - **Architectural joinery close-up** inspecting baluster-to-handrail top sockets (zero air gaps), tread-to-stringer seams, door jamb/hinge/swing depth, and barrel hoops (automated prop-vs-prop BVHTree checks miss architectural gaps).
   - Close-up of the main focal prop(s) with neutral brighter exposure (verify reels, seams, screws, UVs, zero sticker-flat fakes).
   - Shrunk thumbnail / grayscale value check (trace #1 brightest spot -> #2 secondary clue -> open exit/route).
4. **Lock lighting before post-FX (Cycles shadow & fixture grounding)**:
   - Keep **one primary light** motivated by a **visible glowing emissive bulb/pane** inside the hanging lamp, cage, or lantern driving the cone so the light visibly originates from its fixture.
   - Keep Cycles preview bounce tight (`max_bounces=5`, `diffuse_bounces=2`, `glossy_bounces=2`, `sample_clamp_indirect=4.0`, world ambient `0.06-0.14`) so indirect fill never washes out tight dark contact shadows under crates, barrels, boxes, and tabletop props.
   - Calibrate per-style AgX exposure (`+0.55..+0.85` for dark horror vs `-0.45..+0.10` for bright stylized scenes).
   - Remove competing adjacent lamps and eliminate sharp unintended highlight blowouts across walls or TV/appliance casings.
   - Move strongly saturated secondary accents (for example a red valve next to a key screen) if they steal attention or merge with the focal silhouette.
   - Add VHS grain, softness, CRT, or fog ONLY after the clean render reads cleanly.
5. **Unity Play Mode parity**: after exporting to Unity, re-verify lighting, collisions, and materials in real Play Mode captures via [[Visual Fidelity and Reference Comparison]] and [[Asset Quality Rubric and Blind Critique]].

## 7. Технические ловушки Blender MCP / Cycles / glTF | Technical Traps (Six-Style Stress Test)

Concrete engine traps verified during the 6-style Blender `5.3.1` basement stress test (`SixStyleCellars`):

- **Never call `bpy.ops.wm.read_factory_settings()` in live Blender MCP**: it unloads the MCP add-on and kills the bridge. Remove objects, collections, and zero-user data-blocks manually instead.
- **Cycles vs EEVEE toon shading**: `ShaderNodeShaderToRGB` works only in EEVEE, not Cycles. For Cycles toon previews, use calibrated Freestyle ink (`~0.85-1.05 px`, `crease_deg ~134-138`) so small details (dice pips, card stacks) stay crisp instead of smearing black.
- **glTF `QUATERNION` rotation override**: imported glTF roots default to `rotation_mode = 'QUATERNION'` and silently ignore writes to `rotation_euler`. Set `obj.rotation_mode = 'XYZ'` before rotating imported glTF props.
- **glTF opaque glass imports**: glass slots (for example searchlight lenses) frequently import as opaque matte gray (`Roughness=0.5`, `Transmission Weight=0.0`). Override glass slots to low roughness + transmissive glass and verify the interior reflector reads cleanly straight-on.
- **Hollow/slatted support raycast trap**: downward raycasts sink objects through open slats inside crates. Provide an explicit `use_bbox_top=True` fallback for slatted or hollow supports.
- **Coplanar Cycles black cubes (voxel/modular)**: flush coplanar touching faces z-fight to pure black squares in Cycles. Inset overlapping shelf boards, stair blocks, and corners by `4-8 mm`.
- **Curved screens (CRT) and local-vs-scaled space**: never place a flat emissive box in front of a convex CRT glass tube (it clips the bezel). Flood-fill the disconnected curved glass island via `bmesh`, and never compare scaled-meter bounds against unscaled `obj.matrix_world.inverted()` coordinates.
- **Striped textures and parallax tangents**: avoid vertically striped textures (such as `rusty_painted_metal`) on narrow beams, stair stringers, or bench aprons where UV wrapping produces zebra bars. Check the main gameplay camera for accidental parallax tangents (such as a leaning broom handle rising directly behind a tabletop or barrel prop like an antenna, or a hanging lantern overlapping a dark porch post edge).
- **Multi-variant Poly Haven glTF showcase sheets**: assets like `fir_tree_01`, `fir_sapling_medium`, `grass_medium_01`, and `wooden_barrels_01` pack multiple offset meshes (or 19 loose staves spanning 4 m) inside one glTF. Split them into standalone `(0,0,0)`-centered prototypes with scale baked into child `matrix_local` before instancing so `instance_hierarchy` never overwrites scale, floats sub-trees midair, or scatters loose debris across porches.
- **Parenting child trims in world coordinates**: setting `cap.parent = post` while keeping world `(x, y, z)` doubles coordinates and floats caps in front of the camera. Always assign parented child offsets strictly in local parent space.
- **World `ColorRamp` endpoint index shift**: calling `elements.new(pos)` inserts BEFORE index `1`, shifting the original endpoint to index `2` and turning skies pitch black. Set BOTH original endpoints (`[0]` and `[1]`) BEFORE inserting intermediate horizon stops.
- **Unpacked FBX external `Textures/` magenta fallback**: Dusk House PSX FBXs reference PNGs beside the `.fbx` instead of `Kitchen/Textures/`. Relink images recursively by basename (stripping `.001` suffixes) and force `Closest` interpolation before packing.
- **PSX shader distance fog on interiors**: apply shader `Camera Data -> View Z Depth` fog to EVERY material including dark doorway interiors (excluding only emissive bulbs) and match sky zenith/horizon closely to the fog color so doorways never render as un-fogged floating black rectangles.
- **Coplanar modular voxel fence posts**: overlapping adjacent modular fence end-posts (even by `0.15 m`) z-fight to pure `#000000` in Cycles. Space adjacent segments with `>= 2 cm` clearance and include fences in pairwise overlap checks.
- **Poly Haven `shrub_01_1k.gltf` linear strip aspect ratio**: `shrub_01` is a single 105k-vert `2.59 x 0.22 x 0.40 m` hedge strip; normalizing to `target_height=1.25` stretches it to `8-12 m` wide and thrusts weeds through gates, paths, and hay bales. Use compact `fern_02` / young `fir_sapling` clusters instead and audit world bounding boxes against gate/path zones.
- **Single-`MESH` prototype dropped by `instance_hierarchy`**: instancing helpers that only clone `src_root.children` silently emit zero meshes when a generator returns a `MESH` directly (for example parked `hide_render=True` voxel pine trees), wiping out entire forests. Always duplicate `src_root` itself when `src_root.type == "MESH"` and assert minimum visible instanced mesh count in the script.
- **Overlapping integer voxel ridges**: adjacent voxel ridge meshes sharing integer `Y`/`Z` bounds (`y=40..68` vs `y=56..88`) create coplanar Cycles z-fighting rectangles that read as `#000000` holes. Assign strictly disjoint `Y` ranges with small fractional `origin` offsets and valley dips.

## References and Provenance

- Local workstation postmortem (`Cellars` v1 -> v2, Blender `5.3.1`, Cycles `1500x900`): local design/scene-QA lessons captured from owner critique (VHS `4/10`, Party Toon `1/10`, Realistic `5/10` -> rebuilt v2 scenes).
- Local 6-style stress test (`SixStyleCellars`, Blender `5.3.1`, Cycles CPU + OpenImageDenoise): `01_Realistic` through `06_Block_Voxel` (blind review raised Round 1 `3.83/10` avg to `8.58/10` avg across Round 4.1, and owner visual review caught the floating baluster-to-handrail gap from `rise_at` omitting `step_dz` in `03_VHS_Domestic` and `05_Cozy_LowPoly`).
- Local style library profiles: `${UNITY_STYLE_LIBRARY:-$HOME/Documents/Codex/2026-12-29/new-chat/outputs/UnityStyleLibrary}/*/STYLE.md` (`01_Realistic_Parody` through `06_Block_Voxel`).
- Spatial-reasoning context papers cited during the local review (research context, not Unity specs):
  - *SpatialGrammar* (coordinate layout & constraint errors): https://arxiv.org/abs/2604.27555
  - *ViewSpatial-Bench* (spatial viewpoint shift difficulty): https://arxiv.org/abs/2505.21500
- Related guides: [[Visual Identity and Aesthetic Boards]], [[From Blockout to Production-Ready Assets]], [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[Blender Scene Setup Scale Axis and Pivots]], [[Visual Storytelling and Composition QA]], [[Multi-Genre Art Direction Profiles]], [[Environment Set Dressing Cluttering and Relational Scene Layout]], [[URP Atmospheric Lighting Post-Processing and Readability]].
