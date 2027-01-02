---
title: Blender Scene Assembly Style Harmonization and Spatial QA
tags: [blender, scene-assembly, style-harmonization, low-poly, asset-harmonization, style-id, spatial-qa, intersections, levitation, stairs, pipes, doors, lighting, sculta, мешанина, блендер, сцена, стили, гармонизация, левитируют, пересечения, лестница, трубы, неон]
status: local-guidance
---

<!-- tldr:start -->
- Separate persistent style grammar from single-room decor by inspecting at least two distinct locations of any reference game before assembling a scene.
- Enforce detail-tier parity against the project's Art Bible and strongest benchmark asset in frame (silhouette, bevel scale, texel density, roughness, unified shading) rather than locking into a closed catalog.
- Run the 6-step Asset Harmonization Pass on third-party packs (strip collider helpers, verify meter scale, remap packed channels, harmonize palette/roughness/texel density, align geometry tier, apply scale/normals) and reject packs that still clash.
- Compute support Z from real geometry, run pairwise overlap checks, verify structural joints and ground contacts close-up, lock lighting hierarchy before post-FX, and keep tool choice open across Blender, Sculta, and ProBuilder by workflow fit.
<!-- tldr:end -->

# Blender Scene Assembly Style Harmonization and Spatial QA

Technical export accuracy (scale, axes, normals, UVs) does not stop an agent from producing a mismatched cross-style scene mess. Multi-style Blender scene reviews consistently expose five assembly seams: mistaking one room's decor for a whole genre, pairing detailed imported props with primitive stairs and straight pipes, letting props float or clip into supports, adding unrequested decorative text or characters during look-dev tests, and stacking competing lamps before auditing a clean render.

This guide defines universal, genre-neutral assembly and spatial QA practices for any Art Bible direction. Consult an external style library (via `UNITY_STYLE_LIBRARY`) only when explicitly provided by the user.

For camera-level framing lessons before assembly, see [[Blender Scene Benchmarks and Visual Decisions]]. Select one likely failure mode to prevent and one visual strength to preserve, then verify that the intended connection, depth, or action actually reads from the chosen camera.

## 1. Separate Style Grammar from Single-Room Decor

Before building props or choosing lights, inspect at least **two distinct locations** of any named reference game and split persistent grammar from local set dressing:

| Reference Example | Persistent Style Traits (Keep Across Game) | Room-Specific Decor (Do NOT Copy Globally) |
| --- | --- | --- |
| Party / stylized toon (*Gamble With Your Friends*) | Rounded readable silhouettes, oversized shared interactive props, bold actor-vs-floor color separation, clear play space | Pink/cyan casino neon, glowing arcade buttons, venue-specific wall signage |
| Retro / VHS domestic (*Fears to Fathom*) | Everyday domestic proportions, grounded electronics, motivated local light pools, dark windows/passages for tension | One motel wallpaper, one desk layout, heavy grain added before clean readability works |
| Realistic parody (*Scawy Game*) | True-to-life everyday scale (baseboards, switches, tiles, curtains), believable lighting, visual comedy clear without subtitles | Red-washed hallway lighting, heavy rust/grime outside industrial or basement rooms |

Environment-test hygiene:
- During pure environment look-dev tests, omit unrequested decorative signage, logos, or characters unless the task brief asks for them; include signage, neon, or NPCs whenever the location calls for them (shopfronts, cyberpunk streets, arcades, populated hubs).
- Never extrapolate a single flashy screenshot into the default lighting or wall finish of every room.

## 2. Open Style-Archetype Modeling and Material Matrix

The phrase `low-poly` covers incompatible visual languages. Anchor every scene to one cohesive Art Bible direction (or a documented intentional hybrid) rather than mixing unrelated columns by accident.

| Style Archetype (Open Example) | Silhouette & Bevels | Shading & Normals | Textures & Filtering | Lighting & Post-FX | Common Cross-Style Clashes |
| --- | --- | --- | --- | --- | --- |
| Realistic PBR (grounded narrative / parody) | 1:1 proportions, chamfered bevels (`4-12 mm` props, `15-30 mm` arch heuristic), plausible hardware and utility routing | `Smooth by Angle` / `Weighted Normal` (`Keep Sharp = ON`) + baked normals where useful | `1K-2K` PBR (`512-1024 px/m` PC heuristic), `Bilinear`, dielectric albedo bounds `50-243` sRGB | Motivated practicals or sun/sky first; reserve colored disruption lights for narrative moments | Raw box stairs or bare cylinders beside 1K scans; heavy rust dropped into clean living rooms; raw `ARM` plugged into URP Metallic without remapping |
| Stylized Toon / Party (matte or glossy variant) | Chunky rounded OR crisp faceted silhouettes matching the hero prop; simplified fasteners with real structural supports | Consistent normals across props (all rounded smooth or all crisp flat facets); clean shape breaks | Disciplined color blocks (`Bilinear`); matte cozy variants (e.g., *How to Fish*) tune `Roughness 0.88-0.96` / low specular, while glossy toy variants (*Fall Guys*, *Splatoon*) intentionally use controlled specular; outlines optional when Art-Bible consistent | Clear readable lighting with controlled exposure (no blown-out tabletops); match outline/neon choice to the Art Bible across the whole cast | Mixing untuned default `Roughness 0.5` plastic sheen into matte sets; random neon or unrequested venue text in look-dev tests |
| Retro / VHS Domestic | Grounded proportions + detailed hero electronics/clues (ribs, recessed windows, fasteners) | Clean smooth or weighted hard-surface shading on focal foreground props | `1K` wood/fabric/electronics (`Bilinear`); inspect lower-res clue props at actual closeup distance | Clear dominant practical light (e.g., screen glow) + softer route cue; apply VHS grain/softness last | Confusing domestic VHS with jagged PSX geometry; stacking competing bright lamps beside the focal screen |
| PSX / Retro Low-Poly | Faceted angular volumes, `3-4 m` wall/road tessellation, deliberate low-poly silhouettes | Hard/flat edges or simple face shading + `Col` vertex color AO/tinting | `64-256 px` textures (`Point` or anti-shimmer hybrid `Bilinear`), flattened directional shadows when dynamically lit, optional Bayer dither | Fog color matches skybox horizon; verify readability at target low render resolution (`480x270`/`320x240`) with crisp native-res UI | Dropping glossy 2K PBR props beside 128 px `Point`-filtered assets; un-fogged floating black doorway cutouts |
| Cozy Low-Poly | Soft rounded or crisply faceted clusters, clear landmarks and route silhouettes | One unified shading language across all props and walls (never mix smooth glossy primitives with flat-shaded assets) | Painterly noise/ramp shading or cohesive palette swatches; avoid isolated photoreal photos on flat walls | Balanced warm/cool value separation appropriate to time of day (daylight or warm hearth + twilight fill) | Heavy PSX Bayer grime, harsh horror blacks, or glossy pill-like props clashing against faceted foliage |
| Block / Voxel | Stepped blocky volumes locked to **one uniform cell pitch** (or intentional integer multiples, e.g., 1x terrain vs 0.25x micro-props) | Crisp flat tonal separation per face; rigid segment joints | Shared matte palette swatches with directional grain matching block courses; no photoreal scratches | Distinct 3-value face separation under sun, sky fill, and local bounce; avoid coplanar z-fighting between modular segments | Mixing smooth beveled high-poly shapes beside stepped voxel barrels/props; leaving focal foreground stands accidentally empty |

Note on specific kit pitches: a `0.0625 m` voxel pitch is a worked example from specific micro-voxel asset kits, not a universal law (`0.125 m`, `0.25 m`, `0.5 m`, and `1.0 m` are equally valid depending on world scale).

## 3. Asset Compatibility Contract and Detail-Tier Parity

Before duplicating or exporting any asset inside Blender, compare it against the **strongest approved benchmark asset in the same frame**:

| Dimension | Parity Check Rule | Reject / Fix Trigger |
| --- | --- | --- |
| Detail tier (architecture vs hero) | Stair supports, pipes/flanges, door frames/handles, and focal clues match the finish level of adjacent hero furniture | Detailed chair or console sitting beside 3-cube stairs, bare slab door, or unanchored pipe |
| Texel density & filtering | Keep adjacent assets roughly within `0.5x-2.0x` of target px/m and use consistent filtering (`Point` vs `Bilinear`) | Sharp 2K wood touching blurry stretched decals or mixing `Point` + `Bilinear` at equal distance |
| Edge / bevel family | Lock one chamfer scale per project Art Bible (`0 mm` faceted PSX, subtle chamfer realistic, uniform rounding stylized) | Zero-bevel razor primitives beside softly rounded hero furniture |
| Roughness & surface wear | Match wear story and specular response to the Art Bible and room context | Untuned glossy plastic sheen or heavy rust dropped randomly onto a clean prop |
| Readability scale adjustment | Record deliberate hero upscaling explicitly and check proportion against neighbors | Unchecked 10x / 0.15x import scale mismatches |

## 4. 6-Step Asset Harmonization Pass (For Third-Party Packs)

Run this pass in Blender BEFORE bringing any external pack (CC0, Poly Haven, marketplace, or itch.io) into Unity. If a pack cannot match the project Art Bible after adaptation, reject it and author the missing asset natively.

1. **Strip imported helper geometry**: delete or isolate collider/proxy boxes (`UCX_`, `COL_`, opaque trigger cubes shipped inside FBX/GLB).
2. **Verify real meter scale**: check beside a `1 m` cube and a `1.8 m` human/game reference. Fix centimeter/decimeter exports immediately.
3. **Fix channel packing and filename collisions**: remap packed maps (e.g., Poly Haven `ARM`: `R=AO, G=Roughness, B=Metallic`) before wiring into URP Lit `Mask Map` (see [[Unity 6 URP PBR Channel Packing and Mask Maps]]). Rename duplicate atlas filenames (e.g., `Texture001.png` across packs) so materials never overwrite each other.
4. **Harmonize palette, saturation, and roughness**: pull albedos into the Art Bible value range (avoid pure `#000000`/`#ffffff` in PBR) and unify matte vs glossy finish.
5. **Match geometry tier**: add missing bevels/supports/handles on simplified hero parts, or strip noisy grime/micro-clutter when adapting into stylized/cozy sets.
6. **Clean transforms, normals, and pack `.blend`**: verify pivots per [[Blender Scene Setup Scale Axis and Pivots]], blue Face Orientation, `Ctrl+A -> Apply Rotation & Scale`, and pack active textures so reopening produces zero missing paths.

## 5. Modeling Tool Selection and Structural Joinery Principles

**Choose the authoring tool by workflow fit**:
- **Unity `ProBuilder` / greyboxing**: strong for rapid in-engine level blockouts, corridor metric testing, and sightline iteration before final art lock.
- **`Sculta`**: strong for watertight parametric/CSG hard-surface and mechanical assets (enclosures, brackets, gears, threads, pipes, lofts, clean prototypes), exporting `.glb`/`.obj`/`.blend` to Blender when custom UVs, shading, or rigging are needed.
- **`Blender`** (including structured `bpy` scripts and Geometry Nodes): primary tool for organic sculpting/retopo, custom UV packing, high-to-low baking, trim-sheet architecture, skeletal rigging, animation, and full scene assembly.
- **Anti-slop gate**: regardless of tool, shipped production meshes must meet scale (`1 BU = 1 m`), outward normals, clean UVs, real structural parts, and Play Mode visual cohesion (never ship raw untextured primitives as final art unless deliberately minimalist/abstract).

**Calibration `.blend` anchor**: keep one reference collection with a `1x1x1 m` cube, a `1.8 m` humanoid reference (or project character scale proxy), neutral gray/white check spheres, the scene's benchmark prop, and one wall/door module. Build hero assets beside it.

**Universal structural joinery and grounding principles**:
- **Railings, stairs, and balustrades**: seat balusters per tread or evenly spaced against the **actual handrail segment**, with slight socket overlap into the rail underside (never compute height from a disconnected formula that leaves air gaps). Inset treads cleanly inside stringers so edges never z-fight outer faces, anchor newel posts to solid floor/landing geometry, and cut a real ceiling opening where stairs ascend.
- **Pipes and cables**: route around obstacles with real bends/elbows, collar flanges at joints, wall brackets, and explicit origin/destination anchors with natural gravity sag on hanging cables.
- **Doors, windows, and portals**: split walls and trim around real openings with recessed jambs, frames, thresholds, and non-symmetric hardware (hinges on one jamb, handle opposite). Confirm ajar swing angles clear the wall cleanly and give open portals readable interior depth rather than blank black slabs.
- **Shelves, rings, and cylindrical hoops**: query actual upward support-surface `Z` normals instead of guessing heights. Match cylindrical hoops/bands to the parent barrel/cylinder segment count and angle phase with outward radial clearance so rings never clip staves.
- **Foundations, hanging fixtures, and outdoor seating**: sink terrain structures and fence posts slightly below sloped ground so edges never float. Bolt hanging fixtures mathematically up to the real ceiling/roof underside with a flange. Seat multi-leg furniture strictly on open deck/floor footprints with all legs grounded and zero wall clipping.
- **Cut walls and biome horizon depth**: keep cut window/door walls as unified shells with consistent UV space (avoid mid-wall seams). Frame outdoor horizons with biome-appropriate layered depth (multi-tier woodland, dunes, city skyline, ridges, or atmospheric mist depending on setting) so terrain never drops off into an abrupt empty edge. Keep foliage/grass albedo matched to ground brightness so tufts neither turn charcoal-dark nor clash sharply against the terrain.

## 6. Spatial QA and Clean-Render Lighting Gate

Never trust one flattering perspective render. One angle hides floating props, clipping legs, and blown-out surfaces.

1. **Compute support Z from real geometry**: query world bounding boxes or downward raycasts against the real support surface so props sit grounded without millimeter air gaps.
2. **Run automated pairwise overlap checks**: test prop groups against furniture, walls, and each other (explicitly noting exclusions such as intended socket contact or architectural trim inspected manually).
3. **Inspect 4-5 views before Unity export**:
   - Main gameplay framing (clean render before grain/CRT/post-FX).
   - Low side / contact angle checking leg seats, crossbars, and small-prop contact.
   - Structural-joinery close-up inspecting the scene's most complex joints (stairs/railings, hanging mounts, door hinges/depth, hoop clearances, or sci-fi/fantasy equivalents).
   - Focal hero prop close-up at neutral exposure (verify seams, UVs, and surface depth).
   - Shrunk grayscale thumbnail tracing #1 focal luminance -> #2 secondary cue -> exit/route.
4. **Lock lighting hierarchy before post-FX**:
   - Keep a clear dominant key vs subordinate fill so focal gameplay elements read without flat equal-brightness wash.
   - Dark interiors work best with a visible emissive practical fixture driving the primary cone (optional Cycles preview starting points: `max_bounces=5`, `diffuse_bounces=2`, `sample_clamp_indirect=4.0`, low ambient `0.06-0.14`, dark-interior AgX exposure tuned upward vs bright daylight downward). Bright exteriors use directional sun + sky hemisphere; sci-fi/arcade/hub spaces may use multiple distinct local pools if luminance hierarchy still guides the eye cleanly.
   - Remove competing blowouts and overly saturated accidental accents next to key silhouettes. Layer grain, CRT, VHS softness, or heavy fog ONLY after the clean frame reads clearly.
5. **Unity Play Mode parity**: re-verify lighting, collisions, and materials inside real Play Mode captures via [[Visual Fidelity and Reference Comparison]] and [[Asset Quality Rubric and Blind Critique]].

## 7. Universal Blender 5.x / Cycles / glTF / FBX Technical Traps

Engine-level traps to guard against in automated Blender pipelines:

- **Never call `bpy.ops.wm.read_factory_settings()` in live Blender MCP**: it unloads the MCP add-on and kills the bridge. Remove objects, collections, and zero-user data-blocks manually instead.
- **Cycles vs EEVEE toon shading**: `ShaderNodeShaderToRGB` works only in EEVEE, not Cycles. For Cycles toon previews, use calibrated Freestyle ink (`~0.85-1.05 px`, `crease_deg ~134-138`) when outlines are desired so small details stay crisp.
- **glTF `QUATERNION` rotation override**: imported glTF roots default to `rotation_mode = 'QUATERNION'` and silently ignore `rotation_euler` writes. Set `obj.rotation_mode = 'XYZ'` before rotating.
- **glTF opaque glass imports**: transmissive glass slots frequently import opaque matte gray (`Roughness=0.5`, `Transmission Weight=0.0`). Override glass slots explicitly and verify straight-on readability.
- **Hollow/slatted support raycast trap**: downward raycasts drop objects through gaps between slats. Provide a `use_bbox_top=True` fallback for slatted/hollow supports.
- **Coplanar z-fighting black cubes**: flush coplanar overlapping faces in modular/voxel builds z-fight to pure `#000000` in Cycles. Offset adjacent modular segments or inset overlapping boards cleanly (typically `4-20 mm` depending on scale).
- **Curved CRT screens & local-vs-scaled space**: never paste a flat emissive box in front of convex glass. Flood-fill the curved glass island via `bmesh`, and avoid comparing scaled-meter bounds against unscaled `obj.matrix_world.inverted()` coordinates.
- **Striped textures and parallax tangents**: avoid high-contrast striped textures on narrow beams where UV wrapping creates zebra artifacts. Audit the main camera for unintended silhouette tangents (e.g., poles or handles aligning directly behind a focal prop like an antenna).
- **Multi-variant glTF showcase sheets**: some downloaded glTF assets bundle multiple offset variants or loose parts inside one file. Split them into standalone `(0,0,0)`-centered prototypes with scale baked into `matrix_local` before instancing.
- **Parenting trims in world coordinates**: assigning `child.parent = parent` while leaving world coordinates doubles offsets. Compute parented child transforms in local parent space.
- **World `ColorRamp` endpoint shift**: `elements.new(pos)` inserts before index `1`, shifting the original endpoint to index `2` and darkening skies unexpectedly. Set both `[0]` and `[1]` before adding intermediate stops.
- **Missing FBX external `Textures/` magenta fallback**: some packed FBXs point to PNGs beside the `.fbx` instead of a subfolder. Relink images recursively by basename (stripping `.001` suffixes) and verify filter mode before packing.
- **PSX distance fog on interiors**: apply distance fog to interior doorway shells too (excluding emissive bulbs) and match sky horizon closely to fog color so doorways do not appear as un-fogged floating black cutouts.
- **Stretched linear foliage strips**: some downloaded bush/hedge glTFs are wide thin strips; normalizing by target height explodes width across paths/gates. Always audit imported foliage world bounding boxes before scattering.
- **Single-`MESH` prototype dropped by hierarchy instancers**: helpers that clone only `src_root.children` emit zero meshes when a generator outputs a single `MESH` directly. Duplicate `src_root` itself when `src_root.type == "MESH"` and assert non-empty instanced mesh counts.
- **Overlapping ridge meshes**: adjacent low-poly/voxel ridge volumes sharing integer depth bounds z-fight into dark rectangles. Assign disjoint ranges with slight offsets and organic valley dips.

## Related References

- Spatial-reasoning research context (not Unity specs): *SpatialGrammar* https://arxiv.org/abs/2604.27555 and *ViewSpatial-Bench* https://arxiv.org/abs/2505.21500
- Related Vault guides: [[Visual Identity and Aesthetic Boards]], [[From Blockout to Production-Ready Assets]], [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[Blender Scene Setup Scale Axis and Pivots]], [[Visual Storytelling and Composition QA]], [[Multi-Genre Art Direction Profiles]], [[Environment Set Dressing Cluttering and Relational Scene Layout]], [[URP Atmospheric Lighting Post-Processing and Readability]].
