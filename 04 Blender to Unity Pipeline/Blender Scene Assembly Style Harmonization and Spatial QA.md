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
| `02_Party_Toon` (*Gamble With Your Friends*) | Chunky rounded silhouettes, consistent edge radii matching the hero interactive prop, simplified minor fasteners while keeping real supports/joins | Smooth/rounded normals on curved forms; clean color separation; no micro-noise normal maps | Clean flat/painted color blocks, subtle pattern only on rug/felt; `Bilinear`; **do not swap `Animals/Texture001.png` and `Gobkit/Texture001.png`** | Unlit-looking painted feel via clean diffuse + one overhead table lamp; keep part of room shadowed; no neon unless justified by location | Zero photoreal grime/rust, zero casino neon by habit, zero `LUCKY CLUB`-style AI text in look-dev tests. Free `Casino/` pack has props only (no full game tables/mechanics). |
| `03_VHS_Domestic` (*Fears to Fathom*) | Grounded domestic proportions + **detailed electronics/hero clues** (cassette shell ribs, recessed reels, clear windows, screws). Tape grain pairs with detailed models! | Clean smooth/weighted hard-surface shading; detailed silhouettes on hero foreground props | `1K` wood/wallpaper/carpet/electronics (`Bilinear`); test `Tape/` (`256 px` texture) at actual closeup distance before accepting | One dominant action-motivated light (for example TV screen glow) + dimmer route hint (warm stair lamp); apply VHS grain/softness LAST | Do not confuse `03_VHS_Domestic` with jagged low-poly `04_PSX`. Do not put competing bright lamps beside the TV. Video cassette != audio cassette player. |
| `04_PSX` (*Paratopic*) | Deliberately faceted boxy silhouettes, restrained real recession (`3-4 m` wall tessellation), intentional angles | Flat/hard edges or simple face shading + vertex color AO/dampness; avoid ultra-smooth high-poly bevels | `64-128 px` small props, `256 px` walls/large items (`Point`, flattened daylight shadows, optional Bayer dither) | Distance merges into fog color; test `360p`/`480x270` `Point` parity; keep readable contrast on door handles & UI text on stable grid | Never place `1K-2K` glossy PBR props or smooth 20k-tri furniture next to `Kitchen/` PSX sets. `Kitchen/` zip contains FBX+PNG (no GLB). Check `NPC/` scale and deformation. |
| `05_Cozy_LowPoly` (*A Short Hike*) | Soft rounded low-poly clusters, clear elevation ledges, recognizable single landmark prop per area | Clean faceted/soft-shaded forms, gentle value gradient; avoid dark noisy AO corners | Clean solid palette swatches or optional calm watercolor terrain (`Terrain/`); compare both in one scene before committing | High-key gentle daylight, soft contact shadows, warm accents on goals, calm mid-tones on traversal paths | Zero PSX Bayer grime, zero rusted metal noise, zero harsh horror blacks. Avoid overly high-contrast watercolor brushstrokes fighting `Village/` flat models. |
| `06_Block_Voxel` (*Unturned*) | Rigid blocky/stepped volumes locked to a shared grid cell size; match limb width to foliage/prop step size | Flat/crisp plane tonal separation; rigid segment animation joints | Shared swatch palette + optional purpose-built emissive mask; zero photoreal scratches or photo grime | Faces read by value separation under top light, backlight, and interior; readable without textures | Check `Biomes/` step sizes against `Blocky/` avatars (avoid finer micro-steps next to chunky characters). ZaddyFi license forbids redistributing sources or AI training on the kit. |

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

**Structural detail minimum checklist** (from `Cellars` v1 -> v2 defects):
- **Stairs**: stringers/frame, load supports, distinct treads with slight overhang/thickness, handrail with posts and wall/end returns (plus balusters where the style calls for them).
- **Pipes**: routed paths hugging/clearing obstacles, curved elbows/bends, flange collars at joints, wall brackets, valves/gauges where functionally motivated.
- **Doors**: full frame/casing, threshold, hinges, handle/latch on the correct opening side, thickness, and glazed/reinforced window if realistic workshop.
- **Cables**: explicit origin and destination anchor points, natural gravity sag, logical routing (never tight parallel floating strips across a ceiling).
- **Tables, shelves, and small hero clues**: tabletop overhang, real leg thickness and lower crossbars, drawer/door reveals, and hero small clues (such as cassettes, tools, switches) modeled cleanly enough to survive a close-up shot.

## 6. Проверка физики, пересечений и света | Spatial QA and Clean-Render Lighting Gate

Do NOT trust a single pretty perspective render. One camera angle hides floating objects, clipping suitcases, and blown-out housings.

1. **Compute support Z from real geometry**: query world-space bounding boxes / raycasts against the actual tabletop or shelf top surface (`min_z == surface_top_z`, eliminating `3-10 mm` levitation gaps).
2. **Run automated pairwise intersection checks**: test prop groups against each other and against furniture (checking chairs/suitcases vs table legs and crossbars, boxes vs shelf uprights, cassettes vs TV/desk). Explicitly record what automated checks do NOT cover (for example, architectural trim and wall fasteners) and inspect those manually.
3. **Capture 3-4 required verification angles in Blender before Unity export**:
   - Main gameplay/framing camera (clean render without grain/CRT/post-FX).
   - Low side / tabletop contact view verifying leg seats, crossbars, floor contact, and small-prop gaps.
   - Close-up of the main focal prop(s) with neutral brighter exposure (verify reels, seams, screws, UVs, zero sticker-flat fakes).
   - Shrunk thumbnail / grayscale value check (trace #1 brightest spot -> #2 secondary clue -> open exit/route).
4. **Lock lighting before post-FX**:
   - Keep **one primary light** motivated by the scene focal action (for example TV screen glow or single overhead table lamp).
   - Remove competing adjacent lamps and eliminate sharp unintended highlight blowouts across walls or TV/appliance casings.
   - Move strongly saturated secondary accents (for example a red valve next to a key screen) if they steal attention or merge with the focal silhouette.
   - Add VHS grain, softness, CRT, or fog ONLY after the clean render reads cleanly.
5. **Unity Play Mode parity**: after exporting to Unity, re-verify lighting, collisions, and materials in real Play Mode captures via [[Visual Fidelity and Reference Comparison]] and [[Asset Quality Rubric and Blind Critique]].

## References and Provenance

- Local workstation postmortem (`Cellars` v1 -> v2, Blender `5.3.1`, Cycles `1500x900`): local design/scene-QA lessons captured from owner critique (VHS `4/10`, Party Toon `1/10`, Realistic `5/10` -> rebuilt v2 scenes).
- Local style library profiles: `${UNITY_STYLE_LIBRARY:-$HOME/Documents/Codex/2026-12-29/new-chat/outputs/UnityStyleLibrary}/*/STYLE.md` (`01_Realistic_Parody` through `06_Block_Voxel`).
- Spatial-reasoning context papers cited during the local review (research context, not Unity specs):
  - *SpatialGrammar* (coordinate layout & constraint errors): https://arxiv.org/abs/2604.27555
  - *ViewSpatial-Bench* (spatial viewpoint shift difficulty): https://arxiv.org/abs/2505.21500
- Related guides: [[Visual Identity and Aesthetic Boards]], [[From Blockout to Production-Ready Assets]], [[Concept Art, Asset Sheets and Reference-Driven Modeling]], [[Blender Scene Setup Scale Axis and Pivots]], [[Visual Storytelling and Composition QA]], [[Multi-Genre Art Direction Profiles]].
