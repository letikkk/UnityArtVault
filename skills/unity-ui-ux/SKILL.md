---
name: unity-ui-ux
description: "Build accessible, maintainable Unity 6.7 LTS (and 6.3 LTS) interfaces and onboarding flows: UI Toolkit Panel Renderer (RegisterUIReloadCallback) vs UIDocument, UXML/USS tokens, Runtime Data Binding, UI Toolkit vs uGUI decision matrix, gamepad focus navigation, WCAG 2.2 / XAG v3.2 / GAG accessibility, UnityEngine.Accessibility, CRT OFF toggle, and first-60s FTUE. Enforces monochrome white-text VotV system UI, critical-only red accents, diegetic-software color bounds, and era-matched retro OS/phone chrome. Diagnose желтизна, rainbow HUD accents, UIStroke, gradients, and adaptive hints."
---

# Unity UI, UX, and Accessibility

Use Pillar 10 guides in UnityArtVault before authoring menus, HUDs, settings screens, accessibility options, or tutorials.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its creative production rules at the requested stage.

For a named look, inspect supplied images and proactively find and open multiple relevant screenshots when needed. Record sources and extract layout, typography, palette, density, borders, shapes, icons, motion, states, display effects and navigation. Mark unknowns. Avoid unsupported generic cards, glass, neon or oversized spacing. Build one original working screen and compare its normal, focused and error states from the player camera before scaling out. Fix and recapture.
For in-world devices implement the task in the device. Let the player open an app, choose a file and act. Preserve progress outside the window. Verify cancellation, error recovery, world consequences, save/load, input focus and exit.

Relevant guides: [[Visual Research and Reference Gathering]], [[UI Art Direction, Reference Analysis and Visual Fidelity]], [[Diegetic Computers, Operating Systems and Interactive Devices]], [[Visual Fidelity and Reference Comparison]].

For game UI, start from the project's visual language and a readable layout with open space. Default system UI (menus, HUD, inventory, map, subtitles, toasts) to monochrome white and neutral gray text (`R == G == B`) on transparent or translucent black backing with sharp `0px` corners (Voices of the Void principle). Do not invent multiple competing rainbow accents; reserve restrained red strictly for critical danger, alert, chase, error, or low-resource states. Keep color fills inside diegetic in-world software (radar, PC, mail, phone), and match OS/phone era to the setting (retro beveled XP/2000 and keypad LCD phones instead of modern flat Windows 10 or rounded iOS chrome in 2000s settings). No habitual yellow, amber, gold or cream cast. Check neutral samples and isolate scene lighting from UI tint. Avoid stacking opaque fills, gradients and strokes (UIStroke look) on every element. Use spacing, type and alignment first. Preserve contrast, purposeful fields and visible focus. Compare a static state with an intentional response such as a fade, masked reveal, moving indicator or one clipped glint. Avoid perpetual shimmer. Verify rapid interruptions, reduced motion and keyboard or gamepad focus in Play Mode. Record a sequence to judge motion.

Read the Surface audit section of [[UI Art Direction, Reference Analysis and Visual Fidelity]] and the UI review section of [[UI Game Feel and Interaction Feedback]]. Use the optional USS scan for explicit styling when available. Test unobtrusive hints against deliberate exploration and repeated wrong input.

[[UI Game Feel and Interaction Feedback]] · [[Color Psychology and Palette Design]] · [[Invisible Tutorials and Adaptive Hints]]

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
5. Enforce Xkoster player-survival UX rules: mandatory CRT/scanline/chromatic-aberration OFF toggle, first-60s zero-death onboarding with visible stakes/HP/crosshair/Quit button, and the Golden Rule of In-Game Text (concise scannable prompts during play, zero tutorial text walls).
