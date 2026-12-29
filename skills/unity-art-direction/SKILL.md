---
name: unity-art-direction
description: "Direct a game aesthetic, art bible, palette, composition, UI motion, fade and glints. Diagnose yellow tint, habitual gradients, UIStroke, repeated fills and generic layouts. Use for арт-дирекшен, палитра, желтизна, блики, обводки and визуальный стиль."
---

# Unity Art Direction

Start with `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` and the project-specific constraints. Use the actual Unity and package versions. For API details consult unity-official through the router.

```bash
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --source native "<specific task in Russian or English>"
```

Read relevant sections using `--read "Title" "heading"`. Use the following guides as needed.

[[Visual Identity and Aesthetic Boards]] · [[Color Psychology and Palette Design]] · [[Visual Storytelling and Composition QA]] · [[UI Game Feel and Interaction Feedback]] · [[Secondary Motion and Reactive Objects]]

For environment staging use [[Blender Scene Benchmarks and Visual Decisions]] ("First frame" + one matching case). Preserve the best working silhouette or light group, diagnose the first lost cue and compare that area before and after the fix. In blind review read cases only after the independent pass.

## New game

Before new game production, run the detailed GDD interview in [[Living Game Design Documents]] using the local GDD.ru.md template from the vault rules. Record the answers in project documents, confirm the scope and one primary Style ID, and keep source folders separate per [[Visual Identity and Aesthetic Boards]]. When resuming, ask only about relevant gaps and changes.

## Workflow

1. Read the current Art Bible and inspect applicable visual references, gathering real examples if a style is named. Separate stable traits from guesses. For an open brief compare two supported directions on the same small scene. Record silhouette, contrast, materials, type, visual rhythm and exceptions.
2. For game UI, start from the project's visual language and a readable layout with open space. No habitual yellow, amber, gold or cream cast. Check neutral samples and isolate scene lighting from UI tint. Avoid stacking opaque fills, gradients and strokes (UIStroke look) on every element. Use spacing, type and alignment first. Preserve contrast, purposeful fields and visible focus. Compare a static state with an intentional response such as a fade, masked reveal, moving indicator or one clipped glint. Avoid perpetual shimmer. Verify rapid interruptions, reduced motion and keyboard or gamepad focus in Play Mode. Record a sequence to judge motion.
3. For UI follow `unity-ui-ux` and the Surface audit in [[UI Art Direction, Reference Analysis and Visual Fidelity]]. Where applicable run `python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/ui_style_audit.py "path/to/screen.uss"`. Treat matches as inspection candidates. Check the actual composite including textures and lighting.
4. For production assets require a visual sheet. Follow local editor rules. Review blind first, then compare reference, baseline and fixed Play Mode captures. Test on a varied background and preserve purposeful accents. Record approved examples and reasons in existing project documents.
