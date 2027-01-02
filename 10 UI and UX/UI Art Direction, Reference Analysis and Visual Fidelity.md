---
title: UI Art Direction, Reference Analysis and Visual Fidelity
tags: [ui, art-direction, style-matching, visual-fidelity, typography, интерфейс, стилистика, votv, voices-of-the-void]
status: local-guidance
---

<!-- tldr:start -->
- Follow the **Visual-Language-First UI Principle**: derive palette, shape language, corner radii, borders, typography, and density directly from the target game's genre, tone, and Art Bible. Treat the Voices of the Void monochrome minimal HUD as one optional preset, never a universal default.
- Inspect multiple real screenshots of any named reference across states, separating layout geometry, typography, and density from screen-space display effects.
- Build one vertical-slice screen across interactive states, verify in Play Mode, diagnose unintended warm/amber AI casts (желтизна), uncoordinated rainbow clutter, and redundant `UIStroke`/gradient box stacks, and treat `ui_style_audit.py` strictly as a read-only candidate inventory.
<!-- tldr:end -->

# UI Art Direction, Reference Analysis and Visual Fidelity

## Visual-Language-First UI Principle

Every game's UI belongs to its own visual language. Derive UI palette, shape language (corner radii, borders, bevels, elevation), typography, and density directly from the project's **genre, tone, and Art Bible**:

- **Stylized, cozy, fantasy parchment, sci-fi, arcade, and RPG UIs** may freely use intentional color palettes, warm tones, rounded shapes, illustrated panels, themed borders, subtle gradients, and multi-state semantic tokens when documented in the Art Bible and tested for readability.
- **Anti-slop guardrail (what to avoid across every genre)**: prevent uncoordinated rainbow-accent clutter (5-7 competing saturated hues with no semantic role), habitual SaaS card stacks slapped over unrelated games, unreadable low-contrast text, and unmotivated gradients or stacked strokes (`UIStroke` bloat). Limit active semantic accents per screen, build hierarchy through spacing, typography, and alignment first, and prove `>= 4.5:1` normal text contrast plus non-color state redundancy (shape, icon, value contrast, or label).

### Optional Preset: Voices of the Void Monochrome Minimal HUD

When a project specifically calls for a grounded minimalist horror, sim, tactical, or **Voices of the Void (VotV)**-style interface, use this **optional preset** (do NOT apply it as a global default for other genres):

- System UI (menus, pause, settings, HUD, inventory, map, subtitles, toasts) uses neutral monochrome white and gray text (`R == G == B`) on transparent or translucent black backing with sharp `0px` corners.
- Reserve one restrained red strictly for critical danger, chase, alarm, error, low resource, or recording markers.
- Keep color fills inside in-world diegetic software (radar, mail, PC, phone) so the outer HUD disappears against the scene.

### Era-Matched Diegetic Hardware (Scoped to Setting)

Apply era-matching OS and hardware rules **only** to games that include in-world computers, phones, or retro display FX. Match chrome to the fiction's era: 1980s monochrome CRT terminals, 2000s beveled Windows XP / Windows 2000 Classic windows and keypad LCD phones, 2020s flat/mobile screens, or sci-fi holo-slates. Do not force retro OS bezels or CRT/scanline shaders onto modern or stylized games, and provide an OFF toggle whenever retro screen-space FX, flicker, or motion bob exist.

## Unintended Warm/Amber AI-Cast Diagnostics

Do not ban warm palettes by habit. Separate **accidental warm/amber/yellow AI tint** (default LLM beige/cream/yellow UI styling or uncalibrated scene post-FX bleed, often called `желтизна`) from **intentional warm Art Bible palettes** (sunlit, cozy, terracotta, fantasy parchment, gold currency, or amber CRT terminals):

- When UI is meant to be neutral, test neutral gray control swatches and isolate UI rendering from scene lighting, bloom, or LUT color grading.
- When UI is intentionally warm, record the exact token hex values in the Art Bible and verify `>= 4.5:1` normal text contrast (avoiding white-on-yellow or low-contrast beige-on-cream).

## Named Reference Analysis

When a brief names only a game (for example, "UI inspired by Voices of the Void"), first clarify which screen state the task needs: gameplay HUD, inventory, or in-world desktop. Open multiple real screenshots using [[Visual Research and Reference Gathering]] and log sources and versions. A game title alone never verifies exact colors, fonts, or display shaders.

Fill four fields per visual token: what is visible in the screenshot, how it was measured, the rule adopted for your original UI, and where it is verified.

| Token | What to Extract | Where to Verify |
| --- | --- | --- |
| Typography | Letter proportions, casing, weight, leading, tabular numerals | Long localized strings, confusable glyphs, text scaling |
| Palette | Roles for surface, text, selection, and error/status | Bright and dark backdrops, grayscale readability |
| Composition | Safe working area share, grid axes, alignment | Narrow and wide aspect ratios (e.g., `1280x800`, `16:9`) |
| Density | Visible rows, header height, padding rhythm | Populated real data list instead of an empty panel |
| Borders | Stroke weight, bevel direction, divider lines | Adjacent and nested containers |
| Shapes | Sharp corners, radii, shadows, visual rhythm | Windows, buttons, dialogs |
| Icons | Grid size, silhouette clarity, detail level, labels | Actual runtime pixel size and selected state |
| Motion | Reveal order and duration from recorded frames | Open, close, interrupt, reduced motion |
| States | Idle, hover, focus, pressed, disabled, error, complete | Mouse, keyboard, and gamepad |
| Display FX | Glow, noise, scanlines, perspective, bezel | Effects enabled and disabled (when applicable) |
| Navigation | Back stack, nesting, modality | Cancel, focus restoration, repeat entry |

## Worked reference: one adjustable row | Responsive layout, фокус

[Microsoft's XAG 112](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112) includes an [actual Minecraft Dungeons first-launch settings capture](https://learn.microsoft.com/en-us/xbox/images/gaming-accessibility/minecraft-dungeons-acc.png). On its 1000 x 563 image the four settings form one stack near the center, roughly x=290..710. A row pairs a left label with a right value. The outlined first row is distinct from the separate Continue control at the foot of the screen. **Not observable from this still:** focus restoration, animation time, behavior when text expands, or a hardware binding. Do not copy the logo, type treatment, or pixel art. Borrow only a relationship that serves the new task.

Original transfer: the ferry operator's *Signal desk* pairs a bell-caption setting with its value and has a separate action that rings the bell. In `skills/unity-ui-ux/assets/FerrySignalCard.cs.txt` the toggle and signal are distinct Buttons; the label and value are children of the **same** toggle so the label does not become an extra tab stop. On a constrained row the value moves below the label. The code changes layout in place, rather than deleting the focused element and hoping `tabIndex` happens to recover the same object. The callback reports an actual requested signal; disabling captions does not silence the signal itself. This shows structure and interaction, not production localization or narration.

To try the specimen: use a disposable Unity scene with a themed UIDocument and active EventSystem/input configured for the project's UI pipeline. Copy the text into `FerrySignalCard.cs` and mount it once from the view's OnEnable after obtaining its root; remove that instance and clear its callback on OnDisable. No third-party art or packages are required for the card itself.

```csharp
var card = new FerrySignalCard();
document.rootVisualElement.Add(card);
card.BellRequested = RingWorldBell; // A project method, not implemented by the card.
```

**Exercise**: at a 460-panel-unit container focus the setting and turn it Off. Shrink the available width to 238 units and replace its label with a longer translation while it remains focused. Wait for layout. Read `label.worldBound`, `value.worldBound` and `button.worldBound` in the same coordinate system: both children should lie in the button; wide columns should not overlap horizontally, and narrow stacked contents should not overlap vertically. Confirm focus still identifies the original toggle and the current value is Off. Activate the bell, then re-enable captions. Re-expand and check the same setting again. These widths exercise one specimen; the correct project breakpoints depend on glyphs, font scale, safe area and input. Record the observed failure before changing the template. For a reproducible engine-only trial, run `python3 -B skills/unity-ui-ux/scripts/check_ferry_card.py --editor /path/to/Unity` from the Vault checkout with a licensed local Unity 6000.6.12f1 install. This opens a new temporary project, exercises 13 assertions in headless Play Mode, then discards the project; no open game is edited. Follow with real gamepad, touch, accessible-name, motion and screenshot review on the target build; geometry measurements cannot certify them.

## Vertical Slice

Build one original key screen first (for example, an archive window with title, populated list, selected row, primary action, and error state). Drive text, spacing, borders, and states from shared tokens. Validate the clean layout over real gameplay backgrounds before adding optional CRT, noise, or glow FX, and expose OFF toggles for any retro screen-space effects.

Avoid dropping in unmotivated SaaS card stacks, generic glassmorphism, neon glow, or oversized padding that fight the Art Bible. Author original icons and styling that express the extracted principles rather than copying another game's assets.

Capture `idle`, `focused`, `pressed`, `disabled`, `error`, and `complete` states from the gameplay camera. Verify selection stays legible with optional FX disabled and that long localized copy never clips buttons. Run [[Visual Fidelity and Reference Comparison]], fix systemic issues in shared tokens, and only then scale to other screens.

For device behavior and persistence, see [[Diegetic Computers, Operating Systems and Interactive Devices]].

## Surface audit

Before scaling across screens, inspect a bare layout pass with optional decorative layers stripped, then explain the functional or Art Bible role of every fill, border, gradient, and glow you restore. Cross-check [[Color Psychology and Palette Design]], [[UI Game Feel and Interaction Feedback]], and [[Visual Storytelling and Composition QA]].

For UI Toolkit USS files, you can run the optional read-only candidate scanner:

```bash
python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/ui_style_audit.py" "Assets/UI/Screen.uss"
```

Treat `ui_style_audit.py` strictly as a **read-only candidate inventory**, never a pass/fail gate. Review flagged lines against the live screenshot:

- **Expected reviewable hits (NEVER automatic defects to delete)**: `:focus` and `:focus-visible` accessibility borders, icon sprite `background-image` rules (`url(...)`/`resource(...)`), deliberate Art Bible warm hues (parchment, gold, amber CRT, `--color-warning`), and purposeful panel fills or gradients.
- **Scanner limitations**: it performs approximate text matching only. It does not resolve CSS/USS variables, runtime states, inheritance, image contents, shader colors, dynamic C# styling, or uGUI. Declaration counts do not equal screen pixel coverage, `gradient(...)` text does not prove engine syntax support, and zero matches never prove the screen passed visual QA.
