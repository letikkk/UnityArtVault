---
title: Unity 6 Input System Action Maps Rebinding Prompts and Buffering
tags: [unity6, unity67, unity63, input-system, rebinding, gamepad, prompts, input-buffering, gameplay]
status: verified
---

<!-- tldr:start -->
- In **Unity 6.7 LTS (`6000.7`)**, `com.unity.inputsystem` is a version-matched core package (`@6.7`, bundled with the Editor); on **Unity 6.3 LTS (`6000.3`)**, pin UPM `com.unity.inputsystem@1.20` (`1.20.2`).
- Separate gameplay, menu, vehicle, and dialogue controls into distinct Action Maps with one active map owner so pause menus never leak attack or jump inputs into the world.
- Always disable an action before `PerformInteractiveRebinding`, exclude noisy mouse axes, call `operation.Dispose()` in both `OnComplete` and `OnCancel`, and save overrides via `SaveBindingOverridesAsJson()` into your versioned settings file.
- Pair `GetBindingDisplayString()` and `PlayerInput.currentControlScheme` with a device-prompt glyph atlas, and drive responsive actions through a 100-150 ms frame-accurate input buffer.
<!-- tldr:end -->

# Unity 6 Input System Action Maps Rebinding Prompts and Buffering

Legacy `Input.GetAxis` / `Input.GetKey` breaks down as soon as a game needs runtime key remapping, seamless keyboard-to-gamepad glyph switching, or deterministic input buffering. This guide covers production Input System workflows for **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. Unity 6.7 LTS vs Unity 6.3 LTS Package Setup

| Setup Detail | Unity 6.7 LTS (`6000.7`) | Unity 6.3 LTS (`6000.3`) |
| --- | --- | --- |
| Package versioning | Core package (`com.unity.inputsystem@6.7`), version-matched to Editor | UPM registry package (`com.unity.inputsystem@1.20`, `1.20.2`) |
| Project Settings | Set `Active Input Handling` to `Input System Package (New)` (avoid `Both` in production to eliminate duplicate polling overhead) | Same (`Active Input Handling = 1`) |
| Project-wide actions | Reuse or customize the Project-Wide Input Actions asset (`Project Settings > Input System Package`) and enable `Generate C# Class` for zero-string-lookup safety | Same |
| UI integration | `InputSystemUIInputModule` drives uGUI and UI Toolkit navigation automatically | Same |

## 2. Action Maps and Single-Owner Mode Switching

Partition actions by player context rather than scattering `if (isPaused) return;` checks across 20 MonoBehaviours:

| Action Map | Active When | Example Actions |
| --- | --- | --- |
| `Gameplay` | Normal play | `Move` (Vector2), `Look` (Vector2), `Jump`, `Attack`, `Interact`, `Pause` |
| `UI` | Pause, inventory, dialogue, title screens | `Navigate`, `Submit`, `Cancel`, `Point`, `Click`, `ScrollWheel`, `Resume` |
| `Vehicle` / `PhotoMode` | Specialized mode | Dedicated bindings without polluting `Gameplay` |

Rules for clean Action Map ownership:
1. Create a single `InputRouter` service (ScriptableObject or DI service) that owns the generated `GameInputActions` instance and switches maps atomically (`Disable()` old map before `Enable()` new map).
2. Subscribe to `started` / `performed` / `canceled` callbacks in `OnEnable` and unsubscribe in `OnDisable`; never leave orphaned lambdas pointing at destroyed objects.
3. When two modes share a toggle, prefer one owner that stays active across the switch. Otherwise pass ownership only after the activating control is released. Sharing a binding or disabling a map does not, by itself, consume the input.

### One-shot commands versus intentional repeat

Decide the contract per command: **one commit per press**, **once on release/completion**, **continuous while held**, or **deliberate repeat**. Test the number of domain changes, not just whether a callback fired.

| Source | Choose a single commit path |
| --- | --- |
| Input System | For a one-shot press, use a Button with press-only behavior and one `performed` subscriber, or poll `WasPressedThisFrame()` in one owner in the configured input update phase. The poll remains true for that input frame; reading it does not consume it. For hold/tap completion use the corresponding interaction's `performed`. Press And Release can perform twice. `canceled` can mean map disable, not physical release. |
| IMGUI | `EventType.KeyDown` can auto-repeat. Track matching physical down/up transitions per shortcut. Ignore character-only, Layout and Repaint events. Observe the release even if command ownership changes; consume only keyboard events the control actually owns, never a text field's input. |
| UI Toolkit | For a standard Button, handle `Button.clicked` as the sole activation path; the control already translates submit into click. For a custom focusable control, handle `NavigationSubmitEvent` when it owns focus, and stop propagation only when handled. Don't also route raw Enter, gameplay submit or an ancestor callback to the same command. Preserve navigation repeat and text editing. |

An IMGUI adapter for the **one-shot** case only:

```csharp
using System;
using UnityEngine;

// One instance per physical IMGUI shortcut. Keep it across OnGUI calls.
public sealed class ShortcutEdge
{
    readonly KeyCode binding;
    bool active, down;
    public ShortcutEdge(KeyCode binding)
    {
        if (binding == KeyCode.None) throw new ArgumentException("Expected a physical key");
        this.binding = binding;
    }

    // Call once on attach/focus regain, not per event.
    public void Attach(bool? heldNow) { active = true; down = heldNow ?? true; }
    public void Detach() { active = false; down = true; }

    public bool Observe(EventType type, KeyCode key, bool ownsShortcut)
    {
        if (!active || key != binding) return false;
        if (type == EventType.KeyUp) { down = false; return false; }
        if (type != EventType.KeyDown) return false;
        bool first = !down;
        down = true;
        return first && ownsShortcut;
    }
}
```

At the owning input boundary, pass the physical key and event type before another handler consumes them. Commit only on `Observe(...) == true`; a control losing text focus halfway through a held key must not gain a new press. If releases can be missed, detach on focus loss/disable and attach once with the current physical held state on regain/re-enable. When the backend cannot sample, pass `null`: wait for a matching release (the first tap may intentionally be skipped). Input System initial-state checks can also see controls already actuated when a map enables; check the action type and `wantsInitialStateCheck`. Pair callback subscriptions/unsubscriptions on enable/disable or panel attach/detach.

Verify: hold through keyboard repeat → one commit; release and tap immediately → second commit even within a cooldown-sized interval; switch owner or lose focus while held → no ghost commit; release/repress → works; a focused text field and a held navigation direction still repeat normally. Never put a time-based debounce on all input to fix a one-shot command.

Unity references: [IMGUI KeyDown](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/EventType.KeyDown.html), [InputAction frame, enable and phase semantics](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.20/api/UnityEngine.InputSystem.InputAction.html), [Input System interactions](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.20/manual/Interactions.html), [UI Toolkit navigation events](https://docs.unity3d.com/6000.0/Documentation/Manual/UIE-Navigation-Events.html). Use the equivalent API documentation for the project's pinned package.

## 3. Runtime Interactive Rebinding and Persistence

Runtime rebinding requires four strict steps: disable the target action, exclude noisy axes, dispose the `RebindingOperation` on every exit path, and persist JSON overrides.

```csharp
using System;
using UnityEngine;
using UnityEngine.InputSystem;

public sealed class ActionRebinder : MonoBehaviour
{
    private InputActionRebindingExtensions.RebindingOperation activeRebind;

    public void StartRebind(
        InputAction action,
        int bindingIndex,
        Action<string> onUpdated,
        Action onCancelled)
    {
        if (action == null || bindingIndex < 0 || bindingIndex >= action.bindings.Count)
            return;

        activeRebind?.Cancel();
        action.Disable();

        activeRebind = action.PerformInteractiveRebinding(bindingIndex)
            .WithControlsExcluding("<Mouse>/position")
            .WithControlsExcluding("<Mouse>/delta")
            .WithCancelingThrough("<Keyboard>/escape")
            .OnMatchWaitForAnother(0.05f)
            .OnComplete(op =>
            {
                Cleanup(op, action);
                onUpdated?.Invoke(action.GetBindingDisplayString(bindingIndex));
            })
            .OnCancel(op =>
            {
                Cleanup(op, action);
                onCancelled?.Invoke();
            });

        activeRebind.Start();
    }

    private void Cleanup(
        InputActionRebindingExtensions.RebindingOperation op,
        InputAction action)
    {
        op.Dispose();
        activeRebind = null;
        action.Enable();
    }

    private void OnDestroy()
    {
        // Dispose directly without calling Cancel() so OnCancel/onCancelled UI callbacks
        // do not fire on a destroying object.
        var op = activeRebind;
        activeRebind = null;
        op?.Dispose();
    }
}
```

### Persisting Overrides Safely

- Call `string json = inputActions.SaveBindingOverridesAsJson();` after each rebind and write it into your atomic settings file (see [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]]) rather than stuffing large strings into `PlayerPrefs`.
- On boot, call `inputActions.LoadBindingOverridesFromJson(json);` before enabling maps.
- For composite bindings (such as 2D `WASD` Up/Down/Left/Right), iterate the part bindings (`binding.isPartOfComposite`) rather than targeting the parent composite index `0`.
- Always provide a one-click Reset to Defaults action using `action.RemoveAllBindingOverrides()` or `inputActions.RemoveAllBindingOverrides()`.

## 4. Multi-Device Control Schemes and Dynamic Glyph Prompts

Players swap seamlessly between Mouse+Keyboard, Xbox, PlayStation DualSense, and Switch Pro controllers on PC. Never hardcode `"Press E"` or `"Press A"` in UI strings:

1. Define explicit Control Schemes (`KeyboardMouse`, `Gamepad`) in the `.inputactions` asset and tag every binding with its scheme group.
2. Detect active device changes via `PlayerInput.onControlsChanged` or `InputSystem.onActionChange` (filtering out micro stick drift using a `0.15` deadzone threshold before switching prompts!).
3. Resolve the prompt token with `action.GetBindingDisplayString(bindingIndex, out string deviceLayoutName, out string controlPath)`:
   - Map `deviceLayoutName` (`DualShockGamepad`, `DualSenseGamepadHID`, `XInputController`, `SwitchProControllerHID`, `Keyboard`, `Mouse`) + `controlPath` (`buttonSouth`, `leftShoulder`, `e`) to a ScriptableObject Glyph Table returning an SVG/Sprite icon for UI Toolkit or TMP Sprite Asset tag for uGUI.
   - Fall back gracefully to the localized `GetBindingDisplayString` text if an unfamiliar controller layout lacks a custom glyph.

## 5. Frame-Accurate Input Buffering

Players frequently press Jump, Dodge, or Attack 2-8 frames before landing or before a previous animation recovery finishes. Without buffering, the game feels broken and unresponsive. Pair exact buffer timing with [[Combat and Movement Tuning Frame Data and Jump Curves]]:

| Action Class | Recommended Buffer Window | Notes |
| --- | --- | --- |
| Platformer Jump / Dash | `100 - 150 ms` (6-9 frames at 60 fps) | Consume immediately on ground contact or dash cooldown completion |
| Melee Attack / Combo Chain | `120 - 180 ms` (7-11 frames at 60 fps) | Store latest requested attack only; clear on hitstun or stagger |
| Parry / Deflect | `0 - 50 ms` (0-3 frames at 60 fps) | Keep tight or unbuffered so mistimed presses do not auto-parry late |

### Zero-GC Input Buffer Struct

```csharp
using UnityEngine;

public struct InputBuffer
{
    private float expiresAtTime;
    private readonly float windowSeconds;

    public InputBuffer(float windowSeconds = 0.12f)
    {
        this.windowSeconds = windowSeconds;
        this.expiresAtTime = -1f;
    }

    public void RecordPress() => expiresAtTime = Time.time + windowSeconds;

    // Strict '<' prevents phantom frame-0 activation when a default-initialized struct has expiresAtTime == 0f.
    public bool IsBuffered => Time.time < expiresAtTime;

    public bool TryConsume()
    {
        if (!IsBuffered) return false;
        expiresAtTime = -1f;
        return true;
    }

    public void Clear() => expiresAtTime = -1f;
}
```

Use `Time.unscaledTime` instead of `Time.time` if hitstop pauses `Time.timeScale` so player inputs pressed during hitstop still buffer cleanly!

See also [[Combat and Movement Tuning Frame Data and Jump Curves]], [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]], [[Game Accessibility WCAG XAG and Unity Accessibility Module]], and [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]].

## Common Mistakes

- Forgetting `operation.Dispose()` on `RebindingOperation` (including inside `OnDestroy` if the player closes the menu mid-rebind): causes native memory leaks and Unity console warnings.
- Starting `PerformInteractiveRebinding()` while the `InputAction` is still enabled: throws an `InvalidOperationException`.
- Switching between keyboard and gamepad prompts on raw `Mouse.delta` or tiny analog stick noise (`< 0.15`): causes UI icons to flicker rapidly when a controller sits on a desk.
- Polling input in a loop that does not match the project's Input System update mode can miss or duplicate commands. Poll once in the matching update phase; if a different physics/render loop executes the command, enqueue the observed edge and consume it once.
- Leaving `Active Input Handling` set to `Both` after migrating off legacy `Input`: keeps both input backends active every frame for no benefit.

## Checklist

- [ ] `Active Input Handling` is set to `Input System Package (New)` with generated C# wrapper class enabled.
- [ ] Controls are split into dedicated Action Maps (`Gameplay`, `UI`, mode maps) managed by a single `InputRouter`.
- [ ] Interactive rebinding disables the action, excludes `<Mouse>/position` and `<Mouse>/delta`, handles composites, disposes on complete/cancel/destroy, and includes Reset to Defaults.
- [ ] Binding overrides serialize via `SaveBindingOverridesAsJson()` and reload cleanly on startup before maps enable.
- [ ] Prompts switch cleanly across Keyboard/Mouse, Xbox, PlayStation, and Switch layouts with a deadzone guard against analog stick flicker.
- [ ] Timing-sensitive real-time verbs (jump, dodge, melee combos) feed a zero-GC `InputBuffer` (`100 - 150 ms`) consumed safely inside `FixedUpdate` or state transitions (omit input buffering for turn-based, puzzle, or slow menu interactions where queuing causes misinputs).

## Verified Primary References

- Unity 6.7 LTS Input System Core Package (`@6.7`) Manual & Rebinding Guides: https://docs.unity3d.com/Packages/com.unity.inputsystem@6.7/manual/index.html, https://docs.unity3d.com/Packages/com.unity.inputsystem@6.7/manual/user-rebinding-runtime.html, https://docs.unity3d.com/Packages/com.unity.inputsystem@6.7/manual/rebind-action-runtime.html
- Unity 6.3 LTS Input System Package (`@1.20`, `1.20.2`) Manual & Rebinding Guides: https://docs.unity3d.com/Packages/com.unity.inputsystem@1.20/manual/index.html, https://docs.unity3d.com/Packages/com.unity.inputsystem@1.20/manual/user-rebinding-runtime.html, https://docs.unity3d.com/Packages/com.unity.inputsystem@1.20/manual/rebind-action-runtime.html
- Unity 6.7 LTS What's New (Input System promoted to core package): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity Input System Official Source Repo (Unity Companion License, reference only): https://github.com/Unity-Technologies/InputSystem
