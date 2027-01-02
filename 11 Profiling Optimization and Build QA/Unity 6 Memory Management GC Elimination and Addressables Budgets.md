---
title: Unity 6 Memory Management GC Elimination and Addressables Budgets
tags: [memory, gc, memory-profiler, addressables, zero-alloc, zlinq, optimization, unity6]
status: verified
---

<!-- tldr:start -->
- Track all four Unity memory domains separately on target hardware using the Memory Profiler package (`com.unity.memoryprofiler`): Managed Heap, Native Engine, Graphics/VRAM, and Untracked/Executable.
- Diff two Memory Profiler snapshots across a repeated gameplay or scene-transition loop to catch leaked `Texture2D`, `RenderTexture`, `Material`, and un-released Addressables handles before shipping.
- Target `0 B/frame` steady-state managed GC allocations during active gameplay (`NonAlloc` physics/collections, pre-sized buffers, `StringBuilder`, zero-alloc Cysharp `ZLinq`/`UniTask`/`MemoryPack`, and Incremental GC as a safety net, not a leak cure).
- Manage Addressables 2.10 (`com.unity.addressables@2.10`) strictly by group and reference count: pair every `LoadAssetAsync`/`InstantiateAsync` with `Release`/`ReleaseInstance` and isolate small UI icons from large level bundles.
<!-- tldr:end -->

# Unity 6 Memory Management GC Elimination and Addressables Budgets

Memory leaks and garbage-collection stalls crash mobile/console builds and cause jarring micro-stutters on desktop PCs. Unity 6.7 LTS (6000.7) and Unity 6.3 LTS (6000.3) combine the Memory Profiler package, Incremental GC, zero-allocation C# patterns, and Addressables 2.10 to keep RAM and VRAM flat across multi-hour play sessions.

## 1. The Four Unity Memory Domains

Never read only one total RAM number. Separate where bytes live inside `Window > Analysis > Memory Profiler`:

| Memory Domain | What Lives Here | Typical Leak / Bloat Culprits |
| --- | --- | --- |
| Managed (C# Heap) | C# classes, arrays, strings, closures, `List<T>` backing stores, boxed structs | Per-frame LINQ/closures, unsubscribed C# events retaining scene controllers, unbounded caches |
| Native (Engine C++) | `Mesh`, `Texture2D` CPU copies, `AudioClip`, `Shader`, `AssetBundle` headers, `GameObject` | `Read/Write Enabled` left ON (doubles mesh/texture cost), `Decompress On Load` on 4-min audio, orphaned `new Material()` / `new Texture2D()` |
| Graphics (VRAM / GPU) | GPU texture mips, `RenderTexture`, shadow atlases, lightmaps, APV/Surface Cache GI buffers | Uncompressed `RGBA32` textures, unused 4K hero maps on small props, leaked `RenderTexture.GetTemporary` without `ReleaseTemporary` |
| Executable and Untracked | Engine binaries, IL2CPP code, native plugins (FMOD/Wwise), OS driver buffers | Unstripped managed/native assemblies, bloated `Resources/` index, audio banks never unloaded |

## 2. Memory Profiler Snapshot Diff Workflow

Use `com.unity.memoryprofiler` on a standalone Development Build (Editor snapshots include Inspector/AssetDatabase caches that distort results):

1. Launch the standalone Development Player, load into the main hub or level 1, and wait 5 seconds for startup allocations to settle.
2. Capture **Snapshot A (Baseline)** via `Window > Analysis > Memory Profiler`.
3. Play a representative 3-5 minute loop, transition cleanly to level 2 and back to level 1 (repeat twice so one-time lazy initializations stabilize).
4. Trigger `GC.Collect()` + `Resources.UnloadUnusedAssets()` in a debug hook (optional, to expose truly pinned leaks vs deferred reclamation) and capture **Snapshot B (Post-Loop)**.
5. Open **Compare Snapshots (A vs B)** -> **All Of Memory** and **Unity Objects**:
   - Any `Texture2D`, `Mesh`, `Material`, `AudioClip`, or `ScriptableObject` count growing strictly per scene transition is a hard leak.
   - Inspect `References` / `Referenced By` on leaked objects to find the exact static field, singleton event, or unreleased Addressables handle keeping it alive.
6. For automated CI memory auditing, reference Unity CSE Consulting's `MemorySnapshotDataTools` (Unity Companion License, reference only) to parse `.snap` files into DuckDB/SQLite and generate HTML diff reports.

## 3. GC Allocation Elimination and Incremental GC

Enable **Incremental GC** (`Project Settings > Player > Other Settings > Use incremental GC`) so collections slice across multiple frames (~1-2 ms budget) instead of pausing 15-40 ms. However, Incremental GC does NOT cure steady-state allocations: continuous per-frame garbage still triggers frequent collections and heap expansion.

Zero-allocation C# rules for `Update()`, `FixedUpdate()`, `LateUpdate()`, and UI ticks:

| Allocating Anti-Pattern | Zero-Allocation Replacement |
| --- | --- |
| `Physics.RaycastAll` / `OverlapSphere` (allocates array every call) | `Physics.RaycastNonAlloc` / `Physics.OverlapSphereNonAlloc` into pre-allocated reusable array |
| `System.Linq` (`Where`, `Select`, `ToList`) in hot loops | Simple `for` loops, or MIT **Cysharp ZLinq** (struct-based zero-alloc LINQ) |
| String concatenation `$"HP: {hp}"` every frame | Update UI text only on value change; reuse `StringBuilder` or `Span<char>` formatting |
| Lambda closures capturing local/member variables per call | Static delegates, cached delegate fields, or struct callbacks |
| `new WaitForSeconds(0.5f)` inside Coroutines | Cached `WaitForSeconds` fields, or Unity 6 `Awaitable` / MIT **Cysharp UniTask** (see [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]) |
| `GetComponents<T>()` returning fresh array | `GetComponents(List<T> reusableList)` overload |
| `foreach` over `IEnumerable<T>` interface | Iterate concrete `List<T>` / array / `NativeArray<T>` directly (struct enumerator, zero boxing) |
| `material` property access (`renderer.material.color = ...`) | Mutates and leaks a new `Material` instance per call! Use `sharedMaterial` or explicit pooled/disposed instances |

Verify `GC.Alloc = 0 B` across 300 steady-state frames in Unity Profiler Hierarchy (`GC Alloc` column). Also reference MIT **Cysharp MemoryPack** when binary serialization throughput and zero-GC save/network payloads matter.

## 4. Addressables 2.10 Memory Management and Bundle Hygiene

Adopt Addressables (`com.unity.addressables@2.10`, latest `2.10.4` compatible with Unity 6.3 LTS and 6.7 LTS) when memory budgets, multi-level streaming, localization packs, DLC, mobile/console/WebGL limits, or build-size discipline require explicit AssetBundle lifecycle control (small desktop indie games under ~200-300 MB or jams can use direct scene/prefab references while still avoiding `Assets/Resources/` bloat). Route C# loader API patterns to `_upstream` `tools-unity-addressables`; enforce these memory rules when Addressables is in use:

### Reference Counting and Handle Leaks
- Every `Addressables.LoadAssetAsync<T>` call returns an `AsyncOperationHandle<T>` and increments the asset's internal reference count by 1.
- You MUST release every handle (`Addressables.Release(handle)`) when its owning system or scene unloads.
- Every `Addressables.InstantiateAsync` call MUST be paired with `Addressables.ReleaseInstance(instance)` (calling `Destroy(instance)` without `ReleaseInstance` leaks the underlying handle unless explicitly released).
- Monitor active bundle/asset reference counts using the **Addressables Profiler module** (the legacy Addressables Event Viewer / `Send Profiler Events` was **removed in Addressables 2.0 / v2.0.3+**): enable `Editor Preferences > Addressables > Debug Build Layout`, switch Play Mode Script to `Use Existing Build`, and open `Window > Analysis > Profiler` -> `Profiler Modules` -> **`Addressable Assets`**. Every level bundle ref count must drop cleanly back to `0` after unloading that level.

### AssetBundle Granularity and Pinning Traps
Addressables loads and unloads **entire AssetBundles**, not individual assets inside a bundle! Memory for an AssetBundle stays resident until **every single asset** inside that bundle has a reference count of `0`:
- **Never mix lifecycle tiers in one Addressables Group**: putting a 50 KB HUD icon (pinned for the whole game) into the same group as 150 MB of Level 1 textures pins all 150 MB in RAM forever, even after Level 1 unloads.
- Split groups by **unloading lifecycle**: `Core_AlwaysResident` (HUD, player rig, core audio), `Shared_Common` (shared trim sheets, common props), `Level_01`, `Level_02`, `Audio_Localized`.
- Run **Addressables Analyze > Check Duplicate Bundle Dependencies** before every milestone build: an un-addressed shared texture referenced by two separate groups gets duplicated into BOTH AssetBundles, doubling both disk build size and runtime RAM. Move shared dependencies into an explicit `Shared_Common` group.
- Avoid `Assets/Resources/` for gameplay content: every asset inside any `Resources/` folder ships unconditionally in the build and bloats startup lookup tables.

## Common Mistakes

- Calling `renderer.material` in `Update()` or spawn code without destroying the cloned material in `OnDestroy()`: silently leaks thousands of native `Material` instances across a play session.
- Calling `Destroy(go)` on an object spawned via `Addressables.InstantiateAsync` while forgetting `Addressables.ReleaseInstance(go)`: keeps the AssetBundle pinned at ref-count > 0 forever.
- Packing `Pack Together` on a giant catch-all Addressables group containing both menus and level scenes: prevents level RAM from ever freeing.
- Calling `Resources.UnloadUnusedAssets()` mid-combat or on every UI screen close: triggers a heavy synchronous object-graph scan hitch. Reserve it strictly for loading screens.
- Trusting Unity Editor Memory Profiler numbers as final console/mobile RAM budgets: always capture `.snap` files from a standalone Development Build on target hardware.
- Relying on Incremental GC to excuse 50 KB/frame of LINQ and string allocations: still causes heap growth, L2 cache thrashing, and eventual GC spikes.

## Checklist

- [ ] Standalone Development Build Memory Profiler snapshot diff (A vs B across 2+ scene loops) shows zero monotonic object leaks.
- [ ] Steady-state gameplay `GC.Alloc` verified at `0 B/frame` (or `< 512 B` rare event cap) in Unity Profiler.
- [ ] Incremental GC enabled; zero `LINQ`, `RaycastAll`, or uncached string formatting in `Update()`/`FixedUpdate()`.
- [ ] `Read/Write Enabled` disabled on all textures and meshes except explicitly CPU-sampled assets.
- [ ] Addressables Profiler module (`Addressable Assets`, with `Debug Build Layout` + `Use Existing Build`) confirms level bundle ref counts return to `0` on scene unload.
- [ ] Addressables Analyze (`Check Duplicate Bundle Dependencies`) returns zero unplanned asset duplications across groups.
- [ ] `Assets/Resources/` holds zero large levels, textures, or long audio clips.

## Verified Primary References

- Unity Memory Profiler Package Manual (`com.unity.memoryprofiler`): https://docs.unity3d.com/Manual/com.unity.memoryprofiler.html
- Unity Memory Profiler Module Reference: https://docs.unity3d.com/Manual/ProfilerMemory.html
- Unity Addressables 2.10 Manual and Memory Management: https://docs.unity3d.com/Packages/com.unity.addressables@2.10/manual/index.html and https://docs.unity3d.com/Packages/com.unity.addressables@2.10/manual/MemoryManagement.html
- Unity 6 Ebook - Ultimate Guide to Profiling Unity Games: https://unity.com/resources/ultimate-guide-to-profiling-unity-games-unity-6
- Unity CSE Consulting MemorySnapshotDataTools (Unity Companion License, reference only): https://github.com/Unity-Technologies/MemorySnapshotDataTools
- Cysharp Zero-Allocation Unity Libraries (MIT License - ZLinq, UniTask, MemoryPack, R3): https://github.com/cysharp
