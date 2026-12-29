---
title: Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA
tags: [testing, qa, ci, utf, performance-testing, screenshot-regression, build-size, il2cpp, docker, unity6]
status: verified
---

<!-- tldr:start -->
- Run a five-layer Unity 6 QA pyramid in CI: Static/Asset Audit, EditMode unit/asset tests (seconds), PlayMode integration tests, Performance Testing Package (`com.unity.test-framework.performance@6.7` core) frame/memory soak tests, and Graphics Test Framework (`ImageAssert.AreEqual`) screenshot regressions.
- Account for Unity 6.6+/6.7 LTS disabling Domain Reload on Enter Play Mode by default: reset all static caches inside `[SetUp]`/`[TearDown]`, `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]`, or Unity 6.6+/6.7 `[AutoStaticsCleanup]` / `[NoAutoStaticsCleanup]`.
- Audit player size and stripping with Unity 6.6+ built-in Build Analysis, `com.unity.build-report-inspector`, IL2CPP Managed Stripping (`Minimal`/`Medium`/`High` + `link.xml`), and clear Build Profile Asset Import Overrides before release.
- Drive interactive Editor/Player testing, compilation, and screenshots through `using-unity` `unity-pipeline` and `unity-cli`, and run deterministic Linux CI builds in Unity 6.7 LTS headless Docker (`unity/editor-base`).
<!-- tldr:end -->

# Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA

Manual playtesting catches game-feel and artistic flaws; automated test gates catch broken prefabs, frame-time regressions, memory leaks, shader visual breaks, and build bloat before a milestone reaches players. Target Unity 6.7 LTS (6000.7) for new pipelines and Unity 6.3 LTS (6000.3) for active maintenance.

## 1. The Unity 6 Automated QA Pyramid

| Layer | Package / Tool | Speed | Runs Headless (`-nographics`)? | What It Catches |
| --- | --- | --- | --- | --- |
| 1. Static and Asset Audit | Project Auditor (built-in 6.4+) + EditMode Asset Validators | `5 - 30 s` | Yes | Bad texture sRGB/Read-Write flags, missing shaders, forbidden `AudioClip.Create`, URP misconfigs, orphaned `.meta` (see [[Automated Unity Asset Verification Checklist]]) |
| 2. EditMode Unit Tests | `com.unity.test-framework@1.6` (`1.5`/`1.6`+ core embedded in Unity 6) | `5 - 30 s` | Yes | Pure C# combat math, save migration schemas, ScriptableObject tables, state transitions |
| 3. PlayMode Integration Tests | `com.unity.test-framework@1.6` (`1.5`/`1.6`+ core embedded in Unity 6) | `1 - 5 min` | Yes (physics/logic) / GPU needed for render | Scene loading, input-to-character response, UI Toolkit focus/click flows, Addressables release checks |
| 4. Performance and Soak Tests | `com.unity.test-framework.performance@6.7` (core in 6.6+) | `3 - 30 min` | GPU runner required for real render budgets | Frame-time `p95`/`p99` regressions, `GC.Alloc` spikes, multi-minute memory leak drift |
| 5. Visual Screenshot Regression | `com.unity.testframework.graphics@8.0` (`ImageAssert.AreEqual`) | `2 - 10 min` | GPU runner required | Broken URP Render Graph passes, pink shaders, tonemapping/lighting shifts, UI layout clipping |

## 2. Unity Test Framework (UTF 1.5 / 1.6+) and Headless CLI Execution

Keep EditMode and PlayMode test assemblies isolated with `defineConstraints: ["UNITY_INCLUDE_TESTS"]` and `overrideReferences: true` (`nunit.framework.dll`). Route detailed NUnit mocking and assembly JSON templates to `_upstream` `tools-unity-test-framework`.

### Domain Reload OFF Hygiene (Unity 6.6+ / 6.7 LTS Default)
New projects from Unity 6.6 onward default to **Enter Play Mode without Domain Reload**. Static fields, event subscriptions, and singleton instances persist across PlayMode tests unless explicitly cleared:
- Reset every test-touched static state in NUnit `[SetUp]` and `[TearDown]`.
- Reset production static caches with `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` or Unity 6.6+/6.7 `Unity.Scripting.LifecycleManagement` source-generated `[AutoStaticsCleanup]` / `[NoAutoStaticsCleanup]`.
- Use `using-unity` `unity-pipeline` or `unity-cli` for local interactive test execution, method reload, and screenshot inspection (also reference MIT `hatayama/unity-cli-loop` for headless CLI verification loops).

### Headless Batchmode CI Command Pattern (Linux / macOS / Windows)

```bash
# EditMode fast gate (zero GPU required, emits NUnit XML)
unity -batchmode -nographics -projectPath "$PROJECT_DIR" \
  -runTests -testPlatform EditMode \
  -testResults "$ARTIFACT_DIR/editmode-results.xml" \
  -logFile "$ARTIFACT_DIR/editmode.log"

# PlayMode integration gate (remove -nographics on GPU runners for render/VFX tests)
unity -batchmode -projectPath "$PROJECT_DIR" \
  -runTests -testPlatform PlayMode \
  -testResults "$ARTIFACT_DIR/playmode-results.xml" \
  -logFile "$ARTIFACT_DIR/playmode.log"
```

Unity 6.7 LTS introduces official **Headless Linux Editor in Docker (`unity/editor-base`)**, simplifying reproducible EditMode tests, asset validation, and CI player builds inside Linux containers without fragile custom base images.

## 3. Performance Testing Package and Automated Soak Tests

From Unity 6.6 onward (including Unity 6.7 LTS), `com.unity.test-framework.performance` is bundled as a core package version-matched to the Editor (`@6.7`); on Unity 6.3 LTS install it via Package Manager.

### Automated Frame Time and GC Budget Test (`PlayMode`)

```csharp
using System.Collections;
using NUnit.Framework;
using Unity.PerformanceTesting;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

public class StreetBlockPerformanceTests
{
    [UnityTest, Performance]
    public IEnumerator MainGameplayLoop_FrameTimeAndGcBudget()
    {
        yield return SceneManager.LoadSceneAsync("SC_StreetBlock_Test");
        yield return null; // settle 1 frame

        var gcGroup = new SampleGroup("GC.Alloc", SampleUnit.Byte);
        yield return Measure.Frames()
            .WarmupCount(30)
            .MeasurementCount(180)
            .Run();

        using var gcRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Memory, "GC Allocated In Frame");
        for (int i = 0; i < 60; i++)
        {
            yield return null;
            Measure.Custom(gcGroup, gcRecorder.LastValue);
        }
    }
}
```

### Automated Soak Test Recipe (Nightly CI Gate)
Run a 10-30 minute automated PlayMode soak scene on a dedicated GPU runner nightly or before every release candidate:
1. Drive a scripted camera/bot through every lighting zone, interior transition, VFX burst, and enemy spawn/despawn wave.
2. Sample `Profiler.GetTotalAllocatedMemoryLong()`, `GC.GetTotalMemory(false)`, active `AudioSource` count, and `p99` frame ms every 60 seconds.
3. Fail the CI job if:
   - Total allocated memory grows monotonically after warmup by more than `+5%` over 15 minutes (leak signature).
   - Any unhandled Exception or `Error` log occurs (`LogAssert.ignoreFailingMessages = false`).
   - `p99` frame time exceeds your platform budget (`16.67 ms` at 60 FPS / `33.33 ms` at 30 FPS) on target-class hardware.

See [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]] and [[Unity 6 Memory Management GC Elimination and Addressables Budgets]] to diagnose failures.

## 4. Automated Screenshot Regression (Graphics Test Framework 8.0)

Use `com.unity.testframework.graphics@8.0` (`ImageAssert.AreEqual`) to catch subtle rendering regressions across URP upgrades, shader edits, and lighting bakes:
- Lock determinism in every visual test scene: fixed `Random.InitState(seed)`, deterministic time/wind uniform override, disabled dynamic clouds/random flicker, fixed camera resolution (`1280x720` or `480x270` for PSX), and fixed quality tier.
- Compare captured frames against versioned golden PNG baselines using calibrated RMSE / per-pixel tolerances (never exact byte-for-byte hash checks across different GPU drivers!).
- Maintain separate golden image sets per graphics API / platform tier (`Vulkan_PC`, `D3D12_PC`, `Metal_macOS`) so minor driver rasterization rounding does not cause false failures.
- Run visual regression tests on a real GPU runner (never `-nographics` or software rasterizer if testing shaders, APV, Surface Cache GI, or post-processing).

## 5. Build Size Analysis and Stripping Hygiene

Measure what actually ships in a clean empty output folder before every milestone:
1. **Unity 6.6+ / 6.7 LTS Build Analysis Window**: Inspect build duration breakdowns, asset category totals, and per-asset footprint directly inside the Editor without extra tooling.
2. **Build Report Inspector (`com.unity.build-report-inspector@0.3`)**: On Unity 6.3 LTS (or when inspecting archived `.buildreport` files via `BuildReport` / `BuildSummary` / `PackedAssetInfo`), inspect exact uncompressed asset contributions and build step times.
3. **Clear Build Profile Asset Import Overrides**: Verify `File > Build Profiles` has no local `Force Uncompressed` or `Force No Crunch` texture override left active before cutting a release build.
4. **IL2CPP Managed Stripping**: Use `Minimal` (IL2CPP default), `Medium`, or `High` (note: `ManagedStrippingLevel.Low` is marked for future deprecation / not recommended in Unity 6.x and becomes compiler-obsolete `CS0618` in Unity `7000.0`), protect reflection/serializer types in `link.xml`, and always launch the real built player to catch `MissingMethodException` or stripped shader variants.
5. Route detailed scripted `BuildPipeline.BuildPlayer`, platform stripping, and `Editor.log` size-parser scripts to `_upstream` `unity-build-pipeline` and `unity-build-size`.

## Common Mistakes

- Running visual or GPU performance tests with `-nographics`: skips real GPU rendering completely and reports false green builds.
- Ignoring Unity 6.6+/6.7 LTS Domain Reload OFF in PlayMode tests: causes order-dependent test flakes where test B passes alone but fails after test A mutates a static singleton.
- Building release players into a dirty output folder containing leftover debug symbols or stale AssetBundles: skews build size reports and ships junk files.
- Failing to set a hard `BuildReport.summary.result == BuildResult.Succeeded` check in CI build scripts: lets broken builds exit with code 0.
- Comparing raw PNG hashes across Windows D3D12 and Linux Vulkan GPUs in screenshot tests: triggers constant false failures from 1-bit driver rounding differences.
- Leaving Build Profile `Force Uncompressed` texture overrides on during release packaging: balloons build size by 4x-8x even when texture `.meta` settings look compressed.

## Checklist

- [ ] EditMode and PlayMode `.asmdef` assemblies enforce `UNITY_INCLUDE_TESTS` and reset static state cleanly for Domain Reload OFF.
- [ ] Headless EditMode + Asset Audit gate runs on every pull request with zero console errors allowed.
- [ ] Performance Testing Package (`@6.7` / `@6.6+` core) tracks frame time and `GC.Alloc` regressions on a repeatable test scene.
- [ ] Nightly soak test verifies flat memory and zero exceptions over `>= 10 - 15 min` of automated gameplay transitions.
- [ ] Golden screenshot regression tests (`ImageAssert.AreEqual`) lock fixed seeds/resolution and run on a real GPU runner.
- [ ] Clean-folder release build audited with Unity 6.6+ Build Analysis or Build Report Inspector, with Asset Import Overrides cleared and the built player actually launched and verified.

## Verified Primary References

- Unity Test Framework 1.6 Manual (`1.5`/`1.6`+ core embedded in Unity 6): https://docs.unity3d.com/Packages/com.unity.test-framework@1.6/manual/index.html
- Unity Performance Testing Package 6.7 and 6.6 Manual: https://docs.unity3d.com/Packages/com.unity.test-framework.performance@6.7/manual/index.html and https://docs.unity3d.com/Packages/com.unity.test-framework.performance@6.6/manual/index.html
- Unity Graphics Test Framework 8.0 Manual: https://docs.unity3d.com/Packages/com.unity.testframework.graphics@8.0/manual/index.html
- Unity Build Report Inspector 0.3 Manual: https://docs.unity3d.com/Packages/com.unity.build-report-inspector@0.3/manual/index.html
- Unity 6.7 LTS and 6.6 Release Notes (Docker Headless Linux Editor `unity/editor-base`, Domain Reload OFF default, Build Analysis window, Core Performance Testing): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html and https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
- Unity CLI Headless Verification Loop Reference (MIT License): https://github.com/hatayama/unity-cli-loop
