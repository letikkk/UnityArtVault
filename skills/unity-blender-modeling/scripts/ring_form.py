"""Original editable profile loft for Blender. No operators or scene resets."""
from math import cos, sin, tau, hypot, isfinite
import bpy


def ring_form(name, sections, sides, collection, *, smooth_sides=True, phase=0.0):
    """Build a capped object along local +Z, in Blender units.

    Sections are (z, cx, cy, radius_x, radius_y) from bottom to top.
    No overlapping rings, zero-radius poles, forked limbs or drilled bores.
    Returns a linked object; no changes to mode, selection, units or materials.
    """
    rings = [tuple(float(n) for n in row) for row in sections]
    if not isinstance(sides, int) or not 3 <= sides <= 1024:
        raise ValueError("sides must be an integer in [3, 1024]")
    if len(rings) < 2 or any(len(r) != 5 or not all(map(isfinite, r))
                             or min(r[3:]) <= 0 for r in rings):
        raise ValueError("need at least two finite sections with positive radii")
    if any(b[0] <= a[0] for a, b in zip(rings, rings[1:])):
        raise ValueError("z values must increase strictly")
    if not isfinite(phase):
        raise ValueError("phase must be finite")
    if name in bpy.data.objects:
        raise ValueError("object already exists: " + name)
    circle = [(cos(phase + tau*i/sides), sin(phase + tau*i/sides)) for i in range(sides)]
    verts = [(cx+rx*x, cy+ry*y, z) for z, cx, cy, rx, ry in rings for x, y in circle]
    # Use profile distance, not just ring index, for V spacing.
    distance = [0.0]
    for a, b in zip(rings, rings[1:]):
        distance.append(distance[-1] + hypot(*(y-x for x,y in zip(a,b))))
    faces, uvs = [], []
    for j in range(len(rings)-1):
        for i in range(sides):
            k = (i+1) % sides
            faces.append((j*sides+i, j*sides+k, (j+1)*sides+k, (j+1)*sides+i))
            u0, u1 = .01 + .98*i/sides, .01 + .98*(i+1)/sides
            v0, v1 = [.01 + .64*distance[t]/distance[-1] for t in (j, j+1)]
            uvs.append(((u0,v0),(u1,v0),(u1,v1),(u0,v1)))
    for j, ids, center in ((0, list(reversed(range(sides))), .25),
                            (len(rings)-1, list(range(sides)), .75)):
        faces.append(tuple(j*sides+i for i in ids))
        # Two non-overlapping planar cap islands. Tune texel density for final use.
        uvs.append(tuple((center + (.15 if j else -.15)*circle[i][0],
                          .825 + .15*circle[i][1]) for i in ids))
    mesh = bpy.data.meshes.new(name + "_Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    layer = mesh.uv_layers.new(name="UV0")
    for poly, coords in zip(mesh.polygons, uvs):
        poly.use_smooth = smooth_sides and poly.index < len(faces)-2
        for loop_index, uv in zip(poly.loop_indices, coords):
            layer.uv[loop_index].vector = uv
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    return obj
