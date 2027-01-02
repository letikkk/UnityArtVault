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
4. **Trap focus inside modals and restore previous focus on close**: Record `previousFocus = panelRoot.focusController?.focusedElement;`, move focus into the modal (safe `Cancel` button for destructive confirms), contain every directional `NavigationMoveEvent` and recover out-of-scope focus on the **panel root**, and call `previousFocus?.Focus()` on close.
5. **Recover from mouse-click focus loss**: Clicking empty backdrop sets `focusedElement` to `null`. When `focusedElement == null`, Unity dispatches `NavigationMoveEvent` to the **panel root (`visualTree`)**, NOT to child modal containers - so recovery MUST listen on `panelRoot`!

### Working Modal Focus Trap, Back-Cancel, and Null-Focus Recovery (C#)

One guard owns the attached panel. Supply each modal's focusable controls in Tab order, including a safe first target. While a popup is open, treat its list as the active scope if the control mounts it elsewhere under the panel. Keep background pointer targets inert while the modal is visible.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UIElements;
using Direction = UnityEngine.UIElements.NavigationMoveEvent.Direction;

public sealed class UiFocusGuard : IDisposable
{
    private sealed class Scope
    {
        public VisualElement Root, ReturnTarget;
        public IReadOnlyList<VisualElement> Nodes;
        public Func<VisualElement, Direction, VisualElement> Link;
        public Action Cancel;
    }

    private readonly VisualElement panelRoot;
    private readonly Stack<Scope> scopes = new Stack<Scope>();
    private IVisualElementScheduledItem recovery;
    private readonly Func<VisualElement> ownerDefault;

    public UiFocusGuard(VisualElement panelRoot, Func<VisualElement> ownerDefault = null)
    {
        this.panelRoot = panelRoot;
        this.ownerDefault = ownerDefault;
        panelRoot.RegisterCallback<NavigationMoveEvent>(Move, TrickleDown.TrickleDown);
        panelRoot.RegisterCallback<NavigationCancelEvent>(Cancel, TrickleDown.TrickleDown);
        panelRoot.RegisterCallback<FocusOutEvent>(FocusOut, TrickleDown.TrickleDown);
    }

    public void Push(VisualElement root, IReadOnlyList<VisualElement> nodes, Action cancel,
        Func<VisualElement, Direction, VisualElement> link = null)
    {
        var scope = new Scope { Root = root, Nodes = nodes, Link = link, Cancel = cancel,
            ReturnTarget = panelRoot.focusController?.focusedElement as VisualElement };
        if (First(scope) == null)
            throw new ArgumentException("An attached modal needs an enabled focus target.");
        scopes.Push(scope);
        First(scope).Focus();
    }

    public void Pop()
    {
        if (scopes.Count == 0) return;
        var target = scopes.Pop().ReturnTarget;
        if (Usable(target) && (scopes.Count == 0 || Inside(scopes.Peek(), target)))
            target.Focus();
        else if (scopes.Count > 0) First(scopes.Peek())?.Focus();
        else
        {
            var fallback = ownerDefault?.Invoke();
            if (Usable(fallback)) fallback.Focus();
        }
    }

    private bool Usable(VisualElement e)
    {
        if (e == null || e.panel == null || e.panel != panelRoot.panel ||
            !e.enabledInHierarchy || !e.canGrabFocus) return false;
        for (var n = e; n != null; n = n.parent)
            if (!n.visible || n.resolvedStyle.display == DisplayStyle.None ||
                n.resolvedStyle.visibility == Visibility.Hidden) return false;
        return true;
    }

    // Call after explicit row/filter/enabled-state mutations and after relayout.
    // FocusOut alone is not guaranteed when the current control becomes unusable.
    public void Refresh()
    {
        if (scopes.Count == 0) return;
        var s = scopes.Peek();
        var current = panelRoot.focusController?.focusedElement as VisualElement;
        foreach (var n in s.Nodes)
            if (Usable(n) && Inside(s, n) &&
                (current == n || (current != null && n.Contains(current)))) return;
        var fallback = First(s);
        if (fallback != null) fallback.Focus();
        else s.Cancel?.Invoke(); // Owner must close this empty scope, not leave it inert.
    }

    private static bool Inside(Scope s, VisualElement e) =>
        e != null && (e == s.Root || s.Root.Contains(e));

    private VisualElement First(Scope s)
    {
        foreach (var e in s.Nodes) if (Inside(s, e) && Usable(e)) return e;
        return null;
    }

    private void FocusOut(FocusOutEvent evt)
    {
        if (scopes.Count == 0 || recovery != null ||
            Inside(scopes.Peek(), evt.relatedTarget as VisualElement)) return;
        recovery = panelRoot.schedule.Execute(() => {
            recovery = null;
            if (scopes.Count == 0) return;
            Refresh();
        });
    }

    private void Move(NavigationMoveEvent evt)
    {
        if (scopes.Count == 0) return;
        var s = scopes.Peek();
        var current = panelRoot.focusController?.focusedElement as VisualElement;
        var d = evt.direction;
        panelRoot.focusController?.IgnoreEvent(evt); // Disable panel-wide default traversal.
        int index = -1;
        for (int i = 0; i < s.Nodes.Count; i++)
        {
            var n = s.Nodes[i];
            if (Usable(n) && Inside(s, n) && (n == current || (current != null && n.Contains(current))))
            { index = i; break; }
        }
        if (index >= 0 && (d == Direction.Left || d == Direction.Right))
        {
            var n = s.Nodes[index];
            if (n is Slider || n is SliderInt || n is TextField || n is DropdownField)
                return; // Let the control handle the event without panel focus traversal.
        }
        evt.StopPropagation(); // Consume even when the scope has no target in this direction.
        if (index < 0) { First(s)?.Focus(); return; }
        if (d == Direction.Next || d == Direction.Previous)
        {
            int step = d == Direction.Next ? 1 : -1;
            for (int i = 0; i < s.Nodes.Count; i++)
            {
                index = (index + step + s.Nodes.Count) % s.Nodes.Count;
                var e = s.Nodes[index];
                if (Inside(s, e) && Usable(e)) { e.Focus(); break; }
            }
            return;
        }

        var origin = s.Nodes[index];
        var linked = s.Link?.Invoke(origin, d);
        foreach (var n in s.Nodes)
            if (n == linked && Inside(s, n) && Usable(n)) { n.Focus(); return; }
        Vector2 axis;
        switch (d)
        {
            case Direction.Up: axis = Vector2.down; break;   // Panel +Y is down.
            case Direction.Down: axis = Vector2.up; break;
            case Direction.Left: axis = Vector2.left; break;
            case Direction.Right: axis = Vector2.right; break;
            default: return;
        }
        float best = float.PositiveInfinity;
        VisualElement target = null;
        foreach (var n in s.Nodes)
        {
            if (n == origin || !Inside(s, n) || !Usable(n)) continue;
            Vector2 delta = n.worldBound.center - origin.worldBound.center;
            float along = Vector2.Dot(delta, axis);
            float perp = Mathf.Abs(delta.x * axis.y - delta.y * axis.x);
            float score = along + perp * 2.2f;
            if (along > 0 && score < best) { best = score; target = n; }
        }
        target?.Focus(); // Stay put when there is no candidate.
    }

    private void Cancel(NavigationCancelEvent evt)
    {
        if (scopes.Count == 0) return;
        evt.StopPropagation();
        scopes.Peek().Cancel?.Invoke(); // Screen owner closes its view and calls Pop().
    }

    public void Dispose()
    {
        panelRoot.UnregisterCallback<NavigationMoveEvent>(Move, TrickleDown.TrickleDown);
        panelRoot.UnregisterCallback<NavigationCancelEvent>(Cancel, TrickleDown.TrickleDown);
        panelRoot.UnregisterCallback<FocusOutEvent>(FocusOut, TrickleDown.TrickleDown);
        recovery?.Pause();
        recovery = null;
        scopes.Clear(); // Teardown removes scopes; do not refocus stale views.
    }
}
```

Wire the guard after panel attachment and dispose it on detach. Give each screen a persistent Back or Close action even when every content action is disabled. Pass a receiving-screen default resolver (not a cached dead element); if the opener was destroyed and the default is being attached or laid out, that screen must seed focus after attachment. Navigation tests should record every focus change on an unlinked edge, wrap Tab and Shift+Tab, adjust sliders and text carets, open a dropdown popup, and close two nested modals in reverse order. A background element should never receive directional focus, even for one frame. A focusable control can reserve transparent border widths in its normal style and recolor on `:focus`. For a composite wrapper toggle `.is-focused` from bubbling `FocusInEvent` and `FocusOutEvent` (keep the class when the related target stays inside). USS has no `:focus-within` selector.


### Guarding Gamepad Focus Across Custom Edge Links

When a layout has non-uniform columns (e.g., a left sidebar tab list beside a right-side settings grid), automatic spatial navigation can skip a column. Intercept `NavigationMoveEvent` on the boundary container, inspect `evt.direction` (`NavigationMoveEvent.Direction.Right` / `Left`), call `explicitTarget.Focus()`, and call **both `evt.StopPropagation()` AND `element.focusController.IgnoreEvent(evt)`** (replacing deprecated `evt.PreventDefault()` in Unity 6; omitting `IgnoreEvent` causes `FocusController` to overwrite your explicit target with default directional navigation!).

### A small live reflow and commit fixture

Test a real input-to-outcome path, not just the style sheet or a simulated focus array. A neutral fixture is an attached light-control screen with two in-game modes, a persistent Back, a scroll body, and a status label; the same pattern serves a fantasy inventory, arcade selector, accessibility setting or diegetic panel. It is not a universal visual preset.

The view owns layout and reads the actual setting; the gameplay command owns changes. For this **single local lamp** slice the Light is authoritative. Place a Unity Light in view of the player camera and assign it from the scene. The following controller receives attached elements built by the screen owner (3 Buttons in a ScrollView row, Label in the same scope) and the existing guard above. Mount only after layout with a persistent Back; the owner handles showing the parent screen, calls Pop after it is visible, and seeds its default on reattachment. The labels here exemplify localization arguments, not a string table implementation.

```csharp
using System;
using UnityEngine;
using UnityEngine.UIElements;

public sealed class LampMenu : IDisposable
{
    readonly VisualElement body, row;
    readonly ScrollView scroll;
    readonly Button on, off, back;
    readonly Label status;
    readonly Light lamp;
    readonly UiFocusGuard guard;
    readonly Action close;
    IVisualElementScheduledItem repair;
    bool rtl, largeText;
    string lit = "Lamp on", dark = "Lamp off", unavailable = "Unavailable";

    public LampMenu(VisualElement body, VisualElement row, ScrollView scroll,
        Button on, Button off, Button back, Label status, Light lamp,
        UiFocusGuard guard, Action close)
    {
        this.body = body; this.row = row; this.scroll = scroll;
        this.on = on; this.off = off; this.back = back; this.status = status;
        this.lamp = lamp; this.guard = guard; this.close = close;
        body.RegisterCallback<GeometryChangedEvent>(OnGeometry);
        body.RegisterCallback<FocusInEvent>(OnFocus);
        foreach (var b in new[] { on, off, back })
        {
            b.style.whiteSpace = WhiteSpace.Normal;
            b.style.flexGrow = 1;
        }
        on.clicked += TurnOn;
        off.clicked += TurnOff;
        back.clicked += Close;
        Readback();
        guard.Push(body, new VisualElement[] { on, off, back }, Close);
        Reflow();
    }

    public void ApplyLocale(string onLabel, string offLabel, string backLabel,
        string litLabel, string darkLabel, string unavailableLabel,
        bool rightToLeft, bool expanded)
    {
        on.text = onLabel; off.text = offLabel; back.text = backLabel;
        lit = litLabel; dark = darkLabel; unavailable = unavailableLabel;
        rtl = rightToLeft; largeText = expanded;
        Readback(); Reflow();
    }

    public void Readback()
    {
        bool usable = lamp != null && lamp.gameObject.activeInHierarchy;
        status.text = !usable ? unavailable : lamp.enabled ? lit : dark;
        on.SetEnabled(usable && !lamp.enabled);
        off.SetEnabled(usable && lamp.enabled);
        // Keep Back usable even when the light or either mode is unavailable.
        QueueRepair();
    }

    void TurnOn() => Commit(true);
    void TurnOff() => Commit(false);
    void Commit(bool enabled)
    {
        if (lamp != null && lamp.gameObject.activeInHierarchy)
            lamp.enabled = enabled; // Actual world commit, idempotent.
        Readback(); // Report readback, not the requested value.
    }

    void OnGeometry(GeometryChangedEvent e) => Reflow();
    void Reflow()
    {
        // Example threshold in panel units; determine it with longest translated labels.
        var dir = largeText || body.contentRect.width < 540 ? FlexDirection.Column :
            rtl ? FlexDirection.RowReverse : FlexDirection.Row;
        if (row.style.flexDirection.value != dir) row.style.flexDirection = dir;
        QueueRepair();
    }
    void OnFocus(FocusInEvent e) => QueueRepair();
    void QueueRepair()
    {
        if (repair != null) return;
        repair = body.schedule.Execute(() => {
            repair = null;
            guard.Refresh();
            var target = body.focusController?.focusedElement as VisualElement;
            if (target == on || target == off || target == back) scroll.ScrollTo(target);
        });
    }
    void Close() => close(); // Owner unmounts this fixture and pops the scope.

    public void Dispose()
    {
        repair?.Pause(); repair = null;
        body.UnregisterCallback<GeometryChangedEvent>(OnGeometry);
        body.UnregisterCallback<FocusInEvent>(OnFocus);
        on.clicked -= TurnOn; off.clicked -= TurnOff; back.clicked -= Close;
    }
}
```

Wire a scene-state invalidation (e.g. lamp removed/replaced, mode disabled by a rule) to the same Readback path; do not poll strings per frame. A production menu should use a stable domain ID/command service rather than let each Button own independent state; replace the simple Light command with that service. Keep the physical left/right graph derived from current world bounds and the tab/reading order semantic (update the Nodes list if a locale actually changes that order). Static directional links must be rebuilt or removed when rows stack.

Acceptance sequence on the **attached screen**: focus On with a dark lamp, press Submit, see the lit world and the localized readback (On now disabled), continue with a valid control. Enlarge/translate the labels and resize the panel without reopening; force narrow stacking and verify all controls remain reachable via scrolling. Change to RTL in the wide layout and verify physical directions, then disable both commands or remove the lamp and confirm Back remains the target. Close after removing its original opener and ensure the receiving screen focuses its current fallback. Reopen once and verify one action produces one commit; close while repair is pending and verify no stale callback survives. Captures/Play Mode evidence are needed to establish text fit, actual navigation and visual quality; a successful compile alone is not such evidence.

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

## 5. Unity 6 UI Toolkit Runtime Footguns

Cross-check these UI Toolkit runtime pitfalls (detailed further in [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]]) when authoring gamepad-navigable menus and HUDs:

- **Deprecated `EventBase.PreventDefault()`**: use `evt.StopPropagation()` + `panel.focusController.IgnoreEvent(evt)` (`IgnoreEvent` covers `PointerDownEvent`, `MouseDownEvent`, and `NavigationMoveEvent`).
- **Panel-wide `visualTree` trapping**: attach global `NavigationMoveEvent` / `FocusInEvent` traps on `root.panel.visualTree` (`TrickleDown` for global/null-focus interception; `BubbleUp` for normal control navigation).
- **No CSS box `outline-*` in USS**: only SDF `-unity-text-outline*` exists (no `outline`, `outline-width`, `outline-color`, `outline-offset`, or `border-style`). Build dual-ring focus indicators with nested frames, `Painter2D`, or constant-width border color swaps.
- **Deferred `.Focus()` after `DisplayStyle.Flex`**: `resolvedStyle.display` updates only after the next style/layout pass; defer `.Focus()` one tick (`schedule.Execute(...)`) and read `resolvedStyle` in `GeometryChangedEvent`, a scheduled item, or `LateUpdate()`.
- **Controls and 2D spatial focus**: preserve `Slider`/`SliderInt` Left/Right scrubbing, honor `Next`/`Previous`, and keep a 2D spatial modal fallback instead of collapsing 2D grids to a 1D DFS wrap.
- **Smooth scheduling and animation safety**: use `.Every(0)` + `TimerState.deltaTime` instead of fixed `.Every(16)`; invoke completion with `false` on detached targets; snap one-shot pulses (`SinePulse`) back to resting `From` (not peak `To`) on cancel or reduced motion.
- **`PanelSettings` cloning and text scaling**: clone shared `PanelSettings` via `Instantiate()` before runtime mutation (destroy in `OnDestroy`); **never multiply `PanelSettings.scale` for text size** - scale USS typography tokens instead.
- **Backdrop-aware contrast and input cleanup**: verify `>= 3:1` non-text contrast on custom `Painter2D` gauges against **both** track **and** world/sky backdrop; keep pause toggles idempotent and clean up `InputActionMap` subscriptions in `OnDisable()`.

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
- Unity 6000.0 ScriptReference - `EventBase.PreventDefault`, `IPanel.visualTree`, `IVisualElementScheduledItem.Every`, `TimerState`, `IResolvedStyle.display`, `PanelSettings`: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/eventbase/preventdefault , https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/ipanel/visualtree , https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/ivisualelementscheduleditem/every , https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/timerstate , https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/iresolvedstyle/display , and https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/panelsettings
- Unity 6000.0 Manual - USS properties reference (no box `outline-*`): https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-uss/properties/reference
- Xbox Accessibility Guideline 102 (Contrast): https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102
- Unity 6.3 LTS What's New (UI Test Framework, SVG Vector Graphics, UI Shader Graph): https://docs.unity3d.com/6000.3/Documentation/Manual/WhatsNewUnity63.html
- Unity [focus events](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-events/reference/uie-focus-events), [navigation directions](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/navigationmoveevent/direction), and [USS pseudo-classes](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-uss/selectors/pseudo-classes).
