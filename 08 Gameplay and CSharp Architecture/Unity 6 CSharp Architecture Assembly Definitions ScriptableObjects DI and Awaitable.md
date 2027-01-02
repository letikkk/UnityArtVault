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

For changes that must persist in a scene or prefab rather than a runtime object, use [[Unity Editor Scene and Prefab Authoring with Preview Undo and Persistence]]. Its negative control is a second instance of the same source, not a second assertion about the first instance.

## 2. Assembly Definition (.asmdef) Layering

Once a project moves beyond a throwaway prototype or 48h game jam into multi-scene production or automated test suites, split code out of the default `Assembly-CSharp` and mirror the folder hierarchy documented in [[Naming Folders and Import Conventions]] with acyclic `.asmdef` layers (small jams or single-scene utilities may stay in `Assembly-CSharp` or a minimal 1-2 assembly split):

| Layer Assembly | Allowed References | Owns | Compile Budget Target |
| --- | --- | --- | --- |
| `Game.Core` | System libraries only; enable `noEngineReferences` | Plain C# value types, interfaces and rules; SO adapters live in an engine-facing assembly | < 0.5 s |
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
                ActiveChannels[i].raised = null;
        }
        ActiveChannels.Clear();
    }

    // Keep backing event private so callers cannot use raw += and bypass ActiveChannels cleanup.
    private event Action<int> raised;

    public void RegisterListener(Action<int> listener)
    {
        if (listener == null) return;
        if (!ActiveChannels.Contains(this))
            ActiveChannels.Add(this);
        raised -= listener;
        raised += listener;
    }

    public void UnregisterListener(Action<int> listener) => raised -= listener;

    public void Raise(int value) => raised?.Invoke(value);
}
```

### Generic event channels with Domain Reload disabled

An open generic type is an unsuitable Unity startup entry point. Register one clearing delegate per closed `Channel<T>` in its static constructor. Run those delegates from a non-generic `SubsystemRegistration` hook. Keep the registration list across Play Mode entries: the closed type's static constructor runs once per AppDomain. Both registration and dispatch in this example run on the main thread.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

internal static class ChannelReset
{
    private static readonly List<Action> clearers = new List<Action>();
    internal static void Register(Action clear) => clearers.Add(clear);

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    private static void Reset()
    {
        foreach (Action clear in clearers) clear();
    }
}

public static class Channel<T> where T : struct
{
    private static readonly List<Action<T>> handlers = new List<Action<T>>();
    private static int _dispatchDepth;
    private static bool removed;
    static Channel() => ChannelReset.Register(Reset);

    private static void Reset()
    {
        handlers.Clear();
        removed = false;
        _dispatchDepth = 0;
    }

    public static void Subscribe(Action<T> handler)
    {
        if (handler != null && !handlers.Contains(handler)) handlers.Add(handler);
    }

    public static void Unsubscribe(Action<T> handler)
    {
        if (handler == null) return;
        int i = handlers.IndexOf(handler);
        if (i < 0) return;
        if (_dispatchDepth == 0) handlers.RemoveAt(i);
        else { handlers[i] = null; removed = true; }
    }

    public static void Publish(T message)
    {
        _dispatchDepth++;
        try
        {
            int end = handlers.Count;
            for (int i = 0; i < end; i++) handlers[i]?.Invoke(message);
        }
        finally
        {
            if (--_dispatchDepth == 0 && removed) Compact();
        }
    }

    private static void Compact()
    {
        handlers.RemoveAll(IsRemoved);
        removed = false;
    }

    private static readonly Predicate<Action<T>> IsRemoved = handler => handler == null;
}
```

Removing a listener during dispatch suppresses its remaining calls. An addition first appears on the next publish, which can be a nested publish. Tombstones preserve iteration indices until the outermost call returns, including when a listener throws. Pre-size storage and cache delegates at subscription time; measure allocations on the warmed publish path. Test self-unsubscribe, removal of a later listener, nested publish, exception unwinding, and three consecutive Play Mode entries.

For service registries keyed by interface, retain an identity token per registration. A replacement gets a fresh token. On release compare the captured token with the current entry by reference and remove only on a match; a stale scene's disposal cannot unregister its successor. At lookup evict destroyed components even when stored as an interface: `raw is UnityEngine.Object u && u == null`. Use the same token comparison during eviction, and perform registration and release on the owning thread.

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
        catch (OperationCanceledException) when (ct.IsCancellationRequested)
        {
            // Expected teardown of this operation.
        }
        catch (Exception ex)
        {
            Debug.LogException(ex); // The trigger has no awaiting caller to observe faults.
        }
    }

    private void OpenDoorVisuals()
    {
        // Trigger animator or audio cue here.
    }
}
```

The door example lasts until destruction; disabling a component does not cancel its destruction token. For a reversible enable/disable lifetime, use the per-attempt ownership below.

Critical `Awaitable` rules:
- **Never await the same `Awaitable` instance twice** - Unity returns the instance to an internal pool as soon as the first `await` completes, causing undefined behavior or silent corruption on a second `await`.
- **Guard background threads for WebGL and `try/finally` return**: Wrap `Awaitable.BackgroundThreadAsync()` inside `#if !UNITY_WEBGL` (single-threaded WebGL throws/fails on thread switching; fall back to main-thread async or `Awaitable.NextFrameAsync()` chunking) and put worker execution inside `try { ... } finally { await Awaitable.MainThreadAsync(); }` (without passing a canceled token into `finally`) so cancellation never strands callers off the main thread before touching any `UnityEngine.Object`, `Transform`, or `UI Toolkit` element.
- Prefer `async Awaitable` over `async void` so exceptions surface cleanly; for fire-and-forget entry points, wrap bodies in `try/catch` and log non-cancellation faults.

### Interaction ownership and state transitions

Create a per-attempt context. Inside one `try/finally`, allocate its cancellation source, acquire the attempt's input lease, then await the operation. Record each acquired resource immediately so partial setup can unwind. On cancel, first record `CancelledByPlayer`, `Superseded`, or `AbortedTeardown`; release that attempt's lease synchronously in `OnDisable` / `OnDestroy`, then signal its token. Cancellation can resume a continuation inline. Use idempotent release and clear the active context only when its identity still matches. Dispose its CTS after the operation and cancellation dispatch have both finished. Only a current, live attempt can apply its result or display a player-cancel notice.

The owner of an input map enables or disables it. A consumer of a shared `InputActionReference` subscribes and unsubscribes its handlers; calling `.action.Disable()` also disables the same action for other consumers and can synchronously fire `canceled`. For per-player copies, resolve the action from that player's asset. For continuous axes, quantize to the display precision or apply hysteresis around the last published value. Notify on a meaningful change or endpoint; repeated samples of a held input should produce no new notices or per-frame allocations.

### Executable state ownership and cross-module contracts

For an operation crossing two systems, list the command, legal source state, identity/owner checks, atomic writes to both systems, externally visible effects, and recovery exits before wiring adapters. For a state that can wait indefinitely, demonstrate how it resumes or cancels without requiring the unavailable resource to arrive first. Rejection and a repeated terminal command must leave all authoritative facts unchanged. A prose promise is not a transition until a public entry point and test demonstrate it.

Example: a crafting order reserves material from inventory. Starting moves free stock into escrow; pausing retains that reservation; only its original owner can resume; cancellation returns it; completion creates exactly one item. The snapshot spans stock, reservation and order phase. This models one order costing one unit with known immutable initial stock (three units). Real projects carry a stable order ID, recipe revision and quantity in the aggregate, and an authoritative unique-order ledger if a completed order can be retried after a new one begins.

```csharp
// Game.Core/CraftOrder.cs (no engine references).
public enum CraftPhase { Waiting, Working, Paused, Completed, Cancelled }
public enum CraftCommand { Start, Pause, Resume, Finish, Cancel }

public readonly struct CraftSnapshot
{
    public readonly CraftPhase Phase;
    public readonly int Owner, Stock, Escrow, Products;
    public CraftSnapshot(CraftPhase phase, int owner, int stock, int escrow, int products)
    {
        Phase = phase; Owner = owner; Stock = stock; Escrow = escrow; Products = products;
    }
}

public sealed class CraftOrder
{
    private readonly int actor;
    private CraftSnapshot state = new CraftSnapshot(CraftPhase.Waiting, 0, 3, 0, 0);
    public CraftOrder(int actor)
    {
        if (actor <= 0) throw new System.ArgumentOutOfRangeException(nameof(actor));
        this.actor = actor;
    }
    public CraftSnapshot Snapshot => state;

    public bool TryApply(int sender, CraftCommand command)
    {
        if (sender != actor) return false;
        CraftSnapshot next;
        switch (state.Phase, command)
        {
            case (CraftPhase.Waiting, CraftCommand.Start):
            case (CraftPhase.Paused, CraftCommand.Resume):
                next = new CraftSnapshot(CraftPhase.Working, actor, 2, 1, 0); break;
            case (CraftPhase.Working, CraftCommand.Pause):
                next = new CraftSnapshot(CraftPhase.Paused, actor, 2, 1, 0); break;
            case (CraftPhase.Working, CraftCommand.Finish):
                next = new CraftSnapshot(CraftPhase.Completed, 0, 2, 0, 1); break;
            case (CraftPhase.Working, CraftCommand.Cancel):
            case (CraftPhase.Paused, CraftCommand.Cancel):
                next = new CraftSnapshot(CraftPhase.Cancelled, 0, 3, 0, 0); break;
            default: return false;
        }
        // Commit the entire domain change before publishing an event; no callbacks here.
        state = next;
        return true;
    }

    public bool TryRestore(CraftSnapshot s)
    {
        // Validate the relationship, not merely independent field ranges.
        bool valid;
        switch (s.Phase)
        {
            case CraftPhase.Waiting:
            case CraftPhase.Cancelled:
                valid = s.Owner == 0 && s.Stock == 3 && s.Escrow == 0 && s.Products == 0; break;
            case CraftPhase.Working:
            case CraftPhase.Paused:
                valid = s.Owner == actor && s.Stock == 2 && s.Escrow == 1 && s.Products == 0; break;
            case CraftPhase.Completed:
                valid = s.Owner == 0 && s.Stock == 2 && s.Escrow == 0 && s.Products == 1; break;
            default: valid = false; break;
        }
        if (!valid) return false;
        state = s;
        return true;
    }
}

// Main-thread adapter utility: each mount/attempt receives a unique identity,
// even when selecting the same target or replaying the same command.
public sealed class AttemptSlot
{
    public object Current { get; private set; }
    public object Replace(out object retired)
    {
        retired = Current;
        return Current = new object();
    }
    public bool IsCurrent(object ticket) => ticket != null && ReferenceEquals(Current, ticket);
    public bool Retire(object ticket)
    {
        if (!IsCurrent(ticket)) return false;
        Current = null; // Detach BEFORE any cancellation, input or user callback.
        return true;
    }
}
```

```csharp
// Game.Tests.EditMode/CraftTests.cs.
using NUnit.Framework;

public sealed class CraftTests
{
    [TestCase(CraftCommand.Finish, CraftPhase.Completed)]
    [TestCase(CraftCommand.Cancel, CraftPhase.Cancelled)]
    public void PausedCheckpointContinuesIdentically(CraftCommand terminal, CraftPhase expected)
    {
        var order = new CraftOrder(7);
        Assert.That(order.TryApply(7, CraftCommand.Start), Is.True);
        Assert.That(order.TryApply(7, CraftCommand.Pause), Is.True);
        var loaded = new CraftOrder(7);
        Assert.That(loaded.TryRestore(order.Snapshot), Is.True);
        foreach (var x in new[] { order, loaded })
        {
            var before = x.Snapshot;
            Assert.That(x.TryApply(8, CraftCommand.Resume), Is.False);
            Assert.That(x.TryApply(7, CraftCommand.Finish), Is.False);
            Assert.That(x.Snapshot, Is.EqualTo(before));
            Assert.That(x.TryApply(7, CraftCommand.Resume), Is.True);
            Assert.That(x.TryApply(7, terminal), Is.True);
            var done = x.Snapshot;
            Assert.That(done.Phase, Is.EqualTo(expected));
            Assert.That(done.Escrow, Is.Zero);
            Assert.That(x.TryApply(7, terminal), Is.False);
            Assert.That(x.Snapshot, Is.EqualTo(done));
        }
        Assert.That(loaded.Snapshot, Is.EqualTo(order.Snapshot));
    }

    [Test]
    public void BadCrossModuleCheckpointAndInvalidPhaseAreRejected()
    {
        var order = new CraftOrder(7);
        var before = order.Snapshot;
        // Every numeric field is in range, yet a working order has no reservation.
        Assert.That(order.TryRestore(new CraftSnapshot(CraftPhase.Working, 7, 3, 0, 0)), Is.False);
        Assert.That(order.TryRestore(new CraftSnapshot(CraftPhase.Working, 8, 2, 1, 0)), Is.False);
        Assert.That(order.TryRestore(new CraftSnapshot((CraftPhase)99, 0, 3, 0, 0)), Is.False);
        Assert.That(order.Snapshot, Is.EqualTo(before));
    }

    [Test]
    public void ReentrantReplacementCannotBeClearedByOldCompletion()
    {
        var slot = new AttemptSlot();
        var first = slot.Replace(out _);
        var second = slot.Replace(out var retired);
        Assert.That(retired, Is.SameAs(first));
        // A synchronous external cancel/accept callback mounts a newer attempt.
        var newest = slot.Replace(out _);
        Assert.That(slot.Retire(second), Is.False);
        Assert.That(slot.IsCurrent(second), Is.False);
        Assert.That(slot.IsCurrent(newest), Is.True);
        Assert.That(slot.Retire(newest), Is.True);
        Assert.That(slot.Retire(newest), Is.False);
    }
}
```

Treat `CraftSnapshot` as a domain value; map it to a serializable DTO, never rely on serialization of readonly fields. Restore only after the combined candidate passes its domain validator, then rebuild presentation and derived fields; never replay a command that carries a new purchase, award or external side effect. For larger state spaces, enumerate phase x command x role x resource-present cases with expected state and count of effects, inject failures between side effects, and compare the restored model's next several deterministic steps to an uninterrupted model.

The adapter captures the actual target identity (and validates the live component/range while required), the attempt ticket, and each resource lease. After every awaited step **and every outward call** that can synchronously invoke handlers, re-check that the ticket, scene/panel instance and target are still current. Do not equate selected item ID with operation identity. Commit coupled domain state before publication, and do not close views, set stale receipts or mutate globals after a reentrant subscriber replaced the attempt. On disable, detach the ticket before releasing input/target leases and signaling cancellation; detach all resources actually acquired during partial setup. Release resources owned by the retired ticket even if a different ticket is active, but never release the successor's resource. Neither a cancellation token alone nor a reentrancy bool covers these identity checks.

Before claiming an implementation is complete, trace each visible promise to the code that produces its effect and an assertion from the actual entry point. Test disabled/replaced target, duplicate input, listener re-entry during publish, cancel during setup, cancel while paused, and restart/reload from every overtly reachable intermediate state. Include a representative vertical slice with the real view, input source and dependency wiring; unit tests do not establish that the view or adapter is connected.

### Player action to visible world outcome - one complete vertical slice

When a design promises two choices, a physical interaction or a consequence, implement a small playable path before expanding the system: authored data -> actual input callback -> validated domain mutation -> scene/presentation change -> next decision or recovery. Exercise the player's entry point, not just private state-setters. Giving a choice a description, an enum or a status label is not sufficient if it changes no world affordance. Bind real instances from a small authored fixture; verify the fixture can be opened, used in either order, interrupted, resumed and completed. Events and state should describe what happened (quantity, selected object, result), not merely that something happened.

This compact nursery example uses code-authored content and UI Toolkit native buttons to tend two plants in freely chosen order. Each action physically changes the plant's height; a mature plant can be collected once, visibly removing it from the garden and increasing the collected count. Disabling and reopening the screen preserves partial growth. Replace the placeholder mesh and layout with genre-specific assets rather than treating this prototype as an art target.

```csharp
// Game.Core/Plot.cs - one authored plant instance, not a global plant type.
public sealed class Plot
{
    public readonly string Id;
    public readonly int Needed;
    public int Steps { get; private set; }
    public bool Collected { get; private set; }
    public bool Ready => Steps == Needed && !Collected;

    public Plot(string id, int needed)
    {
        if (string.IsNullOrEmpty(id) || needed <= 0)
            throw new System.ArgumentException("A plot needs a stable ID and positive work.");
        Id = id; Needed = needed;
    }
    public bool Tend()
    {
        if (Collected || Steps >= Needed) return false;
        Steps++;
        return true;
    }
    public bool Collect()
    {
        if (!Ready) return false;
        Collected = true;
        return true;
    }
}
```

```csharp
// Game.Gameplay/Nursery.cs - compatible UIDocument path in Unity 6.
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
[DefaultExecutionOrder(100)]
public sealed class Nursery : MonoBehaviour
{
    private readonly Plot[] plots = { new Plot("fern", 2), new Plot("mint", 3) };
    private readonly GameObject[] plants = new GameObject[2];
    private readonly List<Action> unsubscribe = new List<Action>();
    private GameObject world;
    private VisualElement controls;

    private void OnEnable()
    {
        var root = GetComponent<UIDocument>().rootVisualElement;
        if (root == null) { Debug.LogError("Enable the configured UIDocument first.", this); return; }
        if (world == null)
        {
            world = new GameObject("nursery-world");
            world.transform.SetParent(transform, false);
            for (int i = 0; i < plots.Length; i++)
            {
                var plant = GameObject.CreatePrimitive(PrimitiveType.Capsule);
                plant.name = plots[i].Id;
                plant.transform.SetParent(world.transform, false);
                plants[i] = plant;
            }
        }
        var mounted = controls = new VisualElement();
        mounted.name = "nursery-controls";
        mounted.style.width = 230;
        root.Add(mounted);
        for (int i = 0; i < plots.Length; i++)
        {
            int index = i; // Capture the authored instance, not the changing loop variable.
            var p = plots[index];
            mounted.Add(new Label { name = "progress-" + p.Id });
            AddButton(mounted, "tend-" + p.Id, "Tend " + p.Id, () => plots[index].Tend());
            AddButton(mounted, "collect-" + p.Id, "Collect " + p.Id, () => plots[index].Collect());
        }
        mounted.Add(new Label { name = "total" });
        RenderAll();
    }

    private void AddButton(VisualElement mounted, string id, string text, Func<bool> command)
    {
        var b = new Button { name = id, text = text };
        Action onClick = () =>
        {
            if (!ReferenceEquals(mounted, controls) || !isActiveAndEnabled) return;
            if (command()) RenderAll(); // A rejected command has no side effect.
        };
        b.clicked += onClick;
        unsubscribe.Add(() => b.clicked -= onClick);
        mounted.Add(b);
    }

    private void RenderAll()
    {
        int collected = 0;
        for (int i = 0; i < plots.Length; i++)
        {
            var p = plots[i];
            float height = 0.15f + 0.45f * p.Steps;
            plants[i].transform.localScale = new Vector3(0.35f, height, 0.35f);
            plants[i].transform.localPosition = new Vector3(i * 2f, height, 0f);
            plants[i].SetActive(!p.Collected);
            controls.Q<Label>("progress-" + p.Id).text =
                p.Collected ? p.Id + ": collected" : p.Id + ": " + p.Steps + "/" + p.Needed;
            controls.Q<Button>("tend-" + p.Id).SetEnabled(!p.Collected && !p.Ready);
            controls.Q<Button>("collect-" + p.Id).SetEnabled(p.Ready);
            if (p.Collected) collected++;
        }
        controls.Q<Label>("total").text = "Collected: " + collected;
    }

    private void OnDisable()
    {
        var retired = controls;
        controls = null; // Reject callbacks for old UI before releasing its handlers.
        foreach (Action release in unsubscribe) release();
        unsubscribe.Clear();
        retired?.RemoveFromHierarchy();
    }
    private void OnDestroy() { if (world != null) Destroy(world); }
}
```

Setup: make an empty 3D scene, aim its camera at (1, 0.7, 0) so both plant positions are visible with room for the narrow screen-space menu, and add a light. Put `Nursery` and `UIDocument` on an object at the origin. Create a Panel Settings asset with the normal runtime theme, named `NurseryPanel` under `Assets/Resources/` for this test fixture, and assign it to the document. No UXML is required; the script adds its own subtree. Use one runtime input backend configured for UI navigation and pointer clicks. The demo toggles the host and its document together. For a live independent document/tree replacement, remount via the lifecycle ownership rules in [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]]. Keep the physical world and plant domain separate from the UI; a larger game would inject the persistent domain service into a fresh presenter.

```csharp
// Game.Tests.PlayMode/NurseryTest.cs; references Game.Core, Game.Gameplay,
// Unity Test Framework and NUnit. Submit through the actual bound UI event.
using System.Collections;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using UnityEngine.UIElements;

public sealed class NurseryTest
{
    private static void Submit(VisualElement root, string id)
    {
        var button = root.Q<Button>(id);
        Assert.That(button, Is.Not.Null);
        Assert.That(button.panel, Is.Not.Null);
        Assert.That(button.enabledInHierarchy, Is.True);
        using (var evt = NavigationSubmitEvent.GetPooled())
        {
            evt.target = button;
            button.SendEvent(evt);
        }
    }

    [UnityTest]
    public IEnumerator InterleaveInterruptAndCollect()
    {
        var settings = Resources.Load<PanelSettings>("NurseryPanel");
        Assert.That(settings, Is.Not.Null, "Create the fixture Panel Settings with runtime theme.");
        var host = new GameObject("test-nursery");
        host.SetActive(false);
        var doc = host.AddComponent<UIDocument>();
        doc.panelSettings = settings;
        host.AddComponent<Nursery>();
        try
        {
            host.SetActive(true);
            yield return null;
            var root = doc.rootVisualElement;
            var fern = host.transform.Find("nursery-world/fern");
            Assert.That(fern, Is.Not.Null);
            float initial = fern.localScale.y;
            Submit(root, "tend-fern");
            Assert.That(fern.localScale.y, Is.GreaterThan(initial));
            var partial = fern.localScale.y;
            Submit(root, "tend-mint");
            var old = root.Q<Button>("tend-fern");
            host.SetActive(false);
            yield return null;
            Assert.That(old.panel, Is.Null);
            host.SetActive(true);
            yield return null;
            root = doc.rootVisualElement;
            Assert.That(fern.localScale.y, Is.EqualTo(partial));
            Assert.That(root.Q<Label>("progress-fern").text, Is.EqualTo("fern: 1/2"));
            Assert.That(root.Q<Label>("progress-mint").text, Is.EqualTo("mint: 1/3"));
            Submit(root, "tend-fern");
            Submit(root, "collect-fern");
            Assert.That(fern.gameObject.activeSelf, Is.False);
            Assert.That(root.Q<Label>("total").text, Is.EqualTo("Collected: 1"));
            Assert.That(root.Q<Button>("collect-fern").enabledInHierarchy, Is.False);
            Submit(root, "tend-mint");
            Submit(root, "tend-mint");
            Submit(root, "collect-mint");
            Assert.That(root.Q<Label>("total").text, Is.EqualTo("Collected: 2"));
        }
        finally { Object.Destroy(host); }
    }

    [Test]
    public void RejectedAndRepeatedCommandsDoNotCreateASecondProduct()
    {
        var plot = new Plot("test", 2);
        Assert.That(plot.Collect(), Is.False);
        Assert.That(plot.Tend(), Is.True);
        Assert.That(plot.Collect(), Is.False);
        Assert.That(plot.Tend(), Is.True);
        Assert.That(plot.Tend(), Is.False);
        Assert.That(plot.Collect(), Is.True);
        Assert.That(plot.Collect(), Is.False);
        Assert.That(plot.Tend(), Is.False);
        Assert.That(plot.Steps, Is.EqualTo(2));
    }
}
```

The PlayMode fixture is a test to run, not proof it has run under a particular Editor or player version. Also activate both buttons with the configured pointer/gamepad and observe the actual scene while alternating the order. The pure domain test cannot prove input routing or rendering. If your feature relies on audio, animation, physics, or accessibility as evidence, bind and assert at least one real authored clip, moving transform, collider or visible text/focus change as appropriate. For timed actions, test interruption at a partial step and just before completion and do not infer completion solely from a timer: store the authoritative outcome when it actually occurs.

Primary references: [UIKit navigation events](https://docs.unity3d.com/6000.0/Documentation/Manual/UIE-Navigation-Events.html), [Button.clicked](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/UIElements.Button-clicked.html), [synthesizing events](https://docs.unity3d.com/6000.0/Documentation/Manual/UIE-Events-Synthesizing.html), and [UIDocument](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/UIElements.UIDocument.html).


## 6. Pragmatic Indie C# Architecture (Slay the Spire 2 Code-Review Lessons)

Adapted from Xkoster's live code review of *Slay the Spire 2* (https://youtu.be/h1xl0lxzE4s). **Context caveat**: *Slay the Spire 2* is built on Godot/C#, **not** Unity, and Xkoster explicitly prefers OOP inheritance over ECS (`[01:30:26]`). Treat these six lessons as pragmatic indie shipping patterns, not universal engine law:

1. **Gameplay Sequencer (Top-Level Async Game Master)**: Centralize turn, wave, or phase flow inside one readable `async/await` (`Awaitable` or `UniTask`) sequencer (`SetupCombat -> StartTurn -> LockInput -> Hooks -> Energy -> Draw`), as seen in *Slay the Spire 2* `CombatManager` and *Inscryption* (`[00:45:01]`-`[00:50:01]`). Avoid scattering game flow inside UI button callbacks (`EndTurn` directly invoking enemy AI).
2. **Concrete OOP Pyramid vs Premature Abstraction**: For content-heavy indie games, a direct top-down hierarchy (`Card` base class with virtual hooks, explicit `Hooks` methods, content definitions directly in C# instead of over-engineered node editors) often ships faster than deep interface/ECS abstraction (`[00:10:00]`, `[01:20:05]`, `[02:20:01]`). Keep the useful half of patterns: static command entry points (`RelicCmd.Obtain()`), Builder pattern for complex actions, and a simple `ModelDB` content registry (`[00:15:02]`, `[00:55:17]`, `[02:05:03]`).
3. **Strict Logic-to-Visual Decoupling**: Keep enemy AI state machines and move functions separate from intent icons and animation triggers (`[02:05:03]`, `[02:15:01]`); avoid instantiating UI banners directly from core combat logic (`[01:00:14]`).
4. **Metadata-Driven Localization (`DynamicVar` / `StringVar`)**: Bind upgradeable/previewable numeric slots into localized strings while keeping clean base constants in code (`[01:55:03]`-`[02:00:03]`). Pair this in Unity with Unity 6.7's built-in `Localization` runtime Smart Strings.
5. **Comments as Jungle Warnings + Localized Hacks**: Explain non-obvious traps ("quicksand and snakes") inside tricky code. A hack isolated inside one file is survivable; cross-file hidden coupling is fatal (`[02:15:01]`-`[02:20:01]`).
6. **AI-Assisted Code Reading & Senior Steering**: Use LLMs to extract complex algorithms (for example, procedural map generators) into interactive step-through visualizers, while keeping a human engineer steering architecture so AI does not trap the codebase in junior-dev state (`[00:40:03]`, `[01:10:01]`; see also https://youtu.be/P-LNp_5fJmU and https://youtu.be/sb4-gwyams0). When writing retryable state transitions, design them to be idempotent (https://youtu.be/-RNE98mqnMQ), and remember cross-CPU float drift and RNG complicate deterministic multiplayer (https://youtu.be/_WfaW9kCfz4).

## 7. Unity 6 and .NET Standard 2.1 Engineering Footguns and Self-Audit

Unity 6 defaults to the **`.NET Standard 2.1`** API Compatibility Level for cross-platform safety and smaller builds. Audit these recurring runtime and compile-time traps before milestone lock:

1. **`.NET Standard 2.1` missing overloads (`CS1501`)**: `File.Move(string, string, bool overwrite)` exists only in .NET Core 3.0+ and .NET 5+ (verified in `dotnet/dotnet-api-docs` `File.xml`), so calling it under Unity 6 default `.NET Standard 2.1` fails compilation with `CS1501`. Use `File.Replace(tempPath, destPath, backupPath, ignoreMetadataErrors: true)` when the destination exists (same directory!) else 2-arg `File.Move(tempPath, destPath)`. See [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]].
2. **`JsonUtility` and Unity serializer silently ignore `readonly` fields and `readonly struct`**: Unity's native serializer (and therefore `JsonUtility`) skips any field marked `static`, `const`, or `readonly`. Because C# forces every instance field of a `readonly struct` to be `readonly`, `JsonUtility.ToJson` emits `{}` and `FromJson` leaves defaults with **no exception**. Serialize mutable `[Serializable]` DTOs with public or `[SerializeField]` fields and map to immutable `readonly struct` runtime values at boundaries (or use a constructor-capable serializer such as Newtonsoft.Json).
3. **`Time.deltaTime` vs `Time.unscaledDeltaTime`**: never advance gameplay timers, cooldowns, hazards, or physics state with `Time.unscaledDeltaTime` - they keep ticking while paused (`Time.timeScale == 0`). Reserve `Time.unscaledDeltaTime` strictly for pause menus, UI transitions, and intentional unpaused feedback.
4. **`EventChannelSO` private-event encapsulation**: never expose a `public event Action<T>` on a ScriptableObject event channel alongside a Domain Reload OFF reset registry. External `channel.Raised += handler` bypasses `RegisterListener()` and escapes static cleanup on Play Mode re-entry. Keep the backing event `private` and require `RegisterListener`/`UnregisterListener`.
5. **`Awaitable` `try/finally MainThreadAsync()` and session-scoped `CancellationTokenSource`**: always wrap `#if !UNITY_WEBGL` `Awaitable.BackgroundThreadAsync()` work in `try { ... } finally { await Awaitable.MainThreadAsync(); }` (no canceled token in `finally`). Pair `destroyCancellationToken` with a shift/session-scoped `CancellationTokenSource` (canceled and recreated on round restart/teardown) so long-running async work cannot mutate the next run.
6. **Owner-reference session lock tracking**: for shared cursor, pause, input-map, or audio-duck locks, track active holders by owner reference (e.g., `HashSet<object>` or disposable lease tokens) instead of a single bool or a global `ForceReleaseAll()`. Blindly clearing a shared lock lets closing an inventory re-enable gameplay while the pause menu is still open.
7. **Zero dead unused channels or boilerplate**: prune unreferenced `EventChannelSO` assets, empty `Update()` stubs, and speculative wrapper interfaces during pre-milestone audits so dependency graphs and Inspector wiring remain legible.

See also [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]], [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]], [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]], and [[Unity 6 Memory Management GC Elimination and Addressables Budgets]].

## Common Mistakes

- Leaving `static` caches, `static event` handlers, or SO runtime lists unreset on Unity 6.7 LTS with Domain Reload OFF: second Play Mode launch triggers ghost callbacks or duplicate UI entries.
- Mutating config `ScriptableObject` fields at runtime (e.g., decrementing `weaponData.ammo` directly): overwrites the asset in the Editor and shares ammo across every enemy instance.
- Calling `await` twice on a stored `Awaitable` reference instead of creating a fresh `Awaitable` or using `UniTask` / `TaskCompletionSource`.
- Allowing `Game.UI` and `Game.Gameplay` `.asmdef` files to reference each other, forcing everything back into a single monolithic assembly.
- Storing `GetInstanceID()` across saves or assuming 32-bit `int` identity on Unity `6000.4+` / `6000.7` where `EntityId` replaces `InstanceID`.
- Dropping `try/catch` around `BackgroundThreadAsync()` work or touching `UnityEngine.Object` before returning via `MainThreadAsync()`.

## Checklist

- [ ] Every cross-module state change has legal source/target phases, a per-attempt identity, atomic coupled state, an explicit recovery exit, and tests for rejection, duplicate completion, reentrant replacement and snapshot continuation.
- [ ] Project targets Unity 6.7 LTS (`6000.7`) or 6.3 LTS (`6000.3`), with explicit static reset hooks for Domain Reload OFF (`6000.6+`).
- [ ] Scripts are split into acyclic `.asmdef` layers (`Core`, `Systems`, `Gameplay`, `UI`, `App`, `Editor`, `Tests`) with `Auto Referenced` off on feature/test assemblies once past prototype/jam scale.
- [ ] Config `ScriptableObject` assets are treated as read-only at runtime; runtime state lives in plain C# structs/classes or explicitly reset Runtime Sets.
- [ ] Dependency wiring strategy (SO channels vs scoped Service Locator vs `VContainer`) is consistent across the project, avoiding ad-hoc `MonoBehaviour` service singletons (a single composition-root bootstrapper is acceptable when Domain Reload OFF cleanup is handled).
- [ ] Async methods use `Awaitable` (or `UniTask` where zero-alloc combinators are needed), pass `destroyCancellationToken`, never double-await an `Awaitable`, and return to main thread before engine API calls.
- [ ] Persistent identifiers use stable GUIDs or string keys rather than `EntityId` or legacy `InstanceID`.

## Verified Primary References

- Unity 6000.0 Manual - API compatibility levels for .NET: https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/overview-of-dot-net-in-unity/dotnet-profile-support
- Unity 6000.0 Manual - Script serialization rules and JSON serialization: https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/rules and https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/json-serialization
- Microsoft Learn .NET API - `File.Move` and `File.Replace`, plus `dotnet/dotnet-api-docs` `File.xml`: https://learn.microsoft.com/en-us/dotnet/api/system.io.file.move?view=net-9.0 , https://learn.microsoft.com/en-us/dotnet/api/system.io.file.replace?view=net-9.0 , and https://raw.githubusercontent.com/dotnet/dotnet-api-docs/main/xml/System.IO/File.xml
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
- Unity [Domain Reload behavior](https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/code-reloading-editor/domain-reloading) and [SubsystemRegistration](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/runtimeinitializeloadtype/subsystemregistration); Microsoft [static constructors](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/static-constructors).
- Unity Input System 1.11 [InputActionReference](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/api/UnityEngine.InputSystem.InputActionReference.html) and [InputAction](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/api/UnityEngine.InputSystem.InputAction.html).
