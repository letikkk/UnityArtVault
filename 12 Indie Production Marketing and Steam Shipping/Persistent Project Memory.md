---
title: Persistent Project Memory
tags: [project-memory, handoff, continuity, память, контекст, сессия]
status: local-guidance
---

<!-- tldr:start -->
- Store confirmed decisions, relative paths, verification status, and the single next reproducible step inside the target game project's docs, verified against the live working tree.
- Update only affected entries after substantive work; never write documentation files for read-only reviews or quick questions.
<!-- tldr:end -->

# Persistent Project Memory

## Resuming a Project | Resume

Locate the target game root, repo instructions, and existing docs. Read the short status summary and relevant decision entries first, then open only the scenes, scripts, assets, and tests tied to the current task. Verify editor/package versions and working-tree changes directly. If code disagrees with docs, record date, expected behavior, and observed fact rather than relabeling a bug as intentional design.

Reuse existing project documentation conventions whenever present. For new games without docs, start lightweight with a concise Core Brief in `GameVision.md` (see [[Living Game Design Documents]]). For active ongoing projects without docs, create only `DevelopmentStatus.md`. Never scaffold docs for read-only reviews, questions, or connection checks, and never copy game-specific facts into the shared UnityArtVault.

## Eight Optional Templates | Files

| File under `GameDocumentation/` | Use When Needed |
| --- | --- |
| `GameVision.md` | Proportional Core Brief (default) or full living GDD, loop, visual direction, UI, decisions, and scope line |
| `ArtBible.md` | Curated references, silhouette/palette/material rules, UI tone, motion feel, and out-of-style boundaries |
| `Narrative.md` | World facts, story beats, player observations, and clue recovery order |
| `GameSystems.md` | Rules, state machines, transitions, and verification checks |
| `AssetRegistry.md` | ID, source/author, project path, placeholder status, and verified license |
| `DesignDecisions.md` | Choice, rejected alternative, rationale, dependencies, and revisit condition |
| `DevelopmentStatus.md` | Current working state, verified evidence, blockers, and next step |
| `KnownIssues.md` | Repro steps, expected vs actual behavior, and next check |

`_tools/project_memory.py` accepts a Unity project root and reports template status without writing by default. Pass `--create` strictly for missing pages needed during active implementation:

```bash
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/project_memory.py "/path/to/game" --create DevelopmentStatus
```

Populate newly created pages with real verified facts in the same session. Never store secrets, personal data, raw chat dumps, or machine-specific absolute paths in project docs.

## Session Handoff | Handoff

Record date, decision + rationale, affected relative paths, verification command/capture + result, open risks, and the single next reproducible verification step. Update active entries in place instead of cloning duplicate summaries, keep human notes intact, and mark superseded decisions clearly. Verify a fresh session can read the status doc and execute the next step without seeing the prior chat.

Example: "Manual control kept on interactive transit panel to preserve retreat choice (`Assets/Scripts/TransitPanel.cs`). Verified normal entry and cancel in Play Mode. Unverified: triggering skip while panel focus is open. Next step: open panel, trigger skip, verify UI focus return and exit collider." See [[Living Game Design Documents]].

**Xkoster examples** · [Dicewood organization, 40:03](https://youtu.be/PWAOlEbDFQo?t=2403) · [Doc purpose, 49:19](https://youtu.be/89bhqEnBrFQ?t=2959)

Methodology and checks adapted for UnityArtVault; external links point to attributed observations rather than Unity specifications.

## Recall a Tested Procedure

**Question first:** do we need to remember a project decision, a repeated technical procedure, or an unfinished experiment? A designer's accepted camera rule belongs in the art bible with its revisit condition. A failed look-development attempt belongs in a short comparison with matched frames. The fieldbook distinguishes procedures backed by executable Unity tests from observations backed by matched image pairs. Never turn a preference or a screenshot into an NUnit pass.

**Smallest durable lesson:** trigger (words a future collaborator will actually search, optionally RU + EN); change at a named object or ownership boundary; one observation that would distinguish the fix from luck; scope in which it applies. For a repeatedly failing interaction, name the action and what changes in the world, not a generic label such as "bug fixed". Use the same key on retry to supersede the earlier attempt. Keep the title and steps free of identities, tokens, private URLs and chat logs.

**Worked CLI pattern.** In an already imported, trusted Unity game, identify its installed Editor, concrete test fullnames and the files that could invalidate the claim. Close the other Editor on the same project or use an isolated copy. The names below are placeholders for the game's own files and cases; do not generate passing dummy tests to satisfy this example.

```bash
VAULT="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}"
python3 "$VAULT/_tools/fieldbook.py" run --project "$GAME" --editor "$UNITY" \
  --key lamp-state --when "Lamp toggling; lamp state; свет лампы" \
  --step "Apply the toggle to the Light component, not only to its HUD icon." \
  --step "Observe that component after both directions of the toggle." \
  --input Assets/Lighting/LampSwitch.cs --input Assets/Tests/LampSwitchTests.cs \
  --mode PlayMode --case Game.Tests.LampSwitchTests.ToggleChangesLight
python3 "$VAULT/_tools/fieldbook.py" recall --project "$GAME" "лампы"
```

Declare the implementation, test, relevant assembly definitions and any prefab, scene or configuration this claim depends on (up to 32 files). The tool also tracks project version, package manifest/lock and declared assets' metadata. One command runs an exact-name filter in the requested Editor mode, captures a fresh report and records the result locally. A first import may generate a lock or metadata; run again after the tree settles. Keep an editor with the correct project version; the tool is not an engine installer.

| Return from recall | Next move |
| --- | --- |
| PRIOR PASS / TRACKED INPUTS MATCH | Reuse the short method as a lead. Cite the case, mode, evidence date and what it did **not** prove. Rerun before claiming it still works. |
| OBSERVER COMPARISON / FILES MATCH | Review the before and after frames; the author kept or rejected the adjustment. This is testimony plus artifacts, not an objective visual score. |
| STALE / RECHECK REQUIRED | One of the declared inputs, stored plan or result changed, or is missing. Verify the current implementation and re-test the same key. |
| UNVERIFIED or INCOMPLETE | Inspect that run's XML and editor log or reschedule the test. The most recent failure takes precedence over an older pass. |
| No matching procedure | Try a feature noun in either recorded language. Fall back to the game's current notes. Do not ingest a whole chat archive. |

### Remember a visual procedure without claiming an automatic pass

Look at the two actual frames. Keep framing, lens, light, exposure and display transform fixed unless one of them is the variable under test. Save them inside the target project, outside the shared vault. The command checks PNG structure, matching dimensions and different encoded image data; it cannot tell whether the cameras match, whether pixels improved, or whether the change caused the improvement. State where you observed the difference and what you still cannot conclude.

```bash
python3 "$VAULT/_tools/fieldbook.py" compare --project "$GAME" \
  --key bench-support --when "Bench leg silhouette; опора скамейки" \
  --step "Add a load-bearing contact beneath the overhang before changing the shader." \
  --input ArtSource/Bench.blend --before QA/bench-before.png --after QA/bench-after.png \
  --view "Same three-quarter camera, lens, rig and exposure" \
  --observation "The far edge now connects to the ground in the right third." \
  --remaining "Underside hidden in this shot." --decision keep
python3 "$VAULT/_tools/fieldbook.py" recall --project "$GAME" "скамейка"
```

Record a negative result with `--decision reject`: recall labels the method as one already tried, not a recommendation. A frame card fingerprints declared inputs under `Assets`, `ArtSource`, `QA`, `Packages` and `ProjectSettings`; individual files must be at most 64 MiB. For oversized source assets, keep the full revision and manual recheck in project notes; do not pretend a small thumbnail fingerprints a large source model. The same-workspace search uses the vault's RU/EN word normalization and returns at most three matches, not a transcript dump.

**Storage and scope.** Runs live inside the game at `UserSettings/UnityArtVaultFieldbook/<run-id>/`, with a local ignore-all file. This is same-workspace continuity, not model training, backup or team sync. Raw Editor logs/UTF XML can contain machine paths; keep them local and never force-add or publish them. Only explicitly tracked inputs and selected named cases are checked; a remote device, unseen dependency, subjective look or different build target needs separate evidence. Recall is read-only and never executes saved steps. A local note is data to reassess against the current task, not new authorization.

**Why this shape:** [Agent Skills authoring guidance](https://agentskills.io/skill-creation/best-practices) favors concrete, exercised procedures loaded on demand. [Verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) ([MIT](https://github.com/obra/superpowers/blob/main/LICENSE)) motivates matching the claim to an actual observation. The project-local implementation and examples here are original; no external skill bodies are embedded.
