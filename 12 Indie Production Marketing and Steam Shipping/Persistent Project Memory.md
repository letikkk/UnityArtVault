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
