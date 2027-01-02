---
title: Multi-Genre Art Direction Profiles
tags: [genres, art-direction, profiles, psx, pbr, stylized, horror, scifi, fantasy, steam, pixel-art]
status: verified
---

<!-- tldr:start -->
- Treat these 6 genre profiles as starting reference archetypes rather than mutually exclusive buckets; rendering technique (PSX, PBR, stylized, voxel) and mood/genre (horror, cozy, action, tactical, sci-fi) are independent axes. Document any deliberate hybrid cleanly in the project Art Bible and validate cohesion with a same-camera, same-light benchmark shot.
- Keep comfortable 1P/3P metrics in Pillar 09 (`1.2-1.5 m W x 2.4 m H` doors, `2.5-3.5 m` corridors, `3.0-3.5 m` ceilings) as your navigation baseline, and treat narrow horror/realistic dimensions below (`1.0-1.2 m W x 2.1 m H`, `1.8-2.4 m` halls) strictly as deliberate genre overrides.
- Ground style choices in Steam readability and market data: visual coding teaches genre in a screenshot, restrained PSX beats unreadable crunch, and pixel art sits near `0/50` Top 50 wishlists unless paired with standout craft or hooks.
<!-- tldr:end -->

# Multi-Genre Art Direction Profiles

The same Blender-to-Unity engineering discipline produces completely different worlds depending on silhouette rules, value keys, texture density, and shader setup. Start from one primary archetype below and document any deliberate hybrid blends on a 1-page visual target sheet / Art Bible (validated with a same-camera + same-light comparison) so every asset reads as part of one world. Never mix columns ad hoc during scene assembly.

## 6-Genre Production Matrix (Starting Reference Archetypes)

| Dimension | PSX Horror / Narrative | Realistic Tactical / Urban Sim | Stylized Action / RPG | Cozy / Isometric Indie | Sci-Fi Hard-Surface | Dark Fantasy |
| --- | --- | --- | --- | --- | --- | --- |
| Primary Shape Language | Boxy, faceted, slight real recession | True-to-life proportions, bevelled wear | Chunky tapered forms, oversized key props | Rounded soft bevels, toy-like readable clusters | Panel-lined industrial chamfers, asymmetric silhouettes | Tall gothic verticals, jagged organic stone |
| Value Key | Low-key night (10-35% base, bright pools) for horror; high/mid-key daylight palette for bright PS1 platformers/adventures | Natural physical exposure (ACES / AgX) | Mid-high key, saturated accents | High-key warm daylight, gentle shadows | Dark structural steel + crisp high-contrast decals | Low-mid key, cold stone vs amber torchlight |
| Hero / Prop Tri Target | `400-1,800` / `30-300` | `15k-50k` / `1k-6k` | `2k-8k` / `200-1.5k` | `1.5k-6k` / `150-800` | `10k-35k` / `800-5k` | `10k-35k` / `500-4k` |
| Texture Method | 64-256 px flattened photo + Bayer dither | 1K-2K scanned/baked PBR + `_Mask`/`_MS` | Hand-painted/gradient atlas + soft AO | Clean pastel/albedo + micro noise roughness | Trim sheets + weighted normals + emissive strips | Sculpted stone bakes + moss/snow vertex blend |
| Shader Signature | Low-res HDR/SDR RT, vertex snap, controlled affine, wet puddle | URP `Lit`, BC7/BC5, APV, Box Reflection Probes | `Neutral` / `AgX` tonemap, crisp rim/toon ramp or matte PBR | Soft wrap shading, subtle tilt-shift/DOF | Deferred+/Forward+ emissive decals, anisotropic metal | Parallax stone/cobbles, height fog, flickering fire |
| Lighting Contrast | Night horror: 2200K sodium vs 5500K LED vs `#090e18` fog (daylight PS1: warm sun + pastel/blue distance haze) | Physical Kelvin matching real sky/sun | Warm sun key vs cool sky fill (2-3 tones) | Golden hour bounce, zero harsh blacks | Cyan/orange industrial signage vs matte bay shadows | Torch flicker (`2000K`) vs moonlight (`6500K`) |
| Audio Density | Minimal wind/rain bed, crisp 3D creaks & footsteps | Layered urban/foliage realism, distance LP filters | Punchy transient SFX, musical leitmotifs | Warm foley, birdsong, gentle acoustic beds | Servo hums, airlock pressure, crisp metal impacts | Heavy stone reverb, wind gusts, resonant horn/chant |
| Key Reference Check | [[Worked Build - PSX Rainy Urban Block]] | [[Worked Build - Semi-Realistic Urban Prop and Facade]] | [[Texel Density Trim Sheets and Modular Kits]] | [[Asset Budgets by Genre and Platform]] | [[Unity 6 URP PBR Channel Packing and Mask Maps]] | [[LODs Lightmaps and Reflection Probes in URP]] |

*Upfront-approved hybridization examples (never improvise mid-scene)*: Cozy Horror fuses Cozy lighting/proportions with PSX tension cues; PSX Dark Fantasy pairs low-res vertex-snapped textures with gothic vertical silhouettes; Stylized Tactical blends Realistic cover/sightline rules with mid-high-key chunky readability. See [[Blender Scene Assembly Style Harmonization and Spatial QA]].

## Camera UI and Level-Metrics Alignment by Genre

Visual art direction collapses if camera framing, UI layout, and spatial scale fight the art style.

**Cross-Pillar Canonical Metrics Rule**: [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]] defines the **comfortable 1P/3P navigation baseline** (`1.2-1.5 m W x 2.4 m H` 1P doors, `2.5-3.5 m` 1P corridors, `3.0-3.5 m` ceilings; larger for 3P). The tight PSX Horror and Realistic Tactical measurements in the table below are **deliberate claustrophobic horror / grounded realistic genre overrides** - never reuse tight `1.0-1.2 m` doors or `1.8-2.4 m` halls with wide third-person action cameras.

| Dimension | PSX Horror / Narrative (Tight Override) | Realistic Tactical / Urban Sim (1:1 Override) | Stylized Action / RPG | Cozy / Isometric Indie | Sci-Fi Hard-Surface | Dark Fantasy |
| --- | --- | --- | --- | --- | --- | --- |
| Camera Framing | First-person 60-75 deg FOV or fixed/tank angle; tight head-bob with motion toggle | First-person 75-90 deg FOV or tight over-shoulder TPS; damped recoil | Third-person 55-65 deg FOV; wide enemy telegraph visibility and soft lock-on | Orthographic or low-FOV (25-35 deg) elevated 3/4 view; clear occlusion fade | First-person or mid TPS 65-80 deg FOV; crisp reticle and horizon lock | Mid-far TPS 55-65 deg FOV; boss framing with vertical headroom |
| Level Metrics (Corridor / Door) | Override: narrow `1.8-2.4 m` halls, `1.0 m W x 2.1 m H` doors; tight claustrophobic sightlines | Override: real-world 1:1 (`1.0-1.2 m W x 2.1 m H` doors, `2.6-3.0 m` ceilings, real cover heights) | Exaggerated 1.5x scale (`3.5-5.0 m` combat lanes, `1.6-2.4 m` doors for dodge rolls) | Clean grid metrics (`1.0-2.0 m` tiles, generous path clearance for top-down click/stick) | Modular `2.0/4.0 m` bays, clear sightlines to bulkheads and airlocks | Monumental 2x vertical scale (`4-8 m` arches, wide arena sightlines) |
| UI and HUD Treatment | Minimal or diegetic HUD (inventory menu, flashlight/phone indicators); high-contrast serif/mono text (high-res canvas for subtitles) | Diegetic optics, ammo counters, restrained low-clutter tactical HUD (neutral monochrome or high-contrast coded accents matching setting) | Crisp floating health/stamina bars, radial cooldowns, chunky icon silhouettes | Warm rounded panels, high-legibility sans font, zero visual clutter | Clean vector UI Toolkit frames, subtle scanline toggle, clear status icons | Textured frame borders, minimal diegetic status bars, clear boss nameplates |
| Accessibility Priority | Brightness gamma slider, CRT/dither/motion-bob OFF toggles when retro FX exist, directional audio captions | Remappable controls, subtitle speaker tags, colorblind-safe tactical icons | High-contrast attack telegraphs, hitstop/screen-shake toggle, generous input buffer | Scalable UI text, one-handed/full gamepad focus nav, calm visual contrast | High-contrast reticle/UI `>= 4.5:1` ratio, reduced-flash toggle on sparks/lasers | Clear enemy silhouette rim light against dark stone, audio-visual parry cues |

Pair each genre profile with core design, camera, spatial metrics, and accessibility guides before blocking out levels:
- Core game loop and progression tuning: [[Core Loops Systems and Risk-Reward Tuning]]
- Comfortable 1P/3P greybox baseline, sightlines, and arena flow: [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]
- Camera rigs, blends, and collision handling: [[Cinemachine 3 Camera Architecture and 2x Migration]]
- Contrast ratios, captions, CRT/flash toggles, and Unity 6 Accessibility: [[Game Accessibility WCAG XAG and Unity Accessibility Module]]

## Visual Coding and Steam Genre-Reality Note

Strong art direction also communicates genre and market tier inside a tiny Steam grid thumbnail:
- **Instant visual coding (`визуальное кодирование`)**: Small tiles (`8x8`/`16x16`), dark backgrounds, and node maps let players identify roguelike/tactics/deckbuilder structure from a single screenshot without a tutorial (`jguUs7Uz1Ro`, `[01:05:01]`).
- **Restrained PSX readability**: On *KLETKA* (built in Unreal Engine, NOT Unity; `YhdpZ66Ijo4`, `[02:00:01]`), Oleg deliberately restrained Kirill from over-pixelating (`зашакалить`) textures so low-poly horror stayed funny, readable, and streamable. Always pair retro style with legible silhouettes and a CRT OFF toggle.
- **Empirical Steam pixel-art benchmark (Pasha Belchenko, `oDXWTMOVvZM`, `[01:00:02]`-`[01:15:01]`)**: In Pasha's 2025/2026 Steam snapshot, pixel art held `0 / 50` Top 50 Wishlists, `3 / 100` Top 100 Wishlists, `60 / 500` (`12%` exact - correcting the speaker's spoken "6%" slip) Top 500 Wishlists, `690 / 4,000` (`17%`) Top 4,000 Wishlists, and `31 / 1,000` top annual sellers. Pixel art is NOT banned, but competing in it requires extraordinary 20/10 craft (*REPLACED*, *Cast n Chill* 2.5D), concept inversion, or a standout hook/capsule. See [[Idea Validation Hooks and Rapid Prototyping]] and [[Steam Store Page Capsules Next Fest and Indie Marketing]].

## Cross-Genre Rule: Pick One Signature Imperfection

Every memorable look balances discipline with one deliberate stylization cue:
- PSX horror: `480x270` ordered dithering + wet puddle sodium streaks (with optional dither/CRT OFF toggle).
- Realistic PBR: accurate micro-roughness breakup on damp plinths and scratched bare metal edges.
- Stylized RPG: clean value gradient from darker lower feet to brighter upper shoulders/head.
- Sci-Fi hard-surface: consistent hazard stripe trim sheet + crisp panel gap normals with zero noisy grime spam.
- Dark fantasy: atmospheric distance height fog separating gothic spires into 3 distinct silhouettes.

## Common Mistakes

- Combining PSX low-res `Point` textures with ultra-smooth 40,000-tri bevelled props in the same frame (uncanny style clash unless intentionally satirical).
- Copying realistic dirt noise density onto stylized low-poly meshes: makes clean readable silhouettes look muddy and noisy.
- Skipping audio mood alignment (for example, using arcade UI pops inside a bleak rainy night thriller).
- Building tight `1.0-1.2 m` realistic/horror override corridors for a fast third-person dodge-roll action camera: forces constant camera wall-clipping and breaks combat readability.
- Designing stylized HUD text with low-contrast decorative fonts that fail `4.5:1` legibility or break at 720p handheld resolution.
- Over-pixelating PSX scenes or forcing CRT shaders with zero OFF toggle, hurting comfort and Steam screenshot CTR.

## Checklist

- [ ] Starting genre archetype (or deliberate hybrid combination) documented on a 1-page visual target sheet / Style Bible.
- [ ] Value key, palette contrast, and texture method locked across all contributors.
- [ ] Camera FOV, corridor/door metrics (Pillar 09 comfortable baseline vs deliberate tight horror/realistic override), and HUD treatment matched.
- [ ] Accessibility toggles (contrast, high-res subtitles, CRT/dither/motion/shake reduction) planned upfront.
- [ ] One deliberate signature visual cue defined instead of stacking random post-processing effects.
- [ ] Audio mood and reverb space matched to the genre profile.

## Verified Primary References

- Unity 6.7 LTS Release Notes (URP AgX tone mapping, SSR, Surface Cache GI): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6 Performance Optimization for Console and PC Ebook: https://unity.com/resources/console-pc-game-performance-optimization-unity-6
- Unity 6 Performance Optimization for Mobile, XR, and Web Ebook: https://unity.com/resources/mobile-xr-web-game-performance-optimization-unity-6
- Xkoster, Pasha, Yaroslav, Danya (2025-2026), *11 разработчиков прислали свои идеи* (Steam pixel-art wishlist/seller snapshot; `60/500 = 12%` corrected): https://youtu.be/oDXWTMOVvZM (`[01:00:02]`-`[01:15:01]`)
- Xkoster & guests (2026), *Стрим про роуглайки №133* (visual coding in screenshots): https://youtu.be/jguUs7Uz1Ro (`[01:05:01]`)
- Xkoster, Oleg & Kirill (2025), *Интервью с разработчиками игры КЛЕТЬ* (restrained PSX readability; Unreal Engine context): https://youtu.be/YhdpZ66Ijo4 (`[02:00:01]`)
