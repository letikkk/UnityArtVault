---
title: UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation
tags: [unity6, unity67, unity63, ui-toolkit, ugui, gamepad, focus, navigation, listview, accessibility]
status: verified
---

<!-- tldr:start -->
- Default to **one** primary runtime UI framework per project to avoid **simultaneous competing interactive focus layers** (`EventSystem` vs `FocusController`); pairing an isolated paused overlay or dev debug console across frameworks is safe only when Input Action Maps / `PanelInputConfiguration` are strictly separated.
- In **Unity 6.7 LTS (`6000.7`)**, uGUI adds `LayoutRebuilder.IsLayoutRebuildPending` and `LayoutGroup.WaitForLayoutAsync()`, while UI Toolkit uses `PanelRenderer`, USS gradients, and built-in Localization.
- When overriding `NavigationMoveEvent` in Unity 6 (replacing deprecated `evt.PreventDefault()`), call **BOTH `evt.StopPropagation()` AND `element.focusController.IgnoreEvent(evt)`** - omitting `IgnoreEvent` lets `FocusController` keep moving focus!
- Register modal focus trapping and null-focus recovery on the **panel's `visualTree` root** (NOT only on the child modal container, where `!scopeRoot.Contains(current)` is dead code and null-focus events never arrive).
<!-- tldr:end -->

# UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation

Running two competing interactive UI focus stacks in the same frame causes double-navigation bugs - while shipping menus that drop gamepad focus strands couch and Steam Deck players. This guide gives an objective **UI Toolkit vs uGUI** matrix and working **Unity 6 Gamepad & Keyboard Focus Navigation** patterns for **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. Objective UI Toolkit vs uGUI Decision Matrix

Choose one primary runtime stack before building your second screen (`https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/ui-system-compare`):

| Dimension | UI Toolkit (`6000.3` / `6000.7` LTS) | uGUI (`com.unity.ugui`) | Winner / Guidance |
| --- | --- | --- | --- |
| Responsive layout & styling | Flexbox + USS `:root` tokens + SVG (`6000.3+`) + gradients (`6000.7`) | `RectTransform` anchors + nested `LayoutGroup` (`WaitForLayoutAsync()` helps in `6000.7`) | **UI Toolkit** for responsive menus, grids, multi-aspect HUDs |
| Data binding & large lists | Native Runtime Data Binding + virtualized `ListView` / `TreeView` | Manual wiring + custom scroll pooling | **UI Toolkit** for inventories, codexes, quest logs, server lists |
| Rich 3D / Particle / Animator VFX | UI Shader Graph (`6000.3+`), USS transitions, RenderTextures | Native `Canvas` + Animator + `ParticleSystem` / 3D meshes | **uGUI** for Animator-choreographed splash/card VFX |
| World-space diegetic UI | Native World-Space UI + `PanelInputConfiguration` | World-Space `Canvas` (mature with 3D lighting/shaders) | Tie - match your primary runtime stack |
| Accessibility & screen readers | Growing support + `UnityEngine.Accessibility` | Mature TMP/uGUI ecosystem + `UnityEngine.Accessibility` | Tie - verify against [[Game Accessibility WCAG XAG and Unity Accessibility Module]] |
| Editor tools & custom inspectors | Unity official standard (UXML/USS parity) | Not used for Editor UI | **UI Toolkit** for all new Editor tools |
| Mixing frameworks rule | Safe ONLY when isolated (e.g., dev console or paused-only modal) | Safe ONLY when isolated (e.g., existing 3D diegetic Canvas) | **Avoid simultaneous competing `EventSystem` vs `FocusController` layers** |

Note on **Unity 6.7 LTS uGUI improvements**: replace fragile `yield return null; LayoutRebuilder.ForceRebuildLayoutImmediate(...)` hacks with `LayoutRebuilder.IsLayoutRebuildPending` and `await layoutGroup.WaitForLayoutAsync()` before measuring rect sizes or scrolling to newly spawned rows.

## 2. Gamepad and Keyboard Focus Navigation in UI Toolkit

Controller and keyboard-only players cannot click to rescue lost focus. Enforce five structural rules:

1. **Explicit `focusable` and `tabIndex` hygiene**: Interactive controls (`Button`, `Toggle`, `Slider`, `DropdownField`) default to `focusable = true`; decorative labels, backdrops, and disabled buttons must stay `focusable = false` (or `SetEnabled(false)`). Keep visual order aligned with UXML tree order.
2. **Seed initial focus on screen open**: Call `defaultTarget.Focus()` (or `panelRoot.schedule.Execute(...)` after layout attaches) whenever opening menus, pause overlays, or modals.
3. **High-visibility `:focus` styling**: Style `:focus` distinctly from `:hover` (`3 px` high-contrast border + accent fill or subtle scale) so players at 3 meters immediately spot the active control.
4. **Trap focus inside modals and restore previous focus on close**: Record `previousFocus = panelRoot.focusController?.focusedElement;`, move focus into the modal (safe `Cancel` button for destructive confirms), intercept escaping `FocusInEvent` and boundary `NavigationMoveEvent` on the **panel root**, and call `previousFocus?.Focus()` on close.
5. **Recover from mouse-click focus loss**: Clicking empty backdrop sets `focusedElement` to `null`. When `focusedElement == null`, Unity dispatches `NavigationMoveEvent` to the **panel root (`visualTree`)**, NOT to child modal containers - so recovery MUST listen on `panelRoot`!

### Working Modal Focus Trap, Back-Cancel, and Null-Focus Recovery (C#)

```csharp
using System;
using UnityEngine.UIElements;

public sealed class UiFocusGuard : IDisposable
{
    private readonly VisualElement panelRoot;  // Attach to panel.visualTree (root of panel)
    private readonly VisualElement scopeRoot;  // Active modal/menu container (may equal panelRoot)
    private readonly VisualElement defaultTarget;
    private readonly Action onCancel;
    private Focusable lastValidFocus;
    private Focusable previousFocus;
    private bool disposed;

    public UiFocusGuard(
        VisualElement panelRoot,
        VisualElement scopeRoot,
        VisualElement defaultTarget,
        Action onCancel)
    {
        this.panelRoot = panelRoot ?? throw new ArgumentNullException(nameof(panelRoot));
        this.scopeRoot = scopeRoot ?? panelRoot;
        this.defaultTarget = defaultTarget;
        this.onCancel = onCancel;
        previousFocus = panelRoot.focusController?.focusedElement;

        // Register on panelRoot (NOT only scopeRoot) so null-focus moves and out-of-scope
        // focus escapes are reliably observed.
        panelRoot.RegisterCallback<FocusInEvent>(OnFocusIn, TrickleDown.TrickleDown);
        panelRoot.RegisterCallback<NavigationMoveEvent>(OnNavigationMove, TrickleDown.TrickleDown);
        panelRoot.RegisterCallback<NavigationCancelEvent>(OnNavigationCancel, TrickleDown.TrickleDown);
    }

    public void Activate()
    {
        panelRoot.schedule.Execute(FocusBestTarget);
    }

    public void Dispose()
    {
        if (disposed) return;
        disposed = true;

        panelRoot.UnregisterCallback<FocusInEvent>(OnFocusIn, TrickleDown.TrickleDown);
        panelRoot.UnregisterCallback<NavigationMoveEvent>(OnNavigationMove, TrickleDown.TrickleDown);
        panelRoot.UnregisterCallback<NavigationCancelEvent>(OnNavigationCancel, TrickleDown.TrickleDown);

        if (previousFocus is VisualElement prev && prev.enabledInHierarchy && prev.canGrabFocus)
            prev.Focus();
    }

    private void FocusBestTarget()
    {
        VisualElement candidate = (lastValidFocus as VisualElement) ?? defaultTarget;
        if (candidate != null && candidate.enabledInHierarchy && candidate.canGrabFocus && scopeRoot.Contains(candidate))
            candidate.Focus();
        else if (defaultTarget != null && defaultTarget.enabledInHierarchy && defaultTarget.canGrabFocus)
            defaultTarget.Focus();
    }

    private void OnFocusIn(FocusInEvent evt)
    {
        if (evt.target is not VisualElement ve) return;

        if (scopeRoot.Contains(ve))
        {
            if (ve is Focusable focusable && ve.canGrabFocus)
                lastValidFocus = focusable;
            return;
        }

        // Modal trap: redirect any focus attempt outside scopeRoot back inside.
        if (scopeRoot != panelRoot)
        {
            evt.StopPropagation();
            FocusBestTarget();
        }
    }

    private void OnNavigationMove(NavigationMoveEvent evt)
    {
        var current = panelRoot.focusController?.focusedElement as VisualElement;
        if (current == null || (scopeRoot != panelRoot && !scopeRoot.Contains(current)))
        {
            // Unity 6 requires BOTH StopPropagation() AND FocusController.IgnoreEvent(evt)
            // so FocusController does not run default directional focus movement.
            evt.StopPropagation();
            panelRoot.focusController?.IgnoreEvent(evt);
            FocusBestTarget();
        }
    }

    private void OnNavigationCancel(NavigationCancelEvent evt)
    {
        evt.StopPropagation();
        onCancel?.Invoke();
    }
}
```

### Guarding Gamepad Focus Across Custom Edge Links

When a layout has non-uniform columns (e.g., a left sidebar tab list beside a right-side settings grid), automatic spatial navigation can skip a column. Intercept `NavigationMoveEvent` on the boundary container, inspect `evt.direction` (`NavigationMoveEvent.Direction.Right` / `Left`), call `explicitTarget.Focus()`, and call **both `evt.StopPropagation()` AND `element.focusController.IgnoreEvent(evt)`** (replacing deprecated `evt.PreventDefault()` in Unity 6; omitting `IgnoreEvent` causes `FocusController` to overwrite your explicit target with default directional navigation!).

## 3. Virtualized ListView Budgets for Inventories and Menus

Never instantiate 200+ `VisualElement` rows inside a plain `ScrollView` - layout cost scales linearly and creates `5 - 15 ms` spikes when opening inventories.

| Item Count | Recommended Container | Recycling Strategy |
| --- | --- | --- |
| `<= 25` static items | `ScrollView` | Direct children acceptable |
| `> 25` dynamic or filterable items | `ListView` or `MultiColumnListView` | Pool visible rows only (`~10 - 20` visual elements for `50` or `5,000` entries) |

`ListView` hygiene rules:
1. Set `virtualizationMethod = CollectionVirtualizationMethod.FixedHeight` and `fixedItemHeight` for uniform rows.
2. Allocate row widgets ONLY in `makeItem`; populate/reset state in `bindItem`; clear visuals and unsubscribe listeners in `unbindItem` so recycled rows never leak stale icons/badges.
3. Keep `selectionType = SelectionType.Single` for gamepad lists and sync `selectedIndex` via `itemsChosen` / `selectionChanged`.

## 4. Automated UI Testing and Live Verification

- Pair UI Toolkit screens with PlayMode mock-HUD tests driving every state (`Normal`, `LowHealth`, `EmptyList`, `GamepadFocus`, `ModalOpen`) and asserting non-zero `element.layout` dimensions and zero clipped text.
- Route live Editor mock-HUD test scaffolding and visual captures to the official `using-unity` skill `create-ui` (`uitk-testing`).
- Run a full zero-mouse gamepad/keyboard pass (`Title -> Settings -> Rebind -> Gameplay -> Pause -> Inventory -> Quit`) before every milestone.

See also [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]], [[Game Accessibility WCAG XAG and Unity Accessibility Module]], and [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]].

## Common Mistakes

- **Calling only `evt.StopPropagation()` on `NavigationMoveEvent`**: Without `element.focusController.IgnoreEvent(evt)`, Unity 6's `FocusController` still performs default directional focus shifting.
- **Checking `!scopeRoot.Contains(evt.target)` inside a callback attached to `scopeRoot`**: Dead code - `evt.target` inside a bubbled callback on `scopeRoot` is always `scopeRoot` or a descendant; register modal traps on `panelRoot` (`visualTree`).
- **Listening for null-focus recovery on a child modal container**: When `focusedElement == null`, `NavigationMoveEvent` dispatches to the panel root, not child containers.
- **Active simultaneous `EventSystem` (uGUI) and `FocusController` (UI Toolkit)**: One D-pad press moves two menus at once. Isolate frameworks strictly with distinct Input Action Maps / `PanelInputConfiguration`.
- **Styling only `:hover` and omitting `:focus`**, or forgetting `unbindItem` cleanup on recycled `ListView` rows.

## Checklist

- [ ] Project picks one primary runtime UI framework (or explicitly documents strict input/focus isolation for any secondary debug overlay / legacy Canvas).
- [ ] Every screen seeds initial focus, styles `:focus` distinctly from `:hover`, traps modal focus on `panelRoot`, and restores previous focus on close.
- [ ] Custom `NavigationMoveEvent` overrides call BOTH `evt.StopPropagation()` AND `focusController.IgnoreEvent(evt)`.
- [ ] Clicking empty backdrop and pressing D-pad/Arrows recovers focus cleanly via `panelRoot`.
- [ ] Lists with `> 25` items use virtualized `ListView` / `MultiColumnListView` with clean `makeItem`/`bindItem`/`unbindItem`.
- [ ] Zero-mouse gamepad walkthrough and `using-unity` `create-ui` (`uitk-testing`) checks pass before milestone lock.

## Verified Primary References

- Unity 6.7 LTS Comparison of UI Systems: https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/ui-system-compare
- Unity 6.7 LTS `FocusController.IgnoreEvent` API: https://docs.unity3d.com/6000.7/Documentation/ScriptReference/UIElements.FocusController.IgnoreEvent.html
- Unity 6.7 LTS Manual - UI Toolkit Overview & Navigation Events: https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements and https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-events/reference/uie-navigation-events
- Unity 6.7 LTS What's New (`LayoutGroup.WaitForLayoutAsync`, `LayoutRebuilder.IsLayoutRebuildPending`, `PanelRenderer`, USS gradients): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6.3 LTS What's New (UI Test Framework, SVG Vector Graphics, UI Shader Graph): https://docs.unity3d.com/6000.3/Documentation/Manual/WhatsNewUnity63.html
