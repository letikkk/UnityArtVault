---
title: Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding
tags: [unity6, unity67, unity63, ui-toolkit, uitk, uxml, uss, panel-renderer, data-binding, world-space-ui]
status: verified
---

<!-- tldr:start -->
- In **Unity 6.7 LTS (`6000.7`)**, mount runtime UI Toolkit screens with **`PanelRenderer`** (introduced in `6000.5`) and bind elements inside `panelRenderer.RegisterUIReloadCallback(...)` - **`PanelRenderer` has NO `rootVisualElement` property**. Keep **`UIDocument`** (`rootVisualElement`) strictly for **Unity 6.3 LTS (`6000.3`)** or legacy scenes.
- Account for the **Unity 6.7 LTS Theme Style Sheet breaking change**: Theme Style Sheets (`.tss`) now override built-in control styles, and USS gains native `linear-gradient()` / `radial-gradient()` plus Unity 6.3 SVG vector icons, UI Shader Graph, and visual filters.
- Drive HUD and menu state through Unity 6 **Runtime Data Binding** (`DataBinding`, `[CreateProperty]`, `INotifyBindablePropertyChanged`) instead of polling `Label.text` every `Update()`; use **World-Space UI** (`PanelSettings` World Space + `PanelInputConfiguration`) for diegetic terminals.
- For live Editor authoring and mock-HUD screenshot verification of UI Toolkit screens, route to the official `using-unity` skill `create-ui`.
<!-- tldr:end -->

# Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding

UI Toolkit (UXML structure + USS styling + C# bindings) is Unity 6's primary retained-mode UI framework for both Editor tools and modern runtime interfaces. This guide documents clean runtime architecture for **Unity 6.7 LTS (`6000.7`)** with explicit **Unity 6.3 LTS (`6000.3`)** compatibility notes.

## 1. Unity 6.7 LTS vs Unity 6.3 LTS UI Toolkit Capabilities

| Capability | Unity 6.7 LTS (`6000.7`) | Unity 6.3 LTS (`6000.3`) |
| --- | --- | --- |
| Scene mounting component | **`PanelRenderer`** (default for new `6000.5+` scenes; uses `RegisterUIReloadCallback`, NO `rootVisualElement`; `UIDocument` still works for existing scenes) | **`UIDocument`** (uses `rootVisualElement`) |
| Styling & theme behavior | Project-wide Default UI Theme (`6000.4+`), USS `linear-gradient()` / `radial-gradient()` (`6000.7`), **breaking change: `.tss` Theme Style Sheets now override built-in styles** | Standard `.tss` + `.uss` hierarchy; native SVG Vector Graphics, UI Shader Graph, USS visual filters (`6000.3`) |
| Runtime Data Binding | Built-in (`DataBinding`, `[CreateProperty]`, converters, `INotifyBindablePropertyChanged`) | Built-in (`6000.0+` / `6000.3`) |
| World-Space UI | Native World-Space rendering + `PanelInputConfiguration` | Native World-Space rendering + `PanelInputConfiguration` |
| Localization | **Built-in Localization + Smart Strings** module (`6000.7`) | `com.unity.localization` UPM package |

Warning on the `6000.7` Theme Style Sheet upgrade: when upgrading a `6000.3` project to `6000.7`, inspect custom `.tss` rules immediately because selectors that previously lost to built-in control defaults now win and can alter padding, margins, or focus outlines.

*uGUI / TextMeshPro tip*: If your project ships on uGUI with TextMeshPro instead of UI Toolkit, use **TMP Material Presets** (right-click the font material -> Create Preset for Glow, Outline, or Shadow variants) rather than duplicating entire Font Assets (`x-FAFUnLKF4`).

## 2. PanelSettings Scaling and USS Design Tokens

Share one base `PanelSettings` asset across screen-space HUD/menu layers (splitting only when you need distinct `Sort Order`, render-texture output, or world-space depth):

| `PanelSettings` Property | Recommended Baseline | Why |
| --- | --- | --- |
| `Scale Mode` | `Scale With Screen Size` | Keeps typography and hit targets consistent from 720p handhelds to 4K monitors |
| `Reference Resolution` | `1920 x 1080` | Matches standard 16:9 authoring and clean integer/half ratios |
| `Screen Match Mode` | `Match Width Or Height` (`Match = 0.5`) | Prevents extreme stretching on 21:9 ultrawide and 16:10 Steam Deck screens |
| `Dynamic Atlas Settings` | Enable with `Max Sub-Texture Size = 512`, `Min Atlas Size = 1024` | Batches runtime icons automatically without thrashing atlas pages with giant 2K backdrops |

### Modular USS Token Architecture

Never hardcode hex colors, pixel paddings, or font sizes across 15 UXML files. Define one root `Tokens.uss` imported by every screen stylesheet:

```css
:root {
    --color-bg-panel: rgba(18, 22, 28, 0.90);
    --color-text-primary: #F3F5F8;
    --color-text-muted: #B6C0CE;
    --color-accent: #4DA3FF;
    --color-danger: #FF5A5F;
    --space-sm: 8px;
    --space-md: 16px;
    --space-lg: 24px;
    --radius-sm: 6px;
    --font-size-body: 18px;
    --font-size-title: 32px;
}

.hud-card {
    background-color: var(--color-bg-panel);
    padding: var(--space-md);
    border-radius: var(--radius-sm);
}

.hud-card__title {
    color: var(--color-text-primary);
    font-size: var(--font-size-title);
}
```

Keep USS selectors shallow (1-2 BEM classes like `.inventory-slot--selected`) rather than deep descendant chains to minimize style-resolution overhead.

## 3. Unity 6 Runtime Data Binding Architecture (`PanelRenderer` 6.7 vs `UIDocument` 6.3)

Unity 6's native Runtime Data Binding eliminates fragile per-frame `Update()` polling and keeps `Game.UI` cleanly separated from `Game.Gameplay` (see [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]).

### Shared ViewModel (`INotifyBindablePropertyChanged`)

```csharp
using System;
using System.Runtime.CompilerServices;
using Unity.Properties;
using UnityEngine;
using UnityEngine.UIElements;

public sealed class PlayerHudViewModel : INotifyBindablePropertyChanged
{
    private float healthNormalized = 1f;
    private string ammoLabel = "12 / 48";

    public event EventHandler<BindablePropertyChangedEventArgs> propertyChanged;

    [CreateProperty]
    public float HealthPercent => Mathf.Clamp01(healthNormalized) * 100f;

    [CreateProperty]
    public string AmmoLabel
    {
        get => ammoLabel;
        set
        {
            if (ammoLabel == value) return;
            ammoLabel = value;
            Notify();
        }
    }

    public void SetHealth(float current, float max)
    {
        float next = max > 0f ? Mathf.Clamp01(current / max) : 0f;
        if (Mathf.Approximately(healthNormalized, next)) return;
        healthNormalized = next;
        Notify(nameof(HealthPercent));
    }

    private void Notify([CallerMemberName] string property = "")
    {
        propertyChanged?.Invoke(this, new BindablePropertyChangedEventArgs(property));
    }
}
```

### Unity 6.7 LTS (`6000.7`) Controller Using `PanelRenderer`

**Critical API rule**: `PanelRenderer` does **NOT** expose `rootVisualElement`. Always register `PanelRenderer.VersionedUIReloadCallback` via `RegisterUIReloadCallback`, cache `version` so re-enable never duplicates subscriptions, expose `Root` on your controller for scripts/tests, and unregister cleanly on disable/destroy:

```csharp
using Unity.Properties;
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(PanelRenderer))]
public sealed class PlayerHudPanelController : MonoBehaviour
{
    private PanelRenderer panelRenderer;
    private readonly PlayerHudViewModel viewModel = new();
    private int lastUiVersion = -1;

    // Expose Root explicitly because PanelRenderer has no rootVisualElement property.
    public VisualElement Root { get; private set; }

    private void Awake()
    {
        panelRenderer = GetComponent<PanelRenderer>();
    }

    private void OnEnable()
    {
        panelRenderer.RegisterUIReloadCallback(OnUiReloaded);
    }

    private void OnDisable()
    {
        if (panelRenderer != null)
            panelRenderer.UnregisterUIReloadCallback(OnUiReloaded);
    }

    private void OnDestroy()
    {
        if (panelRenderer != null)
            panelRenderer.UnregisterUIReloadCallback(OnUiReloaded);
    }

    private void OnUiReloaded(PanelRenderer renderer, VisualElement root, int version)
    {
        // Callback also fires on register and re-enable; skip if tree was not rebuilt.
        if (version == lastUiVersion && ReferenceEquals(Root, root))
            return;

        lastUiVersion = version;
        Root = root;
        Root.dataSource = viewModel;

        var ammoText = Root.Q<Label>("ammo-label");
        ammoText?.SetBinding("text", new DataBinding
        {
            dataSourcePath = new PropertyPath(nameof(PlayerHudViewModel.AmmoLabel)),
            bindingMode = BindingMode.ToTarget
        });

        var healthFill = Root.Q<VisualElement>("health-fill");
        if (healthFill != null)
        {
            var widthBinding = new DataBinding
            {
                dataSourcePath = new PropertyPath(nameof(PlayerHudViewModel.HealthPercent)),
                bindingMode = BindingMode.ToTarget
            };
            widthBinding.sourceToUiConverters.AddConverter((ref float pct) => new StyleLength(Length.Percent(pct)));
            healthFill.SetBinding("style.width", widthBinding);
        }
    }
}
```

### Unity 6.3 LTS (`6000.3`) Compatibility Binder (`UIDocument`)

On Unity 6.3 LTS (or existing legacy `UIDocument` scenes), read `uiDocument.rootVisualElement` inside `OnEnable()`:

```csharp
using Unity.Properties;
using UnityEngine;
using UnityEngine.UIElements;

public sealed class PlayerHudDocumentBinder : MonoBehaviour
{
    [SerializeField] private UIDocument uiDocument;
    private readonly PlayerHudViewModel viewModel = new();

    private void OnEnable()
    {
        VisualElement root = uiDocument.rootVisualElement;
        root.dataSource = viewModel;

        root.Q<Label>("ammo-label")?.SetBinding("text", new DataBinding
        {
            dataSourcePath = new PropertyPath(nameof(PlayerHudViewModel.AmmoLabel)),
            bindingMode = BindingMode.ToTarget
        });
    }
}
```

Binding mode discipline:
- Use `BindingMode.ToTarget` for read-only HUD readouts (health, score, cooldowns).
- Use `BindingMode.TwoWay` only on interactive settings controls (sliders, toggles, dropdowns).
- Use `BindingMode.ToTargetOnce` for static localized headers or item cards initialized once.

## 4. World-Space UI and PanelInputConfiguration

Unity `6000.3` and `6000.7` LTS natively support **World-Space UI Toolkit** for diegetic consoles, computer screens, weapon ammo counters, and floating interaction prompts (see [[Player Onboarding FTUE Diegetic Feedback and HUD Clarity]]):

1. Configure a dedicated `PanelSettings` asset with `Render Mode = World Space` and explicit `Pixels Per Unit` (typically `100 - 300 PPU` for sharp diegetic panels at arm's length).
2. Mount via `PanelRenderer` (`6000.7`) or `UIDocument` (`6000.3`) on the in-world GameObject matching physical terminal dimensions.
3. Add **`PanelInputConfiguration`** in the scene to configure physics raycast distance, `PanelRaycaster` interaction layers, and pointer/XR input routing so world-space buttons receive clicks without invisible trigger colliders blocking them.
4. Budget rule: limit active interactive world-space panels to those near the player (`<= 5 - 10` visible at once) and disable or cull distant panels.

## 5. Localization and Live Authoring Workflow

- On **Unity 6.7 LTS**, wire UXML text through the built-in Localization module and Smart Strings rather than string concatenation in C#, and test pseudo-localization (`+35%` expansion) so German/Russian/French labels never clip (`min-width` + `flex-shrink: 1` + `white-space: normal`).
- For building, restyling, or visually verifying UI Toolkit screens inside a running Unity Editor, route to the official `using-unity` skill `create-ui`.

See also [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]], [[Player Onboarding FTUE Diegetic Feedback and HUD Clarity]], and [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]].

## Common Mistakes

- **Calling `panelRenderer.rootVisualElement`**: Compile error - `PanelRenderer` has NO `rootVisualElement` property; use `RegisterUIReloadCallback` and cache `version` to stop duplicate event subscriptions.
- **Updating `Label.text = $"HP: {hp}";` inside `Update()`**: Allocates garbage strings and rebuilds text meshes every frame; use `INotifyBindablePropertyChanged` Data Binding.
- **Upgrading `6000.3` -> `6000.7` without auditing `.tss` Theme Style Sheets**: New override precedence can shift padding, borders, and focus rings silently.
- **Setting `pickingMode = PickingMode.Position` on full-screen decorative HUD containers**: Silently swallows clicks meant for underlying buttons or 3D raycasts; set `pickingMode = PickingMode.Ignore`.
- **Duplicating full TextMeshPro Font Assets for Glow/Outline variants**: Use TMP Material Presets (`x-FAFUnLKF4`) instead to save texture memory.
- **Putting large `2048x1024` backdrops into Dynamic Atlas** or omitting **`PanelInputConfiguration`** on World-Space UI.

## Checklist

- [ ] New `6000.7` LTS screens use `PanelRenderer` + `RegisterUIReloadCallback` with version gating (`UIDocument` clearly scoped to `6000.3` / legacy scenes).
- [ ] Shared `PanelSettings` uses `Scale With Screen Size` (`1920x1080`, `Match = 0.5`) and safe Dynamic Atlas limits.
- [ ] All colors, fonts, spacing, and radii come from a shared USS `:root` token stylesheet with shallow BEM class selectors.
- [ ] HUD/menu values flow through Runtime Data Binding (`[CreateProperty]`, `INotifyBindablePropertyChanged`) with zero per-frame string allocations.
- [ ] Decorative overlay containers set `pickingMode = PickingMode.Ignore`.
- [ ] World-space panels pair World-Space `PanelSettings` with `PanelInputConfiguration` and distance culling.
- [ ] Live Editor authoring and screenshot review route through `using-unity` `create-ui`.

## Verified Primary References

- Unity 6.7 LTS Panel Renderer Component & `RegisterUIReloadCallback`: https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-support-for-runtime-ui/uie-render-runtime-ui/panel-renderer-component
- Unity 6.7 LTS & 6.3 LTS UI Toolkit Data Binding: https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-data-binding and https://docs.unity.com/en-us/engine/6000.3/manual/uitoolkits/uielements/uie-data-binding
- Unity 6.7 LTS & 6.3 LTS World-Space UI & PanelInputConfiguration: https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-support-for-runtime-ui/world-space-ui/create and https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-support-for-runtime-ui/world-space-ui/panel-input-configuration
- Unity 6.7 LTS What's New & Upgrade Guide (`.tss` override change, USS gradients, built-in Localization): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html and https://docs.unity3d.com/6000.7/Documentation/Manual/UpgradeGuideUnity67.html
- Unity 6.3 LTS What's New (SVG Vector Graphics, UI Shader Graph, USS visual filters): https://docs.unity3d.com/6000.3/Documentation/Manual/WhatsNewUnity63.html
- Unity 6.5 What's New (`PanelRenderer` introduced): https://docs.unity3d.com/6000.5/Documentation/Manual/WhatsNewUnity65.html
- Xkoster Short: Unity TextMeshPro Material Presets (https://youtu.be/x-FAFUnLKF4)
