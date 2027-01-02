# Playbook 04: Game UI, UX, Motion, Accessibility, and Localization

Read this playbook before creating or auditing menus, HUDs, diegetic computers/terminals, settings screens, accessibility features, or localized UI. Pair with skill `unity-ui-ux`.

## 1. Visual-Language-First UI and Anti-Slop Guardrails

- **Visual-Language-First UI Principle.** Derive UI palette, shape language (corner radii, borders, elevation), typography, and density directly from the target game's genre, tone, and Art Bible. Bright stylized, cozy, fantasy parchment, sci-fi, arcade, and RPG UIs may freely use intentional color palettes, warm tones, rounded shapes, illustrated panels, and multi-state semantic tokens.
- For a named reference look, open real screenshots across multiple states and extract layout, type hierarchy, density, borders, icons, motion, and navigation. Avoid unmotivated generic SaaS card stacks, glassmorphism, neon, or oversized padding that fight the Art Bible.
- **Anti-slop guardrail (all genres).** Prevent uncoordinated rainbow-accent clutter (5-7 competing hues with no semantic role), unreadable contrast, and unmotivated stacked opaque fills + gradients + strokes (`UIStroke` bloat) on every row. Limit active semantic accents per screen, build hierarchy through spacing, typography, and alignment first, and prove `>= 4.5:1` text contrast plus non-color state redundancy (shape, icon, value contrast, or label).
- **Optional Preset: Voices of the Void monochrome minimal HUD.** Use monochrome white/neutral gray text (`R == G == B`) on transparent or translucent black backing (`0px` corners), critical-only red accents, and color confined to in-world diegetic software strictly when the Art Bible calls for a grounded minimalist horror, sim, tactical, or VotV-inspired interface. Do NOT enforce it as a universal default.
- **Unintended Warm/Amber AI-Cast Diagnostics.** Isolate accidental LLM warm/yellow/amber/cream defaults or uncalibrated post-FX bleed from intentional warm, sunlit, terracotta, parchment, gold, or amber-CRT Art Bible palettes. Check neutral control swatches when neutrality is intended, and verify `>= 4.5:1` text contrast on warm themes. See [[Color Psychology and Palette Design]].
- For USS stylesheets, you can run the optional **read-only candidate inventory** (manual visual review required, NEVER a pass/fail gate):
  `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/ui_style_audit.py" "Assets/UI/Screen.uss"`
  Expect reviewable hits on `:focus` / `:focus-visible` accessibility borders, icon sprite `background-image` rules, and deliberate Art Bible warm hues; NEVER delete accessible focus rings or intentional palettes just to clear scanner counts.
- Fix unjustified repeated decoration at the shared style source rather than per widget.

## 2. Single-Screen State & Motion Gate

- Before scaling across screens, build and verify **one key screen** on real game backgrounds in all six states: `idle`, `focused`, `pressed`, `disabled`, `error`, and `complete`.
- Compare a static state with an intentional, non-looping response (fade, masked reveal, moving indicator, or one clipped glint). Avoid perpetual shimmer.
- Verify rapid interruptions, reduced-motion mode, and full keyboard/gamepad focus navigation in Play Mode. Record a short frame sequence to judge motion timing (a single still cannot prove animation quality).
- See [[UI Art Direction, Reference Analysis and Visual Fidelity]] and [[UI Game Feel and Interaction Feedback]].

## 3. Diegetic Devices, Onboarding, and Accessibility

- Diegetic computers, terminals, and interactive devices must perform real tasks with persistent state outside the window, clear cancellation, error recovery, world consequences, save/load parity, input focus handling, and clean exit. **Scope era-matching OS/hardware rules strictly to settings that use them**: 1980s CRT terminals, 2000s beveled Windows XP / Windows 2000 Classic windows and keypad LCD phones, contemporary mobile/flat OS chrome, or futuristic holo-slates. See [[Diegetic Computers, Operating Systems and Interactive Devices]].
- Teach through playable first-60s interactions without text walls, avoiding confusing slow-recovery early deaths (exempting high-lethality instant-respawn twitch/arcade games where `< 0.5 s` retry teaches timing); tie adaptive hints to observed player difficulty rather than eager spoilers. See [[Player Onboarding FTUE Diegetic Feedback and HUD Clarity]] and [[Invisible Tutorials and Adaptive Hints]].
- Target `WCAG 2.2` / `XAG` legibility (including `>= 12 px` recommended at `1280x800` Steam Deck; `>= 4.5:1` text contrast), screen-reader hooks (`UnityEngine.Accessibility`), remappable input, and an **OFF toggle for CRT / scanline / flash / flicker / motion-bob FX whenever those retro or comfort-sensitive effects exist** (`N/A` if absent). See [[Game Accessibility WCAG XAG and Unity Accessibility Module]].

## 4. Architecture and Localization

- Use `using-unity` as authority for UI Toolkit `Panel Renderer` vs `UIDocument` and runtime data binding. Choose UI Toolkit vs uGUI with [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]] and [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]].
- Route all player-facing text and locale-sensitive fonts through `com.unity.localization` with `LocalizationSettings.SelectedLocale` as the single runtime source of truth (never hand-roll parallel language state). Plan for 30-50% expansion, CJK/Cyrillic `TMP_FontAsset` fallbacks (`LocalizedTmpFont`), Smart Strings, table-completeness checks (zero `"No translation found..."` leaks), and `TMP_Text.isTextOverflowing` sweeps. See [[Unity 6 Localization TextMeshPro Fonts and RTL Pipelines]].
