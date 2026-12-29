# UnityArtVault Repository Instructions

This repository is the shared source for UnityArtVault (Obsidian vault, skills, agents, rules, and search tooling).

- Canonical remote: `https://github.com/letikkk/UnityArtVault` (public, default branch `main`).
- Full Unity, Blender, and indie-production agent rules live in `rules/AGENTS.md`. Apply them only when the task involves Unity 6, Blender-to-Unity pipelines, game design, or indie production.

## Editing and Syncing to GitHub

When you modify any note, skill, agent, rule, or script inside this repository:

1. Keep this public repo clean: never commit secrets, tokens, emails, private keys, copied LihFolk files, or ignored directories (`_upstream/`, `.obsidian/`, `_tools/.cache/`, `__pycache__/`).
2. Use only ASCII hyphen (`-`) in authored `.md`, `.json`, and `.py` files (no Unicode en/em/minus dashes).
3. Rebuild the index and run integrity validation:
   ```bash
   python3 _tools/build_index.py
   python3 -m unittest discover -s _tools/tests -v
   ```
4. If you update files under `skills/` or `.codex-plugin/plugin.json`, refresh the local Codex marketplace install with:
   ```bash
   python3 _tools/install_codex.py --sync-cache --verify
   ```
5. Check `git status` and `git diff`, show the changes, and after user confirmation (or when explicitly asked to sync/push) commit and push to `origin/main`:
   ```bash
   git add -A
   git commit -m "<short clear message>"
   git push origin main
   ```
6. Authentication note: plain `git push` requires local GitHub auth (SSH key, system `gh auth login`, or credential helper). Antigravity can push via its connected GitHub plugin. If push fails on missing credentials, report the error clearly instead of searching for or storing tokens in the repo.

## Reproducing `_upstream/`

Third-party reference packs (199 indexed skills) are excluded from Git. To restore them locally at the pinned commits, run the commands in `_tools/upstream_sources.txt`.
