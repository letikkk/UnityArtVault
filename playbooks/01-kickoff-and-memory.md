# Playbook 01: Kickoff, Visual Direction, Project Memory, and Vault Sync

Read this playbook when starting a new game, aligning visual direction, resuming an ongoing game chat, or maintaining UnityArtVault itself.

## 1. Proportional New-Game Kickoff Brief

- Match kickoff discovery depth to the requested milestone rather than blocking every project behind a massive upfront questionnaire (see [[Living Game Design Documents]]).
- Default kickoff uses a concise **5-8 question Core Brief** (in English by default, or Russian if requested): player fantasy, core verb, win/fail loop, camera/scale, visual anchor, target platform/constraints, and v1 done-line.
- For rapid prototypes, game jams, or direct implementation requests, state assumptions clearly and start building right away.
- The 93-question Russian template `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/templates/GDD.ru.md` is **strictly optional** - use it only when the user explicitly requests a full Russian production GDD interview.
- Read supplied material first, never re-ask settled facts, and separate confirmed facts, agent proposals, open items, and delegated decisions. Silence never approves a major scope change.
- Never start an interview for standalone tasks, read-only reviews, bug fixes, or connection checks.

## 2. Project-Specific Visual Direction (Art Bible)

- Establish visual cohesion through a project-specific **Visual Direction / Art Bible** (2-4 curated real references, silhouette/value/material rules, lighting mood, and explicit out-of-style boundaries) rather than locking every game to a rigid 6-style catalog.
- Only read a style preset folder if the user explicitly supplies `UNITY_STYLE_LIBRARY` (or names a project-specific style doc); inspect its scope boundaries and asset licenses when supplied.
- Deliberate multi-style contrasts are valid when they serve gameplay or narrative readability (for example, diegetic CRT UI inside a physical room) and are documented upfront.
- Validate harmony with a same-camera, same-light Play Mode capture of 3-5 representative assets before mass production. See [[Visual Identity and Aesthetic Boards]] and `playbooks/03-art-direction-and-styles.md`.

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
