"""Recall project-private procedures from named Unity tests or reviewed before/after frames.

Local trusted projects only. No shell, external services, skill installation or automatic
execution of recalled text. Results concern the selected tests and tracked inputs only.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
import struct
import subprocess
import sys
import uuid
import zlib
from xml.etree import ElementTree as ET

from vault import tokenize


STORE = "UserSettings/UnityArtVaultFieldbook"
HEX = re.compile(r"[0-9a-f]{32}")
AUTO = ("ProjectSettings/ProjectVersion.txt", "Packages/manifest.json", "Packages/packages-lock.json")
MAX_XML = 16 * 1024 * 1024


def root_of(project):
    root = Path(project).resolve(strict=True)
    if not (root / "Assets").is_dir() or not (root / AUTO[0]).is_file():
        raise ValueError("Select the target Unity project, not the vault")
    return root


def inside(root, rel):
    # Reject POSIX, Windows and symlink escapes, including inside the private store.
    if not isinstance(rel, str) or not rel or ":" in rel or "\\" in rel or any(
        p in ("", ".", "..") for p in rel.split("/")
    ):
        raise ValueError("Expected an ordinary project-relative path")
    path = root
    for part in PurePosixPath(rel).parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Symlinks are not supported: " + rel)
    return path


def file_hash(path):
    if not path.is_file() or path.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("Input missing, not a regular file, or over 64 MiB: " + path.name)
    with path.open("rb") as f:
        h = hashlib.sha256()
        for part in iter(lambda: f.read(65536), b""):
            h.update(part)
    return h.hexdigest()


def fingerprints(root, files, extra_roots=()):
    if not 1 <= len(files) <= 32:
        raise ValueError("List 1 to 32 inputs, including the implementation and test")
    paths = {}
    for rel in set(files) | set(AUTO):
        path = inside(root, rel)
        if rel.split("/")[0] not in ("Assets", "ProjectSettings", "Packages", *extra_roots):
            raise ValueError("Input is outside allowed project source folders")
        if rel in AUTO and rel not in files and not path.exists():
            paths[rel] = None  # Appearance of a new lock file also invalidates the run.
        else:
            paths[rel] = file_hash(path)
        if rel.startswith("Assets/") and not rel.endswith(".meta"):
            meta = inside(root, rel + ".meta")
            paths[rel + ".meta"] = file_hash(meta) if meta.exists() else None
    return paths


def result_xml(path, required, mode, started):
    if not path.is_file() or not 1 <= path.stat().st_size <= MAX_XML:
        raise ValueError("Missing or oversized NUnit XML")
    data = path.read_bytes()
    if b"<!DOCTYPE" in data.upper() or b"<!ENTITY" in data.upper() or b"\x00" in data:
        raise ValueError("Expected plain UTF-8 NUnit XML")
    top = ET.fromstring(data.decode("utf-8-sig"))
    if top.tag != "test-run" or top.get("result") != "Passed":
        raise ValueError("NUnit did not report a passing run")
    start = datetime.fromisoformat((top.get("start-time") or "").replace("Z", "+00:00"))
    end = datetime.fromisoformat((top.get("end-time") or "").replace("Z", "+00:00"))
    if start.tzinfo is None or end.tzinfo is None or start.timestamp() < int(started) or end < start or end > datetime.now(timezone.utc):
        raise ValueError("Report predates this run or has invalid timestamps")
    platforms = {p.get("value") for p in top.findall("./test-suite/properties/property[@name='platform']")}
    if platforms != {mode}:
        raise ValueError("Expected Unity " + mode + " platform evidence")
    cases = list(top.iter("test-case"))
    names = [c.get("fullname") for c in cases]
    if not names or None in names or len(set(names)) != len(names) or set(names) != set(required):
        raise ValueError("Exact named cases did not run once each")
    if any(n.get("result") != "Passed" for n in list(top.iter("test-suite")) + cases):
        raise ValueError("Found non-passing test suite or case")
    if any(int(top.get(k, "-1")) != n for k, n in (
        ("total", len(names)), ("passed", len(names)), ("skipped", 0), ("failed", 0), ("inconclusive", 0)
    )):
        raise ValueError("Result counters disagree with the observed cases")
    return hashlib.sha256(data).hexdigest()


def compact(text, limit):
    if not isinstance(text, str) or not text.strip() or len(text) > limit or any(ord(c) < 32 for c in text):
        raise ValueError("Use short, single-line recipe fields")
    return text.strip()


def store_dir(root, create=False):
    p = inside(root, STORE)
    if create:
        p.mkdir(mode=0o700, parents=True, exist_ok=True)
        ignore = inside(root, STORE + "/.gitignore")
        if not ignore.exists():
            with ignore.open("x", encoding="utf-8") as f:
                f.write("*\n")
        if ignore.read_text(encoding="utf-8").strip() != "*":
            raise ValueError("Private fieldbook .gitignore must ignore all contents")
    return p


def write_json(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, sort_keys=True, indent=2)
        f.write("\n")


def read_json(path):
    if not path.is_file() or path.stat().st_size > 65536:
        raise ValueError("Invalid local receipt")
    return json.loads(path.read_text(encoding="utf-8"))


def run(a):
    root = root_of(a.project)
    editor = Path(a.editor).expanduser().resolve(strict=True)
    if not editor.is_file() or editor.name.lower() not in ("unity", "unity.exe"):
        raise ValueError("Select a trusted installed Unity Editor executable")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", a.key):
        raise ValueError("Use a short lowercase recipe key")
    if not 1 <= len(a.step) <= 4 or not 1 <= len(a.case) <= 20 or len(set(a.case)) != len(a.case):
        raise ValueError("Use 1-4 short steps and 1-20 distinct test case fullnames")
    if any(";" in name for name in a.case):
        raise ValueError("Semicolons in test names are not supported")
    cases = [compact(v, 256) for v in a.case]
    inputs = sorted(set(a.input))
    pre = fingerprints(root, inputs)
    started = datetime.now(timezone.utc)
    plan = {"schema": 1, "key": a.key, "when": compact(a.when, 160),
            "steps": [compact(s, 220) for s in a.step], "start": started.isoformat(),
            "mode": a.mode, "graphics": a.graphics, "cases": cases, "inputs": inputs, "before": pre}
    runid = uuid.uuid4().hex
    folder = store_dir(root, True) / runid
    folder.mkdir(mode=0o700)
    write_json(folder / "plan.json", plan)
    plan_hash = file_hash(folder / "plan.json")
    rel = STORE + "/" + runid
    print("evidence:", rel, flush=True)
    xml = folder / "result.xml"
    # Filters are anchored and escaped. The independent result check compares full names.
    filters = ";".join("^" + re.escape(v) + "$" for v in cases)
    cmd = [str(editor), "-batchmode", *([] if a.graphics else ["-nographics"]),
           "-projectPath", str(root), "-runTests", "-testPlatform", a.mode, "-testFilter", filters,
           "-testResults", str(xml), "-logFile", str(folder / "editor.log")]
    receipt = {"state": "UNVERIFIED", "plan": plan_hash}
    try:
        rc = subprocess.run(cmd, cwd=root, check=False, timeout=a.timeout).returncode
        receipt["exit"] = rc
        if rc:
            raise ValueError("Editor exit " + str(rc) + "; inspect this run's XML and editor.log")
        if fingerprints(root, inputs) != pre:
            raise ValueError("Tracked inputs changed during this run; rerun once stable")
        digest = result_xml(inside(root, rel + "/result.xml"), cases, a.mode, started.timestamp())
        receipt.update(state="OBSERVED", xml=digest)
    except (OSError, ValueError, ET.ParseError, subprocess.TimeoutExpired) as exc:
        receipt["reason"] = str(exc)
    write_json(folder / "receipt.json", receipt)
    print(receipt["state"], receipt.get("reason", f"{len(cases)} exact cases passed"))
    return 0 if receipt["state"] == "OBSERVED" else 1


def png_fingerprint(path):
    if path.suffix.casefold() != ".png" or not path.is_file() or not 1 <= path.stat().st_size <= 64 * 1024 * 1024:
        raise ValueError("Select two regular PNG captures under 64 MiB inside the game")
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Missing PNG signature")
    pos, size, ended = 8, None, False
    pixels = hashlib.sha256()
    payload_length = 0
    while pos + 12 <= len(data):
        length, tag = struct.unpack_from(">I4s", data, pos)
        end = pos + 8 + length
        if end + 4 > len(data):
            raise ValueError("Incomplete PNG chunk")
        if zlib.crc32(data[pos + 4:end]) != struct.unpack_from(">I", data, end)[0]:
            raise ValueError("PNG checksum mismatch")
        if size is None:
            if tag != b"IHDR" or length != 13:
                raise ValueError("Missing PNG header")
            size = struct.unpack_from(">II", data, pos + 8)
            if not all(size):
                raise ValueError("Empty frame")
        if tag in (b"IDAT", b"PLTE", b"tRNS"):
            pixels.update(data[pos + 8:end])
            if tag == b"IDAT":
                payload_length += length
        pos = end + 4
        if tag == b"IEND":
            ended = length == 0 and pos == len(data)
            break
    if not ended or not payload_length:
        raise ValueError("PNG has no complete image data")
    return size, pixels.hexdigest(), hashlib.sha256(data).hexdigest()


def compare(a):
    root = root_of(a.project)
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", a.key) or not 1 <= len(a.step) <= 4:
        raise ValueError("Use a short lowercase key and 1-4 short steps")
    captures = (a.before, a.after)
    info = [png_fingerprint(inside(root, f)) for f in captures]
    if info[0][0] != info[1][0] or info[0][1] == info[1][1]:
        raise ValueError("Require equal frame sizes and different image payloads")
    inputs = sorted(set(a.input))
    pre = fingerprints(root, inputs, ("ArtSource", "QA"))
    plan = {"schema": 1, "key": a.key, "when": compact(a.when, 160),
            "steps": [compact(s, 220) for s in a.step], "start": datetime.now(timezone.utc).isoformat(),
            "mode": "frame comparison", "inputs": inputs, "before": pre, "view": compact(a.view, 160),
            "observation": compact(a.observation, 220), "remaining": compact(a.remaining, 160),
            "decision": a.decision, "frames": [{"path": f, "hash": v[2]} for f, v in zip(captures, info)],
            "size": list(info[0][0])}
    runid = uuid.uuid4().hex
    folder = store_dir(root, True) / runid
    folder.mkdir(mode=0o700)
    write_json(folder / "plan.json", plan)
    write_json(folder / "receipt.json", {"state": "COMPARED", "plan": file_hash(folder / "plan.json")})
    print(f"Recorded observer comparison, not a visual PASS: {STORE}/{runid}")
    return 0


def tokens(text):
    return set(tokenize(text))


def recall(a):
    root = root_of(a.project)
    store = store_dir(root)
    if not store.exists():
        print("No fieldbook here; use the existing project notes.")
        return 0
    latest = {}
    for directory in store.iterdir():
        if not HEX.fullmatch(directory.name):
            continue
        rel = STORE + "/" + directory.name
        plan = read_json(inside(root, rel + "/plan.json"))
        if plan["key"] not in latest or plan["start"] > latest[plan["key"]][0]["start"]:
            latest[plan["key"]] = plan, rel
    query = tokens(a.query)
    # Use the vault's RU/EN stemmer (lamp inflections, shared stopwords). Rarer
    # matched feature words win over a generic word present in almost every recipe.
    docs = [(tokens(p["key"] + " " + p["when"]), p, r) for p, r in latest.values()]
    weights = {t: 1 + math.log((len(docs) + 1) / (1 + sum(t in d for d, _, _ in docs))) for t in query}
    matches = sorted(((sum(weights[t] for t in query & d), p["start"], p, r)
                      for d, p, r in docs), key=lambda x: (x[0], x[1]), reverse=True)
    if not matches or not matches[0][0]:
        print("No matching procedure. Try an exact keyword or use the project's status note.")
        return 0
    for count, _, p, rel in matches[:3]:
        if not count:
            break
        receipt_path = inside(root, rel + "/receipt.json")
        receipt = read_json(receipt_path) if receipt_path.exists() else {"state": "INCOMPLETE"}
        status = receipt["state"]
        if status == "COMPARED":
            try:
                intact = (file_hash(inside(root, rel + "/plan.json")) == receipt.get("plan")
                          and all(file_hash(inside(root, f["path"])) == f["hash"] for f in p["frames"])
                          and fingerprints(root, p["inputs"], ("ArtSource", "QA")) == p["before"])
            except (OSError, ValueError):
                intact = False
            status = "OBSERVER COMPARISON / FILES MATCH" if intact else "STALE / RECHECK REQUIRED"
        elif status == "OBSERVED":
            try:
                xml = inside(root, rel + "/result.xml")
                intact = (file_hash(inside(root, rel + "/plan.json")) == receipt.get("plan")
                          and file_hash(xml) == receipt["xml"] and fingerprints(root, p["inputs"]) == p["before"])
            except (OSError, ValueError):
                intact = False
            status = "PRIOR PASS / TRACKED INPUTS MATCH" if intact else "STALE / RECHECK REQUIRED"
        print(f"{status} | {p['key']} | {p['start']} | {p['mode']}")
        print("  Trigger:", p["when"])
        if status.startswith("OBSERVER"):
            print("  Observer decision:", p["decision"], "|", p["observation"])
            print("  View:", p["view"], "| Outstanding:", p["remaining"])
            print("  Before -> after:", " -> ".join(f["path"] for f in p["frames"]))
        if status.startswith(("PRIOR PASS", "OBSERVER")):
            for step in p["steps"]:
                print("  Tried (do not repeat):" if p.get("decision") == "reject" else "  -", step)
        else:
            print("  Recheck this run and its inputs before reusing the procedure.")
        if "cases" in p:
            cases = p["cases"]
            print("  Cases:", ", ".join(cases[:3]), f"(+{len(cases)-3} more)" if len(cases) > 3 else "")
        print("  Evidence:", rel)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    r = sub.add_parser("run", help="Run selected named tests in an authorized trusted local Unity project")
    for flag in ("project", "editor", "key", "when"):
        r.add_argument("--" + flag, required=True)
    for flag in ("step", "case", "input"):
        r.add_argument("--" + flag, action="append", required=True)
    r.add_argument("--mode", choices=("EditMode", "PlayMode"), required=True)
    r.add_argument("--graphics", action="store_true", help="Omit -nographics (not proof of visual quality)")
    r.add_argument("--timeout", type=int, default=600)
    c = sub.add_parser("compare", help="Remember a reviewed pair of equal-sized PNGs; not a visual score")
    for flag in ("project", "key", "when", "before", "after", "view", "observation", "remaining"):
        c.add_argument("--" + flag, required=True)
    for flag in ("step", "input"):
        c.add_argument("--" + flag, action="append", required=True)
    c.add_argument("--decision", choices=("keep", "reject"), required=True)
    q = sub.add_parser("recall", help="Read at most three matches; never runs commands or writes")
    q.add_argument("--project", required=True)
    q.add_argument("query")
    a = parser.parse_args()
    try:
        if a.action == "run" and not 5 <= a.timeout <= 3600:
            raise ValueError("Timeout range is 5-3600 seconds")
        return {"run": run, "compare": compare, "recall": recall}[a.action](a)
    except (KeyError, TypeError, OSError, ValueError) as exc:
        print("fieldbook:", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
