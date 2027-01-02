"""Portable stdlib-only installer for the UnityArtVault Codex local marketplace plugin.

Installs `.codex-plugin/plugin.json`, skill entrypoints, and their bundled resources into:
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


def _source_plugin_files(vault_root: Path) -> dict[str, Path]:
    """Only authored plugin files; never follow links or package local caches."""
    manifest_src = vault_root / ".codex-plugin" / "plugin.json"
    skills_src = vault_root / "skills"
    if not manifest_src.is_file() or manifest_src.is_symlink():
        raise FileNotFoundError(f"Missing regular Codex manifest: {manifest_src}")
    if not skills_src.is_dir() or skills_src.is_symlink():
        raise FileNotFoundError(f"Missing regular skills directory: {skills_src}")
    files = {".codex-plugin/plugin.json": manifest_src}
    for skill_dir in sorted(p for p in skills_src.iterdir() if p.is_dir() and not p.name.startswith(".")):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue
        if skill_dir.is_symlink() or skill_md.is_symlink():
            raise ValueError(f"Symlink in skill package: {skill_dir}")
        files[skill_md.relative_to(vault_root).as_posix()] = skill_md
        for folder in ("scripts", "references", "assets", "agents", "examples"):
            resource = skill_dir / folder
            if not resource.exists() and not resource.is_symlink():
                continue
            if resource.is_symlink() or not resource.is_dir():
                raise ValueError(f"Invalid skill resource directory: {resource}")
            for path in sorted(resource.rglob("*")):
                relative = path.relative_to(resource)
                if any(part.startswith(".") or part == "__pycache__" for part in relative.parts):
                    continue
                if path.is_symlink():
                    raise ValueError(f"Symlink in skill package: {path}")
                if path.is_file() and path.suffix not in (".pyc", ".pyo", ".swp", ".swo"):
                    files[path.relative_to(vault_root).as_posix()] = path
    return files


def _copy_plugin_tree(vault_root: Path, dest_dir: Path, dry_run: bool = False) -> list[str]:
    files = _source_plugin_files(vault_root)
    if not dry_run:
        if dest_dir.exists():
            shutil.rmtree(dest_dir)
        for rel, src in files.items():
            dst = dest_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    return list(files)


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


def verify_install(codex_home: Path, expected_version: str, expected_skills: list[str], check_cache: bool = False,
                   source_files: dict[str, Path] | None = None) -> list[str]:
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
        if source_files is not None:
            for rel, source in source_files.items():
                installed = base / rel
                if not installed.is_file() or installed.is_symlink():
                    issues.append(f"missing-resource: {installed}")
                elif installed.read_bytes() != source.read_bytes():
                    issues.append(f"resource-mismatch: {installed}")
        for fpath in sorted(base.rglob("*")):
            if fpath.is_file() and fpath.suffix in (".md", ".json", ".py", ".yaml", ".yml", ".sh"):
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
    effective_argv = list(sys.argv[1:] if argv is None else argv)
    args = parser.parse_args(effective_argv)

    vault_root = args.vault_root.resolve()
    codex_home = args.codex_home.resolve()
    manifest = json.loads((vault_root / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    expected_skills = sorted(p.parent.name for p in (vault_root / "skills").glob("*/SKILL.md"))

    if args.verify and args.dry_run:
        print("Dry run skipped verification write checks.")
        return 0

    if not (args.verify and not args.sync_cache and (codex_home / "local-marketplace" / "plugins" / PLUGIN_NAME / ".codex-plugin" / "plugin.json").is_file() and effective_argv == ["--verify"]):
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
        issues = verify_install(codex_home, version, expected_skills, check_cache=args.sync_cache or (codex_home / "plugins" / "cache" / MARKETPLACE_NAME / PLUGIN_NAME).is_dir(), source_files=_source_plugin_files(vault_root))
        if issues:
            print(f"Codex verification failed with {len(issues)} issue(s):", file=sys.stderr)
            for item in issues:
                print(f"  - {item}", file=sys.stderr)
            return 1
        print(f"Codex install verified clean: version {version}, {len(expected_skills)} skills, 0 home-path leaks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
