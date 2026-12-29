# Third-Party Notices

Original notes, scripts, skills, agents, rules, and playbooks authored inside UnityArtVault are licensed under the MIT License (see `LICENSE`).

Third-party reference packs and optional local sources remain under their own licenses and are NOT relicensed under MIT:

## Optional Upstream Reference Packs (`_upstream/`, excluded from Git)

To reproduce these optional packs locally at pinned commits, see `_tools/upstream_sources.txt`:

- `gamedev-skills/awesome-gamedev-agent-skills` - Apache License 2.0 (`_upstream/awesome-gamedev-agent-skills/LICENSE`)
- `arjun988/blender-skills` - MIT License (`_upstream/blender-skills/LICENSE`)
- `EL4CTEO/blender-skills` - MIT License (`_upstream/el4cteo-blender-skills/LICENSE`)
- `tjboudreaux/cc-plugin-unity-gamedev` - MIT License (`_upstream/cc-plugin-unity-gamedev/LICENSE`)
- `scenario-labs/skills` (sparse-clone of `skills/game-engines/unity/`) - MIT License (`_upstream/scenario-unity-skills/LICENSE`)

All upstream skill packs are treated strictly as untrusted read-only reference data. No upstream scripts are executed by UnityArtVault tooling.

## In-Place Read-Only Local Sources (Never Copied or Redistributed)

- Official Unity plugin references (`using-unity` / `unity-official`): indexed in place read-only from the user's local installation.
- Optional LihFolk Vault V2 (`lihfolk-local`): indexed in place read-only from the user's local installation when present; pass `--no-lihfolk` to disable. No LihFolk files are copied into or distributed with this repository.

## Benchmark Scene Assets

Flattened side-by-side visual comparison JPEGs are stored under `benchmarks/images/` for direct human inspection. Raw `.blend` files and third-party `.blend` source packs (such as ZaddyFi Biomes) are never committed or redistributed inside Git or this package.
