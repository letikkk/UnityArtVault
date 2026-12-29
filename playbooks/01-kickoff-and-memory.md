# Playbook 01: Kickoff, Style Lock, Project Memory, and Vault Sync

Read this playbook when starting a new game, locking a visual style, resuming an ongoing game chat, or maintaining UnityArtVault itself.

## 1. New Game GDD Interview

- Before producing a new game, run the detailed interview from `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/templates/GDD.ru.md` using [[Living Game Design Documents]].
- Read all supplied material first. Mark already known answers with their source; never re-ask settled questions.
- Ask unanswered questions in manageable thematic rounds, resolving gaps and conflicts, then record the answers yourself.
- Cover the complete story (opening through every ending) or full session loop, gameplay, visuals, UI, sound, technical constraints, and acceptance criteria.
- Separate facts, proposals, open items, and decisions explicitly delegated to the agent. Silence never approves a proposal.
- Confirm the summary and v1 scope with the user before starting production unless explicitly told to proceed with stated assumptions.
- On resume, ask only about relevant gaps or changes. Never start a GDD interview for a standalone task, read-only review, or connection check.

## 2. Single Style ID Lock

- Pick one primary `Style ID` with the user at kickoff and record it in the GDD, Art Bible, and every row of the asset registry.
- Read `${UNITY_STYLE_LIBRARY:-$HOME/Documents/Codex/2026-12-29/new-chat/outputs/UnityStyleLibrary}/<Style_ID>/STYLE.md` (especially `Границы подборки` and asset licenses).
- Create a dedicated folder for any new visual direction. Never copy or import the whole style library into a Unity project, and never combine styles by default.
- Intentional exceptions or multi-genre hybrids require explicit user approval upfront in GDD/Art Bible, documented purpose and adaptation plan, and a same-camera AND same-light comparison.
- See [[Visual Identity and Aesthetic Boards]] and `playbooks/03-art-direction-and-styles.md`.

## 3. Cross-Chat Project Memory (`unity-project-memory`)

- On ongoing game projects, resume from existing project docs and verify claims against the working tree.
- After implementation, update affected facts, decisions, evidence, and the single next reproducible step in place.
- If no equivalent documentation exists during active implementation, scaffold only the needed pages under `GameDocumentation` using:
  `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/project_memory.py" "/path/to/game" --create DevelopmentStatus`
- Never write documentation files for read-only reviews, quick questions, or unrelated tasks.
- Never store secrets, personal data, chat dumps, or machine-specific absolute paths in project docs. See [[Persistent Project Memory]].

## 4. UnityArtVault GitHub Sync

- Canonical public repo: `https://github.com/letikkk/UnityArtVault` (default branch `main`). Repo entry point: `AGENTS.md`.
- After editing any note, playbook, skill, agent, rule, or `_tools/` script:
  1. Run `python3 _tools/build_index.py` (must pass with 0 issues).
  2. Run `python3 -m unittest discover -s _tools/tests -v` (all tests must pass).
  3. Keep `_upstream/`, `.obsidian/`, `_tools/.cache/`, and `__pycache__/` untracked; ASCII hyphens only; zero secrets or personal `/home/<user>/` paths.
  4. Show `git status` and `git diff`, and ask before committing or pushing to `origin/main` (unless the user already asked to push).
