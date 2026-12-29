---
name: unity-gameplay-architecture
description: "Design and implement Unity 6.7 LTS (and 6.3 LTS) gameplay systems in C#: assembly definitions, ScriptableObject events, DI vs Service Locator, Gameplay Sequencer async flow, Awaitable (WebGL-safe), Domain Reload OFF ([AutoStaticsCleanup]), Input System rebinding/buffering, MonoBehaviour vs ECS CharacterController, Cinemachine 3.x, AI Navigation 2.x, and atomic versioned saves. Supports interactive devices and cinematic input handoff."
---

# Unity Gameplay and C# Architecture

Use Pillar 08 guides in UnityArtVault before designing or refactoring Unity 6 runtime gameplay systems.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its creative production rules at the requested stage.

For world devices model commands, state, feedback, refusal, cancellation and re-entry. Keep state outside transient UI. For cinematic handoff test skip and full playback through one completion path. Restore camera, focus and input without duplicate rewards or input leaking to gameplay.

Relevant guides: [[Interaction Depth and Systemic Object Design]], [[Diegetic Computers, Operating Systems and Interactive Devices]], [[Gameplay Pacing, Dead Time and Cinematic Transitions]].

Model guarded transitions from the gameplay matrix. Verify interruption, alternate order, save/load, double activation and reset.

[[Systemic Content and Mechanics Matrices]] · [[Meaningful Choices and Consequences]]

## Workflow

1. Query relevant guides:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<topic>"`
   Core notes:
   - `Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable`
   - `Unity 6 Input System Action Maps Rebinding Prompts and Buffering`
   - `Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps`
   - `Cinemachine 3 Camera Architecture and 2x Migration`
   - `AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP`
   - `Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync`
2. Target Unity 6.7 LTS (`6000.7`) first:
   - Core packages include `Input System`, `Cinemachine`, built-in `Localization` runtime, and core ECS `Character Controller` (`com.unity.charactercontroller`); note that MonoBehaviour `UnityEngine.CharacterController` stays built-in in `UnityEngine.PhysicsModule` on both 6.3 and 6.7 LTS.
   - Domain Reload OFF by default: use `[AutoStaticsCleanup]` / `[NoAutoStaticsCleanup]` (`Unity.Scripting.LifecycleManagement`, diagnostics `UAL0010`/`UAL0013`) and reset runtime `ScriptableObject` event delegates via a `SubsystemRegistration` static registry (do not rely on `SO.OnDisable()`).
   - Note `Object.GetEntityId()` public replacement (`6000.5+`), `Dictionary` serialization, and Unity 6.3 LTS (`6000.3`) compatibility deltas.
3. Favor pragmatic indie architecture: for turn/phase-driven games, consider a centralized async Gameplay Sequencer (`Awaitable`/`UniTask`) and direct OOP hierarchies over premature abstraction (inspired by *Slay the Spire 2*'s Godot/C# code review; adapt thoughtfully to Unity).
4. Defer to official `using-unity` skills (`fix-3d-physics-collisions`, `initialize-ai-navigation`) for live Editor CLI setup and troubleshooting.
5. Keep runtime code zero-GC in hot loops (`NonAlloc` casts, pooled `Awaitable`, no per-frame LINQ), guard `Awaitable.BackgroundThreadAsync()` with `#if !UNITY_WEBGL`, use `Time.time < expiresAtTime` (strict `<`) for input buffers, and dispose rebind handles in `OnDestroy` without triggering UI cancel callbacks.
