---
title: Unity 6 URP Lighting APV Surface Cache GI Forward Plus and Shadows
tags: [lighting, urp, apv, surface-cache-gi, forward-plus, shadows, agx, ssr, lightmapper, unity6]
status: verified
---

<!-- tldr:start -->
- Target Unity 6.7 LTS (`6000.7`) for real-time URP Surface Cache GI, AgX tone mapping (matching Blender 5.x AgX), Screen Space Reflections (SSR), and GPU Occlusion Culling; Enlighten Realtime GI and Baked Occlusion Culling are deprecated in 6.7 LTS.
- Use Unity 6.3 LTS (`6000.3`) and 6.7 LTS Adaptive Probe Volumes (APV) for automated per-pixel indirect GI, always paired with real-time direct shadows so dynamic and static objects keep crisp contact shadows.
- Choose the URP Rendering Path by project need: `Forward+` (default balanced PC/console), `Deferred+` (many overlapping local lights, GBuffer decals, Unity 6.7 SSR), or plain `Forward` (low-light mobile/WebGL/PSX avoiding tile-clustering cost). Both **`Forward+` and `Deferred+`** support Reflection Probe blending and GPU Resident Drawer / GPU Occlusion Culling.
- Control shadow cost first by capping Main Light cascade counts (1-4), tuning split distances to gameplay camera sightlines, and sizing the Additional Light shadow atlas tightly.
<!-- tldr:end -->

# Unity 6 URP Lighting APV Surface Cache GI Forward Plus and Shadows

Unity 6.7 LTS (6000.7) reshapes URP lighting by adding real-time Surface Cache GI, AgX tone mapping, and Screen Space Reflections while deprecating Enlighten Realtime GI and Baked Occlusion Culling (Unity 6.0 LTS reached EOL on 2026-10-16). Projects on Unity 6.3 LTS (6000.3) rely on Progressive Lightmapper + Adaptive Probe Volumes (APV) + Reflection Probes.

## 1. Choosing a URP Global Illumination Strategy (6.7 LTS vs 6.3 LTS)

| GI Mode | Unity Version | Best For | Key Constraints and Tradeoffs |
| --- | --- | --- | --- |
| Surface Cache GI (Real-time diffuse GI) | Unity 6.7 LTS (`6000.7`) | Dynamic time-of-day, destructible/moving architecture, fast lookdev without long lightmap bakes | **URP-only, diffuse-only, completely replaces baked lightmaps.** Setup requires ALL 4 steps: (1) disable Static Batching, (2) set `Graphics > Mesh Settings > Default Mesh Buffer Target = Raw`, (3) add `Surface Cache Global Illumination` Renderer Feature, (4) add `Lighting > Surface Cache Global Illumination` Volume override with bounded `Size`. **Skinned Mesh Renderers** are not natively supported as Surface Cache GI contributors (use Light Probes / Runtime Light Probes API / APV fallback for animated characters). Verify GPU budget on mid-range hardware. |
| Adaptive Probe Volumes (APV) + Baked Lightmaps | Unity 6.3 LTS and 6.7 LTS | Static interiors/exteriors, mobile/lower-end PC, deterministic night/horror lighting | Delivers per-pixel indirect bounce without manual probe grids; relies on real-time direct lights/shadows for sharp direct shadowing |
| Progressive GPU / CPU Lightmapper (Baked Indirect / Shadowmask) | Unity 6.3 LTS and 6.7 LTS | Static architecture requiring crisp baked contact bounce and lowest runtime GPU cost | Requires clean non-overlapping UV2 islands (see [[LODs Lightmaps and Reflection Probes in URP]]) |
| Enlighten Realtime GI | Deprecated in 6.7 LTS | Legacy maintenance projects only | Do not adopt for new Unity 6 projects; migrate dynamic GI to Surface Cache GI (6.7) or APV |

### Unity 6.7 LTS Lookdev Upgrades (AgX, SSR, Fixed Exposure)
- **AgX Tone Mapping**: Unity 6.7 LTS adds AgX inside URP Volume Tonemapping, matching Blender 5.x AgX lookdev so saturated emissives and bright highlights roll off identically between Blender and Unity.
- **Screen Space Reflections (SSR)**: Unity 6.7 LTS adds URP SSR for wet streets, puddles, and glossy floors; pair SSR with Reflection Probes as fallback for off-screen rays.
- **Fixed Exposure & Runtime Light Probe API**: 6.7 LTS supports Fixed Exposure workflows and runtime creation/removal of light probes for procedurally streamed rooms.
- Verify URP Volume overrides and post-processing setup with `using-unity` `urp-postprocessing` and [[URP Atmospheric Lighting Post-Processing and Readability]].

## 2. Adaptive Probe Volumes (APV) Setup and Anti-Leakage Rules

APV replaces manual Light Probe Groups by subdividing probe bricks automatically around scene geometry density.

Setup steps in Unity 6.3 LTS and 6.7 LTS:
1. Enable `Light Probe System = Adaptive Probe Volumes` inside your URP Asset.
2. Add a `Probe Volume` component covering your playable zones (Global or Local per zone) and adjust `Min/Max Probe Spacing` (`1 m` near detailed interiors, `3 - 9 m` across open streets, `27 m` distant shells) to control GPU memory and bake time.
3. Enable `Sky Occlusion` when combining sun/moonlit exteriors with sheltered interiors so indoor rooms darken naturally as sky visibility drops.
4. Always combine APV (indirect bounce) with real-time direct lighting and shadows: probe grids cannot represent sharp hard direct shadow edges on their own and look blocky if forced to carry direct shadowing.

Anti-leakage checklist for indoor-to-outdoor transitions:
- Model interior/exterior dividing walls with real thickness (`>= 0.20 m`) rather than single zero-thickness planes.
- Tune `Normal Bias`, `View Bias`, and `Virtual Offset` in the Lighting window APV panel so probes embedded inside walls push out toward valid air space instead of sampling dark wall interiors.
- Assign separate `Rendering Layer Masks` for sealed basements or windowless rooms adjacent to bright streets when bias tuning alone leaks light.

## 3. Rendering Paths (`Forward+`, `Deferred+`, and `Forward`) and Reflection Probe Blending

Choose `Rendering Path` on your Universal Renderer asset to match scene light density and platform budget:
- **`Forward+` (balanced PC/console default)**: clusters additional point/spot lights in screen-space tiles/depth slices (no legacy 8-light-per-object ceiling), blends overlapping Reflection Probes smoothly across doorways, and supports **GPU Resident Drawer + GPU Occlusion Culling**.
- **`Deferred+` (light-heavy interiors, decals, 6.7 SSR)**: handles dozens of overlapping local lights, GBuffer decals, and Unity 6.7 Screen Space Reflections cleanly; **also supports GPU Resident Drawer + GPU Occlusion Culling** (Unity 6.1+ / 6.3 LTS / 6.7 LTS).
- **Plain `Forward` (low-light mobile / WebGL / PSX)**: avoids tile-clustering overhead when scenes keep <= 8 lights per object and do not require GPU Resident Drawer.

Reflection Probe placement budgets:
- One `Box Projection` probe per distinct indoor room (`128` resolution for matte/dim rooms, `256` for glossy hero spaces) tightly fitted to room bounds so interior floors never reflect outdoor sky.
- Transition probes at doorways and courtyards with `Blend Distance = 1.0 - 2.0 m`.
- Keep total active realtime reflection probes at `0` on mobile and at most `1` time-sliced probe on PC (prefer baked probes + 6.7 LTS SSR).

## 4. Shadow Cascades and Shadow Atlas Budgets

Shadow cascades apply exclusively to the **Main Directional Light** (configured in the active URP Asset under `Shadows`). Additional point/spot lights draw into a shared **Additional Lights Shadow Atlas** (note each point light consumes 6 cubemap shadow faces in the atlas!).

| Platform / Quality Tier | Main Light Resolution | Cascade Count | Typical Cascade Splits | Max Shadow Distance | Additional Lights Atlas |
| --- | --- | --- | --- | --- | --- |
| Mobile / WebGL Low-Mid | `1024 - 2048` | `1 - 2` | `35% / 100%` (2 cascades) | `25 - 45 m` | `512 - 1024` (0-1 shadow casters) |
| PC Indie / Mid (1080p 60 FPS) | `2048` | `3 - 4` | `10% / 25% / 55% / 100%` | `50 - 80 m` | `2048` (2-4 active shadow casters) |
| PC High / Current Console | `2048 - 4096` | `4` | `8% / 20% / 45% / 100%` | `80 - 150 m` | `4096` (4-8 active shadow casters) |

Shadow quality and cost rules:
- Tighten `Max Shadow Distance` to match fog or corridor sightlines (for example, `50 - 65 m` in a foggy night street): every meter wasted beyond camera visibility reduces texel density near the player.
- Keep `Cascade 0` tight (`8 - 12%` of Max Distance) so foreground characters and weapon shadows stay crisp without jumping to `4096` resolution.
- Tune `Normal Bias` first to eliminate shadow acne on angled surfaces, then adjust `Depth Bias` minimally to avoid detached "peter-panning" shadows under boots and wheels.
- Disable `Cast Shadows` on small clutter props, distant LOD shells, light cones, and transparent VFX particles.
- Verify real shadow pass cost in Frame Debugger and Profiler. See [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]].

## Common Mistakes

- Enabling Static Batching on a new Unity 6.7 LTS Surface Cache GI scene: breaks per-object surface cache tracking (Unity disables Static Batching by default in new 6.7 URP templates for this reason).
- Relying on APV alone without real-time direct shadows: produces blurry, stepped shadows under characters and furniture.
- Turning on real-time shadows on 6 point lights inside a small room: point lights consume 6 atlas slices each (36 shadow passes per frame), crashing GPU frame time and shrinking every shadow slice to blurry low resolution.
- Setting `Max Shadow Distance = 300 m` inside an interior or foggy corridor where visibility ends at `60 m`: throws away 80% of shadow-map precision.
- Leaving plain `Forward` instead of `Forward+` or `Deferred+` on a multi-lamp street: lights abruptly snap off when more than 8 lights touch a road ribbon, and GPU Resident Drawer cannot activate.
- Using zero-thickness single-sided planes between outdoors and indoors with APV: causes severe sky/moonlight bleeding across walls.

## Checklist

- [ ] Target GI strategy chosen deliberately: Surface Cache GI (all 4 setup steps + Light Probe/APV fallback for `Skinned Mesh Renderers` in Unity 6.7 LTS dynamic scenes) or APV + Progressive Lightmapper (6.3/6.7 LTS static/baked scenes); Enlighten Realtime GI avoided.
- [ ] Universal Renderer `Rendering Path` chosen deliberately (`Forward+` balanced default, `Deferred+` for heavy local lights/decals/SSR, or plain `Forward` for low-light mobile/WebGL/PSX).
- [ ] APV wall thickness `>= 0.20 m`, Sky Occlusion configured, and `Normal Bias`/`Virtual Offset` verified with zero light leaks.
- [ ] Main Light `Cascade Count`, splits, and `Max Shadow Distance` tuned to actual gameplay sightlines and fog cutoff.
- [ ] Additional Light shadow casters capped tightly (spot lights preferred over 6-face point lights wherever directional pools work).
- [ ] Interior `Box Projection` Reflection Probes isolate every room from outdoor sky (paired with SSR in 6.7 LTS where budgeted).
- [ ] Shadow pass cost and light count verified in Frame Debugger and URP Rendering Debugger.

## Verified Primary References

- Unity 6.7 LTS Release Notes and Upgrade Guide (Surface Cache GI, AgX, SSR, Static Batching default, Enlighten/Baked Occlusion deprecation): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html and https://docs.unity3d.com/6000.7/Documentation/Manual/UpgradeGuideUnity67.html
- Unity 6.7 LTS Surface Cache GI Introduction and Setup: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/surface-cache-gi-introduction and https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/lighting/surface-cache-gi/set-up
- Unity 6.7 LTS and 6.3 LTS Adaptive Probe Volumes Manual: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/probevolumes.html and https://docs.unity3d.com/6000.3/Documentation/Manual/urp/probevolumes.html
- Unity 6.7 LTS and 6.3 LTS Progressive Lightmapper Manual: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/configure/progressive-lightmapper and https://docs.unity.com/en-us/engine/6000.3/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/configure/progressive-lightmapper
- Unity 6.7 LTS and 6.3 LTS Shadow Cascades Manual: https://docs.unity3d.com/6000.7/Documentation/Manual/shadow-cascades-use.html and https://docs.unity3d.com/6000.3/Documentation/Manual/shadow-cascades-use.html
- Unity 6.7 LTS and 6.3 LTS URP Performance Configuration: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/configure-for-better-performance.html and https://docs.unity3d.com/6000.3/Documentation/Manual/urp/configure-for-better-performance.html
