"""Read-only review of explicit local USS decorations. Counts source rules, never pixels."""
import argparse
import collections
import json
from pathlib import Path
import re

BLOCK = re.compile(r"([^{};]+)\{([^{}]*)\}")
HEX = re.compile(r"#([0-9a-f]{8}|[0-9a-f]{6}|[0-9a-f]{4}|[0-9a-f]{3})\b", re.I)
FUNCTION = re.compile(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*([\d.]+))?\s*\)", re.I)


def colors(value):
    for match in HEX.finditer(value):
        digits = match[1]
        if len(digits) in (3, 4):
            digits = "".join(c * 2 for c in digits)
        if len(digits) == 8 and digits[-2:] == "00":
            continue
        yield tuple(bytes.fromhex(digits[:6]))
    for match in FUNCTION.finditer(value):
        if match[4] and not match[4].strip("0."):
            continue
        yield tuple(map(int, match.groups()[:3]))


def audit(source):
    cleaned = re.sub(r"/\*.*?\*/", lambda m: "\n" * m[0].count("\n"), source, flags=re.S)
    matches = []
    counts = collections.Counter()
    total = 0
    for m in BLOCK.finditer(cleaned):
        total += 1
        props = {}
        for declaration in m[2].split(";"):
            key, sep, value = declaration.partition(":")
            if sep:
                props[key.strip().lower()] = value.strip().lower()
        signals = set()
        for key, value in props.items():
            if value in ("none", "initial", "transparent", "unset"):
                continue
            if key in ("background", "background-color", "background-image"):
                if not ((HEX.fullmatch(value) or FUNCTION.fullmatch(value)) and not list(colors(value))):
                    signals.add("surface")
            if "gradient(" in value:
                signals.add("gradient")
            if re.fullmatch(r"border(?:-(?:top|right|bottom|left))?-width|outline-width|-unity-text-outline-width", key):
                if not re.fullmatch(r"0+(?:\.0+)?(?:px|%)?", value):
                    signals.add("edge")
            if "color" in key or key.startswith("--") or key == "background":
                for r, g, b in colors(value):
                    if r >= 80 and r >= g >= r * 0.58 and g - b >= 12:
                        signals.add("warm-swatch")
        if signals:
            counts.update(signals)
            start = m.start(1) + len(m[1]) - len(m[1].lstrip())
            matches.append(dict(line=cleaned.count("\n", 0, start) + 1,
                                selector=m[1].strip(), signals=sorted(signals)))
    return dict(rules=total, counts=dict(counts), matches=matches)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    for path in args.files:
        if path.suffix.lower() != ".uss" or not path.is_file():
            parser.error(f"Expected a USS file: {path}")
        print(json.dumps({"path": str(path), **audit(path.read_text(encoding="utf-8-sig"))},
                         ensure_ascii=False, sort_keys=True))
