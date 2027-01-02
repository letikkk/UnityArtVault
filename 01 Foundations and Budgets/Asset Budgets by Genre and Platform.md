---
title: Asset Budgets by Genre and Platform
tags: [budgets, performance, psx, pbr, stylized, unity6, urp]
status: verified
---

<!-- tldr:start -->
- Lock triangle, draw call, texture memory, and texel density budgets before modeling hero assets.
- Use PSX 30-1,800 tri budgets for retro low-poly scenes and keep quads under 3-4 m for vertex lighting and snapping.
- Reserve 2K-4K textures strictly for hero close-up assets or shared trim sheets; keep small props on 128-512 px or packed atlases.
- Budget GPU overdraw and shadow casters first - lighting and transparent VFX break frame time faster than raw triangle count.
<!-- tldr:end -->

# Asset Budgets by Genre and Platform

An asset is only "high quality" if it hits the art direction AND ships at stable frame rate on the target hardware. Define numbers up front so artists and agents never guess.

## Reference Budget Matrix (Starting Production Heuristics, PC 1080p Target, Unity 6 URP)

All triangle, SetPass, CPU/GPU, and RAM/VRAM figures below are **starting production heuristics**, not hard Unity 6.7 engine ceilings. Real scenes running GPU Resident Drawer on `Forward+` or `Deferred+` vary heavily based on material consolidation, shadow casters, and overdraw.

| Asset Class | PSX / Retro Low-Poly | Stylized Indie | Semi-Realistic PBR | Realistic AA |
| --- | --- | --- | --- | --- |
| Hero building / landmark | 400 - 1,800 tris | 2,000 - 8,000 tris | 8,000 - 25,000 tris | 25,000 - 80,000 tris |
| Repeating background shell | 40 - 250 tris | 200 - 1,200 tris | 1,000 - 4,000 tris | 4,000 - 15,000 tris |
| Street / interior prop | 30 - 300 tris | 200 - 1,500 tris | 500 - 4,000 tris | 2,000 - 10,000 tris |
| Hero prop (first-person view) | 150 - 900 tris | 1,500 - 6,000 tris | 4,000 - 15,000 tris | 10,000 - 30,000 tris |
| Playable character / NPC | 300 - 1,200 tris | 4,000 - 15,000 tris | 12,000 - 35,000 tris | 30,000 - 80,000 tris |
| Foliage card cluster (tree) | 40 - 300 tris | 500 - 2,500 tris | 2,500 - 10,000 tris | 8,000 - 30,000 tris |
| Texture size (tile / prop) | 64 - 256 px | 256 - 1,024 px | 512 - 2,048 px | 1,024 - 4,096 px |
| Texel density (env standard) | 64 - 128 px / m | 256 - 512 px / m | 512 - 1,024 px / m | 1,024 - 2,048 px / m |
| Total scene SetPass calls (heuristic) | < 120 | < 250 | < 450 | < 800 |
| Realtime shadow-casting lights | 0 - 1 main | 1 main + 2 local | 1 main + 4 local | 1 main + mixed baked |

For mobile or WebGL targets, divide triangle counts, VRAM texture dimensions, and realtime lights by 2x to 4x, and disable transparent particle overdraw stacking. **Texture compression by target** (note: PVRTC was removed in Unity 6.4): use **ASTC (`6x6` or `4x4`)** for Android, iOS, and mobile WebGL subtargets; desktop WebGL browsers frequently lack `WEBGL_compressed_texture_astc` and require **DXT/BCn** (or separate WebGL texture-compression subtarget builds) to avoid software CPU decompression and VRAM bloat.

## Frame Time CPU GPU Memory and Build Size Budgets (Unity 6.7 LTS and 6.3 LTS)

Geometry targets mean little if CPU simulation, GC spikes, or GPU fill rate breach your frame budget. Target Unity 6.7 LTS (6000.7) for new projects and Unity 6.3 LTS (6000.3) for active maintenance (Unity 6.0 LTS reached EOL on 2026-10-16). Treat every ms and memory ceiling below as a **starting production heuristic** to refine on real target hardware. Do not dismiss frame-budget misses with the "24 FPS cinematic" myth: 25 vs 60 vs 144 FPS motion readability is clearly distinguishable to human eyes in interactive games (Xkoster, https://youtu.be/Q-9dA8lVexI).

| Target Frame Rate | Total Frame Budget | CPU Main Thread Target | GPU Render Target | Per-Frame Managed GC Alloc |
| --- | --- | --- | --- | --- |
| 30 FPS (console quality / handheld) | 33.33 ms | <= 24.0 ms (Scripts <= 8 ms, Physics <= 4 ms, Render Submit <= 8 ms, UI/Audio <= 4 ms) | <= 28.0 ms | 0 B steady state (< 1 KB spike cap) |
| 60 FPS (PC / console standard) | 16.67 ms | <= 12.0 ms (Scripts <= 4 ms, Physics <= 2 ms, Render Submit <= 4 ms, UI/Audio <= 2 ms) | <= 14.0 ms | 0 B steady state (< 512 B spike cap) |
| 120 FPS (competitive / XR) | 8.33 ms | <= 6.0 ms (Scripts <= 2 ms, Physics <= 1 ms, Render Submit <= 2 ms, UI/Audio <= 1 ms) | <= 7.0 ms | 0 B steady state |

Platform RAM, VRAM, and build-size guardrails before shipping:

| Platform Target | Total RAM Budget | Graphics / VRAM Pool | Shipped Download / Build Ceiling |
| --- | --- | --- | --- |
| WebGL / Browser (itch.io / portal) | <= 512 MB - 1 GB heap | <= 256 - 512 MB | <= 100 - 200 MB per file (compressed) |
| Mid-Range Mobile (Android / iOS) | <= 1.2 - 1.8 GB total | <= 400 - 600 MB | <= 150 MB base install + Addressables packs |
| Mid-Range PC (1080p, 8 GB GPU) | <= 4 - 6 GB RAM | <= 2.5 - 4.0 GB VRAM | <= 2 - 8 GB indie / <= 25 GB AA |
| Current-Gen Console | <= 8 - 10 GB usable | Shared pool per platform | Split patches via Addressables / DLC |

Measure every budget on a standalone Development build on target hardware rather than the Unity Editor. See [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]], [[Unity 6 Memory Management GC Elimination and Addressables Budgets]], and [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]].

## Worked Example: Budgeting a Wet Rainy Street Block (PSX / Retro Low-Poly)

This example covers a dark urban street; the same rendering-tier budgets apply equally to daylight platformers, cozy towns, or retro racers. Suppose you build a 120 m urban street corridor at 1:1 scale in Unity 6 URP:

- 4 hero buildings (1,200 tris each) = 4,800 tris; shared 256 px atlas or 512 px panel tiles.
- 10 background shells (150 tris each) = 1,500 tris.
- 30 street props (lamps, benches, bins, fences, barriers at ~140 tris avg) = 4,200 tris.
- 24 foliage meshes (cypresses and shrubs at ~180 tris avg) = 4,320 tris.
- Road + sidewalk modular strips subdivided every 3-4 m = ~2,400 tris.
- Total geometry: ~17,220 tris before fog culling. Frame cost stays dominated by shadow maps, wet reflection calculations, and rain particle overdraw rather than geometry.

## Do vs Do Not

| Do | Do Not |
| --- | --- |
| Spend triangles on silhouette breaks (cornices, recessed porches, chamfered hero rims) | Spend 8,000 tris on tiny bolts invisible past 1.5 m |
| Share one material / trim sheet across dozens of props so SRP Batcher works | Give every bench and lamp post a unique 2K texture set |
| Measure cost with Unity Frame Debugger and Profiler on the target platform | Guess performance from the Blender viewport FPS |
| Treat LODs and fog far-clip culling as part of authoring | Export only LOD0 for a 2 km corridor and hope culling saves it |

## Common Mistakes

- Leaving a single 40 m wall as two giant triangles in PSX style: affine warping tears UVs apart and per-vertex lighting dies in the middle. See [[PSX Architecture and Tessellation Rules]].
- Putting 2048 px uncompressed textures on small distant props: burns VRAM and causes mip shimmering.
- Enabling realtime shadows on every streetlamp: explodes shadow pass draw calls. Use baked/emissive pools or limited shadow casters.
- Mixing texel densities inside the same room: a 2K coffee mug next to a 128 px table breaks cohesion instantly.

## Checklist

- [ ] Genre row chosen from [[Multi-Genre Art Direction Profiles]] and recorded in the project README.
- [ ] Hero, shell, prop, character, and foliage triangle targets defined.
- [ ] Target FPS (30/60/120), CPU/GPU ms sub-budgets, per-frame GC cap, and RAM/VRAM ceilings locked.
- [ ] Standard texel density chosen and enforced across adjacent assets.
- [ ] Material count minimized with shared atlases or trim sheets.
- [ ] Far clip, fog envelope, and LOD switching planned before assembly.

## Verified Primary References

- Unity 6.7 LTS Release Notes: https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6 Ebook - Ultimate Guide to Profiling Unity Games: https://unity.com/resources/ultimate-guide-to-profiling-unity-games-unity-6
- Unity 6 Ebook - Optimize Console and PC Game Performance: https://unity.com/resources/console-pc-game-performance-optimization-unity-6
- Unity 6 Ebook - Optimize Mobile, XR, and Web Game Performance: https://unity.com/resources/mobile-xr-web-game-performance-optimization-unity-6
- Unity Release Lifecycle Data: https://endoflife.date/api/unity.json
- Unity 6.4 Release Notes (PVRTC removal): https://docs.unity3d.com/6000.4/Documentation/Manual/WhatsNewUnity64.html
- Unity 6.7 LTS WebGL Texture Compression Manual: https://docs.unity3d.com/6000.7/Documentation/Manual/webgl-texture-compression.html
- Xkoster - Frame-rate readability (25 vs 60 vs 144 FPS): https://youtu.be/Q-9dA8lVexI
