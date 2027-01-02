"""Read-only, contract-based check for evaluated static Blender meshes."""
import argparse
from collections import Counter
import json
from math import isfinite
from pathlib import Path
import sys
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def num(x, label, lo=0.0):
    if type(x) not in (int, float) or not isfinite(x) or x < lo:
        raise ValueError(f"{label} must be a finite number >= {lo}")
    return x


def vec(x, label, positive=False):
    if not isinstance(x, list) or len(x) != 3:
        raise ValueError(f"{label} must have three numbers")
    return Vector([num(n, label, 0.0 if positive else -float("inf")) for n in x])


def known(d, allowed, label):
    if not isinstance(d, dict) or set(d) - set(allowed):
        raise ValueError(f"{label}: unknown keys or not an object")
    return d


def measure(scene, spec):
    known(spec, ("objects", "meters_per_unit"), "contract")
    targets = spec.get("objects")
    if not isinstance(targets, dict) or not targets:
        raise ValueError("objects must be a non-empty name-to-contract map")
    meters = num(spec.get("meters_per_unit", scene.unit_settings.scale_length), "meters_per_unit")
    if meters <= 0:
        raise ValueError("meters_per_unit must be positive")
    graph = bpy.context.evaluated_depsgraph_get()
    rows, failures = {}, []
    for name, cfg in targets.items():
        known(cfg, ("size_m","tol_m","max_tris","closed","uv","probes"), name)
        if "tol_m" in cfg and "size_m" not in cfg:
            raise ValueError("tol_m needs size_m")
        if "size_m" in cfg and "tol_m" not in cfg:
            raise ValueError("size_m needs explicit tol_m")
        if "closed" in cfg and type(cfg["closed"]) is not bool:
            raise ValueError("closed must be true or false")
        if "max_tris" in cfg and (type(cfg["max_tris"]) is not int or cfg["max_tris"] <= 0):
            raise ValueError("max_tris must be a positive integer")
        if "uv" in cfg and (not isinstance(cfg["uv"], str) or not cfg["uv"]):
            raise ValueError("uv must name an exact UV layer")
        obj = bpy.context.view_layer.objects.get(name)
        if obj is None or obj.type != "MESH":
            failures.append(name + ": missing mesh from current view layer")
            continue
        ev = obj.evaluated_get(graph)
        mesh = ev.to_mesh(preserve_all_data_layers=True, depsgraph=graph)
        try:
            mesh.calc_loop_triangles()
            points = [(ev.matrix_world @ v.co) * meters for v in mesh.vertices]
            tris = [tuple(t.vertices) for t in mesh.loop_triangles]
            if not points or not tris:
                failures.append(name + ": empty geometry")
                continue
            if any(not all(isfinite(x) for x in p) for p in points):
                failures.append(name + ": non-finite world coordinates")
                continue
            lo, hi = [Vector([f(p[i] for p in points) for i in range(3)]) for f in (min, max)]
            size = hi-lo
            # Area threshold relative to this object's world-space diagonal.
            tiny = max(1e-30, size.length_squared * 1e-12)
            bad = sum((points[b]-points[a]).cross(points[c]-points[a]).length <= tiny
                      for a,b,c in tris)
            row = rows[name] = dict(size_m=list(size), tris=len(tris),
                                     degenerate_tris=bad, origin_m=list(ev.matrix_world.translation*meters))
            if bad:
                failures.append(f"{name}: {bad} degenerate triangle(s)")
            if "size_m" in cfg:
                delta = size - vec(cfg["size_m"], "size_m", positive=True)
                tol = num(cfg["tol_m"], "tol_m")
                if any(abs(x) > tol for x in delta):
                    failures.append(f"{name}: world-axis size outside tolerance")
            if "max_tris" in cfg and len(tris) > cfg["max_tris"]:
                failures.append(f"{name}: triangle cap exceeded")
            if cfg.get("closed", False):
                # Test oriented edge incidence on source topology, not welded UV seams.
                directed = Counter((a,b) for tri in tris for a,b in zip(tri, (tri[1],tri[2],tri[0])))
                wrong = sum(directed[(a,b)] != 1 or directed[(b,a)] != 1
                            for a,b in {tuple(sorted(e)) for e in directed})
                loose = sum(e.is_loose for e in mesh.edges)
                used = {v for tri in tris for v in tri}
                row.update(unpaired_edges=wrong, wire_edges=loose, unreferenced_vertices=len(points)-len(used))
                if wrong or loose or len(used) != len(points):
                    failures.append(f"{name}: shell topology failed")
                # An intentionally hollow solid can have reversed inner shells.
                # This does not certify outward winding, vertex fans or self-intersections.
            if "uv" in cfg:
                uv = mesh.uv_layers.get(cfg["uv"])
                if uv is None:
                    failures.append(f"{name}: missing UV layer {cfg['uv']}")
                else:
                    zero = 0
                    for tri in mesh.loop_triangles:
                        a,b,c = [uv.uv[i].vector for i in tri.loops]
                        area2 = (b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x)
                        zero += int(not isfinite(area2) or abs(area2) <= 1e-14)
                    row["collapsed_uv_tris"] = zero
                    if zero:
                        failures.append(f"{name}: {zero} collapsed UV triangle(s)")
            probes = cfg.get("probes", [])
            if not isinstance(probes, list):
                raise ValueError("probes must be a list")
            if probes:
                tree = BVHTree.FromPolygons(points, tris, all_triangles=True)
                row["probes_m"] = []
                for p in probes:
                    known(p, ("name","world_m","min_m","max_m"), "probe")
                    if not isinstance(p.get("name"), str) or not p["name"]:
                        raise ValueError("each probe needs a name")
                    if not ({"min_m", "max_m"} & p.keys()):
                        raise ValueError("probe needs at least one distance bound")
                    lower = num(p.get("min_m",0),"min_m")
                    upper = num(p["max_m"],"max_m") if "max_m" in p else float("inf")
                    if lower > upper:
                        raise ValueError("min_m exceeds max_m")
                    d = tree.find_nearest(vec(p["world_m"], "world_m"))[3]
                    row["probes_m"].append({"name":p["name"], "distance":d})
                    if d is None or not lower <= d <= upper:
                        failures.append(f"{name}: surface distance failed at {p['name']}")
        finally:
            ev.to_mesh_clear()
    return dict(pass_contract=not failures, blender=bpy.app.version_string, frame=scene.frame_current,
                meters_per_unit=meters, objects=rows, failures=failures)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    if "--" not in sys.argv:
        parser.error("put -- contract.json after the script path")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    report = measure(bpy.context.scene, json.loads(args.contract.read_text(encoding="utf-8")))
    print("VAULT_MESH_CONTRACT " + json.dumps(report, sort_keys=True, allow_nan=False), flush=True)
    if not report["pass_contract"]:
        raise RuntimeError("mesh failed its contract; see VAULT_MESH_CONTRACT")


if __name__ == "__main__":
    main()
