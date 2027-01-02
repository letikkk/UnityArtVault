---
name: unity-ui-ux
description: "Build accessible, maintainable Unity 6.7 LTS (and 6.3 LTS) interfaces and onboarding flows: UI Toolkit Panel Renderer (RegisterUIReloadCallback) vs UIDocument, UXML/USS tokens, Runtime Data Binding, UI Toolkit vs uGUI decision matrix, gamepad focus navigation, WCAG 2.2 / XAG v3.2 / GAG accessibility, UnityEngine.Accessibility, retro FX OFF toggles, and first-60s FTUE. Applies the visual-language-first UI principle (palette, shape, typography, and optional VotV monochrome preset derived from the Art Bible) and era-matched diegetic devices. Diagnoses unintended yellow casts (желтизна), uncoordinated rainbow accents, UIStroke bloat, gradients, fade/glint motion, focus, reduced motion, and adaptive hints."
---

# Unity UI, UX, and Accessibility

Use Pillar 10 guides in UnityArtVault before authoring menus, HUDs, settings screens, accessibility options, or tutorials.

## Fast lane: turn one reference observation into a working interaction

Start with the exact player task in one reference frame. Say separately **what the frame shows**, **what input behavior is unknown**, and **what the new screen will do**. Test that promise twice: first in its usual configuration, then after a disruptive change (longer text, narrow window, interrupted selection, or another input device). Body text fitting inside a panel does not prove that the *value* stays visible or the *same action* retains focus.

For a small UI Toolkit settings control, inspect **Worked reference: one adjustable row** in [[UI Art Direction, Reference Analysis and Visual Fidelity]] and the original `assets/FerrySignalCard.cs.txt` next to this skill. It is an optional C# starting specimen, not an installed game component or universal skin. Instantiate one card inside an existing themed UIDocument; verify the focused button by identity after reflow and submit through the actual event. Return the before/after evidence and a single specific correction, not a list of hypothetical defects.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its creative production rules at the requested stage.

For a named look, inspect supplied images and proactively find and open multiple relevant screenshots when needed. Record sources and extract layout, typography, palette, density, borders, shapes, icons, motion, states, display effects, and navigation. Mark unknowns. Build one original working screen and compare its normal, focused, and error states from the player camera before scaling out. Fix systemic issues in shared tokens and recapture.

Apply the **Visual-Language-First UI Principle**: derive palette, shape language (corner radii, borders, elevation), typography, and density directly from the target game's genre, tone, and Art Bible. Bright stylized, cozy, fantasy parchment, sci-fi, arcade, and RPG UIs may freely use intentional color palettes, warm tones, rounded shapes, panels, and multi-state semantic tokens. Keep the **Voices of the Void (VotV) monochrome minimal HUD** (`R == G == B` white/neutral gray text, `0px` corners, critical-only red, color confined to in-world diegetic software) strictly as **one optional preset** for grounded minimalist horror, sim, or tactical interfaces, never a universal default.

Apply anti-slop diagnostics across every genre: prevent uncoordinated rainbow-accent clutter, habitual SaaS card stacks, unreadable contrast, unintended **yellow** / amber AI casts (isolating accidental LLM tint or post-FX bleed from intentional warm Art Bible palettes), and unmotivated stacked fills, **gradients**, and strokes (**UIStroke** bloat). Limit active semantic accents per screen, build hierarchy with spacing, typography, and alignment first, and prove `>= 4.5:1` text contrast plus non-color state redundancy and visible **focus** rings.

For in-world devices, implement the real task inside the device with persistent progress outside the window, cancellation, error recovery, world consequences, save/load parity, input focus handling, and clean exit. Scope era-matching OS and hardware rules (e.g., 1980s monochrome CRT, 2000s beveled XP/2000 Classic and keypad LCD phones, modern mobile, or sci-fi holo-slates) strictly to settings that use those eras.

Compare a static state with an intentional, non-looping response such as a **fade**, masked reveal, moving indicator, or one clipped **glint**. Avoid perpetual shimmer. Verify rapid interruptions, **reduced motion**, and keyboard or gamepad **focus** in Play Mode by recording a short frame sequence.

Read the Surface audit section of [[UI Art Direction, Reference Analysis and Visual Fidelity]] and the UI review section of [[UI Game Feel and Interaction Feedback]]. Treat optional `_tools/ui_style_audit.py` output strictly as a read-only candidate inventory (`:focus`/`:focus-visible` borders, icon sprite `background-image` rules, and deliberate Art Bible warm hues are expected reviewable hits, never automatic defects to delete). Test unobtrusive adaptive hints against deliberate exploration and repeated wrong input.

Relevant guides: [[Visual Research and Reference Gathering]], [[UI Art Direction, Reference Analysis and Visual Fidelity]], [[Diegetic Computers, Operating Systems and Interactive Devices]], [[Visual Fidelity and Reference Comparison]], [[UI Game Feel and Interaction Feedback]], [[Color Psychology and Palette Design]], [[Invisible Tutorials and Adaptive Hints]].

## Workflow

1. Query relevant guides:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<ui or accessibility topic>"`
   Core notes:
   - `Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding`
   - `UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation`
   - `Game Accessibility WCAG XAG and Unity Accessibility Module`
   - `Player Onboarding FTUE Diegetic Feedback and HUD Clarity`
2. Defer to official `using-unity` skill `create-ui` (and `uitk-testing`) for live Editor CLI UXML/USS authoring and mock UI verification.
3. Honor Unity 6.7 LTS `PanelRenderer` breaking changes: use `panelRenderer.RegisterUIReloadCallback(...)` (`VersionedUIReloadCallback`, caching `version` to avoid duplicate subscriptions) because `PanelRenderer` does NOT expose `.rootVisualElement` (keep `UIDocument` clearly labeled for Unity 6.3 LTS). For custom gamepad focus handling in `NavigationMoveEvent`, call both `evt.StopPropagation()` and `panel.focusController.IgnoreEvent(evt)`.
4. Enforce WCAG 2.2 contrast (4.5:1 normal text, 3:1 large text and UI components), non-color-only cues, full keyboard/gamepad focus navigation, remappable inputs, captions/subtitles, and **`UnityEngine.Accessibility`** support across the 4 OS screen readers (VoiceOver iOS/macOS, TalkBack, Windows Narrator).
5. Enforce scoped player-survival UX rules: CRT/scanline/chromatic-aberration/flicker/motion-bob OFF toggles **whenever retro or comfort-sensitive FX exist**, first-60s onboarding without confusing slow-recovery instant deaths (exempting intentional high-lethality instant-respawn twitch/arcade games), visible stakes/HP/crosshair/Quit button (desktop standalone builds), and concise scannable prompts during play without tutorial text walls.
