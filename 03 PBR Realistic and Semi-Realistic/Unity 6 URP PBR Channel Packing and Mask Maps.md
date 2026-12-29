---
title: Unity 6 URP PBR Channel Packing and Mask Maps
tags: [pbr, urp, unity6, textures, normal-map, mask-map, materials]
status: verified
---

<!-- tldr:start -->
- URP Lit packs Metallic into Red and Smoothness (`1 - Roughness`) into Alpha of a single non-sRGB texture; flip Roughness maps before packing.
- Always use OpenGL (+Y green channel) Tangent Space normal maps for Unity and disable sRGB on Normal, Metallic, Roughness, AO, and Mask maps.
- Keep dielectric albedo values physically bounded using matched sRGB / linear pairs (Unity chart range `50-243` sRGB / `~0.03-0.90` linear): charcoal `#323232` (`50/255` sRGB = `0.032` linear) to `#393939` (`0.040` linear), white plaster `<= #dadada` (`218/255` sRGB = `0.70` linear), fresh snow `<= #f3f3f3` (`243/255` sRGB = `0.90` linear).
- Use BC7 on PC for crisp Base Color and Mask maps, BC5 for Normal maps, and ASTC 6x6/4x4 on mobile.
<!-- tldr:end -->

# Unity 6 URP PBR Channel Packing and Mask Maps

Most broken PBR materials in Unity trace back to three import mistakes: wrong sRGB color space, uninverted Roughness plugged into Smoothness, or DirectX (-Y) normal maps imported directly from Substance/Unreal packs.

## URP Lit vs HDRP / Custom Shader Channel Layout

| Shader | Base Map (sRGB ON) | Normal (sRGB OFF, OpenGL +Y) | Metallic / Smoothness (sRGB OFF) | Occlusion (sRGB OFF) |
| --- | --- | --- | --- | --- |
| Unity 6 URP `Lit` | RGB = Albedo, A = Alpha (Cutout/Trans) | RGB = Tangent Normal (+Y up) | R = Metallic, G = optional AO (shared natively with `_OcclusionMap` via `LitInput.hlsl`), B = Unused, A = Smoothness (`1 - Roughness`) | `_OcclusionMap` reads `.g` (can reuse the same packed texture!) |
| Unity HDRP / Custom Mask | RGB = Albedo | RGB = Tangent Normal (+Y up) | R = Metallic, G = AO, B = Detail Mask, A = Smoothness (`1 - Roughness`) | Packed in Mask G |
| Blender `ORM` export (must convert!) | RGB = Albedo | RGB = Normal (+Y) | R = AO, G = Roughness, B = Metallic | In ORM R |

Never drop a raw glTF/Blender `ORM` texture into URP Lit `MetallicMap` directly - R will become AO instead of Metallic and Alpha will stay solid 1.0 (mirror shiny!).

## Python (Pillow) Converter: ORM / Separate PBR to URP MetallicSmoothness

```python
# Requires Pillow (pip install pillow)
from PIL import Image, ImageOps

def pack_urp_metallic_smoothness(metallic_path: str, roughness_path: str, out_path: str, ao_path: str | None = None):
    metal = Image.open(metallic_path).convert("L")
    rough = Image.open(roughness_path).convert("L")
    smooth = ImageOps.invert(rough)  # URP expects Smoothness = 1 - Roughness
    # Optional: pack AO into G so one non-sRGB texture feeds both Metallic Map and Occlusion Map (LitInput.hlsl reads .g).
    green = Image.open(ao_path).convert("L") if ao_path else Image.new("L", metal.size, 255)
    zero = Image.new("L", metal.size, 0)
    Image.merge("RGBA", (metal, green, zero, smooth)).save(out_path)
```

## Real-World PBR Calibration Table (Verified sRGB Albedo & Smoothness)

| Material | Albedo Hex (approx) | Metallic | Smoothness (`1 - Rough`) | Notes |
| --- | --- | --- | --- | --- |
| Dry weathered concrete | `#7f7d78` - `#94918a` | `0.0` | `0.15 - 0.28` | Matte, never glossy unless wet |
| Wet rain-soaked asphalt | `#2c2e32` - `#3a3d42` | `0.0` | `0.58 - 0.88` (puddles `0.85+`) | Darken dry albedo ~35% for porosity |
| Painted plaster / stucco | `#b8afa2` - `#d1cbc2` | `0.0` | `0.12 - 0.25` | Clamp bright whites below `#dadada` |
| Aged red brick | `#7e473a` - `#945546` | `0.0` | `0.15 - 0.25` | Mortar slightly lower smoothness (`0.08`) |
| Rusted painted steel | `#5c4338` (rust) / `#7a8289` (bare) | `0.0` (rust) / `0.90-1.0` (bare) | `0.15` (rust) / `0.55-0.75` (bare) | Rust is dielectric (`Metallic = 0`) |
| Galvanized pole steel | `#9ba2a8` | `0.85 - 1.0` | `0.45 - 0.62` | High specular tint from albedo |
| Clean glass / shop window | `#182026` (dark interior) | `0.0` | `0.92 - 0.98` | Strong Fresnel reflection + low alpha |
| Fresh damp wood slats | `#4e3a2b` - `#624a38` | `0.0` | `0.30 - 0.45` | Higher smoothness along worn edges |

## Compression Settings in Unity 6 (Desktop vs Mobile)

| Texture Map | Desktop PC (DX11/Vulkan) | Mobile (iOS/Android) | sRGB |
| --- | --- | --- | --- |
| Base Color / Albedo | `BC7` (High Quality) or `DXT1` (no alpha) | `ASTC 6x6` (env) / `4x4` (hero) | ON |
| Normal Map | `BC5` (automatic via `NormalMap` type) | `ASTC 5x5` / `4x4` | OFF |
| MetallicSmoothness / Mask / AO | `BC7` (prevents alpha block banding) | `ASTC 4x4` | OFF |
| Emissive | `DXT1` / `BC7` | `ASTC 6x6` | ON |

## Common Mistakes

- Leaving `sRGB (Color Texture)` checked on data maps: sampling with `sRGB = ON` applies `sRGB -> Linear` decode, shifting `0.50` **DOWN to `~0.214`** (NOT `~0.73`, which is the opposite `Linear -> sRGB` encode). GPU sRGB formats **never decode Alpha**, so on URP MetallicSmoothness (`R=Metallic, A=Smoothness`), `sRGB = ON` corrupts **Metallic (R)** (`0.50 -> ~0.214`) while leaving Smoothness (A) untouched; on a standalone RGB Roughness texture, shifting roughness down to `~0.214` makes matte concrete look wet/glossy.
- Importing DirectX (-Y) normal maps downloaded from Fab/Unreal stores without checking "Flip Y": bricks appear lit from below instead of above.
- Using non-binary Metallic values like `0.4` on painted concrete or dust: reserve intermediate values only for thin blended transition fringes (oxidized paint, dust on metal).
- Assigning magenta Built-in `Standard` shaders inside a URP project: convert via `Window -> Rendering -> Render Pipeline Converter` or switch material shader to `Universal Render Pipeline/Lit`.

## Checklist

- [ ] Roughness inverted into Smoothness before packing into Alpha.
- [ ] Normal maps confirmed OpenGL (+Y) with `Texture Type = Normal map`.
- [ ] Non-color maps (`_N`, `_MS`, `_Mask`, `_AO`) have `sRGB` turned OFF.
- [ ] Albedo values stay within physical bounds (no `#000000` or `#ffffff` surfaces).
- [ ] Wet surfaces darken albedo as well as raising smoothness.

## Verified Primary References

- Unity PBR Material Charts (dielectric sRGB / linear calibration): https://docs.unity3d.com/Manual/StandardShaderMaterialCharts.html
- Unity 6.7 LTS URP `Lit` Shader Reference (`_OcclusionMap` reads `.g` via `LitInput.hlsl`): https://docs.unity3d.com/6000.7/Documentation/Manual/urp/lit-shader.html
- Khronos Data Format / IEC 61966-2-1 sRGB Transfer Specification (RGB decoded, Alpha linear): https://www.color.org/chardata/rgb/srgb.xalter
- Unity 6.7 LTS Manual - Texture Import Settings: https://docs.unity3d.com/6000.7/Documentation/Manual/class-TextureImporter.html
