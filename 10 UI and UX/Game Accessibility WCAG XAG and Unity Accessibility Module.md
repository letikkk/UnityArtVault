---
title: Game Accessibility WCAG XAG and Unity Accessibility Module
tags: [accessibility, a11y, xag, gag, wcag, subtitles, remapping, motion-sickness, crt-toggle, xkoster, unity6]
status: verified
---

<!-- tldr:start -->
- Tier accessibility realistically by milestone: ship **GAG Basic** (readable fonts, contrast, audio sliders, pause, CRT/flash/shake OFF toggles) from jams and MVPs onward; schedule **Intermediate** and full OS screen-reader hierarchies for commercial releases.
- Use XAG v3.2 + GAG + WCAG 2.2 (`>= 4.5:1` normal text, `>= 3.0:1` large text/icons, no color-only meaning). For `480x270` PSX low-res games, render subtitles on a **separate high-resolution UI Canvas / Panel** so `>= 28 px` text stays crisp.
- **Unity 6 `UnityEngine.Accessibility` official screen-reader matrix**: **iOS VoiceOver, macOS VoiceOver, Android TalkBack, and Windows Narrator** only (NVDA, Linux, and consoles are NOT supported out of the box).
- Enforce Xkoster 18-Games eye-comfort rules: **CRT / scanline / chromatic aberration OFF toggle whenever those retro FX are used**, zero unreadable white-on-yellow or unmitigated red-on-red palettes (retro monochrome homages offer an eye-comfort palette swap), and regional color-meaning checks (a red checkmark reads as confirmed/positive in China).
<!-- tldr:end -->

# Game Accessibility WCAG XAG and Unity Accessibility Module

Accessibility is core UX quality, not a post-launch patch. Readable captions, scalable text, remappable controls, reduced camera shake, and eye-comfort shader toggles improve playability for a majority of players. All Unity notes target **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)** (Unity `6000.0` LTS reached EOL `2026-10-16`).

## 1. Three-Standard Reference Matrix + Milestone Tiering

Combine three verified authorities, **scoped by production milestone** instead of blocking early jams on enterprise checklists:

| Standard | Best Used For | Milestone Tiering Guidance |
| --- | --- | --- |
| Game Accessibility Guidelines (GAG) | Production triage across **Basic / Intermediate / Advanced** | **Prototype / Jam / MVP**: applicable **Basic** items (readable text, volume sliders, pause, CRT/flash/shake OFF). **Commercial release**: **Basic + Intermediate** (full remapping, toggle-vs-hold, colorblind-safe shapes, customizable captions). |
| Xbox Accessibility Guidelines (XAGs v3.2) | Concrete game-industry thresholds & barrier QA | Reference for subtitle sizing, input remapping, haptic/shake/flash controls, UI narration, and cognitive clarity. |
| W3C WCAG 2.2 | Objective visual contrast, typography, focus, target size | **`>= 4.5:1`** normal text, **`>= 3.0:1`** large text & critical UI icons, **`1.4.1`** no color-only meaning, clear `:focus` rings, adequate click/touch target sizes. |

## 2. Visual, Subtitle, Audio, and Eye-Comfort Budgets

Enforce these targets in Unity 6 UI Toolkit USS styles and uGUI prefabs (see [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]]):

| UI / Presentation Parameter | Target Baseline | Rationale & Genre Caveat |
| --- | --- | --- |
| Normal text contrast (WCAG 2.2 AA) | `>= 4.5:1` against background | Readable over bright/dark moving 3D play |
| Large text & critical HUD icons/borders | `>= 3.0:1` against adjacent pixels | Keeps crosshairs, cooldown rings, focus borders clear |
| Subtitle / caption size (`1080p` ref) | `>= 28 - 32 px` default, scalable to `46+ px` | **PSX note**: in `480x270` low-res games, render UI/subtitles on a **separate native-resolution Canvas / Panel** so text never blurs or wraps off-screen! |
| Subtitle line length & backdrop | `<= 38 - 42 chars/line`, max 2 lines, `60%-80%` dark scrim | Prevents eye fatigue over snow/fire scenes |
| Speaker labels & SFX captions | `[ALICE]:` + optional `[Metal door slams ->]` | Essential for deaf/hard-of-hearing players |
| Independent audio mix sliders | Master, SFX, Dialogue/VO, Music, Ambient (dB-mapped) | Lets players isolate telegraphs cleanly |
| Non-color state redundancy | Shape + Icon + Value contrast + Text/Audio | Protects colorblind/low-vision players without distorting art |

### Material vs HUD Colorblind Strategy Matrix

| Surface | State cues | Gameplay-camera check |
| --- | --- | --- |
| HUD, telemetry or co-op overlay | Start with distinct Okabe-Ito or Paul Tol categories. Give each role a stable glyph, label or line style. Use an opaque backplate when the world underneath makes a cue disappear. | Capture the actual composite on the intended panel and over the brightest live daylight backdrop. For critical bars and gauges, check the filled segment against its track, the needle against its face, and each informative edge against its immediate neighbor. |
| Period or realistic instrument | Keep the authored pigments of enamel, brass or paper. Separate values, change the collar or silhouette, engrave a numeral or stencil, and distinguish operating states through slow cadence and mechanical foley as the fiction allows. | Read it in grayscale, in the dark interior and in grazing daylight. Test with sound off and with a steady-light option. Retain a visible state cue in each condition. |

Use WCAG 2.2 SC 1.4.11 as the reference for required non-text information. In the rendered result, require `>= 3:1` against the adjacent colors needed to read the state. Compute `(Llight + 0.05) / (Ldark + 0.05)` using relative luminance from linearized sRGB. For example, white on `#999999` yields about 2.85:1 and fails. A contrasting border or backing can supply the missing boundary if it actually conveys the bar's current value. [WCAG 2.2 non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), [XAG 103](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103), [Okabe and Ito](https://jfly.uni-koeln.de/color/) and [Paul Tol](https://sronpersonalpages.nl/~pault/)

### Eye-Comfort and Regional Color Rules (Xkoster 18-Games Field Data)
Observed directly in live indie teardowns (`cZh5YN0qjx8`, `oDXWTMOVvZM`; see [[Playtesting Critique and 18-Games Failure Taxonomy]]):
- **CRT / Scanline / Chromatic Aberration OFF Toggle (when retro FX exist)**: Forced painful CRT shaders caused instant player discomfort and drops in multiple 18-Games builds (`#22 Step of Fate`, `#25 Animal Bar`, `cZh5YN0qjx8` `[04:40:01]`, `[05:05:02]`). Whenever a project uses CRT, scanlines, chromatic aberration, or heavy retro flicker shaders, allow turning them OFF without disabling gameplay readability (mark `N/A` if absent).
- **Avoid eye-searing palettes and low-contrast pairings**: Avoid unmitigated white-on-yellow text (`oDXWTMOVvZM`, `[01:40:00]`) and raw red-on-red Virtual-Boy palettes (`oDXWTMOVvZM`, `[01:20:00]`); if a game intentionally pays homage to a monochrome retro display, provide an eye-comfort high-contrast palette swap in Accessibility settings.
- **Respect regional color semantics**: Color cues vary culturally - for example, a **red checkmark reads as positive/confirmed in China** (`cZh5YN0qjx8`, `[03:00:03]`). Pair icons with unambiguous glyphs/text and review localization culturally before Asian launches.

## 3. Motor, Input, and Motion-Sickness Comfort Baselines

### Motor and Input Accessibility
- **Full runtime rebinding**: Wire Unity Input System `PerformInteractiveRebinding` (`com.unity.inputsystem@6.7` core on 6.7 LTS / `@1.20` on 6.3 LTS) with conflict detection, reset-to-default, and JSON overrides (see [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]]).
- **Hold-to-Toggle and Tap-to-Hold**: Offer Toggle or Hold alternatives for sustained holds (sprint, ADS, crouch) and rapid-mash QTEs.
- **Stick & sensitivity tuning**: Separate X/Y look sensitivity, Y-axis invert, stick deadzones (`0.05 - 0.30`), and optional aim assist / lock-on toggle.
- **Unrestricted pause**: Allow pausing during cutscenes and solo gameplay.

### Motion-Sickness and Photosensitivity Controls
- **Camera Shake scale (`0% - 100%`)**: Never lock trauma permanently ON (see [[Game Feel Juice Camera Shake and Audio-Visual Feedback]]).
- **Field of View (FOV) slider**: Expose at least `60 - 105 deg` horizontal (or vertical equivalent) in first-person games, plus optional persistent center reticle dot.
- **Head bob, motion blur, chromatic aberration, vignette, and CRT toggles**: Provide explicit **Off** switches; default head bob and motion blur to gentle or Off.
- **Reduce Screen Flash and environmental flicker**. Apply the conservative WCAG 2.3.1 route of `<= 3 flashes/s` in every sliding one-second window of the combined output, including overlapping lamps, mains flicker, exposure changes and full-screen effects. The standard also allows flashes below its general and red flash thresholds. Check the default presentation. Offer a reduced-flicker setting that holds lamps steady and preserves their meaning with labels, shapes or sound. [WCAG 2.2 three flashes or below threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)

## 4. Unity 6 Native Accessibility Module (`UnityEngine.Accessibility`)

Use Unity 6's built-in **Accessibility module** (both **Unity 6.7 LTS** and **Unity 6.3 LTS**) instead of stale third-party wrappers:

**Exact Supported Native Screen-Reader Matrix (Unity 6)**:
- **Supported out of the box**: **iOS VoiceOver**, **macOS VoiceOver**, **Android TalkBack**, and **Windows Narrator**.
- **NOT supported out of the box**: **NVDA** (Windows third-party reader), **Linux** screen readers (e.g., Orca), and **consoles** require separate testing, third-party bridges, or platform-specific APIs - do not promise universal NVDA/console support based on `UnityEngine.Accessibility` alone.

Implementation workflow (target for commercial release milestone):
1. Check `AssistiveSupport.isScreenReaderEnabled` to detect active supported OS screen readers.
2. Build and register an `AccessibilityHierarchy` exposing `AccessibilityNode` entries with clear `label`, `value`, `hint`, `role`, and screen-space `frame` bounds.
3. Send transient alerts (checkpoint, quest update, low ammo) via `AssistiveSupport.notificationDispatcher.SendAnnouncement(...)` without stealing focus.
4. Update the hierarchy strictly on state/screen transitions (event-driven, never every frame).
5. Reference `Unity-Technologies/a11y-public-sample` (Unity Companion License - inspect for API usage patterns only; do not clone into MIT templates).

## Common Mistakes

- **Assuming `UnityEngine.Accessibility` supports NVDA, Linux, or consoles out of the box**: Only VoiceOver (iOS/macOS), TalkBack (Android), and Windows Narrator are officially supported.
- **Forced CRT / scanline / chromatic aberration filters with no OFF switch**: Causes real eye strain and rapid player drop-off.
- **Putting `>= 28 px` subtitles onto a `480x270` PSX RenderTexture**: Renders illegible smeared glyphs; use a separate high-resolution UI Canvas/Panel.
- **Relying on full-screen colorblind filters instead of shape/value redundancy** or using white-on-yellow / red-on-red text.
- **Hiding subtitles/contrast/input presets behind an unskippable prologue** on commercial builds (surface a concise preset screen pre-gameplay for commercial releases; lightweight Settings menu suffices for jams/prototypes).
- **Linear `0..1` volume sliders instead of logarithmic dB mapping** (`Mathf.Log10(v) * 20f`).

## Checklist

- [ ] Accessibility scope matches milestone tier (**GAG Basic** + CRT/flash/shake OFF for MVP/jams; full **Intermediate** + OS screen-reader tree for commercial launch).
- [ ] Normal text `>= 4.5:1` contrast, large text/icons `>= 3.0:1`, zero color-only state cues (verified in grayscale), and zero eye-searing red-on-red / white-on-yellow pairings.
- [ ] Regional color semantics checked (e.g., red checkmark in China) alongside unambiguous glyphs/text.
- [ ] Subtitles include speaker labels, `<= 42 chars/line`, `>= 28 px` default at `1080p` (separate high-res Canvas/Panel for PSX low-res builds), and dark scrim backdrop.
- [ ] OFF toggles exist for CRT/scanlines, chromatic aberration, head bob, motion blur, screen flash, and Camera Shake (`0%-100%`) whenever those effects are present in the project.
- [ ] Commercial builds wire full runtime rebinding, Hold-to-Toggle, deadzones, First-Boot Preset screen, and `UnityEngine.Accessibility` (tested specifically against iOS/macOS VoiceOver, Android TalkBack, Windows Narrator).

## Verified Primary References

- Microsoft, *Xbox Accessibility Guidelines (XAGs) v3.2*: https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines and https://learn.microsoft.com/en-us/xbox/accessibility/guidelines
- Game Accessibility Guidelines (GAG): https://gameaccessibilityguidelines.com/ and https://gameaccessibilityguidelines.com/full-list/
- W3C Recommendation (2024), *WCAG 2.2*: https://www.w3.org/TR/WCAG22/
- Unity 6.7 LTS & 6.3 LTS Manuals, *Accessibility Module*: https://docs.unity.com/en-us/engine/6000.7/manual/accessibility and https://docs.unity.com/en-us/engine/6000.3/manual/accessibility
- Unity Input System Manual (`6.7` core), *Runtime Rebinding*: https://docs.unity3d.com/Packages/com.unity.inputsystem@6.7/manual/user-rebinding-runtime.html
- Unity Technologies, *a11y-public-sample* (Unity Companion License; reference only): https://github.com/Unity-Technologies/a11y-public-sample
- Xkoster (2025-2026), *18 Игр за 180 Минут №198* (forced CRT discomfort, regional red-checkmark cue): https://youtu.be/cZh5YN0qjx8 (`[03:00:03]`, `[04:40:01]`, `[05:05:02]`)
- Xkoster & panel (2025-2026), *11 разработчиков прислали свои идеи* (Virtual-Boy red-on-red & white-on-yellow readability): https://youtu.be/oDXWTMOVvZM (`[01:20:00]`, `[01:40:00]`)
