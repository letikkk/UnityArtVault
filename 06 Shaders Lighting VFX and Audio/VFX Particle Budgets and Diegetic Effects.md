---
title: VFX Particle Budgets and Diegetic Effects
tags: [vfx, particles, vfx-graph, decals, urp, overdraw, rendering-debugger, rain, performance, unity6]
status: verified
---

<!-- tldr:start -->
- Guard transparent overdraw first using Unity 6 URP Rendering Debugger (`Window > Analysis > Rendering Debugger` -> Overdraw mode; legacy Scene View Overdraw does not exist in URP).
- Pick CPU `ParticleSystem` for compact gameplay bursts, physics collisions, and mobile/WebGL; reserve GPU `VFX Graph` for thousands of compute-driven particles on PC and console.
- Keep URP Decal Renderer Feature projections lean (`DBuffer` for accurate lit response vs `Screen Space` for lower memory/bandwidth) and enable GPU Instancing on shared decal materials.
- Set tight manual culling bounds and `Pause and Catchup` simulation on every emitter so off-screen VFX never waste GPU compute or fragment fill rate.
<!-- tldr:end -->

# VFX Particle Budgets and Diegetic Effects

Well-timed particles and grounded surface decals bring scenes alive, while huge stacked alpha clouds stall GPU fill rate and wash out lighting contrast. In Unity 6.7 LTS and Unity 6.3 LTS URP, measure VFX fill cost with Rendering Debugger and Frame Debugger rather than visual guesswork.

## 1. CPU ParticleSystem vs GPU VFX Graph Budgets (Unity 6 URP)

| Need | Best Tool | Typical Active Budget | Culling and Shader Rules |
| --- | --- | --- | --- |
| Rain box, puddles, sparks, steam, muzzle flash, gameplay collision bursts | Built-in `ParticleSystem` (CPU) | `150 - 600` active particles/system; `Max Particles` capped | `Culling Mode = Pause and Catchup`; prefer Unlit or Simple Lit particles; cut alpha margins tightly |
| Large storm debris, ember swarms, volumetric ribbon trails, 10k+ particles | `VFX Graph` (GPU Compute) | `5,000 - 50,000+` on PC/Console (avoid low mobile/WebGL) | Explicit manual `Bounds` (avoid `Always Simulate`); prefer Indirect Draw + Unlit shader unless direct shadows are required |
| Light shaft / sodium lamp cone | Single crossed/billboard additive mesh quad (no particles) | `1 - 4` tris per lamp | Custom Fresnel grazing-angle fade; zero depth write; no shadow casting |
| Bullet holes, grime stains, wet puddles, cracks on arbitrary geometry | URP `Decal Renderer Feature` + `Decal Projector` | `<= 20 - 50` visible overlapping projectors per view | Enable **GPU Instancing** on decal materials; limit projection depth box tightly |

### Shader Complexity and Culling Guardrails
- Transparent Unlit particle shaders cost a fraction of Lit particle shaders in Forward+. Only enable Lit shading or Soft Particles (which read the camera depth texture) on hero smoke or foreground explosions.
- Trim transparent dead pixels around sprite flipbooks using custom tight quad meshes or sprite mesh generation (`ParticleSystem` Mesh/Sprite trim) so the fragment shader skips invisible corners.
- Keep stacked full-screen transparent particle layers at or below `3 - 4` layers on mobile and `6 - 8` layers on PC 1080p.

## 2. Inspecting Overdraw in Unity 6 URP (Rendering Debugger)

Legacy Built-in Scene View Overdraw shading mode was removed in URP. Measure transparent and opaque pixel overdraw in Unity 6.7 LTS and 6.3 LTS with the URP Rendering Debugger:
1. Open `Window > Analysis > Rendering Debugger`.
2. Open the `Rendering` panel and switch `Overdraw Mode` to `Transparent` (for VFX and foliage) or `All`.
3. Open the `Material` panel to inspect material lighting complexity across active lights and decals.
4. To use Rendering Debugger inside a standalone Development Player build, disable `Strip Debug Variants` in `Project Settings > Graphics > URP` during profiling, then re-enable it before Release builds.

See [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]] for full GPU fill-rate profiling steps.

## 3. URP Decal Renderer Feature (DBuffer vs Screen Space)

Unity 6 URP projects surface detail (bullet impacts, blood, scorch marks, road cracks, puddle grime) through the `Decal Renderer Feature` added to your Universal Renderer asset and `Decal Projector` components in the scene.

| Technique | How It Works | Visual Result | Performance Tradeoff |
| --- | --- | --- | --- |
| `DBuffer` | Renders decals into dedicated G-buffer albedo/normal/MAOS targets before opaque lighting | Physically accurate lighting, shadows, and reflections on decals | Extra render pass and VRAM bandwidth; requires Depth/DepthNormals prepass and MRT (unsupported on OpenGL ES 3.0 / non-MRT GPUs - fall back to `Screen Space` decals) |
| `Screen Space` | Reconstructs surface position from Depth/Normals buffer and blends over already-lit opaque pixels | Fast surface tinting and simple normal overrides; no full re-lighting | Lower memory overhead on mobile/mid-range GPUs; requires `DepthNormals` texture |

Decal performance rules:
- Minimize total `Decal Renderer Feature` usage where baked trim sheets or vertex color weathering can achieve the same look cleanly.
- Always enable **GPU Instancing** on every Decal Shader Graph / URP Decal material so repeated bullet holes or grime stamps batch into minimal draw calls.
- Enable `Decal Layers` (Rendering Layer Masks) when you must stop wall/floor decals from projecting onto passing characters or weapons.
- Keep `Decal Projector` Z-depth boxes thin (`0.15 - 0.5 m`) and configure `Angle Fade` so decals do not streak across perpendicular walls.

## 4. Worked Weather and Urban Night VFX Specs

### Player-Attached Rain Sheet (Zero Map Waste)
- Attach as child of Player rig (or follow camera XZ smoothly).
- `Simulation Space`: `World` (drops fall straight or slanted in world space even while sprinting).
- `Shape`: Box `18 x 12 x 18 m`, positioned `+6 m` Y above player.
- `Emission`: `250 - 400` particles/s (PSX/mobile: `200`, PC PBR: `450`).
- `Velocity`: `-14 m/s` Y, slight wind slant `(1.2, 0, -0.6)`.
- `Renderer`: `Stretched Billboard`, `Length Scale = 2.5 - 3.5`, `Speed Scale = 0.04`.
- `Color / Material`: `Alpha Blended` pale slate `#7f94b5` at `16-22%` alpha (never solid white opaque lines).
- `Shadows / Receive Shadows`: OFF. `Depth Write`: OFF.

### Ground Rain Splashes
- Smaller emitter box (`10 x 1 x 10 m`) placed `0.05 m` above ground.
- `120` tiny flipbook ripple rings/s, `Lifetime 0.15 - 0.25 s`, fade alpha smoothly `0.35 -> 0.0`.
- Suppress splash emitter automatically inside roofed interiors using trigger volumes or an upward short raycast check.

### Sodium Streetlamp Volumetric Cone (Cheap and Atmospheric)
- Avoid expensive fullscreen volumetric raymarching on retro or low-end targets.
- Place 1-2 intersecting thin tapered cone meshes pointing downward from the lamp lens.
- Custom unlit additive shader: fades smoothly at camera grazing angles (Fresnel dot product), fades to `0` near top/bottom edges (UV gradient), low tint `#ff9633` at `6-10%` alpha.

### Electrical Short-Circuit Spark Burst
- One-shot `Burst`: `18 - 30` tiny stretched bright amber quads (`#ffc966`, HDR emissive intensity `3.0` to kiss Bloom - requires `HDR = ON` on the URP Asset).
- Gravity Modifier `1.8`, Collision `World` (low quality bounce `0.45`, dampen `0.3`), Lifetime `0.2 - 0.5 s`.
- Trigger matching real recorded spark clip simultaneously (see [[Real Recorded Audio Pipeline and Licensing]]).

## Common Mistakes

- Looking for legacy Scene View `Overdraw` mode in URP: use `Window > Analysis > Rendering Debugger` instead.
- Leaving `VFX Graph` culling on `Always Simulate` or oversized default bounds: executes GPU compute simulations for off-screen rooms every frame.
- Placing dozens of non-instanced overlapping `Decal Projector` boxes across every wall: spikes draw calls, DBuffer bandwidth, and screen-space overdraw.
- Using `Simulation Space = Local` on a player-attached rain emitter: rain sticks rigidly to the camera while turning. Always use `World`.
- Leaving `Max Particles = 1000` default with giant `Size = 8` soft smoke quads stacked 10 layers deep: collapses GPU fill rate even on desktop cards.
- Forgetting to trim empty alpha borders on flipbook sprites: burns fragment shader cycles over invisible transparent corners.
- Placing coplanar decal/overlay planes at exact `0.000 m` offset causes Z-fighting flicker (offset slightly or use URP Decals; Xkoster, https://youtu.be/03gV-bnxDLU). In 2D Unity Tilemaps, eliminate floating-point hairline seam gaps between sliced tiles by packing tiles into a `Sprite Atlas` with `Point` filter (Xkoster, https://youtu.be/61x-UxssB70).

## Checklist

- [ ] Transparent and decal overdraw verified in URP `Rendering Debugger` (`Overdraw Mode`).
- [ ] `Max Particles` tightly capped and `Culling Mode` verified (`Pause and Catchup` + tight bounds on VFX Graph).
- [ ] Shared URP Decal materials have **GPU Instancing** enabled and thin projection boxes with `Angle Fade`.
- [ ] For weather/rain scenes: `Simulation Space = World` on player-attached emitters with interior roof suppression, and raindrops use subtle slate alpha (`15-22%`) rather than harsh opaque white needles.
- [ ] Diegetic bursts synced with SFX (real recorded audio when project policy mandates it).

## Verified Primary References

- Unity 6.7 LTS and 6.3 LTS URP Rendering Debugger Reference: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/features/rendering-debugger-reference.html and https://docs.unity3d.com/6000.3/Documentation/Manual/urp/features/rendering-debugger-reference.html
- Unity 6.7 LTS and 6.3 LTS URP Decal Renderer Feature Reference: https://docs.unity.com/en-us/engine/6000.7/manual/visual-effects/decals/renderer-feature-decal/reference and https://docs.unity.com/en-us/engine/6000.3/manual/visual-effects/decals/renderer-feature-decal/reference
- Unity 6.7 LTS and 6.3 LTS Configure URP for Better Performance: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/configure-for-better-performance.html and https://docs.unity3d.com/6000.3/Documentation/Manual/urp/configure-for-better-performance.html
- Unity 6 Ebook - Optimize Console and PC Game Performance: https://unity.com/resources/console-pc-game-performance-optimization-unity-6
- Xkoster - Z-fighting flickering & 2D Tilemap seam gaps (`03gV-bnxDLU`, `61x-UxssB70`): https://youtu.be/03gV-bnxDLU and https://youtu.be/61x-UxssB70
