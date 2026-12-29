"""Generate INDEX_SLIM.md and validate UnityArtVault integrity.

Checks:
  - YAML frontmatter keys (title, tags, status) on native content notes
  - TL;DR markers on native content notes
  - Forbidden Unicode dashes (U+2012..U+2015, U+2212) in authored .md, .json, and .py files
  - Broken Obsidian wikilinks [[Target]] across native notes, INDEX_SLIM.md, skills, agents, and rules
  - Root hub doc count parity when root hub files exist
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vault as v  # noqa: E402

UNICODE_DASHES = ("\u2012", "\u2013", "\u2014", "\u2015", "\u2212")
ROOT_EXEMPT_TLDR = {"000 Home.md", "INDEX_SLIM.md", "SYMPTOMS.md", "README.md", "AGENTS.md", "THIRD_PARTY_NOTICES.md"}
SKIP_ROOT_DIRS = {"_upstream"}
SKIP_ANY_DIRS = {"__pycache__"}


def _iter_authored_files(vault_root: Path) -> list[Path]:
    out: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(vault_root):
        cur = Path(dirpath)
        rel = cur.relative_to(vault_root)
        dirnames[:] = sorted(
            d for d in dirnames
            if not d.startswith(".")
            and d not in SKIP_ANY_DIRS
            and not (rel == Path(".") and d in SKIP_ROOT_DIRS)
        )
        for fname in sorted(filenames):
            if fname.endswith((".md", ".json", ".py")):
                out.append(cur / fname)
    return out


def _iter_extra_wikilink_files(vault_root: Path) -> list[Path]:
    out: list[Path] = []
    index_slim = vault_root / "INDEX_SLIM.md"
    if index_slim.is_file():
        out.append(index_slim)
    skills_dir = vault_root / "skills"
    if skills_dir.is_dir():
        out.extend(sorted(skills_dir.glob("*/SKILL.md")))
    agents_dir = vault_root / "agents"
    if agents_dir.is_dir():
        out.extend(sorted(agents_dir.glob("*.md")))
    rules_agents = vault_root / "rules" / "AGENTS.md"
    if rules_agents.is_file():
        out.append(rules_agents)
    playbooks_dir = vault_root / "playbooks"
    if playbooks_dir.is_dir():
        out.extend(sorted(playbooks_dir.glob("*.md")))
    return out


def _check_wikilinks(path: Path, vault_root: Path, known_titles: set[str], issues: list[str]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = str(path.relative_to(vault_root))
    no_fence = re.sub(r"```.*?```", "", text, flags=re.S)
    no_inline = re.sub(r"`[^`\n]+`", "", no_fence)
    for link in re.findall(r"\[\[([^\]|#]+)", no_inline):
        target = link.strip().lower()
        if target and target not in known_titles:
            issues.append(f"broken-wikilink: {rel} -> [[{link.strip()}]]")


def _check_root_counts(vault_root: Path, note_paths: list[Path], issues: list[str]) -> None:
    actual_native = len([p for p in note_paths if p.name not in v.SKIP_NATIVE_ROOT_FILES])
    pillar_notes = [
        p for p in note_paths
        if p.parent != vault_root and re.match(r"^\d{2}\s", p.parent.name)
    ]
    actual_pillars = len({p.parent.name for p in pillar_notes})
    actual_guides = len(pillar_notes)
    skills_dir = vault_root / "skills"
    actual_skills = len(list(skills_dir.glob("*/SKILL.md"))) if skills_dir.is_dir() else None

    home_path = vault_root / "000 Home.md"
    if home_path.is_file():
        home_text = home_path.read_text(encoding="utf-8", errors="replace")
        for expected in (
            f"({actual_guides} Guides across {actual_pillars} Pillars)",
            f"{actual_native} searchable native notes",
        ):
            if expected not in home_text:
                issues.append(f"count-mismatch: 000 Home.md missing '{expected}'")

    plugin_path = vault_root / "plugin.json"
    if plugin_path.is_file():
        plugin_text = plugin_path.read_text(encoding="utf-8", errors="replace")
        for expected in (
            f"{actual_guides} curated guides across {actual_pillars} pillars",
            f"{actual_native} searchable native notes",
        ):
            if expected not in plugin_text:
                issues.append(f"count-mismatch: plugin.json missing '{expected}'")
        if '"license": "MIT"' not in plugin_text:
            issues.append("license-missing: plugin.json missing '\"license\": \"MIT\"'")

    codex_manifest_path = vault_root / ".codex-plugin" / "plugin.json"
    if codex_manifest_path.is_file():
        cm_text = codex_manifest_path.read_text(encoding="utf-8", errors="replace")
        for dash in UNICODE_DASHES:
            if dash in cm_text:
                issues.append(f"unicode-dash: .codex-plugin/plugin.json contains U+{ord(dash):04X}")
                break
        if re.search(r"/home/[A-Za-z0-9._-]+/", cm_text):
            issues.append("hardcoded-home-path: .codex-plugin/plugin.json")
        for expected in (
            f"{actual_guides} curated guides across {actual_pillars} pillars",
            f"{actual_native} searchable native notes",
        ):
            if expected not in cm_text:
                issues.append(f"count-mismatch: .codex-plugin/plugin.json missing '{expected}'")
        if '"license": "MIT"' not in cm_text:
            issues.append("license-missing: .codex-plugin/plugin.json missing '\"license\": \"MIT\"'")

    readme_path = vault_root / "README.md"
    if readme_path.is_file():
        readme_text = readme_path.read_text(encoding="utf-8", errors="replace")
        expected_items = [f"{actual_guides} guides across {actual_pillars} pillars"]
        if actual_skills:
            expected_items.append(f"{actual_skills} focused skills")
        for expected in expected_items:
            if expected not in readme_text:
                issues.append(f"count-mismatch: README.md missing '{expected}'")


def _native_note_paths(vault_root: Path) -> list[Path]:
    out: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(vault_root):
        cur = Path(dirpath)
        rel = cur.relative_to(vault_root)
        dirnames[:] = sorted(
            d for d in dirnames
            if not d.startswith((".", "_")) and not (rel == Path(".") and d in v.SKIP_NATIVE_DIRS)
        )
        for fname in sorted(filenames):
            if fname.endswith(".md") and fname != "INDEX_SLIM.md":
                out.append(cur / fname)
    return out


def validate_vault(vault_root: Path = v.DEFAULT_VAULT_ROOT) -> list[str]:
    issues: list[str] = []
    note_paths = _native_note_paths(vault_root)
    known_titles = {p.stem.lower() for p in note_paths}
    known_titles.add("index_slim")

    for path in _iter_authored_files(vault_root):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(vault_root))
        for dash in UNICODE_DASHES:
            if dash in text:
                issues.append(f"unicode-dash: {rel} contains U+{ord(dash):04X}")
                break

    for path in note_paths:
        rel = str(path.relative_to(vault_root))
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.name not in {"README.md", "AGENTS.md", "THIRD_PARTY_NOTICES.md"}:
            meta, body = v.parse_frontmatter(text)
            if not meta.get("title"):
                issues.append(f"missing-frontmatter-title: {rel}")
            if not meta.get("tags"):
                issues.append(f"missing-frontmatter-tags: {rel}")
            if not meta.get("status"):
                issues.append(f"missing-frontmatter-status: {rel}")
            if path.name not in ROOT_EXEMPT_TLDR:
                tldr, _ = v.extract_tldr(body)
                if not tldr:
                    issues.append(f"missing-tldr: {rel}")
        # Ignore code spans and fenced code blocks when checking wikilinks.
        _check_wikilinks(path, vault_root, known_titles, issues)

    for path in _iter_extra_wikilink_files(vault_root):
        _check_wikilinks(path, vault_root, known_titles, issues)

    _check_root_counts(vault_root, note_paths, issues)
    if (vault_root / "plugin.json").is_file() and not (vault_root / "LICENSE").is_file():
        issues.append("missing-license: LICENSE file required at repo root")

    return issues


def generate_index_slim(vault_root: Path = v.DEFAULT_VAULT_ROOT) -> str:
    idx = v.build_search_index(
        vault_root=vault_root,
        unity_refs_root=None,
        lihfolk_root=None,
        include_lihfolk=False,
    )
    by_folder: dict[str, list[dict]] = {}
    for doc in idx["docs"]:
        if doc["source"] != "native":
            continue
        folder = str(Path(doc["rel"]).parent)
        folder = "(Root)" if folder == "." else folder
        by_folder.setdefault(folder, []).append(doc)

    lines = [
        "---",
        "title: INDEX_SLIM",
        "tags: [index, auto-generated]",
        "status: verified",
        "---",
        "",
        "# INDEX_SLIM",
        "",
        f"Auto-generated index of {sum(len(x) for x in by_folder.values())} native notes in UnityArtVault.",
        "",
    ]
    for folder in sorted(by_folder):
        lines.append(f"## {folder}")
        for doc in sorted(by_folder[folder], key=lambda d: d["title"]):
            tldr_summary = " / ".join(doc["tldr"][:2]) if doc["tldr"] else ""
            stem = doc.get("stem") or Path(doc["rel"]).stem
            link = f"[[{stem}|{doc['title']}]]" if stem.lower() != doc["title"].lower() else f"[[{doc['title']}]]"
            lines.append(f"- {link} (`{doc['rel']}`): {tldr_summary}")
        lines.append("")

    content = "\n".join(lines).rstrip() + "\n"
    (vault_root / "INDEX_SLIM.md").write_text(content, encoding="utf-8")
    return content


def main() -> int:
    generate_index_slim(v.DEFAULT_VAULT_ROOT)
    issues = validate_vault(v.DEFAULT_VAULT_ROOT)
    if issues:
        print(f"Validation found {len(issues)} issue(s):")
        for item in issues:
            print(f"  - {item}")
        return 1
    print("INDEX_SLIM.md rebuilt and vault validation passed with 0 issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
