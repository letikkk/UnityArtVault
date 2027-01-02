"""Create an original editable static prop and contract in a NEW output folder."""
import argparse
import json
from math import pi
from pathlib import Path
import sys
import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from ring_form import ring_form


def make_material(name, rgb, roughness, metallic):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    node = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    for slot, val in (("Base Color", (*rgb, 1)), ("Roughness", roughness), ("Metallic", metallic)):
        node.inputs[slot].default_value = val
    return mat


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="directory that does not already exist")
    parser.add_argument("--sides", type=int, default=32, choices=range(8, 129), metavar="8..128")
    if "--" not in sys.argv:
        parser.error("put -- NEW_OUTPUT_DIRECTORY after script path")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError("run in a factory-startup headless session with no loaded .blend")
    dst = args.out.expanduser().resolve()
    dst.mkdir(exist_ok=False)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    group = bpy.data.collections.new("Mug")
    scene.collection.children.link(group)
    enamel = make_material("Green enamel", (.037, .175, .13), .32, .18)
    edge = make_material("Satin brass", (.46, .22, .07), .32, .65)
    fiber = make_material("Red fiber", (.25, .054, .03), .48, .05)

    def form(name, profile, mat):
        part = ring_form(name, [(z, 0, 0, r, r) for z,r in profile], args.sides, group)
        part.data.materials.append(mat)
        return part

    form("Body", [(0,.068),(.004,.076),(.014,.081),(.035,.083),(.156,.092),
                  (.181,.092),(.211,.085),(.226,.068),(.230,.063),(.245,.063)], enamel)
    form("Foot", [(.001,.069),(.004,.0767),(.010,.080),(.013,.081)], edge)
    form("Collar", [(.234,.0631),(.236,.066),(.244,.066),(.246,.063)], edge)
    lid = form("Lid", [(.246,.061),(.249,.067),(.254,.068),(.261,.065),(.267,.055)], fiber)
    bevel = lid.modifiers.new("Lid edge highlight", "BEVEL")
    bevel.width, bevel.segments, bevel.limit_method, bevel.angle_limit = .0007, 2, "ANGLE", .25
    for name,x,z in (("TopSeat",.083,.197),("BottomSeat",.078,.069)):
        part = form(name, [(0,.013),(.003,.014),(.009,.0125),(.016,.0095)], edge)
        part.location, part.rotation_euler[1] = (x,0,z), pi/2

    # Keep the original curve editable in the .blend. The GLB exporter tessellates it.
    cu = bpy.data.curves.new("Ear path","CURVE")
    cu.dimensions, cu.resolution_u, cu.bevel_depth, cu.bevel_resolution = "3D", 16, .008, 3
    cu.use_fill_caps = True
    curve = cu.splines.new("BEZIER")
    curve.bezier_points.add(4)
    for p,co in zip(curve.bezier_points,
                    [( .083,0,.197),(.134,0,.185),(.147,0,.135),(.134,0,.091),(.077,0,.069)]):
        p.co = co
        p.handle_left_type = p.handle_right_type = "AUTO"
    obj = bpy.data.objects.new("Handle",cu)
    group.objects.link(obj)
    cu.materials.append(fiber)
    bpy.context.view_layer.update()
    # With non-quarter-divisible samples, cardinal extrema can lie between vertices.
    # This fixed size gate assumes the even cardinal-aligned default; use a chord bound otherwise.
    from math import cos
    tolerance = max(.0005, 2*.092*(1-cos(pi/args.sides)) + .00001)
    spec = {"objects":{"Body":{"size_m":[.184,.184,.245],"tol_m":tolerance,
            "max_tris":20*args.sides, "closed":True, "uv":"UV0",
            "probes":[{"name":"rim seat","world_m":[.063,0,.242],"max_m":.0005}]}}}
    (dst/"body.contract.json").write_text(json.dumps(spec, indent=2)+"\n", encoding="utf-8")
    bpy.ops.wm.save_as_mainfile(filepath=str(dst/"mug.blend"))
    bpy.ops.export_scene.gltf(filepath=str(dst/"mug.glb"), export_format="GLB", export_apply=True)
    print("MUG_CREATED", dst)


if __name__ == "__main__":
    main()
