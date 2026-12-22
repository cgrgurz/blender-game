"""Game model check. Does NOT change the scene, only prints a report.
Checks the selected meshes, or all visible meshes if none is selected."""
import re
from itertools import combinations

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

TOLERANCE = 1e-4          # scale / rotation tolerance
MERGE_DISTANCE = 1e-5         # overlapping vertex distance (meters)
MAX_BONES = 4     # most bones per vertex
MAX_TRIS = 300_000  # above this the intersection test is skipped


def check():
    selected = [o for o in bpy.context.view_layer.objects if o.type == "MESH" and o.select_get()]
    objs = selected or [o for o in bpy.context.view_layer.objects if o.type == "MESH" and o.visible_get()]
    dg = bpy.context.evaluated_depsgraph_get()
    report, trees, total = [], {}, 0

    def add(level, name, message):
        report.append((level, name, message))

    for o in objs:
        name = o.name
        # --- transform ---
        if min(o.matrix_world.to_3x3().determinant(), 0) < 0:
            add("ERROR", name, "negative scale")
        elif any(abs(v - 1) > TOLERANCE for v in o.scale):
            add("ERROR", name, "unapplied scale: %.3f, %.3f, %.3f" % tuple(o.scale))
        if o.matrix_basis.to_quaternion().angle > TOLERANCE:
            add("LOOK", name, "unapplied rotation")
        if re.fullmatch(r"(Cube|Sphere|Icosphere|Cylinder|Plane|Cone|Torus|Circle|Grid|Suzanne|Mesh|Object)(\.\d+)?", name):
            add("LOOK", name, "default name")
        if re.search(r"[^A-Za-z0-9_.\-]", name):
            add("LOOK", name, "name has a space or special character")

        # --- geometry (modifiers applied) ---
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        bm = bmesh.new()
        bm.from_mesh(me)
        if not bm.faces:
            add("ERROR", name, "has no faces")
            bm.free()
            ev.to_mesh_clear()
            continue

        tris = sum(len(f.verts) - 2 for f in bm.faces)
        total += tris
        corners = [o.matrix_world @ v.co for v in bm.verts]
        low = Vector([min(c[i] for c in corners) for i in range(3)])
        high = Vector([max(c[i] for c in corners) for i in range(3)])
        size = high - low
        add("INFO", name, "%d triangles, %.3f x %.3f x %.3f m" % (tris, *size))

        loose = sum(1 for v in bm.verts if not v.link_faces)
        if loose:
            add("ERROR", name, "%d loose vertices" % loose)
        zero_area = sum(1 for f in bm.faces if f.calc_area() < 1e-10)
        if zero_area:
            add("ERROR", name, "%d zero-area faces" % zero_area)
        doubles = len(bmesh.ops.find_doubles(bm, verts=bm.verts, dist=MERGE_DISTANCE)["targetmap"])
        if doubles:
            add("LOOK", name, "%d overlapping vertices" % doubles)
        over_shared = sum(1 for e in bm.edges if len(e.link_faces) > 2)
        if over_shared:
            add("ERROR", name, "%d edges with more than two faces" % over_shared)
        open_edges = sum(1 for e in bm.edges if e.is_boundary)
        if open_edges:
            add("LOOK", name, "%d open edges" % open_edges)

        # --- normals ---
        flipped = sum(1 for e in bm.edges if len(e.link_faces) == 2 and not e.is_contiguous)
        if flipped:
            add("ERROR", name, "mixed normals (direction disagrees on %d edges)" % flipped)
        elif not open_edges and not over_shared:
            # each closed part is measured separately
            seen, inward = set(), 0
            for f0 in bm.faces:
                if f0 in seen:
                    continue
                stack, volume = [f0], 0.0
                seen.add(f0)
                while stack:
                    f = stack.pop()
                    k = [v.co for v in f.verts]
                    volume += sum(k[0].dot(k[i].cross(k[i + 1])) for i in range(1, len(k) - 1))
                    for e in f.edges:
                        for g in e.link_faces:
                            if g not in seen:
                                seen.add(g)
                                stack.append(g)
                inward += volume < 0
            if inward:
                add("ERROR", name, "%d parts with inward normals" % inward)

        # --- pivot ---
        p = o.matrix_world.translation
        margin = max(size) * 0.05 + 1e-4
        if any(p[i] < low[i] - margin or p[i] > high[i] + margin for i in range(3)):
            add("LOOK", name, "pivot outside the model")
        else:
            base = Vector(((low.x + high.x) / 2, (low.y + high.y) / 2, low.z))
            add("INFO", name, "pivot is %.3f m from the base center" % (p - base).length)

        # --- UVs, material ---
        if not me.uv_layers:
            add("LOOK", name, "no UVs")
        if not any(s.material for s in o.material_slots):
            add("LOOK", name, "no material")
        elif any(s.material is None for s in o.material_slots):
            add("LOOK", name, "empty material slot")

        # --- weights ---
        armature = next((m.object for m in o.modifiers if m.type == "ARMATURE" and m.object), None)
        if armature:
            bones = {b.name for b in armature.data.bones if b.use_deform}
            idx = {g.index for g in o.vertex_groups if g.name in bones}
            weights = [[g.weight for g in v.groups if g.group in idx and g.weight > 1e-4] for v in o.data.vertices]
            missing = sum(1 for w in weights if not w)
            too_many = sum(1 for w in weights if len(w) > MAX_BONES)
            bad_sum = sum(1 for w in weights if w and abs(sum(w) - 1) > 0.01)
            if missing:
                add("ERROR", name, "%d vertices without weight" % missing)
            if too_many:
                add("LOOK", name, "%d vertices with more than %d bones" % (too_many, MAX_BONES))
            if bad_sum:
                add("LOOK", name, "%d vertices whose weights do not add up to 1" % bad_sum)

        bm.transform(o.matrix_world)
        trees[name] = (BVHTree.FromBMesh(bm), low, high)
        bm.free()
        ev.to_mesh_clear()

    # --- intersections between objects ---
    if total <= MAX_TRIS:
        for (a, (ta, a0, a1)), (b, (tb, b0, b1)) in combinations(trees.items(), 2):
            if all(a0[i] <= b1[i] and b0[i] <= a1[i] for i in range(3)):
                n = len(ta.overlap(tb))
                if n:
                    add("LOOK", "%s + %s" % (a, b), "intersecting or touching (%d face pairs)" % n)
    else:
        add("INFO", "-", "large model, intersection test skipped. Select parts and run again")

    order = {"ERROR": 0, "LOOK": 1, "INFO": 2}
    report.sort(key=lambda r: order[r[0]])
    print("=== MODEL CHECK: %d objects, %d triangles ===" % (len(objs), total))
    for s, name, m in report:
        print("[%s] %s: %s" % (s, name, m))
    print("=== %d ERROR, %d LOOK ===" % tuple(sum(r[0] == k for r in report) for k in ("ERROR", "LOOK")))
    return report


if __name__ == "__main__":
    result = check()
