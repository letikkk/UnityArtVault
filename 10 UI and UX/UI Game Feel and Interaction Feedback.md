---
title: UI Game Feel and Interaction Feedback
tags: [ui, game-feel, motion, fade, glint, sheen, outline, uistroke, gradients, блики, фейд, обводка, заливка, градиент]
status: local-guidance
---

<!-- tldr:start -->
- Build hierarchy with typography, spacing, alignment, and contrast first. Every fill, border (`UIStroke`), and gradient should serve a clear functional or Art Bible role rather than blanket-wrapping every row.
- Compare a static control pass against one purposeful, non-looping response (fade, masked reveal, moving indicator, or single clipped glint). Preserve legibility, input responsiveness, visible focus, and reduced motion comfort.
<!-- tldr:end -->

# UI Game Feel and Interaction Feedback

## UIStroke, Fills, Gradients, and Warm-Cast Hygiene

Diagnose unintended uniform **yellow** / amber AI casts and habitual box-in-box clutter where background, card, row, icon, and label all receive identical fills, **gradients**, and outlines (**UIStroke** here describes repetitive visual contour clutter, not a Unity class name). This is an anti-slop diagnostic, not a ban on intentional warm palettes, stylized RPG/cozy cards, ornamental frames, or purposeful panel fills grounded in the Art Bible.

Open one real screen populated with long copy. Inspect a minimal baseline pass without decorative wrappers. Separate groups using proximity, whitespace, type weight, shared alignment axes, silhouette, and open background areas. Re-add only the fills, borders, or gradients that serve readability, interaction affordance, or the game's documented visual style.

| Element | Start With | Add a Layer When |
| --- | --- | --- |
| Heading and label | Size, weight, contrast, alignment | A local scrim or backing is needed over busy/unpredictable gameplay |
| List | Shared open plane, row rhythm, alignment | Selected row highlight, group break, or column comparison |
| Button | Label or clear icon plus full hit target | Distinct primary-action fill or tactile keycap style from the Art Bible |
| Outline (`UIStroke`) | Position and icon silhouette | Keyboard/gamepad **focus** ring, accessibility contrast, explicit input field boundary |
| Gradient | Flat token or visible scene | Edge readability scrim, intentional material sheen, or Art Bible lighting feel |

Solid filled panels remain completely valid for modal dialogs, inventories, deckbuilder cards, or RPG frames over busy 3D worlds. Removing a decorative fill must never shrink the interactive click target. Never delete useful input boundaries or high-contrast accessibility **focus** borders just to look minimal.

## Fade and Glint Motion

Pick the primary state change on a screen and build two short probes using identical data: one instant state swap, and one version driven by purposeful motion or light. Compare them rather than stacking every effect together.

| Technique | Starting Probe Example | Remove When |
| --- | --- | --- |
| Fade | Hint fade-out over `100-180 ms` after completion while critical info appears immediately | Rapid list navigation triggers distracting flicker |
| Local glint | One clipped sheen across a newly inserted keycard or metal badge; keep text clean | Every hovered row glints or the glint mimics an alert |
| Masked reveal | Archive image reveals along a brief scan sweep | The animation delays access to the underlying file |
| Offset and settle | Tab indicator slides or pressed button rebounds on release | The click target shifts under the pointer or reflows the whole layout |
| Progress trace | Drive LED reacts to copying; counter updates strictly on confirmation | Visual feedback runs ahead of actual committed state |

Every transition must be interruptible: redirect from the current interpolated state toward the new target and cancel stale completion callbacks. On close, release focus and pointer capture and restore the prior focus target. Never rely on `opacity: 0` alone to hide interactive elements from input. Gameplay state updates immediately from command completion regardless of animation duration. Under **reduced motion**, replace sweeping glints or sliding motion with static markers or crisp instant/short fades. Verify exact APIs against the project's Unity version (`unity-official`).

## Worked Examples

**Minimal archive screen (grounded preset).** Camera names sit on the left, live feed centered, one timeline across the bottom. Labels have no redundant boxes; active selection uses a marker and higher-contrast type, with keyboard **focus** visually distinct. A single scrim keeps timecodes legible over any frame. Switching feeds runs a short cross-fade on the video image while the camera ID updates instantly. Errors persist until resolved. Blanket row glints would distract in a plain digital terminal.

**Styled menu over a live scene.** Title and commands sit in an open column over a calm screen area. A directional gradient scrim darkens only the text lane when scene lighting fluctuates. Moving **focus** shifts a clear indicator across entries. If the menu is styled as an engraved brass plaque or fantasy crest, a single clipped glint on open fits the material.

## UI review

1. Compare `idle`, `focused`, `pressed`, `disabled`, `error`, and `complete` states over real gameplay backgrounds. Cross-check [[Color Psychology and Palette Design]]. Record which decorative layers were removed and which protect legibility or Art Bible identity.
2. Record a short clip or sequence of frames (серия кадров) showing start, mid, and settle states. Rapidly move **focus**, open, close, and immediately reopen the menu. Confirm stale animations never hide the new screen and hidden widgets never intercept input.
3. Repeat with mouse, keyboard, and gamepad (per platform scope), enlarged text scaling, and **reduced motion** enabled. Confirm state clarity remains intact when optional display FX are off. A single static screenshot never proves animation timing.
4. Compare against [[UI Art Direction, Reference Analysis and Visual Fidelity]]. If multiple motion cues were tested, keep only the one that clarifies the action best. Fix systemic issues in shared style tokens and recapture the same screen.

**XKoster examples** · [Stream #194, tool and reward, 45:18](https://youtu.be/Ggm2MeNvxzU?t=2718) · [Liquid motion](https://www.youtube.com/shorts/oo-d6urEm9Q)

The method and checks above are adapted for UnityArtVault. Links point to author observations, not Unity specifications.
