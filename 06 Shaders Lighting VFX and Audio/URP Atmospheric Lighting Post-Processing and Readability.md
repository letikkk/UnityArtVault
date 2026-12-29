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

| Setting | PSX Rainy Night Horror | Realistic PBR Interior/Night | Stylized Daylight Action |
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
