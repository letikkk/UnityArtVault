---
name: unity-gameplay-architecture
description: "Author Unity scenes and prefab overrides with preview, Undo/Redo, batch and Play Mode verification. Design and implement Unity 6 gameplay systems on the project's pinned Editor: assembly definitions, ScriptableObject events, DI vs Service Locator, Gameplay Sequencer async flow, Awaitable (WebGL-safe), Domain Reload OFF ([AutoStaticsCleanup]), Input System rebinding/buffering, 2D sprites/tilemaps/physics, multiplayer netcode authority, MonoBehaviour vs ECS CharacterController, Cinemachine 3.x, AI Navigation 2.x, and atomic versioned saves."
---

# Unity Gameplay and C# Architecture

Use Pillar 08 guides in UnityArtVault before designing or refactoring Unity 6 runtime gameplay systems.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its routing rules at the requested stage.

For world devices model commands, state, feedback, refusal, cancellation, and re-entry. Keep state outside transient UI. For cinematic handoff test skip and full playback through one idempotent completion path. Restore camera, focus, and input without duplicate rewards or input leaking to gameplay.

Relevant guides: [[Interaction Depth and Systemic Object Design]], [[Diegetic Computers, Operating Systems and Interactive Devices]], [[Gameplay Pacing, Dead Time and Cinematic Transitions]].

For interconnected mechanics, model guarded state transitions explicitly (using a lightweight matrix doc when edge-case combinations warrant it) and verify interruption, alternate order, save/load, double activation, and reset.

[[Systemic Content and Mechanics Matrices]] · [[Meaningful Choices and Consequences]]

If holding a key repeats a toggle or an action fires twice, follow [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering#One-shot commands versus intentional repeat]]. Separate raw key repeat, semantic submit, and intentional navigation repeat before changing timing.

## Author the asset when a script alone will not finish the job

Use this path for scene wiring, prefab instances or variants, Inspector changes, Editor menus and bulk authoring. First state which object should change, which source or sibling must not, and what the player will observe after reload. Read [[Unity Editor Scene and Prefab Authoring with Preview Undo and Persistence]]. Use the installed skill's `examples/Editor/SceneRangePlan.cs` and `SceneAuthoringProbe.cs` as a tested template, not as dependencies for every project. Run probes only in a dedicated empty marked batch project. For a live bug, trace one action from the active instance through the serialized reference to a visible state change; compilation alone cannot establish that the scene is wired.

## Workflow

1. Query relevant guides:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<topic>"`
   Pillar 08 entry points:
   - `Unity Editor Scene and Prefab Authoring with Preview Undo and Persistence`
   - `Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable`
   - `Unity 6 Input System Action Maps Rebinding Prompts and Buffering`
   - `Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps`
   - `Cinemachine 3 Camera Architecture and 2x Migration`
   - `AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP`
   - `Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync`
   - `Unity 6 2D Pipeline Sprites Tilemaps and Physics`
   - `Unity 6 Multiplayer Netcode Authority and Replication`
2. Inspect the project's pinned Editor and package lock before choosing APIs. For a new project the Vault covers Unity 6.7 and 6.3 LTS; never upgrade an existing project merely to fit a sample:
   - Core packages include `Input System`, `Cinemachine`, built-in `Localization` runtime, and core ECS `Character Controller` (`com.unity.charactercontroller`); MonoBehaviour `UnityEngine.CharacterController` stays built-in in `UnityEngine.PhysicsModule` on both 6.3 and 6.7 LTS.
   - Domain Reload OFF by default: use `[AutoStaticsCleanup]` / `[NoAutoStaticsCleanup]` (`Unity.Scripting.LifecycleManagement`, diagnostics `UAL0010`/`UAL0013`) and reset runtime `ScriptableObject` event delegates via a `SubsystemRegistration` static registry (do not rely on `SO.OnDisable()`).
   - Note `Object.GetEntityId()` public replacement (`6000.5+`), `Dictionary` serialization, and Unity 6.3 LTS (`6000.3`) compatibility deltas.
3. Scale architecture to project stage: use acyclic `.asmdef` layering, explicit DI, and `ISaveStorageBackend` abstraction for multi-scene production or multi-platform targets; keep 48h jams and tiny prototypes lean without premature boilerplate. For turn/phase-driven games, consider a centralized async Gameplay Sequencer (`Awaitable`/`UniTask`).
4. Defer to official `using-unity` skills (`fix-3d-physics-collisions`, `initialize-ai-navigation`) for live Editor CLI setup and troubleshooting.
5. Keep runtime code zero-GC in hot loops (`NonAlloc` casts, pooled `Awaitable`, no per-frame LINQ), guard `Awaitable.BackgroundThreadAsync()` with `#if !UNITY_WEBGL`, use `Time.time < expiresAtTime` (strict `<`) for input buffers on real-time timing verbs (omit on turn-based/menu games), and dispose rebind handles in `OnDestroy` without triggering UI cancel callbacks.
6. Synthesize cleanly and run the Unity 6 / `.NET Standard 2.1` footgun self-audit before delivery:
   - Use organic world vocabulary (no leaked taxonomy jargon or unwired event channels/stubs); cross-check Part 1 design tables, palette hexes, scaling formulas, and tolerances 1-for-1 against C# code; compute deduction discrepancies dynamically from player observations without leaking world truth.
   - Avoid 3-arg `File.Move(src, dst, overwrite)` (`CS1501` in `.NET Std 2.1`); write same-dir temp file + flush, then `File.Replace(..., ignoreMetadataErrors: true)` when destination exists or `File.Move(temp, dest)` on first write.
   - Never serialize `readonly` fields or `readonly struct` with `JsonUtility` (silently emits empty/defaults); use mutable `[Serializable]` DTOs mapped at boundaries.
   - Verify zero-GC with `UnityEngine.TestTools.Constraints.Is.Not.AllocatingGCMemory()` (aliased), not `GC.GetAllocatedBytesForCurrentThread()` (UUM-100690 Mono false-0 / IL2CPP crash); check `Valid` + `Dispose()` on `ProfilerRecorder("GC Allocated In Frame")` (unavailable in release players).
   - Call `AudioMixer.SetFloat` in `Start()` or later (never `Awake`/`OnEnable`/`AfterSceneLoad`); pool dedicated `AudioSource` voices per mixer group so `pitch`/`outputAudioMixerGroup` never bend active `PlayOneShot` tails.
   - NGO 2.x: construct `new NetworkList<T>()` in `Awake()`, call `base.OnDestroy()`, dirty-flag `OnListChanged` (synchronous `Clear`/`Add`), never treat `clientId == 0` as invalid (`ServerClientId == 0`), and guard `OnClientDisconnectCallback` with `ShutdownInProgress`.
   - UI Toolkit (`6000.0`): replace `PreventDefault()` with `StopPropagation()` + `focusController.IgnoreEvent(e)`, intercept globally on `panel.visualTree`, avoid CSS `outline`/`border-style` in USS, schedule per-tick with `.Every(0)` + `TimerState.deltaTime * 0.001f`, defer `resolvedStyle.display` reads, and clone `PanelSettings` per independent panel (destroy in `OnDestroy`).
