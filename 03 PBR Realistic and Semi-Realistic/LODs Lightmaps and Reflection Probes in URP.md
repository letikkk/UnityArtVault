---
title: LODs Lightmaps and Reflection Probes in URP
tags: [lod, lightmaps, apv, reflection-probes, occlusion, urp, unity6]
status: verified
---

<!-- tldr:start -->
- Author `_LOD0` (100%), `_LOD1` (~50%), `_LOD2` (~25%), and Cull/LOD3 (~10% or billboard) siblings so Unity 6.7 LTS / 6.3 LTS auto-wires `LODGroup`; tune thresholds visually, not by guesswork.
- **Unity 6.7 LTS (`6000.7`) shift**: Real-time **Surface Cache GI** replaces deprecated Enlighten Realtime GI, **Static Batching is disabled by default** in new 6.7 URP templates (incompatible with Surface Cache GI), and **Baked Occlusion Culling is deprecated** in favor of **GPU Resident Drawer** + **GPU Occlusion Culling**.
- On baked-GI scenes (`6000.3` LTS and baked `6000.7` LTS projects), author non-overlapping `UV2` lightmap coordinates (`4-8 px` padding) and pair Adaptive Probe Volumes (APV) with `Box Projection` Reflection Probes per room.
- For deep URP lighting, APV anti-leakage, Forward+, and Render Graph batching rules, cross-reference [[Unity 6 URP Lighting APV Surface Cache GI Forward Plus and Shadows]] and [[Unity 6 URP Render Graph and Custom Shaders]].
<!-- tldr:end -->

# LODs Lightmaps and Reflection Probes in URP

Good PBR geometry still fails inside Unity 6.7 LTS (`6000.7`) and Unity 6.3 LTS (`6000.3`) (note: `6000.0` LTS reached EOL `2026-10-16`) if distant meshes overload vertex shading, baked lightmaps bleed black seams, metallic props reflect the wrong skybox indoors, or static batching conflicts with Unity 6.7 Surface Cache GI.

## 1. LOD Reduction Targets and Screen-Height Thresholds

| LOD Level | Triangle Ratio | Typical Screen Height Threshold | What Changes |
| --- | --- | --- | --- |
| `LOD0` | `100%` | `100% - 45%` | Full beveled silhouette, all minor attachments |
| `LOD1` | `~50%` | `45% - 22%` | Collapse small bevels, drop hidden interior bolts/handles |
| `LOD2` | `~25%` | `22% - 8%` | Simplify curved cylinders (16 -> 8 sides), merge minor submeshes |
| `LOD3` | `~8-12%` | `8% - 2%` | Boxy silhouette proxy or alpha cross-card billboard (trees) |
| `Culled` | `0%` | `< 2%` | Completely hidden behind distance or fog |

Naming convention for Unity automatic `LODGroup` creation on FBX import:
`SM_Streetlamp_LOD0`, `SM_Streetlamp_LOD1`, `SM_Streetlamp_LOD2` as siblings under one empty parent `SM_Streetlamp`.

Tips:
- Enable `Fade Mode = Cross Fade` (with `Animate Cross-fading`) only if your URP shaders support `LOD_FADE_CROSSFADE`; otherwise keep snappy distance switches behind fog or foliage.
- Match collision proxies strictly to `LOD0` silhouette and never swap colliders per LOD.

## 2. Lightmap UV2 Packing Rules (Baked / Mixed URP)

- Every mesh contributing to Global Illumination needs non-overlapping `UV2` (channel 1 in Unity C#).
- Enable `Generate Lightmap UVs` in Unity Model Importer only for simple boxes/props; author dedicated packed `UV2` in Blender for hero buildings and modular interiors.
- Minimum padding between UV islands: `4 px` (512 atlas) to `8 px` (2048 atlas) at the mesh's actual allocated texels-per-unit (`Scale In Lightmap`).
- Recommended `Bake Texels Per Unit`:
  - Playable interior walls / hero floors: `20 - 40 texels/unit`.
  - Standard outdoor streets / building facades: `6 - 12 texels/unit`.
  - Distant background shells: `1 - 3 texels/unit` (or Light Probe lit only).

## 3. Unity 6.7 LTS Surface Cache GI, Batching, and GPU Culling vs Unity 6.3 LTS

Unity 6.7 LTS (`6000.7`) changes core environment GI, batching, and occlusion defaults compared to Unity 6.3 LTS (`6000.3`):

| System | Unity 6.7 LTS (`6000.7`) Default / Guidance | Unity 6.3 LTS (`6000.3`) Guidance |
| --- | --- | --- |
| **Global Illumination** | Real-time **Surface Cache GI** introduced in URP (URP-only, diffuse-only, completely replaces baked lightmaps; requires 4 steps: Static Batching OFF, `Graphics > Mesh Settings > Default Mesh Buffer Target = Raw`, `Surface Cache Global Illumination` Renderer Feature, and Volume override); **Enlighten Realtime GI is deprecated**. **Skinned Mesh Renderers** are not natively supported as Surface Cache GI contributors (use Light Probes / Runtime Light Probes API / APV fallback for animated characters). | Progressive Lightmapper (CPU/GPU) + **Adaptive Probe Volumes (APV)** |
| **Static Batching** | **Disabled by default** in new 6.7 URP/HDRP templates because Static Batching is incompatible with Surface Cache GI; rely on **SRP Batcher** + **GPU Resident Drawer** | Optional on legacy baked scenes, but prefer SRP Batcher / GPU Resident Drawer over Static Batching |
| **Dynamic Batching** | **Removed / obsolete** (since Unity 6.6) | Deprecated in 6.5; avoid relying on it |
| **Occlusion Culling** | **Baked Occlusion Culling is deprecated** (hidden in new 6.7 projects); use **GPU Resident Drawer** + **GPU Occlusion Culling** on **`Forward+` or `Deferred+`** (legacy `Forward`/`Deferred` unsupported; see [[Unity 6 URP Render Graph and Custom Shaders]]) | Baked static Occlusion Culling (`2-4 m` cells) still available alongside GPU Resident Drawer / GPU Occlusion Culling on `Forward+` or `Deferred+` |

For full APV brick-density setup, Surface Cache GI configuration, Forward+ light clustering, and shadow cascade budgets, see [[Unity 6 URP Lighting APV Surface Cache GI Forward Plus and Shadows]].

## 4. Adaptive Probe Volumes (APV) and Reflection Probes

- **Unity 6 APV** (for baked/mixed indirect lighting on `6000.3` LTS and baked `6000.7` LTS scenes):
  - Set `Light Probe System` in URP Lighting Settings to `Adaptive Probe Volumes` when combining indoor rooms with outdoor streets so dynamic NPCs and handheld props receive accurate indirect bounce and sky visibility.
  - Give exterior and interior walls solid thickness (`>= 0.20 m`) and configure Rendering Layers / Sky Occlusion so APV bricks do not leak outdoor moonlight into windowless basements.
- **Reflection Probes** (plus URP Screen Space Reflections in `6000.7` LTS):
  - One outdoor street-level `Box Projection` probe per distinct lighting mood (cool LED courtyard vs warm sodium corridor).
  - One dedicated interior `Box Projection` probe per room, tightly fitting walls/floor/ceiling so wet floors and glass reflect the actual room instead of outdoor blue sky!
  - Resolution: `128` for small rooms/night streets, `256` for glossy hero interiors, `Blend Distance = 1.0 - 2.0 m`.

## 5. Worked Transition: Rainy Outdoor Courtyard -> Apartment Interior

- Exterior courtyard: baked outdoor Reflection Probe (`128`, dark indigo sky + LED signs) + Surface Cache GI (`6000.7` LTS) or soft sodium baked bounce + APV (`6000.3` LTS).
- Entryway vestibule: overlapping transition Reflection Probe (`Blend Distance = 1.5 m`) so wet boots and metallic door handles transition smoothly.
- Apartment room: tight `Box Projection` Reflection Probe matching warm tungsten ceiling light (`2700K`), walls isolated from outdoor sky via `>= 0.20 m` solid thickness, and GPU Occlusion Culling via GPU Resident Drawer (`6000.7` LTS / `6000.3` LTS on `Forward+` or `Deferred+`; only bake legacy `2.0 m` Occlusion Culling cells if targeting a `6000.3` LTS project without GPU Resident Drawer).

## Common Mistakes

- Leaving `Generate Lightmap UVs` enabled on already-packed `UV2` meshes: scrambles islands and wastes half the atlas.
- Overlapping mirrored UVs inside `UV2` (fine on `UV1` albedo, fatal on `UV2` lightmap!): causes half the roof to bake solid black from another island.
- Turning **Static Batching** back ON in a Unity 6.7 LTS Surface Cache GI scene: breaks Surface Cache GI updates and bloats combined mesh memory; use GPU Resident Drawer + SRP Batcher instead (see [[Unity 6 URP Render Graph and Custom Shaders]]).
- Building new Unity 6.7 LTS pipelines around deprecated **Enlighten Realtime GI** or **Baked Occlusion Culling**: forces rework on future upgrades; adopt Surface Cache GI / Progressive Lightmapper + GPU Occlusion Culling instead.
- Relying on one global Reflection Probe in a wet night scene: causes indoor polished floors and kitchen chrome to glow bright blue with outdoor sky reflections.

## Checklist

- [ ] Hero and repeating props ship with `_LOD0`/`_LOD1`/`_LOD2` auto-wired into `LODGroup` and verified screen-height switches.
- [ ] Static baked-GI meshes have non-overlapping `UV2` with `4-8 px` padding (or Surface Cache GI configured cleanly in Unity 6.7 LTS).
- [ ] Static Batching remains OFF in Unity 6.7 LTS Surface Cache GI / GPU Resident Drawer scenes; SRP Batcher verified active.
- [ ] `Box Projection` Reflection Probes isolate every interior room from outdoor sky.
- [ ] Dynamic props and characters match environment lighting via Light Probes / Runtime Light Probes API / APV fallback (note: Surface Cache GI in `6000.7` LTS does not natively support `Skinned Mesh Renderers` as contributors).
- [ ] Culling verified via GPU Resident Drawer / GPU Occlusion Culling (or legacy Occlusion Visualization on `6000.3` LTS).

## Verified Primary References

- Unity 6.7 LTS Manual - What's New in Unity 6.7 (Surface Cache GI, SSR, AgX, defaults): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6.7 LTS Manual - Upgrade Guide to Unity 6.7 (Baked Occlusion Culling & Enlighten Realtime GI deprecation, Static Batching off by default): https://docs.unity3d.com/6000.7/Documentation/Manual/UpgradeGuideUnity67.html
- Unity 6.7 LTS Manual - Surface Cache GI Introduction and Setup: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/surface-cache-gi-introduction and https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/lighting/surface-cache-gi/set-up
- Unity 6.7 LTS & 6.3 LTS Manual - Progressive Lightmapper: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/configure/progressive-lightmapper and https://docs.unity.com/en-us/engine/6000.3/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/configure/progressive-lightmapper
- Unity 6.7 LTS & 6.3 LTS Manual - LOD Group Component Reference: https://docs.unity.com/en-us/engine/6000.7/manual/analysis/graphics-performance-profiling/simplifying-distant-meshes-with-level-of-detail-lod/class-lodgroup and https://docs.unity.com/en-us/engine/6000.3/manual/analysis/graphics-performance-profiling/simplifying-distant-meshes-with-level-of-detail-lod/class-lodgroup
