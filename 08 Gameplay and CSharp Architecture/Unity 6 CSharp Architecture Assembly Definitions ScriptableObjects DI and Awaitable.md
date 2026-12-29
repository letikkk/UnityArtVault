---
title: Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable
tags: [unity6, unity67, unity63, csharp, architecture, asmdef, scriptableobject, di, vcontainer, awaitable, unitask]
status: verified
---

<!-- tldr:start -->
- Target Unity 6.7 LTS (`6000.7`) first with explicit Unity 6.3 LTS (`6000.3`) notes (`6000.0` LTS reached EOL on `2026-10-16`): plan for **Domain Reload OFF by default** (`6000.6+`), `EntityId` replacing `InstanceID` (`6000.4+`), and native `Dictionary` serialization (`6000.6+`).
- Split gameplay code into a strict one-way `.asmdef` dependency graph (`Core` -> `Gameplay` -> `UI` -> `App`) so incremental compiles stay under 1-2 seconds and circular dependencies fail at compile time.
- Default to ScriptableObject Event Channels and config assets for designer-tuned decoupling; adopt MIT `VContainer` (`v1.20.0`) over a hand-rolled Service Locator once a project passes ~15 cross-scene services or requires strict PlayMode/EditMode test injection.
- Use built-in Unity 6 `Awaitable` with `destroyCancellationToken` for standard async gameplay flows; add MIT `UniTask` only when you need zero-alloc combinators (`WhenAll`/`WhenAny`), reactive async LINQ, or WebGL/high-frequency frame loops.
<!-- tldr:end -->

# Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable

Spaghetti MonoBehaviour graphs collapse once a Unity project grows past a few scenes: static caches leak between Play sessions, compile times exceed 15 seconds, and cross-scene references silently break. This guide defines a clean, testable C# architecture calibrated for **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. Unity 6.7 LTS vs Unity 6.3 LTS Scripting Baseline

Unity `6000.0` LTS reached EOL on `2026-10-16`. Build new projects against **Unity 6.7 LTS (`6000.7`)** or maintain existing production lines on **Unity 6.3 LTS (`6000.3`)**, accounting for these architecture-critical platform changes:

| Runtime / Scripting Feature | Unity 6.7 LTS (`6000.7`) | Unity 6.3 LTS (`6000.3`) | Architectural Impact |
| --- | --- | --- | --- |
| Domain Reload on Enter Play Mode | **OFF by default** in new projects (`6000.6+`) | ON by default unless toggled in Editor Settings | Reset every `static` field, event, and cache via `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` or Unity 6.6+/6.7 `Unity.Scripting.LifecycleManagement` source-generated **`[AutoStaticsCleanup]`** (on `partial` types) / **`[NoAutoStaticsCleanup]`** (Roslyn diagnostics `UAL0010` / `UAL0013`) |
| Object identity handle | `EntityId` (`Object.GetEntityId()` public replacing `GetInstanceID()` starting in `6000.5`) | Legacy `int GetInstanceID()` still common | Do not serialize `InstanceID` or assume object IDs pack into a single `int`; use `EntityId` in runtime maps and GUIDs/string IDs in saves |
| Dictionary serialization | Built-in `Dictionary<TKey, TValue>` serialization (`6000.6+`) | Requires wrapper `List<Entry>` + `ISerializationCallbackReceiver` | Simplifies ScriptableObject lookup tables in `6000.7`; keep explicit wrapper structs if sharing packages with `6000.3` |
| Core scripting packages | `Localization` runtime confirmed built-in in `6000.7` LTS; `Burst`, `Mathematics`, and `Collections` remain standard UPM registry packages installed on demand (unless pinned in a live 6.7 manifest) | Installed as explicit UPM packages | Keep `.asmdef` references explicit so builds remain deterministic across upgrades |
| Runtime & compiler preview | Experimental CoreCLR and MSBuild compilation options | Mono / IL2CPP + Bee incremental compiler | Avoid fragile reflection hacks and runtime `Assembly.Load` tricks; prefer source-generated or explicit registration |

### Domain Reload OFF Static Hygiene (Mandatory on 6.6+ / 6.7)

Because new Unity 6.7 projects enter Play Mode without reloading the C# domain, any `static` field or `static event` retains stale listeners or values from the previous Play run. Reset all static state explicitly:

```csharp
using System;
using UnityEngine;

public static class RuntimeBus
{
    public static event Action<int> ScoreChanged;
    private static int currentScore;

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    private static void ResetStatics()
    {
        ScoreChanged = null;
        currentScore = 0;
    }

    public static void AddScore(int delta)
    {
        currentScore += delta;
        ScoreChanged?.Invoke(currentScore);
    }
}
```

Use the built-in **Project Auditor** static-cleanup analyzer (`6000.6+`) and Roslyn diagnostics **`UAL0010` / `UAL0013`** alongside **`[AutoStaticsCleanup]`** (on `partial` classes/structs) or explicit **`[NoAutoStaticsCleanup]`** from `Unity.Scripting.LifecycleManagement` to catch forgotten mutable `static` fields before they cause Play-Mode-only bugs.

## 2. Assembly Definition (.asmdef) Layering

Never leave all gameplay code inside the default `Assembly-CSharp`. Mirror the folder hierarchy documented in [[Naming Folders and Import Conventions]] with strict acyclic `.asmdef` layers:

| Layer Assembly | Allowed References | Owns | Compile Budget Target |
| --- | --- | --- | --- |
| `Game.Core` | Engine / `Unity.Mathematics` only | Plain C# value types, interfaces, event channel SOs, pure math/state logic | < 0.5 s |
| `Game.Systems` | `Game.Core`, UPM packages (Input, AI Nav, CloudSave) | Save system, audio router, input wrapper, pooling, scene flow | < 1.0 s |
| `Game.Gameplay` | `Game.Core`, `Game.Systems` | Player controllers, combat, AI behaviors, interactables | < 1.5 s |
| `Game.UI` | `Game.Core` (and read-only view models) | UI Toolkit presenters, USS/UXML controllers, HUD bindings | < 1.0 s |
| `Game.App` | All runtime layers | Composition root (`LifetimeScope` / bootstrapper), scene wiring | < 0.8 s |
| `Game.Editor` | `includePlatforms: ["Editor"]` + runtime layers | Custom inspectors, validators, build hooks (never ships in Player) | < 1.0 s |
| `Game.Tests.EditMode` / `PlayMode` | Target assembly + `UnityEngine.TestRunner` | Automated EditMode and PlayMode verification | < 1.0 s |

Rules that keep `.asmdef` graphs healthy:
1. Disable `Auto Referenced` on test and feature assemblies so unrelated changes do not recompile the world.
2. Put interfaces in `Game.Core` so `Game.UI` listens to gameplay state without referencing `Game.Gameplay` directly.
3. Keep pure C# logic (damage formulas, inventory rules, save migrations) free of `MonoBehaviour` so EditMode tests run in milliseconds.

## 3. ScriptableObject Architecture vs C# Events

ScriptableObject assets excel as **immutable config data** and **cross-scene communication channels** without singleton coupling. Pair them intentionally with plain C# events:

| Pattern | Best For | Avoid When | Lifecycle Trap |
| --- | --- | --- | --- |
| Config `ScriptableObject` | Weapon stats, enemy archetypes, difficulty curves | Mutating fields at runtime during Play Mode | Edits made in Play Mode persist on disk inside the Editor unless cloned into runtime structs |
| SO Event Channel (`VoidEventChannelSO`, `IntEventChannelSO`) | Designer-wired cross-scene events (HUD, audio, quest triggers) | Per-frame high-frequency telemetry or 1,000+ entity combat ticks | Listeners must unsubscribe in `OnDisable`; inspect listener leaks in Editor |
| SO Runtime Set (`List<T>` asset) | Tracking active enemies, spawn points, interactables across scenes | Heavy multi-threaded job iteration | Clear the list on `OnEnable` / `SubsystemRegistration` when Domain Reload is OFF |
| Plain C# `event Action<T>` | Local component-to-view or system-internal signals | Cross-scene references that require scene-loaded ordering | Always unsubscribe in `OnDisable`/`OnDestroy` to prevent destroyed-object callbacks |

### Minimal Typed ScriptableObject Event Channel (Domain Reload OFF Safe)

Under Domain Reload OFF (`6000.6+` / `6000.7` default), Unity does **NOT** reliably invoke `ScriptableObject.OnDisable()` on Play Mode transitions for already-loaded assets. Clear runtime SO delegates through a static `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` registry (or `EditorApplication.playModeStateChanged` in Editor) **plus** mandatory `MonoBehaviour.OnDisable()` unsubscription:

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

[CreateAssetMenu(menuName = "Game/Events/Int Event Channel")]
public sealed class IntEventChannelSO : ScriptableObject
{
    private static readonly List<IntEventChannelSO> ActiveChannels = new();

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    private static void ResetAllChannels()
    {
        for (int i = 0; i < ActiveChannels.Count; i++)
        {
            if (ActiveChannels[i] != null)
                ActiveChannels[i].Raised = null;
        }
        ActiveChannels.Clear();
    }

    public event Action<int> Raised;

    public void RegisterListener(Action<int> listener)
    {
        if (!ActiveChannels.Contains(this))
            ActiveChannels.Add(this);
        Raised += listener;
    }

    public void UnregisterListener(Action<int> listener) => Raised -= listener;

    public void Raise(int value) => Raised?.Invoke(value);
}
```

## 4. Dependency Injection vs Service Locator vs ScriptableObject Injection

Choose the simplest wiring model that still keeps systems testable and explicit:

| Wiring Strategy | Setup Cost | Testability | Hidden Dependencies | Recommended Scope |
| --- | --- | --- | --- | --- |
| Explicit `[SerializeField]` + SO channels | Lowest | High (inject test SOs) | None | Prototypes, small indie projects (< 15 global services) |
| Scoped Service Locator (interface-keyed) | Low | Medium (must reset locator per test) | High (callers pull silently) | Small teams needing quick global access; always expose a `Clear()` reset hook |
| `VContainer` (`MIT`, `v1.20.0`, source-gen / zero-reflection) | Medium | Highest (pure constructor injection) | None (dependencies visible in constructors) | Medium-to-large Unity 6 games, multi-scene lifecycles, automated PlayMode/EditMode suites |
| `MonoBehaviour` Singletons (`Instance`) | Lowest | Poor (global state bleed) | Highest | Avoid for gameplay services; limit strictly to rare engine boot hooks |

When adopting `VContainer`, place a root `LifetimeScope` in a persistent bootstrap prefab (registering save, audio, input, and scene services) and per-scene child `LifetimeScope` objects for level-local presenters and spawners. Never mix reflection-heavy legacy DI frameworks (such as unmaintained Zenject forks) into IL2CPP builds where `VContainer` provides compile-time safety and zero-GC resolution.

## 5. Async Programming: Unity 6 Awaitable vs UniTask vs Coroutines

Unity 6 ships first-party `Awaitable` (`UnityEngine.Awaitable`), pooled internally to avoid per-call heap allocations in normal linear flows:

| Async Tool | Allocation Profile | Thread Switching | Cancellation | Best Fit |
| --- | --- | --- | --- | --- |
| `Awaitable` (Unity 6 built-in) | Pooled internal objects (near-zero GC when awaited once) | `Awaitable.BackgroundThreadAsync()` / `MainThreadAsync()` (guard with `#if !UNITY_WEBGL`; unsupported on single-threaded WebGL) | `destroyCancellationToken` + `CancellationToken` | Default choice for scene loads, UI transitions, save I/O, timed gameplay sequences |
| `UniTask` (`MIT`, `v2.5.11`) | Value-type struct (`UniTask`), strictly zero-alloc even in hot loops | `SwitchToThreadPool()` / `SwitchToMainThread()` | `GetCancellationTokenOnDestroy()` | High-frequency loops, `UniTask.WhenAll`/`WhenAny`, async LINQ, WebGL single-thread async |
| Coroutines (`IEnumerator`) | Allocates `Coroutine` + iterator state machine + `YieldInstruction` if uncached | Main thread only | `StopCoroutine` (no return value or try/catch propagation) | Simple legacy scripts only; avoid for new I/O or complex error-handling flows |

### Safe Unity 6 Awaitable Pattern (No Double-Await, Proper Cancellation)

```csharp
using System;
using System.Threading;
using UnityEngine;

public sealed class DoorInteractable : MonoBehaviour
{
    [SerializeField] private float openDelaySeconds = 0.35f;

    public void TriggerOpen()
    {
        _ = OpenSequenceAsync(destroyCancellationToken);
    }

    private async Awaitable OpenSequenceAsync(CancellationToken ct)
    {
        try
        {
            await Awaitable.WaitForSecondsAsync(openDelaySeconds, ct);
            // Safe: still on main thread after WaitForSecondsAsync.
            OpenDoorVisuals();
        }
        catch (OperationCanceledException)
        {
            // Expected when GameObject is destroyed or scene unloads.
        }
    }

    private void OpenDoorVisuals()
    {
        // Trigger animator or audio cue here.
    }
}
```

Critical `Awaitable` rules:
- **Never await the same `Awaitable` instance twice** - Unity returns the instance to an internal pool as soon as the first `await` completes, causing undefined behavior or silent corruption on a second `await`.
- **Guard background threads for WebGL**: Wrap `Awaitable.BackgroundThreadAsync()` inside `#if !UNITY_WEBGL` (single-threaded WebGL throws/fails on thread switching; fall back to main-thread async or `Awaitable.NextFrameAsync()` chunking). Always return to the main thread via `await Awaitable.MainThreadAsync()` before touching any `UnityEngine.Object`, `Transform`, or `UI Toolkit` element after `BackgroundThreadAsync()`.
- Prefer `async Awaitable` over `async void` so exceptions surface cleanly; for fire-and-forget entry points, wrap bodies in `try/catch` and log non-cancellation faults.

## 6. Pragmatic Indie C# Architecture (Slay the Spire 2 Code-Review Lessons)

Adapted from Xkoster's live code review of *Slay the Spire 2* (https://youtu.be/h1xl0lxzE4s). **Context caveat**: *Slay the Spire 2* is built on Godot/C#, **not** Unity, and Xkoster explicitly prefers OOP inheritance over ECS (`[01:30:26]`). Treat these six lessons as pragmatic indie shipping patterns, not universal engine law:

1. **Gameplay Sequencer (Top-Level Async Game Master)**: Centralize turn, wave, or phase flow inside one readable `async/await` (`Awaitable` or `UniTask`) sequencer (`SetupCombat -> StartTurn -> LockInput -> Hooks -> Energy -> Draw`), as seen in *Slay the Spire 2* `CombatManager` and *Inscryption* (`[00:45:01]`-`[00:50:01]`). Avoid scattering game flow inside UI button callbacks (`EndTurn` directly invoking enemy AI).
2. **Concrete OOP Pyramid vs Premature Abstraction**: For content-heavy indie games, a direct top-down hierarchy (`Card` base class with virtual hooks, explicit `Hooks` methods, content definitions directly in C# instead of over-engineered node editors) often ships faster than deep interface/ECS abstraction (`[00:10:00]`, `[01:20:05]`, `[02:20:01]`). Keep the useful half of patterns: static command entry points (`RelicCmd.Obtain()`), Builder pattern for complex actions, and a simple `ModelDB` content registry (`[00:15:02]`, `[00:55:17]`, `[02:05:03]`).
3. **Strict Logic-to-Visual Decoupling**: Keep enemy AI state machines and move functions separate from intent icons and animation triggers (`[02:05:03]`, `[02:15:01]`); avoid instantiating UI banners directly from core combat logic (`[01:00:14]`).
4. **Metadata-Driven Localization (`DynamicVar` / `StringVar`)**: Bind upgradeable/previewable numeric slots into localized strings while keeping clean base constants in code (`[01:55:03]`-`[02:00:03]`). Pair this in Unity with Unity 6.7's built-in `Localization` runtime Smart Strings.
5. **Comments as Jungle Warnings + Localized Hacks**: Explain non-obvious traps ("quicksand and snakes") inside tricky code. A hack isolated inside one file is survivable; cross-file hidden coupling is fatal (`[02:15:01]`-`[02:20:01]`).
6. **AI-Assisted Code Reading & Senior Steering**: Use LLMs to extract complex algorithms (for example, procedural map generators) into interactive step-through visualizers, while keeping a human engineer steering architecture so AI does not trap the codebase in junior-dev state (`[00:40:03]`, `[01:10:01]`; see also https://youtu.be/P-LNp_5fJmU and https://youtu.be/sb4-gwyams0). When writing retryable state transitions, design them to be idempotent (https://youtu.be/-RNE98mqnMQ), and remember cross-CPU float drift and RNG complicate deterministic multiplayer (https://youtu.be/_WfaW9kCfz4).

See also [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]], [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]], [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]], and [[Unity 6 Memory Management GC Elimination and Addressables Budgets]].

## Common Mistakes

- Leaving `static` caches, `static event` handlers, or SO runtime lists unreset on Unity 6.7 LTS with Domain Reload OFF: second Play Mode launch triggers ghost callbacks or duplicate UI entries.
- Mutating config `ScriptableObject` fields at runtime (e.g., decrementing `weaponData.ammo` directly): overwrites the asset in the Editor and shares ammo across every enemy instance.
- Calling `await` twice on a stored `Awaitable` reference instead of creating a fresh `Awaitable` or using `UniTask` / `TaskCompletionSource`.
- Allowing `Game.UI` and `Game.Gameplay` `.asmdef` files to reference each other, forcing everything back into a single monolithic assembly.
- Storing `GetInstanceID()` across saves or assuming 32-bit `int` identity on Unity `6000.4+` / `6000.7` where `EntityId` replaces `InstanceID`.
- Dropping `try/catch` around `BackgroundThreadAsync()` work or touching `UnityEngine.Object` before returning via `MainThreadAsync()`.

## Checklist

- [ ] Project targets Unity 6.7 LTS (`6000.7`) or 6.3 LTS (`6000.3`), with explicit static reset hooks for Domain Reload OFF (`6000.6+`).
- [ ] Scripts are split into acyclic `.asmdef` layers (`Core`, `Systems`, `Gameplay`, `UI`, `App`, `Editor`, `Tests`) with `Auto Referenced` off on feature/test assemblies.
- [ ] Config `ScriptableObject` assets are treated as read-only at runtime; runtime state lives in plain C# structs/classes or explicitly reset Runtime Sets.
- [ ] Dependency wiring strategy (SO channels vs scoped Service Locator vs `VContainer`) is consistent across the project with zero `MonoBehaviour` service singletons.
- [ ] Async methods use `Awaitable` (or `UniTask` where zero-alloc combinators are needed), pass `destroyCancellationToken`, never double-await an `Awaitable`, and return to main thread before engine API calls.
- [ ] Persistent identifiers use stable GUIDs or string keys rather than `EntityId` or legacy `InstanceID`.

## Verified Primary References

- Unity 6.7 LTS Asynchronous programming with `Awaitable`: https://docs.unity.com/en-us/engine/6000.7/manual/scripting/programming-distribute-work-threads/async-await-support
- Unity 6.3 LTS Asynchronous programming with `Awaitable`: https://docs.unity.com/en-us/engine/6000.3/manual/scripting/programming-distribute-work-threads/async-await-support
- Unity 6 Manual - Organize scripts into assemblies (`.asmdef`): https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/script-compilation/assembly-definition-files
- Unity 6.7 LTS What's New & Upgrade Guide (Domain Reload, CoreCLR, MSBuild, core packages): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html and https://docs.unity3d.com/6000.7/Documentation/Manual/UpgradeGuideUnity67.html
- Unity 6.6 What's New (Domain Reload OFF default, Dictionary serialization): https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
- Unity Official E-book - Level up your code with game programming patterns (Unity 6 edition): https://unity.com/resources/level-up-your-code-with-game-programming-patterns
- Unity ScriptableObject companion patterns (reference only, no repo LICENSE file): https://github.com/UnityTechnologies/PaddleGameSO and Apache-2.0 Open Project #1: https://github.com/UnityTechnologies/open-project-1
- VContainer (MIT, v1.20.0): https://github.com/hadashiA/VContainer
- UniTask (MIT, v2.5.11): https://github.com/Cysharp/UniTask
- Xkoster - *Slay the Spire 2* C# code review (`h1xl0lxzE4s`, Godot/C# reference): https://youtu.be/h1xl0lxzE4s
- Xkoster - AI coding boundaries, idempotency, and determinism (`P-LNp_5fJmU`, `sb4-gwyams0`, `-RNE98mqnMQ`, `_WfaW9kCfz4`): https://youtu.be/P-LNp_5fJmU , https://youtu.be/sb4-gwyams0 , https://youtu.be/-RNE98mqnMQ , and https://youtu.be/_WfaW9kCfz4
