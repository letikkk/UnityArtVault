---
title: URP Atmospheric Lighting Post-Processing and Readability
tags: [lighting, post-processing, urp, readability, horror, tonemapping, unity6]
status: verified
---

<!-- tldr:start -->
- Pair Tonemapping (`AgX` in Unity 6.7 LTS matching Blender 5.x highlight roll-off, `ACES` for cinematic PBR, or `Neutral` for faithful stylized albedo; plus `Fixed Exposure` in 6.7 LTS) with **`HDR = ON` on the URP Asset** and restrained Bloom (`Threshold >= 1.0`, `Intensity 0.15-0.35`) so only real emissives glow.
- Never ship a "pitch black" horror corridor - keep a dark-indigo ambient floor plus focal warm/cool landmarks so players always read doors, stairs, and exits within 2 seconds.
- Use complementary warm-vs-cool contrast (2200K sodium vs indigo fog; warm tungsten vs cyan CRT/phone glow) to guide player sightlines without intrusive HUD arrows.
- Validate lighting at native game gamma/brightness inside Play Mode with the Frame Debugger and on a standard uncalibrated monitor.
<!-- tldr:end -->

# URP Atmospheric Lighting Post-Processing and Readability

Moody lighting fails most often at the extremes: muddy uniform fog with zero contrast, or pitch-black levels where players bump blindly into walls. Use Volume profiles deliberately per biome and time of day.

## Genre Lighting & Post-Processing Cheat Sheet (Unity 6 URP Volume)

| Setting | Dark / Moody Night (e.g., PSX Horror) | Realistic PBR (Interior / Night) | Stylized Daylight Action |
| --- | --- | --- | --- |
| Tonemapping (requires `HDR = ON`) | None / Custom 5-6 bit Bayer (or `AgX`/`ACES` before quantize) | `AgX` (6.7 LTS, matches Blender 5.x) or `ACES` | `Neutral` (preserves exact painted hues) or `AgX` |
| Exposure | `Post Exposure 0.0` to `+0.3` (or `Fixed Exposure` in 6.7 LTS) | `0.0` to `+0.5` (or `Fixed Exposure`) | `0.0` |
| Bloom Threshold (requires `HDR = ON`) | `1.1 - 1.4` | `1.0 - 1.2` | `1.2 - 1.5` |
| Bloom Intensity | `0.15 - 0.30` (subtle lamp halo) | `0.20 - 0.40` | `0.10 - 0.25` |
| Vignette Intensity | `0.25 - 0.38` | `0.18 - 0.28` | `0.0 - 0.15` |
| Film Grain | Off if Bayer dithering is ON | `0.10 - 0.22` (Thin/Medium) | Off |
| Color Contrast | `+8` to `+15` | `+5` to `+12` | `+5` to `+10` |
| SSAO | Off (use baked vertex color AO!) | `Intensity 0.35-0.65`, `Radius 0.3-0.5` | Optional subtle (`0.25`) |

## Three-Point Navigation Readability Rule for Dark Levels

Every playable dark corridor or outdoor street should maintain three readable value tiers in a grayscale screenshot:
1. **Background Fog / Void (5-15% luminance)**: sky, far alleys, distant shells fading into `#090e18`.
2. **Walkable Ground & Silhouette Edges (15-40% luminance)**: wet sidewalk, curb edge, rim-lit parapet separating walkable route from blockers.
3. **Focal Landmarks & Interactables (65-100% luminance)**: doorway bulb, amber hazard beacon, illuminated shop sign, glowing blue pharmacy cross, NPC silhouette under streetlamp.

Test by converting a gameplay screenshot to pure grayscale. If you cannot instantly trace where to walk next without HUD arrows, push focal pool contrast higher or lighten wet curb rims!

## Using Color Temperature for Storytelling

- **Safe / Familiar Spaces**: warm tungsten (`2700-3200K`, `#ffcb85`) pools over cozy textures, steady non-flickering light.
- **Transitional Urban Streets**: alternating `5500K` cool LED (`#c9ddff`) near modern blocks and `2200K` sodium orange (`#ff9633`) along older alleys.
- **Threat / Climax**: flickering single bulb (`#ffb85c`, subtle irregular pulse instead of robotic sine), unlit windows, narrow sightline surrounded by cold deep shadows.
- **Interactables / Diegetic Signals**: cyan/blue LED (`#4fa8ff`) on crosswalk countdowns, pharmacies, or smartphone screens breaks sharply against warm sodium streets.

## Key-to-Fill Stop Ratios and Ratio-Before-Exposure

Cinematography defines lighting ratio with the ASC formula `(key + fill) : fill` (fill normalized to `1`), where each photographic stop doubles or halves light energy ([StudioBinder](https://www.studiobinder.com/blog/lighting-ratios/), [Sekonic](https://sekonic.com/classroom/lighting-ratios-for-small-flash-photography/)).

| Lighting Ratio | Stop Difference | Mood / Target Use |
| --- | --- | --- |
| `1:1` | `0 stops` | Flat uniform light. Avoid for general scenes because it kills depth cues. |
| `2:1` | `1 stop` | Open, soft, bright stylized daylight or cozy tone. |
| `4:1` | `2 stops` | Standard dramatic baseline with clear form shadows and readable fill. |
| `8:1` | `3 stops` | High-contrast moody, low-key, noir, or tense interior staging. |
| `10:1+` | `> 3.3 stops` | Foreboding horror and heavy silhouette framing. |

- Set direct-to-indirect ratios **before** adjusting global exposure so contrast stays intact ([Experience Points - Legends of Lighting Art](https://www.exp-points.com/asking-the-legends-of-lighting-art)). Blender exposure follows exact stop math: `output_value = render_value * 2^(exposure)` ([Blender 4.5 Manual](https://docs.blender.org/manual/en/4.5/render/color_management.html)).
- Never leave multiple lights at equal intensity. Place the dominant key `1 to 3 stops` above ambient fill, and lift focal objectives or doorways roughly `+2 EV` above surrounding ambient ([Chris Brejon Ch. 6](https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/)).
- Alternate bright and dark pools along routes and frame darker foreground planes against brighter mid/background planes for depth. Stage interactables light-on-dark or dark-on-light ([CG Foundry](https://cgfoundryart.com/guides/game-lighting-fundamentals)).

## Motivated Light Hierarchy and 3-Layer Dark Doorway Depth

- Keep **clear focal lighting hierarchy** leading gaze (`playbooks/03-art-direction-and-styles.md`). For dark/moody interiors, one dominant motivated primary light works best; daylight exteriors use directional sun + sky hemisphere (`2:1`-`4:1`), and multi-zone sci-fi/arcade/stylized hubs may use distinct local pools as long as each sightline preserves clear luminance priority rather than flat equal-brightness wash. Additional localized sculpting lights, bounce fills, gobos, and reflectors (Boon Cotter, Naughty Dog; [Experience Points](https://www.exp-points.com/asking-the-legends-of-lighting-art)) stay strictly **subordinate** (`1-3 stops` dimmer, tight radius, `Cast Shadows = OFF`) so they lift dead corners without competing against the focal light (`W01`, `W03` in [[Blender Scene Benchmarks and Visual Decisions]]) or erasing contact shadows.
- Pair visible practical fixtures with inverse-square falloff (`I ~ 1 / d^2`) and cast bold macro shadow shapes with window frames, grates, or gobos ([CG Foundry](https://cgfoundryart.com/guides/game-lighting-fundamentals)). Over-lighting every fixture and oversized light radii are the #1 junior mistake.
- **3-layer dark doorway depth recipe** (aligned with `B02`, `W01`, `W06` in [[Blender Scene Benchmarks and Visual Decisions]]):
  1. Place a subtle motivated "light around a corner" grazing the inner jamb, door edge thickness, or floor continuation inside the threshold.
  2. Keep the immediate mid-interior dark for tension, framed by warm-vs-cool contrast against the outer wall.
  3. Add a dim secondary cue deeper in the corridor (exit glow, faint skylight sliver, or specular floor glint) so openings read as real 3D volumes instead of flat `#000000` rectangles.
- In free-camera games, avoid rigid static three-point lighting; tie directional key/rim staging to room geometry, sightlines, and thresholds ([Robert Yang, GDC 2018](https://www.blog.radiator.debacle.us/2018/03/gdc-2018-how-to-light-level-slides-and.html)). For stylized silhouettes, Valve applies Fresnel rim `(1 - (n dot v))^4 * (n dot u)` and warm-to-cool terminator hue shifts rather than decaying to muddy gray ([Valve GDC 2008 TF2 PDF](https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf)); in realistic PBR, shadow tint emerges physically from sky/ambient and bounce albedo. On wet dark surfaces where wide lamp cones cause harsh glare, decouple or hand-tune specular response ([Experience Points](https://www.exp-points.com/asking-the-legends-of-lighting-art)).

## PBR Albedo Bounds, AgX, Diagnostic False Color, and URP Limits

Use the dielectric `50-243 sRGB` range, the exceptional `30 sRGB` dark-material floor and a project Bloom target such as `Threshold >= 1.1` in a look-dev or shader validation contract. Specify the material class, exposure and test capture there. In a creative brief, describe what the player's eye can distinguish, such as a lit indicator still legible beside a window at noon.

For a dark-interior URP Lit indicator, keep the housing's reflected pigment in `_BaseColor`. Author an emission-enabled material variant (`_EMISSION`) and cache `Shader.PropertyToID("_EmissionColor")` for its HDR emission color, declared `[HDR] _EmissionColor` in the shader. Vary that color on the intended lamp renderer or material instance. Check the lens with Bloom disabled and external scene lighting switched off. Adjacent walls need separate lighting or an appropriate GI solution if the fixture should illuminate them. [Unity URP Lit shader source](https://raw.githubusercontent.com/Unity-Technologies/Graphics/master/Packages/com.unity.render-pipelines.universal/Shaders/Lit.shader) and [Unity URP Lit reference](https://docs.unity.com/en-us/engine/6000.0/manual/materials-and-shaders/built-in/shaders-in-universalrp/reference/lit-shader)

- **Albedo reflectance floors and ceilings**: Dielectrics `50-243 sRGB` safe default (`30 sRGB` hard technical floor for charcoal/soot; `240-243 sRGB` ceiling), Metals `186-255 sRGB` F0 ([Unity Material Validator](https://docs.unity3d.com/2022.2/Documentation/Manual/MaterialValidator.html), [Chris Brejon](https://chrisbrejon.com/articles/albedo-and-pointers-gamut/), [Racoon Artworks](https://www.racoon-artworks.de/blog_PBRfromrulestomeasurements.php)). Keep `metallic = 1.0` strictly on bare metal, constrain saturation within Pointer's Gamut, and keep architectural shells calmer/lower-saturation than focal props ([Frozenbyte Level Art Wiki](https://wiki.frozenbyte.com/index.php/Level_Art:_Color_and_Lighting)).
- **AgX calibration**: Blender AgX offers `16.5 stops` of dynamic range and Unity 6.7 URP native AgX exposes `Contrast` (`0.5-3`, default `1.193`) and `Mid Gray` (`0.1-0.3`, default `0.18`). Never push PBR albedos past ceilings to compensate for dim AgX midtones; adjust light energy, exposure, or contrast Look presets, and never hard-clamp linear renders prior to display transform ([Chris Brejon Ch. 9](https://chrisbrejon.com/cg-cinematography/chapter-9-compositing/)). Disable grading and post-FX except exposure while auditing base lighting.
- **Blender False Color bands (diagnostic only)** ([Blender 4.5 Manual](https://docs.blender.org/manual/en/4.5/render/color_management.html)):

| Band / Color | Linear Luminance | Meaning |
| --- | --- | --- |
| Low Clip (black) | Below range | Crushed darks (verify if a gameplay/path detail vanished) |
| Blue / Blue-Cyan | `0.0001% - 0.5%` | Deep shadow troughs |
| Cyan / Green-Cyan | `0.5% - 16%` | Readable darks and shadow fill |
| Gray | `16% - 22%` | `18%` middle gray anchor (`0.18` linear) |
| Green-Yellow / Yellow | `22% - 55%` | Key-lit midtones and focal surfaces |
| Orange / Red | `55% - 97%` | Bright highlights and specular accents |
| High Clip (white) | Above range | Reserve strictly for emissives and tiny specular glints |

  Treat False Color and shadow pixel counts strictly as **diagnostic cues**, never universal hard-fail thresholds across styles: first identify which gameplay element or path disappeared (`B01`, `B04`, `C04` in [[Blender Scene Benchmarks and Visual Decisions]]), and never equalize histograms across dark horror and bright stylized scenes.
- **Unity 6 URP light and shadow atlas limits**: Forward supports max `9` lights per object (`1` Main Directional + `8` Additional) and `256` Desktop / `32` Mobile Additional Lights per camera ([Unity 6.2 URP Light Limits](https://docs.unity3d.com/6000.2/Documentation/Manual/urp/lighting/light-limits-in-urp.html)). Forward+ and Deferred remove the per-object limit via tiled culling; the Additional Lights Shadow Atlas packs up to `16` shadow maps (resolution tiers `>= 128`, power-of-two) ([Unity 6.2 URP Asset Manual](https://docs.unity3d.com/6000.2/Documentation/Manual/urp/universalrp-asset.html)). Keep `Cast Shadows = OFF` on bounce/fill lights.

## Common Mistakes

- Dropping Bloom Threshold below `0.8`: turns every white painted wall, paper sign, and fog gradient into blinding radioactive haze.
- Stacking heavy Chromatic Aberration + Motion Blur + Lens Distortion + Film Grain simultaneously: triggers headaches and hides fine art work. Use at most one signature subtle effect (for example, Bayer dithering OR fine grain).
- Placing lights with `Range` too huge and `Intensity` too low: washes out the entire street evenly and destroys moody dark pockets between pools.
- Letting `Baked` + `Realtime` ambient stack accidentally, turning night scenes bright gray. Check `Environment Lighting -> Intensity Multiplier`.

## Checklist

- [ ] Official Unity skill `urp-postprocessing` checked (note: `urp-postprocessing/references/effect-reference.md` currently lists pre-6.7 `TonemappingMode` values `None`/`Neutral`/`ACES`; verify 6.7 `AgX`, `Fixed Exposure`, and `Surface Cache Global Illumination` overrides against installed URP 17.x docs).
- [ ] `UniversalRenderPipeline.asset.supportsHDR == true` (`HDR = ON`, plus HDR `R16G16B16A16_SFloat` RenderTexture for low-res PSX camera targets) verified whenever using Tonemapping or `Bloom Threshold >= 1.0`.
- [ ] Grayscale screenshot clearly separates background, walkable floor, and focal doorway.
- [ ] Bloom Threshold >= `1.0` so non-emissive surfaces never glow.
- [ ] Only one crisp grain/dither signature pass active at a time.
- [ ] Light temperatures guide player sightlines intentionally between zones.

## Verified Primary References

- Unity 6.7 LTS Release Notes (`AgX` Tonemapping, `Fixed Exposure`, SSR): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6.7 LTS Manual - URP Post-Processing and Tonemapping (HDR requirement): https://docs.unity3d.com/6000.7/Documentation/Manual/urp/post-processing-in-urp.html
- Unity 6.7 LTS Manual - URP Bloom Override: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/post-processing-bloom.html
- Unity 6.7 LTS URP Tonemapping (AgX): https://docs.unity.com/en-us/engine/6000.7/manual/post-processing-and-full-screen-effects/urp/effect-list/tonemapping
- Unity 6.2 URP Light Limits & Asset Manual: https://docs.unity3d.com/6000.2/Documentation/Manual/urp/lighting/light-limits-in-urp.html | https://docs.unity3d.com/6000.2/Documentation/Manual/urp/universalrp-asset.html
- Unity Material Validator (PBR Albedo Bounds): https://docs.unity3d.com/2022.2/Documentation/Manual/MaterialValidator.html
- Blender 4.5 Manual (Color Management / AgX / False Color): https://docs.blender.org/manual/en/4.5/render/color_management.html
- Experience Points (Legends of Lighting Art / Boon Cotter): https://www.exp-points.com/asking-the-legends-of-lighting-art
- Chris Brejon CG Cinematography (Ch. 6, Ch. 9, Pointer's Gamut): https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/ | https://chrisbrejon.com/articles/albedo-and-pointers-gamut/
- CG Foundry (Game Lighting Fundamentals): https://cgfoundryart.com/guides/game-lighting-fundamentals
- Robert Yang (GDC 2018 - How to Light a Level): https://www.blog.radiator.debacle.us/2018/03/gdc-2018-how-to-light-level-slides-and.html
- Valve GDC 2008 TF2 Stylized Shading PDF: https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf
- StudioBinder / Sekonic Lighting Ratios: https://www.studiobinder.com/blog/lighting-ratios/ | https://sekonic.com/classroom/lighting-ratios-for-small-flash-photography/
- Related Vault guides: [[Blender Scene Benchmarks and Visual Decisions]], [[Environment Set Dressing Cluttering and Relational Scene Layout]], [[Color Psychology and Palette Design]].
