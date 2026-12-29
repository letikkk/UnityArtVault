"""Portable stdlib-only installer for the UnityArtVault Codex local marketplace plugin.

Installs `.codex-plugin/plugin.json` and `skills/*/SKILL.md` into:
  <codex-home>/local-marketplace/plugins/unity-art-vault/
and registers the entry non-destructively in:
  <codex-home>/local-marketplace/.agents/plugins/marketplace.json

Zero personal absolute paths are injected into installed files.
Set UNITY_ART_VAULT if your vault checkout lives outside ~/Documents/UnityArtVault.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

PLUGIN_NAME = "unity-art-vault"
MARKETPLACE_NAME = "local-vaults"
HOME_PATH_RE = re.compile(r"/home/[A-Za-z0-9._-]+/")


def _default_vault_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _default_codex_home() -> Path:
    return Path.home() / ".codex"


def _copy_plugin_tree(vault_root: Path, dest_dir: Path, dry_run: bool = False) -> list[str]:
    manifest_src = vault_root / ".codex-plugin" / "plugin.json"
    skills_src = vault_root / "skills"
    if not manifest_src.is_file():
        raise FileNotFoundError(f"Missing Codex manifest: {manifest_src}")
    if not skills_src.is_dir():
        raise FileNotFoundError(f"Missing skills directory: {skills_src}")

    copied: list[str] = []
    if not dry_run:
        if dest_dir.exists():
            shutil.rmtree(dest_dir)
        (dest_dir / ".codex-plugin").mkdir(parents=True, exist_ok=True)
        shutil.copy2(manifest_src, dest_dir / ".codex-plugin" / "plugin.json")
    copied.append(".codex-plugin/plugin.json")

    for skill_dir in sorted(p for p in skills_src.iterdir() if p.is_dir() and not p.name.startswith(".")):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue
        rel = f"skills/{skill_dir.name}/SKILL.md"
        if not dry_run:
            target_dir = dest_dir / "skills" / skill_dir.name
            target_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(skill_md, target_dir / "SKILL.md")
        copied.append(rel)
    return copied


def _update_marketplace_json(mp_path: Path, dry_run: bool = False) -> None:
    if mp_path.is_file():
        data = json.loads(mp_path.read_text(encoding="utf-8"))
    else:
        data = {
            "name": MARKETPLACE_NAME,
            "interface": {"displayName": "Local Vaults"},
            "plugins": [],
        }

    plugins = data.setdefault("plugins", [])
    entry = {
        "name": PLUGIN_NAME,
        "source": {"source": "local", "path": f"./plugins/{PLUGIN_NAME}"},
        "policy": {"installation": "AVAILABLE", "authentication": "ON_USE"},
        "category": "Developer Tools",
    }
    replaced = False
    for i, item in enumerate(plugins):
        if isinstance(item, dict) and item.get("name") == PLUGIN_NAME:
            plugins[i] = entry
            replaced = True
            break
    if not replaced:
        plugins.append(entry)

    if not dry_run:
        mp_path.parent.mkdir(parents=True, exist_ok=True)
        mp_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def _sync_plugin_cache(vault_root: Path, codex_home: Path, version: str, dry_run: bool = False) -> Path:
    cache_parent = codex_home / "plugins" / "cache" / MARKETPLACE_NAME / PLUGIN_NAME
    target = cache_parent / version
    if not dry_run and cache_parent.is_dir():
        for child in list(cache_parent.iterdir()):
            if child.name != version:
                if child.is_dir():
                    shutil.rmtree(child)
                else:
                    child.unlink()
    _copy_plugin_tree(vault_root, target, dry_run=dry_run)
    return target


def verify_install(codex_home: Path, expected_version: str, expected_skills: list[str], check_cache: bool = False) -> list[str]:
    issues: list[str] = []
    installed_root = codex_home / "local-marketplace" / "plugins" / PLUGIN_NAME
    roots = [installed_root]
    cache_parent = codex_home / "plugins" / "cache" / MARKETPLACE_NAME / PLUGIN_NAME
    if check_cache and cache_parent.is_dir():
        roots.extend(sorted(p for p in cache_parent.iterdir() if p.is_dir()))
    elif check_cache:
        issues.append(f"missing-cache-dir: {cache_parent}")

    for base in roots:
        manifest_path = base / ".codex-plugin" / "plugin.json"
        if not manifest_path.is_file():
            issues.append(f"missing-manifest: {manifest_path}")
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("version") != expected_version:
            issues.append(f"version-mismatch: {manifest_path} has {manifest.get('version')}, expected {expected_version}")
        if manifest.get("license") != "MIT":
            issues.append(f"license-mismatch: {manifest_path} missing MIT license")
        found_skills = sorted(p.parent.name for p in (base / "skills").glob("*/SKILL.md"))
        if found_skills != expected_skills:
            issues.append(f"skills-mismatch: {base} has {found_skills}, expected {expected_skills}")
        for fpath in sorted(base.rglob("*")):
            if fpath.is_file() and fpath.suffix in (".md", ".json"):
                text = fpath.read_text(encoding="utf-8", errors="replace")
                if HOME_PATH_RE.search(text):
                    issues.append(f"hardcoded-home-path: {fpath}")
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install UnityArtVault into Codex local-marketplace without hardcoded paths")
    parser.add_argument("--vault-root", type=Path, default=_default_vault_root())
    parser.add_argument("--codex-home", type=Path, default=_default_codex_home())
    parser.add_argument("--sync-cache", action="store_true", help="Also refresh ~/.codex/plugins/cache/local-vaults/unity-art-vault/<version> and prune older versions")
    parser.add_argument("--verify", action="store_true", help="Verify installed files, versions, skills, and absence of /home/<user>/ leaks")
    parser.add_argument("--dry-run", action="store_true", help="Print planned actions without writing files")
    args = parser.parse_args(argv)

    vault_root = args.vault_root.resolve()
    codex_home = args.codex_home.resolve()
    manifest = json.loads((vault_root / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    expected_skills = sorted(p.parent.name for p in (vault_root / "skills").glob("*/SKILL.md"))

    if args.verify and args.dry_run:
        print("Dry run skipped verification write checks.")
        return 0

    if not (args.verify and not args.sync_cache and (codex_home / "local-marketplace" / "plugins" / PLUGIN_NAME / ".codex-plugin" / "plugin.json").is_file() and len(argv or []) == 1):
        installed_dir = codex_home / "local-marketplace" / "plugins" / PLUGIN_NAME
        copied = _copy_plugin_tree(vault_root, installed_dir, dry_run=args.dry_run)
        mp_path = codex_home / "local-marketplace" / ".agents" / "plugins" / "marketplace.json"
        _update_marketplace_json(mp_path, dry_run=args.dry_run)
        action = "Would install" if args.dry_run else "Installed"
        print(f"{action} {len(copied)} files to {installed_dir} (version {version})")
        if args.sync_cache:
            cache_target = _sync_plugin_cache(vault_root, codex_home, version, dry_run=args.dry_run)
            print(f"{action} cache copy at {cache_target}")

    if args.verify:
        issues = verify_install(codex_home, version, expected_skills, check_cache=args.sync_cache or (codex_home / "plugins" / "cache" / MARKETPLACE_NAME / PLUGIN_NAME).is_dir())
        if issues:
            print(f"Codex verification failed with {len(issues)} issue(s):", file=sys.stderr)
            for item in issues:
                print(f"  - {item}", file=sys.stderr)
            return 1
        print(f"Codex install verified clean: version {version}, {len(expected_skills)} skills, 0 home-path leaks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
