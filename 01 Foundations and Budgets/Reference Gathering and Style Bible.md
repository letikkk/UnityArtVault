---
title: Reference Gathering and Style Bible
tags: [references, art-direction, concept, textures, workflow]
status: verified
---

<!-- tldr:start -->
- Separate geometry truth (blueprints, footprints, measurements) from mood truth (lighting, fog, color key) and surface truth (orthogonal photos).
- Never pull watermarks, news banners, or halftone dot-grid overlays into texture atlases; mark photos as silhouette-only when dirty.
- Lock a 3-value palette (dark floor, mid anchor, bright focal accent) and one hero light temperature contrast before modeling.
- Validate every asset concept with a 1-second silhouette readability test at actual gameplay distance.
<!-- tldr:end -->

Related local workflow: [[Visual Research and Reference Gathering]].

# Reference Gathering and Style Bible

Great assets rarely come from guessing out of thin air. Separate your references by job so conflicting sources never fight each other during modeling and texturing.

## The Three Reference Buckets

| Bucket | Examples | What It Controls | What It Must Not Override |
| --- | --- | --- | --- |
| Geometry Truth | Floor plans, CAD/OSM footprints, elevation tables, real dimensions | Proportions, door heights (`2.4 m` comfortable 1P baseline; `2.0-2.1 m` horror/1:1 override per [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]), stair riser/tread (0.17 / 0.28 m), curb height (0.15 m) | Lighting mood or weathered grime |
| Surface Truth | Orthogonal overcast photos, PBR scans, close-up material shots | Brick rhythm, mortar thickness, rust streaks, paint peeling, moss height above ground | Camera perspective or street layout |
| Mood Truth | Concept art, film stills, graded screenshots | Fog density, color key, warm-vs-cool contrast, window glow ratio, wet reflection intensity | Exact prop placement or building footprint |

## Photo Hygiene Before Texture Projection

1. Deduplicate near-identical views and keep only the highest-resolution clean copy for projection.
2. Inspect every edge and center for broadcast logos, timestamps, watermarks, cars parked in front of doors, or halftone print overlays.
3. Tag each photo explicitly in a table: `CLEAN_ATLAS`, `CROP_REQUIRED`, or `SILHOUETTE_ONLY`.
4. Verify license and usage rights before shipping photo-derived textures in a commercial build. Use verified CC0/licensed sources or rebuild clean original textures when rights are unclear.

## One-Page Style Bible Template

Copy this into every new game project or biome folder:

```markdown
# Style Bible - <Biome / Project>
- Art mode: PSX retro / Stylized / Semi-realistic PBR / Realistic
- Scale standard: 1 Unity unit = 1 meter (comfortable 1P baseline: doorway 2.4 m H x 1.2-1.5 m W; tight 1P horror / 1:1 override only: 2.1 m H x 1.0-1.2 m W)
- Value key: <Low-key night | Mid-key daylight | High-key stylized - match locked Style ID>
- Color scheme: <Neutral base + motivated key/fill from locked Style ID; urban-night-only example: #090e18 fog vs 2200K #ff9633 sodium - do NOT copy sodium by habit into interiors or UI>
- Surface finish: Wet asphalt roughness 0.15 in puddles / 0.62 damp; stucco 0.85-0.92
- Edge treatment: Faceted hard edges + baked AO vertex colors | Chamfered 2-4 cm bevels
- Forbidden items: Pure #000000 albedo, pure #ffffff diffuse (plus optional project-specific rules, e.g., for grounded horror: neon fog, procedural audio synth; keep neon fog for synthwave/sci-fi and synth audio for chiptune/retro if project allows)
```

## Worked Example: Post-Soviet Rainy Night Facade Study

- Geometry truth: 5-story panel block (3.0 m floor-to-floor, 15.0 m wall height), protruding loggia bays (+0.9 m), recessed entrance porch (-1.2 m).
- Surface truth: cropped overcast panel wall showing moss/dampness in the bottom 0.0-0.8 m plinth; daylight sun shadows flattened before downscaling.
- Mood truth: 5-8% warm interior lit windows (`#ffbe6b`), sodium streetlamps (`2200K`, `#ff9633`), cold wet indigo sky fill (`#0d1526`).
- Result: authentic scale and readable wet silhouettes instead of flat generic gray boxes.

## Visual Cohesion, 3-Second Readability, and Anti-AI-Slop Discipline

Indie field data from Xkoster's curated Russian game-dev synthesis (151 harvested Russian transcripts (497,395 words: 7/7 main Videos, 22/25 curated Streams, and 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions)) highlights three style-bible rules that decide whether players click or bounce:

- **3-second visual eye test**: Players decide whether to click or skip within the first 3 seconds (Xkoster & Pavel, https://youtu.be/z_mz3VvpIsg `[00:15:01]`). Visuals rank second only to price in buyer decisions (https://youtu.be/Qn0rv2aRiXM `[01:10:00]`), and cohesion beats raw polycount (*Tunic*, *Crow Country*, *Voin*).
- **Perceived AI slop equals real slop**: Raw AI key art, over-saturated "neuro-covers" (`нейрообложки`), melting upscales, and unedited stock or AI UI trigger instant player distrust (Xkoster, https://youtu.be/xJ_qPsMG8r4; publishers stream, https://youtu.be/i4DFelpBalk `[02:45:01]`; Q&A, https://youtu.be/wH87aodZl9A `[00:30:02]`). If referencing AI for rough proportions on paper sketches, redraw manually so zero raw AI look ships (https://youtu.be/w2q_gHAG4o8 `[00:25:00]`). See [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]].
- **Store-asset cohesion rule**: Reusing Unity, itch.io, or Sketchfab asset packs is viable in 2026 (*Guns and Goblins*, *KLETKA*) ONLY when unified under one palette, texel density, shader model, and lighting tier. Avoid the "Mr. Bill" screenshot failure mode seen in live reviews (https://youtu.be/h1xl0lxzE4s `[01:35:01]`): mixing modern fences + village buckets + magic plants + mismatched store signs, dirty SSAO halos on planks/nails, floating sprites without contact shadows, smoke escaping barrel bounds, and zero clear focal point. Audit finished shots with [[Asset Quality Rubric and Blind Critique]].

## Common Mistakes

- Sampling a bright sunny photo directly into albedo: harsh sun shadows bake onto north-facing night walls and fight dynamic lights.
- Using concept art for exact map layout: perspective exaggeration breaks collision widths and player navigation.
- Using pure `#000000` black or `#ffffff` white in PBR albedo: kills specular contrast and breaks URP lighting energy conservation. Match Unity's dielectric albedo chart bounds (`50-243` sRGB / `~0.03-0.90` linear): keep charcoal at `#323232-#383838` (`50-56` sRGB / `0.032-0.040` linear), white plaster `<= #dadada` (`218` sRGB / `0.70` linear), and fresh snow `<= #f3f3f3` (`243` sRGB / `0.90` linear).
- Skipping the `SILHOUETTE_ONLY` tag on dirty photos, causing watermarks or diagonal halftone dots to show up inside tiled walls.

## Checklist

- [ ] Geometry, surface, and mood references separated and tagged.
- [ ] Dirty photos flagged `CROP_REQUIRED` or `SILHOUETTE_ONLY`.
- [ ] Third-party asset/photo licenses verified and logged.
- [ ] 3-value palette, light temperature contrast, and project-scoped forbidden list recorded.
- [ ] Real-world human scale metrics locked (1.7-1.8 m eye height; 2.4 m comfortable 1P doorway baseline or documented 2.1 m tight horror/1:1 override).
- [ ] Key screenshots pass a 3-second focal-point check with unified palette/detail tier and zero raw AI-slop tells.

## Verified Primary References

- Unity PBR Material Charts (dielectric/metal calibration): https://docs.unity3d.com/Manual/StandardShaderMaterialCharts.html
- IEC 61966-2-1 (sRGB to linear color-space transfer function reference): https://www.color.org/chardata/rgb/srgb.xalter
- Xkoster - Visual eye test & storefront promotion (`z_mz3VvpIsg`, `Qn0rv2aRiXM`): https://youtu.be/z_mz3VvpIsg and https://youtu.be/Qn0rv2aRiXM
- Xkoster - AI perception, style cohesion, and visual roast (`xJ_qPsMG8r4`, `w2q_gHAG4o8`, `i4DFelpBalk`, `h1xl0lxzE4s`, `wH87aodZl9A`): https://youtu.be/xJ_qPsMG8r4 , https://youtu.be/w2q_gHAG4o8 , https://youtu.be/i4DFelpBalk , https://youtu.be/h1xl0lxzE4s , and https://youtu.be/wH87aodZl9A

**Related production guides** · [[Visual Identity and Aesthetic Boards]] · [[Color Psychology and Palette Design]]
