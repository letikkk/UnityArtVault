#!/usr/bin/env python3
"""Read a display-sRGB beauty PNG plus visible/isolated mattes; never modify captures."""
import argparse
import json
import math
from pathlib import Path
import struct
import subprocess
import sys

MAX_PIXELS = 4096 * 2160
MAX_BYTES = 48 * 1024 * 1024
PNG = b"\x89PNG\r\n\x1a\n"
LINEAR = tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
               for v in (i / 255 for i in range(256)))


def load(path):
    if not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ValueError(f"{path.name}: expected a local PNG under 48 MiB")
    with path.open("rb") as f:
        data = f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES or len(data) < 33 or not data.startswith(PNG) or data[12:16] != b"IHDR":
        raise ValueError(f"{path.name}: invalid PNG")
    w, h, depth, kind = struct.unpack(">IIBB", data[16:26])
    if not w or not h or w * h > MAX_PIXELS or depth != 8 or kind not in (0, 2, 4, 6):
        raise ValueError(f"{path.name}: use an 8-bit RGB/grayscale PNG up to 4096x2160 pixels in area")
    cmd = ["ffmpeg", "-v", "error", "-f", "image2pipe", "-c:v", "png", "-i", "pipe:0",
           "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgba", "pipe:1"]
    run = subprocess.run(cmd, input=data, capture_output=True, timeout=30)
    raw = run.stdout
    if run.returncode or len(raw) != w * h * 4 or any(a != 255 for a in raw[3::4]):
        raise ValueError(f"{path.name}: decode failed or non-opaque alpha; composite beauty / export opaque mattes")
    return w, h, raw


def mask(raw):
    a = raw[0::4]
    if a != raw[1::4] or a != raw[2::4]:
        raise ValueError("matte must be grayscale: target white, everything else black")
    return a.translate(bytes([0] * 128 + [1] * 128))


def quantile(hist, n, p):
    if n == 0:
        return None
    goal = max(1, math.ceil(n * p))
    accum = 0
    for i, count in enumerate(hist):
        accum += count
        if accum >= goal:
            return round(i / 1000, 3)


def measure(w, h, rgb, visible, solo):
    n = w * h
    if not (len(rgb) == n * 4 and len(visible) == len(solo) == n):
        raise ValueError("dimensions do not match")
    total, seen = sum(solo), sum(visible)
    if not total:
        raise ValueError("empty isolated matte: wrong ID or entirely outside this camera")
    if any(v and not s for v, s in zip(visible, solo)):
        raise ValueError("visible matte extends outside isolated matte: check camera, animation and mask rendering")
    edges = [0] * 1001
    count, touches_border = 0, False

    def y(i):
        j = i * 4
        return .2126 * LINEAR[rgb[j]] + .7152 * LINEAR[rgb[j+1]] + .0722 * LINEAR[rgb[j+2]]

    for i, v in enumerate(visible):
        if not v:
            continue
        x, row = i % w, i // w
        if x == 0 or x == w-1 or row == 0 or row == h-1:
            touches_border = True
        yi = None
        for inside, j in ((x > 0, i-1), (x+1 < w, i+1), (row > 0, i-w), (row+1 < h, i+w)):
            if inside and not visible[j]:
                if yi is None:
                    yi = y(i)
                edges[round(abs(yi - y(j)) * 1000)] += 1
                count += 1
    return {"size_px": [w, h], "isolated_px": total, "visible_px": seen,
            "visible_fraction": round(seen/total, 5), "visible_frame_fraction": round(seen/n, 6),
            "visible_touches_frame": touches_border, "boundary_pairs": count,
            "abs_linear_edge_delta_p10": quantile(edges, count, .10),
            "abs_linear_edge_delta_median": quantile(edges, count, .50)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("beauty", "visible", "isolated"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        # Decode sequentially; release temporary RGBA buffers for the mattes.
        w, h, rgb = load(args.beauty)
        planes = []
        for path in (args.visible, args.isolated):
            mw, mh, raw = load(path)
            if (mw, mh) != (w, h):
                raise ValueError("PNG dimensions differ; recapture, do not resize masks")
            planes.append(mask(raw))
            del raw
        print(json.dumps(measure(w, h, rgb, *planes), indent=2))
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        print(f"frame_probe: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
