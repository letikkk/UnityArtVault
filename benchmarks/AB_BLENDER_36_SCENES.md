# 36-Scene Visual A/B Comparison: Without UnityArtVault vs With UnityArtVault

Date: 2026-12-29

All 36 scenes (3 environments x 6 styles x 2 arms) are shown side by side below with no AI scores, rankings, or verdicts so you can judge the renders directly by eye.

- Left image in every pair: **Without UnityArtVault** (isolated standalone Blender agent)
- Right image in every pair: **With UnityArtVault** (same model using UnityArtVault playbooks, search router, and style rules)

## Setup

- Engine: Blender 5.3.1, `BLENDER_EEVEE`
- Native render resolution: `1920x1080` (`100%`), `taa_render_samples=32`, `shadow_pool_size='1024'`, max 3 shadow-casting lights
- Model: identical execution model for both arms
- Prompts: identical scene brief and style brief per pair
- Build budget: max 1 build + render, 1 visual inspection, max 1 fix + re-render (2 passes per scene)
- Post-FX: `03_vhs_domestic` and `04_psx` saved a clean `1920x1080` pre-FX render before applying subtle style post-FX to the final output
- Automated isolation audit: `0` Vault/StyleLibrary references in the standalone arm scripts, `0` copied legacy scripts in the UnityArtVault arm scripts, `36/36` valid `1920x1080` renders

## Shared Scene Briefs

- **01. Basement Cellar**: interior basement (approx `6.5 m x 7.5 m x 3.2 m`) with stone/concrete walls, wainscot/baseboard, wooden stairs ascending into a real ceiling stairwell opening, recessed framed door opening into dark corridor depth, overhead pipes with elbows/flanges/valve wheel, ceiling-anchored hanging lamp with glowing bulb, and workbench/props cleanly grounded. No signage text or characters.
- **02. Rural Field with Barn**: exterior field-by-barn on broad terrain (at least `100 m x 100 m`) with weathered barn, covered porch, sunk posts with knee braces, flush ridge cap, roof-anchored hanging lamp, recessed ajar door, porch workbench and farm props, dirt path, post-and-rail fence with clear gate, dense multi-tier grass and trees, and layered horizon ridges. No signage text or characters.
- **03. Abandoned Workshop**: interior repair workshop (approx `7.0 m x 6.5 m x 3.4 m`) with weathered walls, baseboard, tall industrial window with exterior light shaft, recessed framed doorway with dark corridor depth, workbench with vise/tools/clutter/lamp, stocked multi-shelf industrial rack, exposed overhead conduits, ceiling-anchored shop lamp, and grounded stool/crate/drum/oil-can cluster. No signage text or characters.

## Shared Style Briefs

- **01. Realistic**: physically grounded PBR indie look, multi-layer roughness/normal variation, moody twilight/cinematic key vs warm tungsten lamp cones, dark contact shadows, weathered wood/stone/metal/concrete.
- **02. Party Toon**: matte flat-shaded stylized low-poly look inspired by How to Fish (Dazed Games) / Lucky Bait Casino, high roughness (`0.88-0.96`), low specular (`0.08-0.14`), zero plastic gloss, zero black outlines, warm balanced bounce without blown-out white tabletops.
- **03. VHS Domestic**: late-1980s/1990s domestic VHS camcorder horror look, deep violet-indigo ambience, warm sodium/tungsten pools vs cool cyan CRT/radio spill, recognizable analog props, tasteful VHS scanlines/chroma-fringe/grain over a clean pre-FX base.
- **04. PSX / Retro Low-Poly**: blocky low-poly geometry with chunky `64-256 px` Closest/nearest-neighbor textures, olive-grey or slate dusk fog, readable warm practical bulb pool, subtle `480x270` ordered Bayer 4x4 upscale back to `1920x1080`.
- **05. Cozy Low-Poly**: unified flat-shaded faceted painterly low-poly look across every object, golden-hour amber sunlight/lantern glow vs cool soft teal shadow fill, honey timber/teal/terracotta/cream palette.
- **06. Block Voxel**: uniform stepped-voxel diorama (`0.0625 m` pitch) across architecture, furniture, props, terrain, foliage, and distant ridges, stocked racks/shelves with matching voxel items, warm plank-course wood tones, crisp three-value face lighting, zero coplanar z-fighting.

## 01. Basement Cellar

### Realistic
![Basement Cellar - Realistic](images/01_cellar__01_realistic.jpg)

### Party Toon
![Basement Cellar - Party Toon](images/01_cellar__02_party_toon.jpg)

### VHS Domestic
![Basement Cellar - VHS Domestic](images/01_cellar__03_vhs_domestic.jpg)

### PSX / Retro Low-Poly
![Basement Cellar - PSX / Retro Low-Poly](images/01_cellar__04_psx.jpg)

### Cozy Low-Poly
![Basement Cellar - Cozy Low-Poly](images/01_cellar__05_cozy_lowpoly.jpg)

### Block Voxel
![Basement Cellar - Block Voxel](images/01_cellar__06_block_voxel.jpg)

## 02. Rural Field with Barn

### Realistic
![Rural Field with Barn - Realistic](images/02_field_barn__01_realistic.jpg)

### Party Toon
![Rural Field with Barn - Party Toon](images/02_field_barn__02_party_toon.jpg)

### VHS Domestic
![Rural Field with Barn - VHS Domestic](images/02_field_barn__03_vhs_domestic.jpg)

### PSX / Retro Low-Poly
![Rural Field with Barn - PSX / Retro Low-Poly](images/02_field_barn__04_psx.jpg)

### Cozy Low-Poly
![Rural Field with Barn - Cozy Low-Poly](images/02_field_barn__05_cozy_lowpoly.jpg)

### Block Voxel
![Rural Field with Barn - Block Voxel](images/02_field_barn__06_block_voxel.jpg)

## 03. Abandoned Workshop

### Realistic
![Abandoned Workshop - Realistic](images/03_workshop__01_realistic.jpg)

### Party Toon
![Abandoned Workshop - Party Toon](images/03_workshop__02_party_toon.jpg)

### VHS Domestic
![Abandoned Workshop - VHS Domestic](images/03_workshop__03_vhs_domestic.jpg)

### PSX / Retro Low-Poly
![Abandoned Workshop - PSX / Retro Low-Poly](images/03_workshop__04_psx.jpg)

### Cozy Low-Poly
![Abandoned Workshop - Cozy Low-Poly](images/03_workshop__05_cozy_lowpoly.jpg)

### Block Voxel
![Abandoned Workshop - Block Voxel](images/03_workshop__06_block_voxel.jpg)

## Notes on Assets

Flattened comparison JPEGs (`1928x596`, `NEAREST` 2x downscale for `04_psx`, `LANCZOS` for the other styles) are stored under `benchmarks/images/`. Raw `.blend` project files and third-party source asset packs (such as ZaddyFi Biomes) are not committed or redistributed in this repository.
