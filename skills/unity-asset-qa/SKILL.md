---
name: unity-asset-qa
description: "Blind 10-point visual and technical QA review for Unity 6 assets, environments, characters, audio, UI, vertical slices, demos, and storefront visuals using the unified UnityArtVault rubric, 6 hard fail gates, 4 genre-aware indie-readiness gates, and matched Play Mode before/after captures. Use when auditing quality or checking reference fidelity, placeholders, UI hierarchy, and ship readiness."
---

# Unity Asset QA

Evaluate actual Unity Play Mode captures (never only Blender renders) using the unified review contract shared with `agents/asset-critic.md` and `Asset Quality Rubric and Blind Critique`: **6 core hard fail gates**, **4 genre-aware indie-readiness gates**, and the **10-row weighted score table**.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its creative production rules at the requested stage.

Review blind first, then compare matched Play Mode views with the project Art Bible or reference sheet. Record each visible discrepancy, fix in scope and recapture, or report fixes when review-only. Test interaction, loss of control, and pacing with live input or a recorded run (a still image cannot prove behavior; mark missing evidence `UNVERIFIED`). Keep placeholders distinct from finished assets.

Relevant guides: [[Visual Fidelity and Reference Comparison]], [[From Blockout to Production-Ready Assets]], [[AI Agent Execution Discipline and Creative Quality Standards]].

For game UI, evaluate hierarchy, `>= 4.5:1` contrast, spacing, alignment, and state clarity against the project's Art Bible. Diagnose unintended `yellow`, amber, gold, or cream casts against neutral control swatches (deliberate Art-Bible warm palettes remain valid). Flag redundant stacked opaque fills, `gradients`, and borders (`UIStroke` look) that hurt scannability while preserving purposeful card frames and visible `:focus` rings. Verify intentional motion such as a `fade`, masked reveal, moving indicator, or one clipped `glint` (avoid perpetual shimmer), plus rapid interruptions, `reduced motion`, and keyboard/gamepad `focus` using a recorded frame sequence (mark timing `UNVERIFIED` without one).

For environments, after recording the blind pass, optionally consult [[Blender Scene Benchmarks and Visual Decisions]] to distinguish missing geometry from occluded supports and lighting failures from post-FX losses. Confirm the suspected cause with another angle or clean frame, keeping benchmark comparisons separate from the Play Mode rubric.

[[Visual Storytelling and Composition QA]] · [[UI Game Feel and Interaction Feedback]] · [[Color Psychology and Palette Design]]

## Workflow

1. Load the rubric:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --read "Asset Quality Rubric and Blind Critique" "10-Point"`
2. Verify all **6 core hard fail gates** first (`PASS` / `FAIL` / `UNVERIFIED` / `N/A`):
   - Zero pink/magenta error shaders.
   - Zero visible inverted backface normals.
   - Zero floating props (`> 2 cm` gap when meant to sit grounded), unintended disconnected structural joinery, or blocked doorways.
   - Clean root transform scale `(1, 1, 1)` where physics/colliders require it.
   - Zero Console errors or repeating Play Mode exceptions.
   - Zero uncredited third-party audio/textures or DMCA tracks (and zero `AudioClip.Create` synthesis ONLY when project policy bans it).
3. Check the **4 genre-aware indie-readiness and roast gates** on vertical slices, demos, or storefront assets (mark inapplicable gates `N/A` and re-normalize weights for isolated single-prop reviews):
   - **AI-Slop Perception Gate**: zero raw AI capsules/icons/cards, extra fingers, melting upscales, default generated UI chrome, or placeholder LLM chatter.
   - **Style Coherence, Focal Point, and Rendering Hygiene**: unified palette/detail tier matching the project Art Bible, single clear focal point per key screenshot, clean contact shadows and SSAO, VFX contained within emitter bounds, projectiles spawning from muzzles.
   - **First-60s UX, Accessibility, and Soft-Lock Gate** (playable builds): clear early controls/stakes without confusing or slow-recovery instant deaths (exempt intentional high-lethality instant-respawn twitch/arcade games with `< 0.5 s` retry); visible HUD affordances; explicit Quit button on standalone desktop builds (`N/A` on WebGL/mobile/console); CRT/scanline OFF toggle whenever retro FX exist (`N/A` if absent); zero dead-end autosave soft-locks.
   - **First-3-Seconds Storefront / Capsule Gate** (storefront assets): playable fantasy readable in `<= 3 s` (cold-feed Steam trailer heuristic: hook in `200 ms - 5 s`, never black-screen start; prestige teasers noted as exceptions) and honest screenshot-vs-motion parity.
4. Inspect 4-6 matched Play Mode captures (spawn eye height, grazing reflection angle, ground/joinery close-up, focal prop close-up, grayscale readability check).
5. Return the unified output matching `agents/asset-critic.md`: gate status, reference deviations/`UNVERIFIED` checks, compact **10-row weighted score table** (citing exact pixel evidence for scores `< 8.5`; re-normalize over applicable criteria), **top 3 concrete fixes** ordered by lowest effort/highest impact, and exact **recapture angles** to prove improvement toward `>= 8.5 / 10` (hero) or `>= 7.5 / 10` (shell).
6. For automated texture/material/meta audits, check `Automated Unity Asset Verification Checklist`; for full playtest failure taxonomy, cross-check `Playtesting Critique and 18-Games Failure Taxonomy`.

## Turn a critique into a reusable fix

For repeated asset work, record a local project card only after a matched recapture: **symptom seen from the shipping camera / one variable changed / affected region in before and after / what stayed worse or unknown**. On the next similar asset, test that one change first; if it fails, do not propagate it across the kit. Store captures beside project QA artifacts. Use `fieldbook.py compare` with the two matched PNGs and a specific reason to keep or reject; the next session can recall that card without loading the entire art archive. A Unity fieldbook test receipt may attest to a named importer check, but never to the look of a render. See [[Persistent Project Memory]] for scope and private storage.
