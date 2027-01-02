#!/usr/bin/env python3
"""Compare predeclared local screen cues, not whole-frame similarity. Outputs JSON only."""
import argparse
import json
import math
import random
import subprocess
import sys
from pathlib import Path
from statistics import median

from frame_probe import LINEAR, load

# Values below diagnose display-sRGB appearance, not scene radiance or a perceptual distance.
FIELDS = {"landmark": {"xy"}, "patch": {"value", "spread", "rgb", "grain1", "grain4"},
          "falloff": {"levels"}, "shadow": {"edge", "width"}}
ACTIONS = {
    "xy": "Check camera/pose and fixed anchors first, then silhouette, gap or pivot.",
    "value": "Compare the flat material, lit pass and display transform before changing exposure.",
    "spread": "Inspect the distribution of broad highlights, darks and surface curvature.",
    "rgb": "Compare a neutral control under the same light; separate albedo from grade.",
    "grain1": "Compare clean material scale and grain at 1 px; isolate AA, dithering and compression.",
    "grain4": "Compare 4 px surface detail at gameplay distance before adding a noise layer.",
    "levels": "Inspect near, mid and far light pools on the same surface; test position or fill separately.",
    "edge": "Move the caster or change key direction, then recheck contact and tip in the oblique view.",
    "width": "Test source angular size and caster-receiver distance separately from shadow filtering."
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def number(n):
    return type(n) in (float, int) and math.isfinite(n)


def coord(values, count):
    check(isinstance(values, list) and len(values) == count and
          all(number(v) and 0 <= v <= 1 for v in values), f"expected {count} coordinates in [0,1]")
    return values


def at(uv, w, h):
    x, y = coord(uv, 2)
    return round(x * (w - 1)), round(y * (h - 1))


def pixel(raw, w, x, y):
    i = 4 * (y * w + x)
    return raw[i:i+3]


def Y(rgb):
    return .2126 * LINEAR[rgb[0]] + .7152 * LINEAR[rgb[1]] + .0722 * LINEAR[rgb[2]]


def pct(seq, p):
    s = sorted(seq)
    return s[round((len(s) - 1) * p)]


def patch(frame, rect, fields):
    w, h, raw = frame
    u, v, s, t = coord(rect, 4)
    x0, y0 = at([u, v], w, h)
    x1, y1 = at([s, t], w, h)
    # Inclusive centers. At a border reverse the lag so both samples stay on this material.
    step = max([int(k[-1]) for k in fields if k.startswith("grain")] or [0])
    nx, ny = x1-x0+1, y1-y0+1
    check(min(nx,ny) >= max(3,2*step+1), "patch reversed or too small for selected grain lag")
    points = range(nx*ny)
    if len(points) > 1024:
        points = random.Random(17).sample(points, 1024)
    colors, ys = [], []
    grain = {k: [] for k in fields if k.startswith("grain")}
    for i in points:
        x, y = x0+i%nx, y0+i//nx
        c = pixel(raw,w,x,y)
        val = Y(c)
        colors.append(c)
        ys.append(val)
        for key, values in grain.items():
            d = int(key[-1])
            u, v = (x+d if x+d <= x1 else x-d), (y+d if y+d <= y1 else y-d)
            values.append((abs(val-Y(pixel(raw,w,u,y))) + abs(val-Y(pixel(raw,w,x,v)))) / 2)
    out = {"value": median(ys), "spread": pct(ys,.9)-pct(ys,.1),
           "rgb": [median(k) for k in zip(*colors)]}
    out.update({k: pct(v, .75) for k, v in grain.items()})
    return out


def spot(frame, x, y):
    w, h, raw = frame
    check(1 <= x < w-1 and 1 <= y < h-1, "3x3 sampling window exceeds the image")
    return median(Y(pixel(raw,w,x+dx,y+dy)) for dx in (-1,0,1) for dy in (-1,0,1))


def profile(frame, p):
    w, h, _ = frame
    anchors = p["points"]
    check(isinstance(anchors, list), "points must be a list")
    xy = [at(a,w,h) for a in anchors]
    check(len(set(xy)) == len(xy), "sampling points coincide at this resolution")
    if p["kind"] == "falloff":
        check(3 <= len(xy) <= 8, "give 3-8 ordered points on one receiving material")
        vals = [spot(frame,x,y) for x,y in xy]
        if vals[0] < .02:
            return {}, "near anchor too dark to normalize; choose a different surface"
        return {"levels": [v/vals[0] for v in vals[1:]]}, None
    check(len(xy) == 2, "shadow requires dark and lit endpoints")
    (x,y), (u,v) = xy
    length = max(abs(u-x), abs(v-y))
    check(length >= 20, "shadow transect should span at least 20 pixels")
    vals = [spot(frame,round(x+(u-x)*i/length),round(y+(v-y)*i/length)) for i in range(length+1)]
    count = max(2, len(vals)//10)
    low, high = median(vals[:count]), median(vals[-count:])
    if high-low < .04:
        return {}, "missing dark-to-lit contrast or reversed endpoints"
    curve = [(a-low)/(high-low) for a in vals]
    crossings = []
    for threshold in (.2,.5,.8):
        up = [i for i in range(1,len(curve)) if curve[i-1] < threshold <= curve[i]]
        if len(up) != 1 or curve[0] >= threshold or curve[-1] < threshold:
            return {}, "ambiguous/non-single shadow edge; choose a clean transect or mark manually"
        i = up[0]
        crossings.append((i-1+(threshold-curve[i-1])/(curve[i]-curve[i-1])) / length)
    return {"edge": crossings[1], "width": crossings[2]-crossings[0]}, None


def analyze(ref, candidate, spec, observed):
    check(ref[:2] == candidate[:2], "dimensions differ; do not resize to fake camera agreement")
    check(isinstance(spec,dict) and spec.get("version") == 1, "expected shot contract version 1")
    check(isinstance(spec.get("capture"),str) and spec["capture"].strip(), "state capture assumptions")
    check(isinstance(observed,dict), "observations must map landmark names to normalized points or null")
    probes = spec.get("probes")
    check(isinstance(probes,list) and 0 < len(probes) <= 64, "expected 1-64 probes")
    names, landmarks, rows, unknown = set(), set(), [], []
    for p in probes:
        check(isinstance(p,dict), "expected a probe object")
        name, kind, tol = p["name"], p["kind"], p["tolerance"]
        check(isinstance(name,str) and name.strip() and name not in names, "duplicate/empty name")
        names.add(name)
        check(kind in FIELDS and isinstance(tol,dict) and tol and tol.keys() <= FIELDS[kind]
              and all(number(t) and t > 0 for t in tol.values()), f"{name}: invalid metric or tolerance")
        if kind == "landmark":
            landmarks.add(name)
            a = {"xy": coord(p["xy"],2)}
            if observed.get(name) is None:
                unknown.append({"name":name,"reason":"render landmark not observed; inspect an alternate view"})
                continue
            b = {"xy": coord(observed[name],2)}
        elif kind == "patch":
            a,b = [patch(im,p["rect"],tol) for im in (ref,candidate)]
        else:
            (a,err_a),(b,err_b) = [profile(im,p) for im in (ref,candidate)]
            if err_a or err_b:
                unknown.append({"name":name,"reference":err_a,"render":err_b})
                continue
        for key, margin in tol.items():
            av, bv = a[key], b[key]
            dif = [v-u for u,v in zip(av,bv)] if isinstance(av,list) else [bv-av]
            ratio = max(abs(x) for x in dif) / margin
            rows.append((ratio,{"name":name,"metric":key,"ref":av,"render":bv,
                         "delta":dif if isinstance(av,list) else dif[0],"tolerance":margin,
                         "error_in_tolerances":round(ratio,4),"outside":ratio>1,
                         "inspect":ACTIONS[key]}))
    check(observed.keys() <= landmarks, "unknown or mistyped render landmark")
    return {"capture":spec["capture"],"size_px":list(ref[:2]),"unmeasurable":unknown,
            "deltas":[r for _,r in sorted(rows,key=lambda it:(-it[0],it[1]["name"],it[1]["metric"]))]}


def read_json(path):
    check(path.is_file() and path.stat().st_size <= 256*1024,"expected local JSON under 256 KiB")
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for k in ("reference","render","contract","observed"):
        parser.add_argument(k,type=Path)
    args = parser.parse_args()
    try:
        report = analyze(load(args.reference),load(args.render),read_json(args.contract),read_json(args.observed))
        print(json.dumps(report,indent=2,allow_nan=False))
    except (OSError,ValueError,TypeError,KeyError,OverflowError,subprocess.TimeoutExpired) as e:
        print(f"shot_delta: {e}",file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
