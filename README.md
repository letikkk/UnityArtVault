# UnityArtVault

A shared Obsidian vault for Codex and Antigravity covering Unity 6.7 LTS (with Unity 6.3 LTS notes), Blender 5.2 LTS / 5.3 (with 4.5 LTS notes), and indie game production across 12 pillars.

## What Is Inside

1. Native curated vault (92 guides across 12 pillars plus `00 Start Here.md`, 93 searchable native notes):
   - 01 Foundations and Budgets (6)
   - 02 PSX and Retro Low-Poly (4)
   - 03 PBR Realistic and Semi-Realistic (5)
   - 04 Blender to Unity Pipeline (10)
   - 05 Characters Rigging and Animation (5)
   - 06 Shaders Lighting VFX and Audio (7)
   - 07 Quality Scoring and Multi-Genre QA (6)
   - 08 Gameplay and CSharp Architecture (8)
   - 09 Game Design and Level Design (17)
   - 10 UI and UX (9)
   - 11 Profiling Optimization and Build QA (3)
   - 12 Indie Production Marketing and Steam Shipping (12)
2. Cloned open-source reference packs under `_upstream/` (199 indexed skills; read-only untrusted reference data, zero scripts executed):
   - `gamedev-skills/awesome-gamedev-agent-skills` (Apache 2.0, 41 Unity and engine-agnostic skills indexed; 42 non-Unity engine skills excluded)
   - `arjun988/blender-skills` (MIT, 95 unique skills under `.claude/skills`)
   - `EL4CTEO/blender-skills` (MIT, 28 Blender 5.2 LTS / 5.3 technical skills)
   - `tjboudreaux/cc-plugin-unity-gamedev` (MIT, 21 Unity architecture skills)
   - `scenario-labs/skills` sparse-clone of `skills/game-engines/unity/` (MIT, 14 Unity 6.3 skills)
3. In-place read-only integration with the official installed Unity Antigravity plugin (`using-unity`, 33 reference skills with nested non-SECURITY headings folded into search).
4. Optional in-place read-only lookup into engine-agnostic folders of a local LihFolk Vault V2 installation (351 notes; zero files copied; strictly respects LihFolk's license; pass `--no-lihfolk` to disable).

Total indexed documents across all four sources: **676**.

Seven Pillar 12 research guides are grounded in 151 harvested Russian transcripts (497,395 words: 7/7 main Videos, 22/25 curated Streams, and 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions).

## Open in Obsidian

Open `~/Documents/UnityArtVault` as a vault in Obsidian. Start at `000 Home.md` or `00 Start Here.md`.

## CLI Search Router

```bash
# Search in English or Russian across native notes, upstream packs, official Unity refs, and optional local LihFolk
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py "cinemachine 3 camera rig"
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py "геймдизайн баланс каргокульт"
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py "стим капсула вишлисты нейрообложка"

# Paths only, widened to 6 results
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --paths -k 6 "ui toolkit data binding"

# Native notes only
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --source native "high to low cage baking"

# Read one H2 section
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --read "Real Recorded Audio Pipeline and Licensing" "Loudness"

# Rebuild INDEX_SLIM.md and run integrity validator
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/build_index.py

# Run router and validator unit tests
python3 -m unittest discover -s ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/tests -v
```

## Benchmarks

- [Scene decisions from all 18 pairs (RU)](07%20Quality%20Scoring%20and%20Multi-Genre%20QA/Blender%20Scene%20Benchmarks%20and%20Visual%20Decisions.md) - first-frame checks, case-specific fixes and retest plan. Retrieve one case with `python3 _tools/vault.py --read "Blender Scene Benchmarks" "W03"`.
- [36-Scene Visual A/B Comparison (Full HD EEVEE)](benchmarks/AB_BLENDER_36_SCENES.md) - Side-by-side visual gallery of 36 scenes (18 without UnityArtVault vs 18 with UnityArtVault across cellar, field-by-barn, and abandoned workshop in all 6 styles), without AI scoring.

## Codex Standalone Installation (3.0.0)

The Codex plugin package `unity-art-vault@local-vaults` uses `.codex-plugin/plugin.json` and the 16 portable skills under `skills/` with zero personal absolute paths. Install or refresh it anywhere with:

```bash
git clone https://github.com/letikkk/UnityArtVault.git
python3 UnityArtVault/_tools/install_codex.py --sync-cache --verify
codex plugin add unity-art-vault@local-vaults
```

If you clone the vault outside `~/Documents/UnityArtVault`, export `UNITY_ART_VAULT=/path/to/UnityArtVault` in your shell profile. Run `python3 _tools/install_codex.py --verify` after updates to confirm versions, skills, and zero `/home/<user>/` leaks.

In `3.0.0`, the seven core Pillar 12 research guides retain their 151-transcript scope (497,395 words), while the 30 `local-guidance` craft notes selectively cite examples from the expanded 174-transcript pool (19 extra Shorts, 3 streams, and 1 xk vods clip, reviewed via sampled frames rather than exhaustive viewing of every recording). Local prescriptions and examples are distinct from attributed practitioner claims. See `00 Start Here.md` for links.

Two optional standard-library helpers are available. `_tools/project_memory.py /path/to/game` reports existing template files without writing. Append `--create DevelopmentStatus ArtBible` only for pages needed in a target project during implementation. Existing files are preserved. The agent maintains the contents. `_tools/ui_style_audit.py file.uss` lists explicit style declarations for manual review. Counts are per selector block. It cannot infer the final screen, material, cascade or motion.

```bash
python3 _tools/vault.py "player agency interactive devices"
python3 _tools/vault.py "желтизна UIStroke заливки блики fade"
python3 _tools/vault.py "память проекта новый чат"
python3 _tools/vault.py "co-op progression risk reward"
python3 _tools/vault.py "cutscene pacing travel compression"
python3 _tools/vault.py "concept art asset sheet turnaround"
```

## Capture a mechanic

Ask for `/straighttothevault` (or `$straighttothevault` in a Codex client with skill mentions): `Analyze a lever that charges while held and refunds half on cancel. Draft only.` Text, authorized local images/video and public URLs are supported when the source can actually be inspected. It proposes an English note with a player loop, Unity 6 implementation and tests, its destination and RU/EN search terms. Confirm to save; to skip the confirmation, explicitly say e.g. `Save directly to the Vault.`

## Antigravity Plugin Wiring

Symlinked into `~/.gemini/config/plugins/unity-art-vault/` with:
- `plugin.json` (v3.0.0, symlinked)
- `rules/AGENTS.md` (pure task-routing index `< 2,600` chars; `AGENTS.md` inside `rules/` is symlinked)
- `playbooks/` (6 focused domain rulebooks loaded on demand per task; NOT auto-injected into every chat)
- `skills/` (16 focused skills, including `unity-indie-production` and `straighttothevault`)
- `agents/` (2 read-only specialist agents: `unity-art-lookup` and `asset-critic`)

## Attribution and Licenses

- Original notes, scripts, skills, agents, rules, and playbooks authored in this vault are licensed under the **MIT License** (see `LICENSE`).
- Third-party packs (`_upstream/`, excluded from Git) and optional in-place read-only sources remain under their own licenses (see `THIRD_PARTY_NOTICES.md`).
- Official Unity plugin references and any local LihFolk Vault V2 files are never copied or redistributed here; the router indexes them read-only at their original install locations.

## GitHub Repository and Sync

- Remote repository: https://github.com/letikkk/UnityArtVault (public, default branch `main`).
- Agent entry point: `AGENTS.md` (points to `rules/AGENTS.md` and documents the validation and push workflow for Codex and other AI agents).
- Clone and restore optional upstream packs (excluded from Git via `.gitignore`):
  ```bash
  git clone https://github.com/letikkk/UnityArtVault.git
  # Optional: clone the 5 pinned MIT/Apache 2.0 packs listed in _tools/upstream_sources.txt into _upstream/
  ```
- Before committing and pushing updates to `origin/main`:
  ```bash
  python3 _tools/build_index.py
  python3 -m unittest discover -s _tools/tests -v
  git status
  ```
  Plain `git push` requires local GitHub auth (SSH key, system `gh auth login`, or credential helper). Never commit secrets, `_upstream/`, `.obsidian/`, `_tools/.cache/`, or `__pycache__/`.
