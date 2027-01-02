---
title: Unity 6 2D Pipeline Sprites Tilemaps and Physics
tags: [2d, sprite, spriteatlas, tilemap, ruletile, pixel-perfect, physics2d, urp-2d, unity6]
status: verified
---

<!-- tldr:start -->
- Detect the active render pipeline before setting up pixel-perfect 2D: URP uses built-in `UnityEngine.Rendering.Universal.PixelPerfectCamera` (do not install `com.unity.2d.pixel-perfect` alongside URP), while Built-in uses `UnityEngine.U2D.PixelPerfectCamera`.
- Author `SpriteAtlas` assets through V2 (`SpriteAtlasAsset` and `SpriteAtlasImporter` in Editor, `SpriteAtlas` and `SpriteAtlasManager` at runtime) using `IPreprocessBuildWithReport` instead of manual build menus, packing only sprites inside `Assets/`.
- Unity 6.7 LTS separates two incompatible 2D physics systems: legacy `Rigidbody2D`/`Collider2D`/`Physics2D` and 2D Physics Core (`Unity.U2D.Physics` / `com.unity.2d.physics` components in 6000.7+). Probe which system exists before writing physics code.
<!-- tldr:end -->

# Unity 6 2D Pipeline Sprites Tilemaps and Physics

Unity 6 2D projects fail silently when agents mix Built-in and URP pixel-perfect components, mix SpriteAtlas V1/V2 contexts, or write code against the wrong 2D physics system. Verify installed packages in `Packages/packages-lock.json` and `ProjectSettings/ProjectVersion.txt` before authoring assets or scripts.

## 1. Render Pipeline and Pixel-Perfect Setup

Use URP's 2D Renderer asset (`Renderer2DData`) for 2D lighting, shadows, and sprite rendering, or confirm whether a retro scene intentionally runs Built-in.

| Aspect | URP (Built-in to URP) | Built-in (`com.unity.2d.pixel-perfect`) |
| --- | --- | --- |
| Component | `UnityEngine.Rendering.Universal.PixelPerfectCamera` | `UnityEngine.U2D.PixelPerfectCamera` |
| Extra package | None (do not install `com.unity.2d.pixel-perfect`) | `com.unity.2d.pixel-perfect` v6.0.0+ |
| API style | Enums (`gridSnapping`, `cropFrame`) | Booleans (`pixelSnapping`, `upscaleRT`, `cropFrameX`, `cropFrameY`) |
| When to skip | HD 2D, vector/smooth art, UI-only scenes, HDRP | HD 2D, HDRP |

Sprite import baseline for crisp pixel art:
- Match `Pixels Per Unit` across characters, props, and tiles (for example `16`, `24`, or `32` px/unit).
- Set `Filter Mode = Point (no filter)`, disable mipmaps for crisp pixel sprites, and use uncompressed or clean lossless compression when artifacts appear on small silhouettes.
- Avoid mixing fractional camera zoom or smooth sub-pixel sprites with hard grid snapping.

## 2. SpriteAtlas V2 Pipeline

Always use SpriteAtlas V2 with strict Editor vs runtime separation:

| Context | Types | Allowed Usage |
| --- | --- | --- |
| Editor authoring | `SpriteAtlasAsset`, `SpriteAtlasImporter` | Build preprocessing and editor tooling only |
| Editor preview | `SpriteAtlasUtility.PackAtlases()` | Optional preview; atlases auto-pack on build |
| Runtime | `SpriteAtlas`, `SpriteAtlasManager` | Read-only sprite queries and dynamic loading callbacks |

Key rules:
- Author static `.spriteatlasv2` assets directly in the Editor (they auto-pack on build); reach for `IPreprocessBuildWithReport` when build pipelines must programmatically generate or mutate atlas membership rather than ad-hoc `[MenuItem]` scripts.
- Pack only sprites stored under `Assets/`; never add Unity built-in assets or read-only package assets to a `SpriteAtlas`.
- Use master and variant atlases for resolution tiers, and keep UI sprites separate from world atlases so loading a menu never drags in level sheets.
- Verify padding (`4 px` minimum for bilinear HD sprites; bleed-safe transparent borders for pixel art) to stop edge bleeding at non-integer camera scales.

## 3. Tile Palettes and RuleTiles

Packages: `com.unity.2d.tilemap` and `com.unity.2d.tilemap.extras`.
- Create palettes through `GridPaletteUtility.CreateNewPalette` and verify that the palette asset contains a `GridPalette` sub-asset plus a root `Grid` with the expected `cellLayout` and `cellSize`.
- Author autotiling with `RuleTile`, `HexagonalRuleTile`, or `IsometricRuleTile` via `RuleTile.TilingRule` (`m_Neighbors`, `m_NeighborPositions`, `m_RuleTransform`).
- Do not confuse "don't care" (position omitted from `m_Neighbors`) with `RuleTile.TilingRuleOutput.Neighbor.NotThis` (red X in Inspector, meaning the neighbor must NOT be this tile).
- Verify any generated `RuleTile` by painting a 3x3 block onto a temporary `Tilemap` and confirming `Tilemap.GetSprite` matches the expected center, edge, and corner sprites.

## 4. Two Separate 2D Physics Systems (Unity 6.7 LTS)

Legacy 2D physics and 2D Physics Core share no code and do not interact. A script written for the wrong system can compile and silently fail to collide.

| Signal in Scene or Code | System | Notes |
| --- | --- | --- |
| `Rigidbody2D`, `Collider2D`, `Joint2D`, `Effector2D`, `Physics2D` | Legacy 2D Physics | Default for most existing Unity 2D projects |
| `Physics Pose`, `Area`, `Constraint`, `Simulation` components | 2D Physics Core components | Requires `com.unity.2d.physics` and Unity `6000.7+` |
| `Unity.U2D.Physics` or `UnityEngine.LowLevelPhysics2D` | 2D Physics Core (script) | High-volume scripted simulation (`PhysicsWorld`) |

Check installed types before writing physics code (or pick one system explicitly at project kickoff). Never mix a `Collider2D` wall with a `Unity.U2D.Physics` body expecting them to collide.

## 5. Sorting, Layering, and Common Mistakes

- Establish explicit Sorting Layers (`Background`, `Midground`, `Tilemap`, `Actors`, `Foreground`, `VFX`, `WorldUI`) early; do not fix every z-order bug with `orderInLayer = 999`.
- Use Custom Axis transparency sort (`0, 1, 0`) in URP 2D for top-down Y-sorted scenes, with pivots anchored consistently at character feet.
- Keep `SpriteAtlas` packing verified in Play Mode and player builds, not only with loose Editor sprites.
- Separate fixed-timestep gameplay movement (`FixedUpdate`) from visual animation/camera interpolation.

## Checklist

- [ ] Active render pipeline verified; URP projects do not also install `com.unity.2d.pixel-perfect`.
- [ ] Uniform `Pixels Per Unit`, `Filter Mode`, and Sorting Layers documented in project settings.
- [ ] SpriteAtlas V2 generated via `IPreprocessBuildWithReport` using only sprites under `Assets/`.
- [ ] Generated `RuleTile` rules verified on a 3x3 test patch with `Tilemap.GetSprite`.
- [ ] Single 2D physics system chosen (Legacy vs 2D Physics Core) with zero cross-system collisions assumed.

## Verified Primary References

- Official Unity `using-unity` reference `configure-2d-pixel-perfect` (URP vs Built-in `PixelPerfectCamera` split and import settings)
- Official Unity `using-unity` reference `manage-sprite-atlas` (SpriteAtlas V2 editor/runtime separation and `IPreprocessBuildWithReport`)
- Official Unity `using-unity` reference `create-tile-palette-or-rule-tiles` (`GridPaletteUtility`, `RuleTile.TilingRule`, `Neighbor.This`/`NotThis`)
- Official Unity `using-unity` reference `create-2d-physics` (Legacy `Rigidbody2D` vs Unity `6000.7+` `Unity.U2D.Physics` Core split)
