---
name: unity-profiling-qa
description: "Profile, optimize, memory-audit, and automate QA for Unity 6.7 LTS (and 6.3 LTS) builds: 30/60/120 FPS sub-budgets, Unity Profiler and Job profiling, Frame Debugger Hybrid Batch Groups, URP Rendering Debugger, RenderDoc captures, Memory Profiler snapshot diffs, GC elimination, Addressables 2.10 Profiler module, UTF 1.5/1.6+ / Performance Testing / Graphics Test Framework, Build Analysis, and headless CI."
---

# Unity Profiling, Optimization, and Build QA

Use Pillar 11 guides in UnityArtVault whenever triaging frame spikes, memory growth, GC stalls, shader overdraw, build bloat, or CI test gates.

## Workflow

1. Query relevant guides:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<profiling or qa topic>"`
   Core notes:
   - `Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage`
   - `Unity 6 Memory Management GC Elimination and Addressables Budgets`
   - `Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA`
   - `Automated Unity Asset Verification Checklist`
2. Establish baseline numbers first (target frame ms budget, CPU vs GPU bound, Managed/Native/Graphics memory snapshot) before optimizing.
3. In Unity 6 URP, use `Window > Analysis > Rendering Debugger` (Overdraw view, `Strip Debug Variants` OFF for dev builds) rather than legacy Scene View Overdraw.
4. For Addressables 2.10 memory audits, use the **`Addressable Assets` Profiler module**, `Debug Build Layout`, and `Use Existing Build` (the legacy Addressables Event Viewer / `Send Profiler Events` was removed in 2.0+).
5. Write compiling Performance Testing benchmarks with `yield return Measure.Frames().WarmupCount(30).MeasurementCount(180).Run();` and sample per-frame managed allocations via `ProfilerRecorder.StartNew(ProfilerCategory.Memory, "GC Allocated In Frame")` + `Measure.Custom`.
6. Defer to `using-unity` (`unity-pipeline`, `unity-cli`) for live Editor CLI automation and headless builds; note `unity command render_graph` requires a live Editor Pipeline with the Render Graph Viewer open (not guaranteed in headless `-nographics` CI). Treat `Project Auditor` (built-in 6.4+), Build Analysis (6.6+), and UTF `1.5`/`1.6`+ tests as pre-release gates; avoid `ManagedStrippingLevel.Low` (marked for deprecation, obsolete `CS0618` in Unity `7000.0`).

## Reproducible handoff

For a repeated defect, identify the exact test case and missing observation before optimizing. Use **Claim, Probe and Failure Control** in [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]] to choose the smallest discriminating probe. If another agent will reuse the procedure, run it with the project-local fieldbook and keep only a trigger, short method, test identity and tracked inputs. Read **Recall a Tested Procedure** in [[Persistent Project Memory]] for the command. Do not substitute an EditMode pass for target-device performance or matched visual evidence.
