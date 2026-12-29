---
title: Unity 6 Localization TextMeshPro Fonts and RTL Pipelines
tags: [localization, l10n, i18n, textmeshpro, fonts, cjk, cyrillic, rtl, smart-strings, unity6]
status: verified
---

<!-- tldr:start -->
- Use `com.unity.localization` with `LocalizationSettings.SelectedLocale` as the single source of truth at runtime (never hand-roll parallel language state). Use Localization Scene Controls only for Editor preview.
- Always key String and Asset Tables explicitly by `Locale.Identifier.Code`, fill every table cell (empty entries print "No translation found..." straight into shipped UI), and notify the Editor with `RaiseCollectionModified` after scripted edits.
- Plan for 30-50% text expansion (German, Russian, French), CJK/Cyrillic `TMP_FontAsset` fallback atlases via `LocalizedTmpFont`, and run a table-completeness plus `TMP_Text.isTextOverflowing` sweep across every locale before shipping.
<!-- tldr:end -->

# Unity 6 Localization TextMeshPro Fonts and RTL Pipelines

Bolting localization onto hardcoded UI strings at the end of production breaks layouts, leaks developer error messages onto players' screens, and omits non-Latin glyphs. Install `com.unity.localization` early and route every player-facing string, font, and locale-sensitive asset through tables.

## 1. Package Check and Settings Setup

1. Verify `com.unity.localization` in `Packages/packages-lock.json` (the resolved package state, not just `manifest.json`).
2. Locate existing `LocalizationSettings` with a scoped search (`AssetDatabase.FindAssets("t:LocalizationSettings", new[] { "Assets" })`) so you never accidentally point at a read-only package asset.
3. If missing, create `Assets/Localization/LocalizationSettings.asset` and assign `LocalizationEditorSettings.ActiveLocalizationSettings`.
4. Add locales (for example `en`, `ru`, `de`, `fr`, `zh-Hans`, `ja`, `ko`) via `LocalizationEditorSettings.AddLocale(locale)`.
5. Configure startup locale selection on the settings asset (system language chain by default, or `SpecificLocaleSelector` when pinning a launch locale).

## 2. Runtime Switching vs Editor Preview

Keep authoring preview and runtime language switching strictly separate:
- **Editor preview**: `Window > Asset Management > Localization Scene Controls`.
- **Runtime switch**: assign `LocalizationSettings.SelectedLocale`. Every `LocalizeStringEvent` and `LocalizedAssetEvent` reacts automatically.
- **Anti-pattern**: never maintain a custom `currentLanguage` string or dictionary that bypasses `LocalizationSettings`, because UI, audio, and fonts fall out of sync.

## 3. String Tables, Asset Tables, and Safe Automation

Each `StringTableCollection` or `AssetTableCollection` holds shared keys (`SharedData`) plus one table per locale.
- Match target tables explicitly by `Locale.Identifier.Code`; never assume `GetLocales()` order matches your CSV or JSON import array.
- For Asset Tables, bind entries by asset GUID (`table.GetEntry(sharedId) ?? table.AddEntry(sharedId, guid)`).
- Pass a **directory path** (such as `Assets/Localization`), not a full `.asset` path, to `LocalizationEditorSettings.CreateStringTableCollection`.
- After scripted table edits, mark `collection`, `collection.SharedData`, and each modified table dirty, call `LocalizationEditorSettings.EditorEvents.RaiseCollectionModified(sender, collection)`, and call `AssetDatabase.SaveAssets()`.

Use **Smart Strings** for plurals, gender agreement, and parameterized values (avoid concatenating translated fragments like `"Found " + n + " " + item`, which breaks word order in Russian, German, and Japanese). Store translator context notes alongside each key.

## 4. Binding `LocalizeStringEvent` Safely

- Bind public `UnityEngine.Localization.Components.LocalizeStringEvent` components and wire `OnUpdateString` to `TMP_Text.text` (or `UnityEngine.UI.Text.text` on legacy UI). Never reflect into `internal` editor plugins like `LocalizeComponent_TMPro`.
- When adding persistent listeners in Editor scripts via `UnityEventTools.AddPersistentListener`, set the call state to `UnityEventCallState.EditorAndRuntime` (the default `RuntimeOnly` leaves bindings dormant in the Editor).
- Verify four public read-backs after wiring: `GetPersistentEventCount() > 0`, target/method points to `set_text`, state is `EditorAndRuntime`, and `RefreshString()` updates the displayed label.
- After dynamic text or list updates in uGUI, call `UnityEngine.UI.LayoutRebuilder.ForceRebuildLayoutImmediate(parentTransform)` when container sizes depend on label length.

## 5. Fonts: Cyrillic, CJK, and Fallback Atlases

- Use `LocalizedTmpFont` backed by an Asset Table when switching between Latin/Cyrillic and CJK (`zh-Hans`, `ja`, `ko`) typefaces so each locale gets native glyph proportions and weight.
- Verify dynamic TMP atlas sizing and fallback chains for rare characters (player names, currency symbols, Steam display names) so tofu boxes (`□`) never appear in chat, saves, or credits.
- Keep separate font atlases per script rather than stuffing tens of thousands of CJK glyphs into one huge static atlas.
- For RTL scripts (Arabic, Hebrew), note that base `TMP_Text` needs proper RTL shaping/direction support (check installed package capabilities or dedicated RTL shaping package) and mirror directional UI layouts and progress bars where appropriate.

## 6. Layout Expansion and Completeness Gates

- Budget 30-50% extra width/height for German, Russian, and French strings compared to concise English labels; avoid rigid single-line boxes sized strictly to English copy.
- Check `TMP_Text.isTextOverflowing` programmatically in every supported locale, adjusting only containers that actually overflow.
- Run a **table completeness check** before shipping: every key must hold a non-empty value in every locale table. Empty values render the package's raw `"No translation found for ..."` message directly inside the game UI.
- Remember to rebuild Addressables content (`AddressableAssetSettings.BuildPlayerContent()`) after changing tables or localized assets when Addressables-backed localization is enabled.

## Checklist

- [ ] `com.unity.localization` confirmed in `Packages/packages-lock.json` and `LocalizationSettings` lives under `Assets/`.
- [ ] All runtime language menus mutate `LocalizationSettings.SelectedLocale` only.
- [ ] Every key has translator context and non-empty values in every locale (0 raw missing-translation strings).
- [ ] Smart Strings used for plurals and parameterized grammar; zero sentence concatenation.
- [ ] Cyrillic/CJK fallback fonts tested with `LocalizedTmpFont`; `TMP_Text.isTextOverflowing` checked across all locales including Deck `1280x800`.

## Verified Primary References

- Official Unity `using-unity` reference `localize-unity-project` (`com.unity.localization`, `LocalizationSettings.SelectedLocale`, `LocalizeStringEvent`, `LocalizedTmpFont`, completeness check)
- UnityArtVault note [[Game Accessibility WCAG XAG and Unity Accessibility Module]] (text scaling, legibility, screen readers)
- UnityArtVault note [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]] (layout groups, dynamic text sizing)
