---
title: PSX Low-Res Textures and Dithering
tags: [psx, textures, dithering, pixel-art, importer, unity6]
status: verified
---

<!-- tldr:start -->
- Size PSX textures at power-of-two dimensions: square `64x64` (small props), `128x128` (walls, roads, fences), or `256x256` (multi-bay hero trim sheets and signs) as defaults, plus non-square POT strips (`256x64`, `128x64`, `128x256`) native to PS1 VRAM for curbs, beams, and trims.
- Remove conflicting baked directional sun shadows from photo patches before downscaling whenever dynamic lighting (day or night) controls the mood; bright or unlit PS1 games may keep vibrant saturation and gentle ambient gradients.
- Use Point filtering with no compression for razor-sharp close pixels; switch to Bilinear + Mipmaps (Max Size 512) only when high-frequency panel packs shimmer badly at distance.
- Quantize to 32-64 colors with subtle Bayer 4x4 ordered dithering for authentic PS1 surface crunch.
<!-- tldr:end -->

# PSX Low-Res Textures and Dithering

PSX textures look rich when they preserve micro-grime, mortar seams, and authentic material rhythm at tiny pixel resolutions. Blurry resizes or noisy AI downscales immediately kill the retro illusion.

## Resolution Guide

| Resolution | Best Use | Examples |
| --- | --- | --- |
| `64x64` | Small props, wood planks, signs, leaf clusters | Bench slats, painted pole stripes, trash bins, alpha leaf clumps |
| `128x128` | Standard tiling surfaces | Wet asphalt, mossy stucco, interlocking pavers, fences, rubble limestone |
| `256x256` | Hero multi-bay atlases & storefronts | Facade trim sheets, window grids, school pediments, signage strips |
| `256x64`, `128x64`, `128x256` | Non-square POT strips (native to PS1 VRAM) | Curbs, beams, lintels, trim ribbons, narrow banners without wasted UV space |
| `512x512` | Shared third-party panel packs (optional hybrid) | Pre-authored urban panel libraries when viewed across long streets |

Restrained readability note: avoid over-pixelating (`зашакалить`) gameplay-critical UI, interactive props, or signage to the point of hurting readability; *KLETKA*'s developers deliberately kept retro low-res textures legible during tense gameplay (Xkoster interview, https://youtu.be/YhdpZ66Ijo4 `[02:00:01]`).

## Photo-to-PSX Texture Pipeline

1. Pick an orthogonal, overcast patch marked `CLEAN_ATLAS` (or crop watermarks out first).
2. Remove directional sun shadows and extreme highlights:
   - Run a high-pass / shadow-highlight balance so bricks read evenly lit.
   - Slightly desaturate (10-20%) when strong colored dynamic lights (e.g., 2200K sodium or 5500K LED in a night scene) will tint the wall; daylight, colorful stylized, or lightly lit PS1 games intentionally preserve vibrant saturation and gentle baked ambient gradients.
3. Make tiling edges seamless horizontally (and vertically for asphalt/stucco) before crunching pixels.
4. Downscale using Nearest or Box filter to 64/128/256 px.
5. Quantize palette to 32-64 colors with subtle Bayer 4x4 ordered dithering (ImageMagick or GIMP). Avoid chaotic Floyd-Steinberg noise on tiling textures because it creates visible seam bands. Note: passing level `8` per channel with `o4x4` quantizes each RGB channel to 8 levels (`8^3 = 512` colors, NOT 32-64); use `o4x4,4` (`4^3 = 64` colors), `o4x4,4,4,2` (`32` colors), or an indexed 32-64 color CLUT via `-colors 32` / `-remap` (classic PS1 VRAM used 4-bit 16-color or 8-bit 256-color CLUTs mapped into 15-bit RGB555).

```bash
# Example ImageMagick pipeline: normalize contrast, box-resize to 128px, 64-color ordered dither
# (Use o4x4,4,4,2 for 32 colors, or -colors 32 / -remap clut.png for indexed CLUT palettes.)
magick input_clean.png \
  -modulate 92,85,100 \
  -filter Box -resize 128x128^ -gravity center -extent 128x128 \
  -ordered-dither o4x4,4 \
  T_StuccoOchre_PS1_BC.png
```

## Unity Texture Importer: Crisp Point vs Anti-Shimmer Hybrid

| Setting | Pure PS1 Look (64-256 px) | Hybrid Urban Street (256-512 px packs) |
| --- | --- | --- |
| `Filter Mode` | `Point (no filter)` | `Bilinear` |
| `Mip Maps` | Off (or On with `Mip Map Bias = -1.5`) | On (prevents distant moire shimmer on thin window grids) |
| `Max Size` | `256` | `512` |
| `Compression` | `None` (RGBA32 is tiny at 128 px) | `Normal Quality` or `None` |
| `Wrap Mode` | `Repeat` (tiling) / `Clamp` (signs, cutouts) | `Repeat` / `Clamp` |
| `Read/Write` | Off | Off |

## Common Mistakes

- Leaving DXT/BC1 compression enabled on 64-128 px pixel textures: block artifacts turn clean Bayer dithering into blotchy green/purple squares.
- Keeping `Wrap Mode = Repeat` on cutout signs or alpha foliage cards: creates dark seam lines along the top/side edges of sprites. Always set `Clamp`.
- Applying nearest-neighbor filtering to distant high-frequency fences without fog or mipmaps: creates violent twinkling sparkle while walking.
- Using pure `#000000` gaps in window glass: in night scenes, unlit rooms should hold a subtle slate value (e.g., `#0c121d`) so ambient sky and fog still read the glass plane; in daylight scenes, match reflected sky tone or stylized interior tint.

## Checklist

- [ ] Resolution uses square or non-square POT dimensions (`64`/`128`/`256` px, or `512` px hybrid pack rule) with gameplay details kept readable.
- [ ] Daylight shadows flattened and saturation controlled before downscaling.
- [ ] Zero watermarks, logos, or halftone overlays remain in atlas pixels.
- [ ] `Compression = None` for pure pixel atlases; `Clamp` set on decals, signs, and foliage.
- [ ] Tested while walking down a 60 m corridor for distant moire/sparkle.

## Verified Primary References

- ImageMagick Official Documentation - Ordered Dithering (`o4x4` channel levels): https://imagemagick.org/script/command-line-options.php#ordered-dither
- Unity 6.7 LTS Manual - Texture Import Settings: https://docs.unity3d.com/6000.7/Documentation/Manual/class-TextureImporter.html
- Xkoster - *KLETKA* dev interview (restrained PSX readability): https://youtu.be/YhdpZ66Ijo4
