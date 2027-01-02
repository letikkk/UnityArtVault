---
title: Color Psychology and Palette Design
tags: [palette, color, yellow-cast, neutral, color-grading, палитра, желтизна, баланс-белого]
status: local-guidance
---

<!-- tldr:start -->
- Separate unintended warm/yellow cast (calibration or habitual AI-beige drift) from deliberate warm Art Bible palettes (parchment, golden-hour cozy, amber CRT, gold currency).
- Build UI hierarchy in grayscale value first, then assign role-mapped accents; a monochrome white/gray HUD with critical-only red is one named minimalist preset, not a universal law.
- Pair every color signal with a redundant non-color cue (shape, icon, label, position) and verify text contrast against real gameplay backgrounds.
<!-- tldr:end -->

# Color Psychology and Palette Design

## Palette Roles and Value Hierarchy

Define a visual goal and a testable hypothesis before picking hex values. If a single active instrument must draw the eye as an alarm, verify that it stands out before the player reads any label. The same hue pair can signal comfort, danger, or malfunction depending on genre and context. Test luminance distribution in grayscale first, then verify in color.

Map concrete UI and world roles explicitly: background, primary text, secondary label, selection, focus, warning, error, and disabled. Provide a swatch and state sample for each role. If a warning badge and a routine link share the same gold hue, clarify how players distinguish them. Redundantly encode meaning with shape, icon, label, or placement.

## Diagnosing Unintended Yellow Cast vs Deliberate Warm Palettes

1. Set a neutral control reference. When the Art Bible does not request a warm style, start with equal-channel neutral gray swatches (`R == G == B`) to isolate accidental tinting. Do not inject amber, beige, or olive into every neutral by habit, and do not overcorrect by forcing global blue.
2. Compare the exact same screen over a neutral backdrop and inside the live scene. Inspect source texture tint, parent element color, text color, alpha blending, and overlay layers. If unintended yellow lives inside the swatches themselves, fix the shared tokens rather than patching widgets individually.
3. For in-world screens and diegetic UI, separate scene lighting, monitor material tint, color grading, and camera overlays. Toggle one factor at a time in a test capture. Compare a white patch and a gray ramp at identical exposure instead of compensating a frame-wide cast by tinting every widget blue.
4. Keep deliberate warm direction intentional and Art-Bible justified. Warm palettes (parchment fantasy, terracotta cozy UI, desert gold, golden-hour exteriors, retro amber CRT terminals) are valid first-class palettes when roles are documented, boundaries are controlled, error states remain distinct, and contrast passes WCAG `>= 4.5:1` for normal text (avoid unreadable white-on-yellow or low-contrast beige-on-cream).

## System UI Palette Discipline (Anti-"Rainbow Salad")

Start with a clear value hierarchy, then assign a disciplined, role-mapped palette derived from the project's Art Bible (typically 1-2 primary brand/interaction accents plus distinct semantic status tokens). Reject uncoordinated multi-hue "rainbow salad" where 5+ saturated accents compete with no assigned role.

- **Named Minimalist Preset (VotV-Style Monochrome HUD)**: White and equal-channel neutral gray (`R == G == B`) text on transparent or neutral translucent dark backing, sharp `0px` corners, critical-only red accents, and color fills kept inside in-world diegetic software (radar, PC OS, mail, phone). This preset fits minimalist horror, tactical sims, or *Voices of the Void*-inspired interfaces, NOT every game.
- **Other First-Class Genre Presets**: Fantasy RPGs, cozy indies, stylized shooters, sci-fi HUDs, and casual games legitimately use colored panels, warm parchment, faction hues, and multi-state color coding when roles stay distinct and non-competing.

## Color Review and Anti-Slop Gate

Compare baseline and revised captures over dark, bright, and visually busy backgrounds. Re-check text contrast, `:focus` visibility, and legibility in grayscale (without color). For deliberate warm palettes, evaluate fidelity against the approved Art Bible reference swatch rather than forcing neutrality. For surface, border, and motion verification, open [[UI Game Feel and Interaction Feedback]].

**XKoster Examples** · [Ограниченная палитра](https://www.youtube.com/shorts/8wg4x3E-MW8) · [Выбор эстетики](https://www.youtube.com/shorts/5e20sqP-94o)

The workflow and checks above are adapted for UnityArtVault. Links point to author observations rather than Unity specifications.
