"""Exercise the bundled original card in a new Unity project; never opens an existing project."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--editor", required=True, type=Path, help="Local Unity 6000.6.12f1 executable (tested release).")
    args = parser.parse_args()
    editor = args.editor.expanduser().resolve()
    if not editor.is_file():
        parser.error("Pass a local Unity Editor executable.")
    assets = Path(__file__).resolve().parents[1] / "assets"
    with tempfile.TemporaryDirectory(prefix="vault-card-check-") as work:
        root = Path(work)
        for directory in ("Assets/Resources", "Assets/Editor", "ProjectSettings", "Packages"):
            (root / directory).mkdir(parents=True, exist_ok=True)
        (root / "ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: 6000.6.12f1\n", encoding="utf-8")
        (root / "Packages/manifest.json").write_text('{"dependencies":{}}\n', encoding="utf-8")
        (root / "Assets/Resources/CardTheme.tss").write_text('@import url("unity-theme://default");\nVisualElement {}\n', encoding="utf-8")
        for src, dst in (("FerrySignalCard.cs.txt", "Assets/FerrySignalCard.cs"),
                         ("qa/FieldCardSetup.cs.txt", "Assets/Editor/FieldCardSetup.cs"),
                         ("qa/FieldCardSmoke.cs.txt", "Assets/FieldCardSmoke.cs")):
            shutil.copyfile(assets / src, root / dst)
        log = root / "qa.log"
        try:
            run = subprocess.run([str(editor), "-batchmode", "-nographics", "-noUpm", "-projectPath",
                                  str(root), "-executeMethod", "FieldCardSetup.Begin", "-logFile", str(log)],
                                 timeout=180, check=False)
        except (OSError, subprocess.TimeoutExpired) as error:
            print(f"Unity could not finish: {error}", file=sys.stderr)
            return 2
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines() if log.exists() else []
        results = [s for s in lines if s.startswith("CARD_") or "error CS" in s]
        for s in results:
            print(s)
        passed = sum(s.startswith("CARD_PASS ") for s in results)
        completed = any(s.startswith("CARD_COMPLETE ") and "playing=True" in s for s in results)
        return 0 if run.returncode == 0 and passed == 13 and completed else 1


if __name__ == "__main__":
    raise SystemExit(main())
