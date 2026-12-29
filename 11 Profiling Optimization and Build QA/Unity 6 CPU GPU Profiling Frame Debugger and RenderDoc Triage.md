---
title: Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage
tags: [profiling, performance, profiler, frame-debugger, renderdoc, project-auditor, urp, unity6]
status: verified
---

<!-- tldr:start -->
- Always profile a standalone Development Build on target hardware, never Editor Play Mode FPS; record repeatable worst-case routes and report median plus p95/p99 frame times.
- Separate CPU-bound vs GPU-bound frames first in Unity Profiler Timeline (`Gfx.WaitForPresentOnGfxThread` signals GPU bound; `PlayerLoop` / `Camera.Render` signals CPU bound; `GC.Collect` signals managed allocation spikes).
- Use Unity 6.7 LTS built-in Job profiling (CPU Usage Profiler experimental New Timeline view), Project Auditor (built-in since 6.4, URP analyzer in 6.6), Frame Debugger (`Hybrid Batch Group`), URP Rendering Debugger, and live-Editor `unity command render_graph` (requires `com.unity.pipeline` and an open Render Graph Viewer window) before touching code.
- Capture slow GPU frames in RenderDoc (MIT) directly from the Unity Editor tab (Vulkan/D3D11/D3D12) to root-cause shader pressure, shadow passes, and pixel overdraw.
<!-- tldr:end -->

# Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage

Optimization without measurement wastes engineering time on non-bottlenecks. Unity 6.7 LTS (6000.7) and Unity 6.3 LTS (6000.3) ship an end-to-end profiling stack (Unity Profiler, built-in Job profiling in 6.7, Project Auditor, Frame Debugger, URP Rendering Debugger, and native RenderDoc integration).

## 1. Frame Time Budgets (30, 60, and 120 FPS)

Lock per-subsystem ceilings before optimizing so fixes hold across milestones (see also [[Asset Budgets by Genre and Platform]]):

| Target FPS | Total Frame | CPU Main Thread Ceiling | CPU Subsystem Split (Scripts / Physics / Render Submit / UI+Audio) | GPU Ceiling |
| --- | --- | --- | --- | --- |
| 30 FPS | `33.33 ms` | `<= 24.0 ms` | `8.0 / 4.0 / 8.0 / 4.0 ms` | `<= 28.0 ms` |
| 60 FPS | `16.67 ms` | `<= 12.0 ms` | `4.0 / 2.0 / 4.0 / 2.0 ms` | `<= 14.0 ms` |
| 120 FPS | `8.33 ms` | `<= 6.0 ms` | `2.0 / 1.0 / 2.0 / 1.0 ms` | `<= 7.0 ms` |

Baseline measurement discipline:
1. Build a standalone **Development Build** with `Autoconnect Profiler` enabled (or attach over TCP/USB to target mobile/console hardware). Never treat Unity Editor frame times as ground truth (Scene view, Inspector redraws, and Editor overhead skew both CPU and GPU timelines).
2. Establish a deterministic worst-case camera/gameplay route (fixed seed or scripted flythrough).
3. Run a second diagnostic capture with VSync off (`QualitySettings.vSyncCount = 0`, `Application.targetFrameRate = -1`) to expose true CPU vs GPU headroom, then restore target VSync/caps for verification.
4. Measure at least 3 runs before and after every optimization and compare `p50` and `p95`/`p99` frame times.

## 2. CPU vs GPU Bound Triage in Unity Profiler

Open `Window > Analysis > Profiler` and inspect **Timeline** view first (switch to Hierarchy only to sort self-time offenders inside a known spike).

| Dominant Profiler Marker | Bottleneck Class | First Diagnostic Step |
| --- | --- | --- |
| `Gfx.WaitForPresentOnGfxThread` or `Semaphore.WaitForSignal` (main thread) | **GPU-bound, VSync wait, OR CPU worker/Render Thread wait** | `Gfx.WaitForPresentOnGfxThread` includes VSync waits; `Semaphore.WaitForSignal` on main thread also indicates waiting on CPU worker jobs or Render Thread (CPU render-submit bound). Confirm via Timeline Render Thread / GPU queues before opening Frame Debugger, URP Rendering Debugger Overdraw, or RenderDoc. |
| `WaitForTargetFPS` | **VSync / Frame Cap Idle** (not a bug) | Temporarily disable VSync/cap to measure true remaining headroom |
| `BehaviourUpdate` / `FixedBehaviourUpdate` / custom scripts | **CPU Script-bound** | Add lightweight `ProfilerMarker` scopes (never rely on Deep Profiling for real ms totals); eliminate `O(N^2)` loops, GetComponent scans, and unpooled spawns |
| `RenderPipelineManager.DoRenderLoop_Internal` / `Camera.Render` / `DrawRendererList` | **CPU Render-Submit-bound** | Check SRP Batcher breaks in Frame Debugger, enable GPU Resident Drawer (`Forward+`), reduce unique materials and shadow-casting lights |
| `GC.Collect` / `GC.Alloc` spikes | **Managed Allocation Hitch** | Fix allocations in hot loops (see [[Unity 6 Memory Management GC Elimination and Addressables Budgets]]) |
| `Physics.Simulate` / `Physics.FixedUpdate` | **CPU Physics-bound** | Check `Maximum Allowed Timestep` spiral of death, simplify complex `MeshCollider` shapes, trim Layer Collision Matrix |

### Unity 6.7 LTS Profiler Upgrades and Static Triage
- **Built-in Job Profiling (Unity 6.7 LTS)**: Lives inside the CPU Usage Profiler's experimental **New Timeline** view, natively tracking Job System worker scheduling and sync-point stalls (`JobHandle.Complete()` blocking the main thread), alongside a dedicated Web Requests Profiler module.
- **Project Auditor (Built-in since Unity 6.4, expanded in 6.6)**: Open `Window > Analysis > Project Auditor` for static whole-project audits covering C# hot-path allocations, URP graphics misconfigurations (URP Settings Analyzer), shader variant bloat, and static-state cleanup warnings.
- **Custom Instrumentation**: Wrap high-cost gameplay loops in zero-alloc `ProfilerMarker` (`using (s_Marker.Auto())`) and read hardware GPU timings with `FrameTimingManager` (see `_upstream` `tools-unity-profiling` for C# marker code patterns and `performance-optimization` for the cross-engine triage loop).

## 3. Frame Debugger and URP Rendering Debugger

### Frame Debugger (`Window > Analysis > Frame Debugger`)
Step through every GPU event in a single URP Render Graph frame:
1. Verify Render Graph pass count and confirm fullscreen blits merge cleanly without redundant copy passes.
2. Expand opaque geometry passes and confirm **SRP Batcher** batching and GPU Resident Drawer **`Hybrid Batch Group`** entries.
3. Click any split draw call and read Unity's exact `Why this draw call can't be batched with the previous one` line (common culprits: mismatched `UnityPerMaterial` CBUFFER, `MaterialPropertyBlock` breaking SRP Batcher, differing shader keywords, or different shadow/lightmap states).
4. Count shadow caster draws inside `MainLightShadow` and `AdditionalLightsShadow` passes.
5. In Unity 6.7 LTS, automate live-Editor Render Graph pass inspection (`unity command render_graph` via `com.unity.pipeline`). Note: official Unity 6.7 docs require `com.unity.pipeline` **and** an open **Render Graph Viewer** window (`Window > Analysis > Render Graph Viewer`); do not promise headless `-batchmode -nographics` CI execution until verified on a live `6000.7` build.

### URP Rendering Debugger (`Window > Analysis > Rendering Debugger`)
- Switch `Rendering > Overdraw Mode` to `Transparent` or `All` to locate fill-rate hotspots from particles, foliage alpha cards, and overlapping UI.
- Inspect `Material > Lighting Complexity` to find meshes hit by excessive Forward+ light clusters.
- Inspect GPU Resident Drawer visible vs GPU-culled instance metrics.
- Remember: disable `Strip Debug Variants` in `Project Settings > Graphics > URP` when building a Development Player for Rendering Debugger use, then re-enable stripping for Release builds.

## 4. RenderDoc GPU Capture Workflow (Unity 6)

When Frame Debugger shows a single opaque, shadow, or post-process pass consuming > 3-4 ms on the GPU, capture the frame in **RenderDoc** (MIT License, v1.47, supports Vulkan, D3D11, and D3D12):

1. Install RenderDoc on your workstation and open your Unity 6 project using a supported graphics API (`Vulkan`, `Direct3D11`, or `Direct3D12`).
2. Right-click the **Game** or **Scene** view tab header and select **Load RenderDoc** (or capture a standalone Development Player directly from RenderDoc's Launch Application tab for true release-like GPU timing).
3. Click the RenderDoc camera capture icon on the viewport toolbar to snapshot one exact URP Render Graph frame.
4. Inside RenderDoc's **Event Browser**, toggle **Duration** timings to rank GPU passes by actual hardware milliseconds (do not guess from draw count alone).
5. On the slowest pass:
   - Check **Texture Viewer > Pixel History** on bright/slow pixels to count exact fragment shader executions per pixel (overdraw).
   - Check **Pipeline State > Fragment Shader** to inspect texture sample count, unused G-buffer/depth fetches, and ALU instruction / register pressure.
   - Check bound textures for oversized uncompressed formats (`RGBA32` / `RGBAHalf` where `BC7`/`ASTC` belongs) or missing mipmaps causing texture-cache thrashing.

## Common Mistakes

- Profiling with **Deep Profiling** enabled and quoting those millisecond numbers as real frame budgets: Deep Profiling injects instrumentation on every C# method call and inflates CPU times by 2x-10x. Use targeted `ProfilerMarker` scopes instead.
- Optimizing CPU C# loops when the main thread sits inside `Gfx.WaitForPresentOnGfxThread`: yields zero FPS gain because the frame is GPU-bound.
- Profiling only in the Unity Editor at 1/4 viewport scale: hides both GPU fill-rate bottlenecks and IL2CPP/player runtime behavior.
- Leaving `MaterialPropertyBlock` calls on URP meshes: silently kicks objects out of the SRP Batcher (use GPU Resident Drawer or instanced shader variants instead).
- Ignoring `p95` and `p99` frame spikes while celebrating a 60 FPS average: periodic shader compilation or GC hitches ruin player feel even when average FPS looks green.

## Checklist

- [ ] Baseline captured on standalone Development Build on target hardware (`p50`, `p95`, `p99` recorded).
- [ ] Frame classified strictly as CPU-bound, GPU-bound, or Memory/GC-bound before editing code or art.
- [ ] Project Auditor run with critical URP and C# hot-path warnings resolved.
- [ ] Frame Debugger confirms SRP Batcher and GPU Resident Drawer (`Hybrid Batch Group`) batching with zero unexplained splits.
- [ ] URP Rendering Debugger Overdraw and Lighting Complexity checked on worst-case camera angles.
- [ ] RenderDoc hardware duration capture inspected for any GPU pass exceeding its ms sub-budget.
- [ ] Post-fix re-measurement repeated across 3 runs on identical route and hardware.

## Verified Primary References

- Unity 6 Ebook - Ultimate Guide to Profiling Unity Games: https://unity.com/resources/ultimate-guide-to-profiling-unity-games-unity-6
- Unity 6 Ebook - Optimize Console and PC Game Performance: https://unity.com/resources/console-pc-game-performance-optimization-unity-6
- Unity 6 Ebook - Optimize Mobile, XR, and Web Game Performance: https://unity.com/resources/mobile-xr-web-game-performance-optimization-unity-6
- Unity Frame Debugger Manual: https://docs.unity3d.com/Manual/FrameDebugger.html
- Unity 6.7 LTS and 6.3 LTS URP Rendering Debugger Reference: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/features/rendering-debugger-reference.html and https://docs.unity3d.com/6000.3/Documentation/Manual/urp/features/rendering-debugger-reference.html
- Unity 6.7 LTS and 6.3 LTS RenderDoc Integration Manual: https://docs.unity3d.com/6000.7/Documentation/Manual/RenderDocIntegration.html and https://docs.unity3d.com/6000.3/Documentation/Manual/RenderDocIntegration.html
- RenderDoc Open-Source Graphics Debugger (MIT License): https://github.com/baldurk/renderdoc
- Unity 6.7 LTS and 6.6 Release Notes (Built-in Job Profiling, Project Auditor URP Analyzer, `render_graph` CLI): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html and https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
