---
name: unity-art-direction
description: "Direct a game aesthetic, art bible, palette, composition, UI motion, fade and glints. Diagnose unintended yellow tint, habitual gradients, UIStroke, repeated fills, focus clarity, reduced motion, and generic layouts. Diagnose a lost silhouette, landmark occlusion, or reference mismatch with matched beauty and matte captures. Use for арт-дирекшен, палитра, желтизна, блики, обводки and визуальный стиль."
---

# Unity Art Direction

Start with `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` and the project-specific constraints. Use the actual Unity and package versions. For API details consult `unity-official` through the router.

```bash
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --source native "<specific task in Russian or English>"
```

Read relevant sections using `--read "Title" "heading"`. Use the following guides as needed:

[[Visual Identity and Aesthetic Boards]] · [[Color Psychology and Palette Design]] · [[Visual Storytelling and Composition QA]] · [[UI Game Feel and Interaction Feedback]] · [[Secondary Motion and Reactive Objects]]

For environment staging, optionally consult [[Blender Scene Benchmarks and Visual Decisions]] ("First frame" + one matching case). Preserve the best working silhouette or light group, diagnose the first lost cue, and compare that area before and after the fix. In blind review, read cases only after the independent pass.

## Establishing Visual Direction

Before scaling art production on a new game, capture a cohesive visual direction on a lightweight 1-page Style Bible (jams/prototypes) or full Art Bible (commercial projects) covering shape language, value key, palette roles, material finish, typography, lighting, and UI language. Any aesthetic or intentional hybrid is valid without locking into a closed catalog; keep decisions recorded in existing project docs (optionally consult `UNITY_STYLE_LIBRARY` only if explicitly supplied by the user). When resuming, ask only about relevant gaps and changes.

## Workflow

1. Read the current Art Bible and inspect real visual references (gathering screenshots if a style is named). Separate persistent style grammar from single-room decor and guesses. For an open brief, compare two distinct directions on the same small scene. Record silhouette, contrast, materials, type, visual rhythm, and intentional exceptions.
2. For game UI, start from the project's visual language and a readable layout with clear spacing and grayscale value hierarchy. Diagnose unintended yellow, amber, gold, or cream casts against neutral control swatches (while treating deliberate Art-Bible warm palettes like parchment, cozy gold, or amber CRT as first-class). Avoid stacking redundant opaque fills, gradients, and borders (`UIStroke` look) on every row by habit - lead with spacing, type, and alignment, keeping purposeful card frames, contrast, and visible `:focus` rings. Compare a static state with intentional motion such as a `fade`, masked reveal, moving indicator, or one clipped `glint` (avoid perpetual shimmer). Verify rapid interruptions, `reduced motion`, and keyboard or gamepad `focus` in Play Mode using a frame sequence.
3. For UI, follow `unity-ui-ux` and the Surface audit in [[UI Art Direction, Reference Analysis and Visual Fidelity]]. Optionally run `python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/ui_style_audit.py "path/to/screen.uss"` strictly as a diagnostic candidate scanner (never a ban on intentional color, brand accents, or `:focus` borders). Inspect the actual composite over real textures and lighting.
4. For hero assets, interactive mechanisms, and multi-asset environment kits, prepare or reuse a visual asset sheet (optional for simple secondary props or quick blockouts). Choose modeling tools (`Blender`, `Sculta`, `ProBuilder`) by workflow fit. Review blind first, then compare reference, baseline, and revised Play Mode captures across varied backgrounds. Record approved examples and reasons in project documents.


## When a reference does not read in game

Trigger on "looks nothing like the reference", "landmark disappears", "looks flat", or "пропал силуэт / сцена не похожа на референс". Pick one camera and a second real approach. Name the feature that must read, the feature allowed to change, and what the player should notice first. Do not prescribe a single dominant object for a hidden scene, a two-player composition, or a deliberately busy mural.

Start with the cheapest discrimination, not a beautification pass. With each camera locked, compare the ordinary frame, an object matte including occluders, and the same matte with other geometry hidden. If geometry is visible but still looks wrong, isolate albedo, lighting, and the final grade in turn. Use **Diagnose a Missing Read With Matched Passes** in [[Visual Fidelity and Reference Comparison]] for capture setup, decision branches and one measured example.

```bash
VAULT="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}"
python3 "$VAULT/skills/unity-art-direction/scripts/frame_probe.py" beauty.png visible.png isolated.png
```

This optional read-only probe needs Python 3 and FFmpeg. Use the actual display-sRGB export and neutral ID mattes, not a screenshot of the editor. Without those inputs, compare same-camera thumbnails manually and mark the cause provisional. Keep the one change that solves the agreed read across relevant views; do not strip an intentional occluder, brighten the whole level or permanently change camera exposure just to improve a number.

## Match visible shape, light and surface after the blockout

If the right props are present but the shot still looks wrong, stop adding props. Lock camera and display settings; compare a contour point/negative gap, a patch of one material, near-to-far light samples and a clean shadow boundary. See **Measure a specific shot without grading the whole image** in [[Visual Fidelity and Reference Comparison]] and `examples/shot-contract.json`. With opaque, equal-size display-sRGB PNGs, run `python3 "$VAULT/skills/unity-art-direction/scripts/shot_delta.py" reference.png render.png contract.json render-observed.json`. Read unmeasurable cues first, then change one underlying control and recheck from an oblique angle. Never fit a texture from the still, turn the diagnostic into a grade, or send reference-derived data to a blind candidate.
