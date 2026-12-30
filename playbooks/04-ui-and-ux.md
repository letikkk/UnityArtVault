# Playbook 04: Game UI, UX, Motion, Accessibility, and Localization

Read this playbook before creating or auditing menus, HUDs, diegetic computers/terminals, settings screens, accessibility features, or localized UI. Pair with skill `unity-ui-ux`.

## 1. Reference-Driven Layout and Anti-Decoration Rules

- Start from the project's visual language and a readable layout with open space. For a named reference look, open real screenshots across multiple states and extract layout, type hierarchy, density, borders, icons, motion, and navigation. Avoid unsupported generic cards, glassmorphism, neon, or oversized padding.
- **No habitual yellow, amber, gold, or cream cast.** Verify neutral samples and isolate scene lighting/post-processing from UI tint. A reference-supported warm palette, contrast backing, or focus ring is valid when justified in the Art Bible. See [[Color Psychology and Palette Design]].
- **Monochrome-first system UI (Voices of the Void rule).** Default menus, pause, settings, HUD, inventory, maps, subtitles, and toasts to strictly monochrome white and neutral gray text (`R == G == B`) on transparent or neutral translucent black backing (`0px` corners). Never invent 5-7 competing rainbow accents. Reserve a restrained red strictly for critical danger, chase, error, low-resource, or alert states. Confine color fills to in-world diegetic software (radar, PC, mail, phone).
- **No stacked opaque fills + gradients + strokes (UIStroke look) on every element.** Build hierarchy with spacing, typography, and alignment first; preserve contrast and purposeful interactive fields.
- For USS stylesheets, run the optional candidate scanner (manual visual check still required):
  `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/ui_style_audit.py" "Assets/UI/Screen.uss"`
- Fix unjustified repeated decoration at the shared style source rather than per widget.

## 2. Single-Screen State & Motion Gate

- Before scaling across screens, build and verify **one key screen** on real game backgrounds in all six states: `idle`, `focused`, `pressed`, `disabled`, `error`, and `complete`.
- Compare a static state with an intentional, non-looping response (fade, masked reveal, moving indicator, or one clipped glint). Avoid perpetual shimmer.
- Verify rapid interruptions, reduced-motion mode, and full keyboard/gamepad focus navigation in Play Mode. Record a short frame sequence to judge motion timing (a single still cannot prove animation quality).
- See [[UI Art Direction, Reference Analysis and Visual Fidelity]] and [[UI Game Feel and Interaction Feedback]].

## 3. Diegetic Devices, Onboarding, and Accessibility

- Diegetic computers, terminals, and interactive devices must perform real tasks with persistent state outside the window, clear cancellation, error recovery, world consequences, save/load parity, input focus handling, and clean exit. Match the hardware and OS era to the setting (for example, retro Windows XP / Windows 2000 Classic beveled windows and keypad LCD phones in 2000s settings instead of modern flat Windows 10 or rounded iOS chrome). See [[Diegetic Computers, Operating Systems and Interactive Devices]].
- Teach through playable first-60s interactions without text walls; tie adaptive hints to observed player difficulty rather than eager spoilers. See [[Player Onboarding FTUE Diegetic Feedback and HUD Clarity]] and [[Invisible Tutorials and Adaptive Hints]].
- Target `WCAG 2.2` / `XAG` legibility (including `>= 12 px` recommended at `1280x800` Steam Deck; `>= 4.5:1` text contrast), screen-reader hooks (`UnityEngine.Accessibility`), remappable input, and a **mandatory CRT / scanline / flash / motion-bob OFF toggle** when retro effects exist. See [[Game Accessibility WCAG XAG and Unity Accessibility Module]].

## 4. Architecture and Localization

- Use `using-unity` as authority for UI Toolkit `Panel Renderer` vs `UIDocument` and runtime data binding. Choose UI Toolkit vs uGUI with [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]] and [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]].
- Route all player-facing text and locale-sensitive fonts through `com.unity.localization` with `LocalizationSettings.SelectedLocale` as the single runtime source of truth (never hand-roll parallel language state). Plan for 30-50% expansion, CJK/Cyrillic `TMP_FontAsset` fallbacks (`LocalizedTmpFont`), Smart Strings, table-completeness checks (zero `"No translation found..."` leaks), and `TMP_Text.isTextOverflowing` sweeps. See [[Unity 6 Localization TextMeshPro Fonts and RTL Pipelines]].
