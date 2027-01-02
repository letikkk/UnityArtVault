---
name: unity-project-memory
description: "Resume Unity work across chats, reconcile design decisions, maintain a living GDD, mechanics matrix, verification status, art bible and project documentation, or recall a tested procedure in the current project. Use for память проекта, передача контекста, диздок, новый чат, запомни как делать, прошлый рабочий способ."
---

# Unity Project Memory

Start with `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` and the project-specific constraints. Use the actual Unity and package versions. For API details consult unity-official through the router.

```bash
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --source native "<specific task in Russian or English>"
```

Read relevant sections using `--read "Title" "heading"`. Use the following guides as needed.

[[Persistent Project Memory]] · [[Living Game Design Documents]] · [[Systemic Content and Mechanics Matrices]]

## Recall before rediscovering

When a person says "this worked last time", search the **target game**, not the shared vault or the entire machine. Run the read-only lookup below using a distinctive noun from the feature. At most three local matches return; no setup, writes or automatic command execution on recall.

```bash
VAULT="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}"
python3 "$VAULT/_tools/fieldbook.py" recall --project "$GAME" "lamp"
```

A prior pass is historical, not a fresh run or a visual endorsement. A changed input, missing artifact or later failed attempt blocks reuse as verified. Re-run the named test if current behavior matters. When a repeatable fix is worth remembering, open only **Recall a Tested Procedure** in [[Persistent Project Memory]]. For a visual fix that has actually been reviewed, use `fieldbook.py compare` with matched before/after PNGs; mark the adjustment kept or rejected. A visual card is always an observer judgment, never an NUnit PASS. If neither form fits, keep one observation and a manual recheck in the existing status note. Do not copy the game's fieldbook into the public skill.

## New game kickoff

Match discovery depth to project stage: start with a concise 5-8 question Core Brief in [[Living Game Design Documents]] (or start prototyping directly with stated assumptions when asked). Record the agreed **Visual Direction / Art Bible** per [[Visual Identity and Aesthetic Boards]] (honor `UNITY_STYLE_LIBRARY` only if explicitly provided). Keep the 93-question Russian `GDD.ru.md` template strictly optional for users who explicitly request a full Russian production GDD.

## Workflow

1. Identify the target game root and repository instructions. Check current status, decision log, and relevant existing project docs first. Verify claims against actual scenes, files, recent changes, and project versions. Preserve unresolved differences between intent and implementation; do not copy project facts to the shared vault.
2. Reuse existing project conventions. For active implementation with no equivalent, create only the necessary pages (read the Files section of [[Persistent Project Memory]]). Inspect without writing using `python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/project_memory.py "/path/to/game"`. Add `--create DevelopmentStatus` for a missing status page, or other needed template names. Never scaffold for a question, review, or connection check.
3. Scale `GameVision` proportionally (from a 1-page Core Brief to a full living GDD). Separate proposals, accepted decisions, built behavior, and verified evidence. Keep human notes intact; record dates, reasons, relative paths, blockers, and the single next reproducible verification step. Never include secrets or raw conversations.
4. Re-read changed pages after substantive edits. Check that a fresh session can resume and execute the next verification step without the original chat. Report any conflict or missing evidence; do not claim automatic background syncing.
