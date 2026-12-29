---
name: unity-asset-qa
description: "Blind 10-point visual and technical QA review for Unity 6 assets, environments, characters, audio, vertical slices, demos, and storefront visuals using UnityArtVault rubrics, Xkoster indie-readiness gates, and matched Play Mode before/after captures. Use when auditing quality or deciding if a hero asset or demo is ready to ship. Check reference fidelity, placeholder replacement and evidence of player control. Review UI hierarchy and styling."
---

# Unity Asset QA

Evaluate actual Unity Play Mode captures (never only Blender renders) against strict hard fail gates, Xkoster falsifiable roast gates, and weighted studio criteria.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its creative production rules at the requested stage.

Review blind first, then compare actual matched Play Mode views with the intended reference or sheet. Record each visible discrepancy, fix in scope and recapture, or report fixes when review-only. Check interaction, loss of control and pacing with input or a recorded run. A still cannot verify behavior. Mark missing evidence unverified. Keep placeholders distinct from finished assets. Apply the nine-question final review to the requested stage.

Relevant guides: [[Visual Fidelity and Reference Comparison]], [[From Blockout to Production-Ready Assets]], [[AI Agent Execution Discipline and Creative Quality Standards]].

For game UI, start from the project's visual language and a readable layout with open space. No habitual yellow, amber, gold or cream cast. Check neutral samples and isolate scene lighting from UI tint. Avoid stacking opaque fills, gradients and strokes (UIStroke look) on every element. Use spacing, type and alignment first. Preserve contrast, purposeful fields and visible focus. Compare a static state with an intentional response such as a fade, masked reveal, moving indicator or one clipped glint. Avoid perpetual shimmer. Verify rapid interruptions, reduced motion and keyboard or gamepad focus in Play Mode. Record a sequence to judge motion.

For environments, after recording the blind pass, use [[Blender Scene Benchmarks and Visual Decisions]] to distinguish missing geometry from occluded supports, and lighting failures from post-FX losses. Confirm the suspected cause with another view or a clean frame. Keep the benchmark scores separate from the Play Mode rubric.

Flag actual affected areas and distinguish style choices from defects. Without interaction evidence mark timing unverified.

[[Visual Storytelling and Composition QA]] · [[UI Game Feel and Interaction Feedback]] · [[Color Psychology and Palette Design]]

## Workflow

1. Load the rubric:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --read "Asset Quality Rubric and Blind Critique" "10-Point"`
2. Verify all 6 hard fail gates first:
   - Zero pink/magenta error shaders.
   - Zero visible inverted backface normals.
   - Zero floating props (> 2 cm gap) or blocked doorways.
   - Clean transform scale `(1, 1, 1)` where physics/colliders require it.
   - Zero Console errors or repeating Play Mode exceptions.
   - Zero uncredited third-party audio/textures (and zero `AudioClip.Create` when project policy bans synthesis).
3. Check the 4 Xkoster falsifiable roast gates when reviewing vertical slices, demos, or storefront assets (mark inapplicable gates `N/A` and re-normalize weights for isolated single-prop reviews):
   - AI-slop tells: zero raw AI capsules/icons/cards, extra fingers, melting upscales, default generated UI chrome, or placeholder LLM chatter.
   - Visual coherence and rendering hygiene: unified palette/detail tier, single clear focal point per key screenshot, clean contact shadows and SSAO (no dirty plank/nail halos), VFX contained within emitter bounds, projectiles spawning from the muzzle.
   - First-60s UX and accessibility (playable builds): zero 3-5s instant death, visible stakes/HP/crosshair/Quit button, mandatory CRT/scanline OFF toggle, zero dead-end autosave soft-locks.
   - First-3-seconds capsule / hook check (storefront assets): playable fantasy readable in <= 3 seconds (trailer hook in 200 ms, never black-screen start), honest screenshot-vs-motion parity.
4. Inspect 4-6 matched Play Mode captures (spawn eye height, grazing reflection angle, plinth/UV seam close-up, grayscale readability check).
5. Score all 10 weighted criteria with specific visible evidence (never inflate).
6. Return the top 3 lowest-effort, highest-impact fixes, apply them, recapture identical camera angles, and verify before/after improvement toward >= 8.5 / 10 (hero) or >= 7.5 / 10 (shell).
7. For automated texture/material/meta audits, check `Automated Unity Asset Verification Checklist`; for full playtest failure taxonomy, cross-check `Playtesting Critique and 18-Games Failure Taxonomy`.
