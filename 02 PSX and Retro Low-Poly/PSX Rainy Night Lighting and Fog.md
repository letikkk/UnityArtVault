---
title: PSX Rainy Night Lighting and Fog
tags: [psx, lighting, fog, urp, post-processing, horror, atmosphere]
status: verified
---

<!-- tldr:start -->
- Render into a low-res RenderTexture (480x270 for 16:9 or 320x240 for 4:3) with Point filter, AA Off, and 24-bit depth, displayed via a RawImage.
- Apply 5-bit (32 levels) or 6-bit (64 levels) RGB quantization with a Bayer 4x4 matrix so fog fades with smooth retro banding instead of mud.
- *Rainy Night Atmospheric Profile*: Tune Exp2 fog (`#090e18`, density ~0.045) to soften silhouettes at 10 m and reach full opacity by 45-60 m, then set Camera Far Clip to 75 m. For bright/daylight PS1 scenes, swap fog and sky to matching daylight blue/pastel haze with a warm sun key.
- Drive spatial storytelling with intentional light temperature contrast (night urban example: 5500K cool LED vs 2200K warm sodium vs single flickering tungsten door bulb, plus 5-8% lit apartment windows).
<!-- tldr:end -->

# PSX Rainy Night Lighting and Fog

> **Scope**: This note covers the **Rainy Night Urban / Horror** atmospheric profile inside Pillar 02. The technical pipeline below (low-res `RenderTexture`, Bayer dithering, skybox-matched fog, Far Clip culling) applies equally to **bright daylight, colorful, and stylized PS1 games** - swap `#090e18` fog and sodium/LED lamps for sky-matched pastel/blue distance haze, warm directional sun, and hemisphere bounce.

Night horror fails when everything is either flat pitch-black (player cannot navigate) or evenly bright (zero tension). Fog, low-res dithering, and disciplined light temperatures solve both.

## 1. Low-Res RenderTexture Setup

| Mode | Resolution | Aspect | Best Fit |
| --- | --- | --- | --- |
| Modern indie PS1 widescreen | `480x270` | 16:9 | Exact 4x integer scale on 1080p; comfortable for PC text and readable silhouettes |
| Classic retro PS1 | `320x240` | 4:3 | Pillarboxed horror classics; chunky pixel look |

RenderTexture settings:
- `Color Format`: `R16G16B16A16_SFloat` (HDR) plus **`HDR = ON` on the URP Asset** whenever using Tonemapping (`AgX`/`ACES`) or `Bloom Threshold >= 1.0`. Default SDR `R8G8B8A8_UNorm` (`ARGB32`) clamps color values at `1.0`, disabling HDR bloom thresholds >= `1.0` and distorting ACES/AgX roll-off (only use SDR `ARGB32` for pure SDR retro shading without HDR bloom).
- `Filter Mode`: `Point (no filter)`
- `Anti-Aliasing`: `None` (MSAA blurs edges and breaks integer dithering)
- `Depth Buffer`: `24-bit depth` (prevents Z-fighting across long streets)
- Output: full-screen UI `RawImage` with `Canvas Scaler = Scale With Screen Size`. Keep crisp UI overlays (optional) on a second canvas rendered at native resolution so dialogue text stays readable.

## 2. Color Quantization and Ordered Dithering Pass

Apply a fullscreen URP Render Graph blit pass quantizing RGB to 32 levels (5-bit) or 64 levels (6-bit) with a 4x4 Bayer matrix (`ditherStrength = 0.015 - 0.025`). Always run dithering at the *low* render resolution before upscaling to 1080p so each dither dot matches one chunky pixel.

## 3. Fog and Camera Far Clip Envelope

- Mode: `FogMode.ExponentialSquared` (smooth atmospheric falloff) or `Linear`.
- Fog Color: deep cold indigo-black `#090e18` (match Skybox solid color or horizon cloud band exactly so silhouettes dissolve cleanly with zero popping).
- Visibility tuning:
  - Starts softening architecture: ~10 m.
  - Fully opaque envelope: 45-60 m (`Exp2 density = 0.045`, or Linear `Start = 10`, `End = 55`).
- Camera Far Clip Plane: `75 m` (strictly past full fog opacity; free GPU culling on large 1-2 km maps).

## 4. Ambient Gradient and Zone Light Temperature Map

Set `Environment Lighting -> Source = Gradient`:
- Sky: `#0d1526`
- Equator: `#090e1a`
- Ground: `#04060a`
- Optional overcast moon rim Directional Light: `#1e2d4a`, intensity `0.15`, Shadows `None` (separates roofs from fog without destroying dark interiors).

Example progression across three narrative zones:

| Zone | Dominant Temperature | Light Values | Focal Cue |
| --- | --- | --- | --- |
| Modern Courtyard / Spawn | Cool LED `5500K` (`#c9ddff`) | Range 18 m, Intensity 1.7 | Shopfront glow + 5-8% warm emissive apartment windows (`#ffbe6b`) |
| Mid Urban Corridor | Warm Sodium `2200K` (`#ff9633`) | Spaced every 35-45 m, Range 18 m, Intensity 2.0 | Blinking amber road hazard lights (`#ffaa00`, 1.2 Hz, Range 7 m) marking blockers |
| Climax / Abandoned Landmark | Dim Tungsten (`#ffb85c`) | Single flickering entry bulb, Range 9 m | Dark unlit upper windows with 1 dim focal window drawing the player's eye |

## Common Mistakes

- Matching fog to `#000000` while skybox is `#0d1526`: distant buildings pop out as harsh black paper cutouts against a lighter sky.
- Adding an overly wide or bright fill flashlight that flattens sodium-vs-indigo contrast and washes out low-poly seams up close. Tightly focused narrow-cone flashlights (*Silent Hill*, *Signalis*) work well as primary tension tools when kept scoped to small pools alongside emissive puddles/windows for navigation.
- Forgetting to disable Unity MSAA/FXAA/TAA on the low-res PS1 camera: creates smeared pixel mush.
- Giving every apartment window bright emissive light: ruins tension and looks like a Christmas tree. Stick to 5-8% warm lit windows in active blocks and 0-1 window on ominous landmarks.

## Checklist

- [ ] Low-res RT uses `Point` filter, `AA = None`, 24-bit depth, and HDR `R16G16B16A16_SFloat` (with URP `HDR = ON`) when using Tonemapping or `Bloom Threshold >= 1.0`.
- [ ] Quantization + Bayer 4x4 dithering executes at low resolution prior to upscale.
- [ ] Fog color matches skybox horizon exactly; Far Clip sits 15-20 m beyond full fog opacity.
- [ ] At least two distinct light temperatures separate playable landmarks from background fog.
- [ ] Readability checked in Play Mode at 100% display brightness on a dark room monitor.

## Verified Primary References

- Unity 6.7 LTS Manual - RenderTexture Class Reference (`GraphicsFormat`, depth buffer): https://docs.unity3d.com/6000.7/Documentation/ScriptReference/RenderTexture.html
- Unity 6.7 LTS Manual - URP Post-Processing (HDR prerequisite for Bloom/Tonemapping): https://docs.unity3d.com/6000.7/Documentation/Manual/urp/post-processing-in-urp.html
- Unity 6.7 LTS Manual - Lighting Window and Fog Settings: https://docs.unity3d.com/6000.7/Documentation/Manual/lighting-window.html
