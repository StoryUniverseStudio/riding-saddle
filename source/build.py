"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: brass, canvas, forged-iron, leather, leather-strap, metal-buckle, metal-fastener, metal-stirrup and saddle.
Change where things go in riding_saddle.py. Don't edit the .blend files by hand.
"""
import bmesh, bpy, importlib.util, math, os, sys
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import riding_saddle as model
NAME = 'Riding saddle'; BESIDE = os.path.dirname(os.path.dirname(HERE)); PARTS = {'saddle': 'Saddle', 'leather-strap': 'Leather strap', 'metal-buckle': 'Metal buckle', 'metal-stirrup': 'Metal stirrup', 'metal-fastener': 'Metal fastener'}


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; return s


def materials(level):   # linked, so the pictures are only stored once
    end = {'Hero': '', 'Standard': ' - 4K', 'Background': ' - 1K'}[level]; cloth = 'canvas/Canvas' + (' - 1K' if level == 'Background' else '')
    return load('leather/Leather' + end, 'materials', ['Leather'], True) | load(cloth, 'materials', ['Canvas', 'Linen thread'], True) | load('forged-iron/Forged iron' + end, 'materials', ['Forged iron'], True) | load('brass/Aged brass' + end, 'materials', ['Aged brass'], True)


def modifier(o, group, **k):
    md = o.modifiers.new(group.name, 'NODES'); md.node_group = group; ids = {s.name: s.identifier for s in group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v


def place():   # the sums that put flat leather on a horse, from the saddle's own script
    path = os.path.join(BESIDE, 'saddle', 'source', 'saddle.py')
    if not os.path.exists(path): sys.exit('Missing saddle/source/saddle.py. Get it with asset_tool.py fetch riding-saddle --build')
    spec = importlib.util.spec_from_file_location('saddle', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.place


def over(trees, x, half, side):   # a wide strap thrown across the saddle: it spans the hollows. a is measured along the strap from the middle
    S, N = .004, 160; top = [max([0.] + [1 - d for dx in (-half, -half / 2, 0, half / 2, half) for t in (trees['flaps'], trees['skirts'], trees['seat']) for d in [t.ray_cast(Vector((x + dx, side * i * S, 1)), Vector((0, 0, -1)))[3]] if d is not None]) for i in range(N)]
    get = lambda v, i: v[min(abs(i), N - 1)]; wide = [max(get(top, i + j) for j in range(-3, 4)) for i in range(N)]
    for _ in range(3): wide = [sum(get(wide, i + j) for j in range(-4, 5)) / 9 for i in range(N)]
    wide = [max(a, b) for a, b in zip(wide, top)]; wide = [sum(get(wide, i + j) for j in range(-2, 3)) / 5 for i in range(N)]
    P = [Vector((x, i * S, z)) for i, z in enumerate(wide)]; far = [0.]
    for a, b in zip(P, P[1:]): far.append(far[-1] + (b - a).length)
    def at(a, h):
        a = max(a, 0); i = min(max(sum(f <= a for f in far) - 1, 0), N - 2); f = (a - far[i]) / (far[i + 1] - far[i]); lean = lambda j: (P[min(j + 1, N - 1)] - (P[j - 1] if j else Vector((x, -S, wide[1])))).normalized(); t = lean(i).lerp(lean(i + 1), f).normalized(); p = P[i].lerp(P[i + 1], f) + Vector((0, -t.z, t.y)) * h; return Vector((p.x, p.y * side, p.z))
    return at


def rests(seat, spread, put):   # finds what is underneath, so that straps lie on the leather
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); trees = {k: BVHTree.FromObject(o, dg) for k, o in seat.items()}; STEP, N = .004, 260
    def on(x, half, side, what):
        if what == 'over': return over(trees, x, half, side)
        got = []; use = {'flaps': ['flaps'], 'all': ['flaps', 'skirts', 'seat'], 'under': ['flaps'], 'base': []}[what]
        for i in range(N):
            best = None
            for dx in (-half, -half / 2, 0, half / 2, half):
                p, n = put(x + dx, side * max(i * STEP, 1e-4), 0, spread)
                for k in use:
                    if what == 'under': hit = trees[k].ray_cast(p - n * .004, n, .12)[3]; d = None if hit is None else hit - .004 - .0024
                    else: hit = trees[k].ray_cast(p + n * .3, -n, .301)[3]; d = None if hit is None else .3 - hit
                    if d is not None: best = d if best is None else (min if what == 'under' else max)(best, d)
            got.append(best)
        known = [i for i, d in enumerate(got) if d is not None]; low = .0018 if what == 'under' else 0.
        for i in range(N):
            if got[i] is None: got[i] = got[known[0]] if known and i < known[0] else low
        if what == 'under': got = [max(v, low) for v in got]
        w = 7 if half > .03 else 2; wide = [(min if what == 'under' else max)(got[max(i - w, 0):i + w + 1]) for i in range(N)]; w += 1; even = [sum(wide[max(i - w, 0):i + w + 1]) / len(wide[max(i - w, 0):i + w + 1]) for i in range(N)]   # a wide strap is stiffer
        def at(a, h): f = min(max(a / STEP, 0), N - 1.001); i = int(f); d = even[i] * (1 - f + i) + even[i + 1] * (f - i); p, n = put(x, side * max(a, 1e-4), 0, spread); return p + n * (d + h)
        return at
    return on


def assemble(s, level, m, g):
    cols = []; put = place()
    for name, spread in model.POSES.items():
        col = bpy.data.collections.new(name); s.collection.children.link(col); mid = bpy.data.objects.new(name, None); mid.empty_display_type = 'PLAIN_AXES'; mid.empty_display_size = .2; col.objects.link(mid)
        def add(part, data): o = bpy.data.objects.new(f'{name}, {part}', data); col.objects.link(o); o.parent = mid; return o
        seat = {}
        for part in ('seat', 'skirts', 'flaps', 'pads'): o = seat[part] = add(part, bpy.data.meshes.new(f'{name} {part}')); modifier(o, g['Saddle'], Detail='Hero', Part=part.title(), Spread=spread, Leather=m['Leather'], Lining=m['Canvas'], Thread=m['Linen thread'], **model.SADDLE)
        for i, (part, group, k, path, where) in enumerate(model.parts(spread > .5, rests(seat, spread, put))):   # measured on the Hero shape, so straps are the same at every level
            k = {'Seed': i + 1, **k}
            if path:
                c = bpy.data.curves.new(f'{name} {part}', 'CURVE'); c.dimensions = '3D'; sp = c.splines.new('POLY'); sp.points.add(len(path) - 1); sp.points.foreach_set('co', [v for p in path for v in (*p, 1)]); o = add(part, c); k |= dict(Across=(1, 0, 0), Leather=m['Canvas' if part == 'girth' else 'Leather'], Thread=m['Linen thread'])
            else:
                o = add(part, bpy.data.meshes.new(f'{name} {part}')); k['Metal'] = m['Aged brass' if 'nail' in part else 'Forged iron']
                if isinstance(where, tuple):   # nails: head outwards
                    p, a = where; at = p(a, 0); n = (p(a, .01) - at).normalized(); where = n.to_track_quat('Z', 'X').to_matrix().to_4x4(); where.translation = at
                o.matrix_local = where
            modifier(o, g[group], Detail=level, **k)
        ids = {k.name: k.identifier for k in g['Saddle'].interface.items_tree if k.item_type == 'SOCKET' and k.in_out == 'INPUT'}
        for o in seat.values(): getattr(o.modifiers[0].properties.inputs, ids['Detail']).value = level; o.update_tag()
        cols.append(col)
    return cols


def bake(o):   # swaps an object for the mesh its modifiers make
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.name = o.data.name + ' mesh'
    bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True); bm.free()
    if gaps or vol <= 0 or not len(me.polygons): sys.exit(f'{o.name} is not a closed surface: {gaps} gaps')
    keep = [m for m in me.materials if m]; to = [keep.index(m) if m else 0 for m in me.materials]; idx = [to[f.material_index] for f in me.polygons]   # drops the empty slot
    if any(not me.materials[f.material_index] for f in me.polygons): sys.exit(f'{o.name} has faces with no material')
    me.materials.clear(); [me.materials.append(m) for m in keep]; me.polygons.foreach_set('material_index', idx)
    n = bpy.data.objects.new(o.name, me); o.users_collection[0].objects.link(n); n.parent = o.parent; n.matrix_local = o.matrix_local; name = o.name; bpy.data.objects.remove(o); n.name = name; return n


def save(name): bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def groups_for(): g = {t: load(f'{r}/{t}', 'node_groups', [t], False)[t] for r, t in PARTS.items()}; [x.asset_clear() for x in g.values()]; return g


def tidy():
    for x in [x for x in bpy.data.materials if not x.library]: bpy.data.materials.remove(x)


s = fresh(); cols = assemble(s, 'Standard', materials('Standard'), groups_for()); [c.asset_mark() for c in cols]; tidy(); save(NAME)   # every piece keeps its own modifiers
for level in ('Hero', 'Standard', 'Background'):   # the light ones: fixed shapes
    s = fresh(); m = materials(level); cols = assemble(s, level, m, groups_for()); bpy.context.view_layer.update()
    for c in cols: [bake(o) for o in list(c.objects) if o.modifiers]
    for x in list(bpy.data.node_groups):
        if not x.library: bpy.data.node_groups.remove(x)
    tidy(); bpy.data.orphans_purge(do_recursive=True); empty = [o.name for c in cols for o in c.objects for q in o.material_slots if not q.material]
    if empty: sys.exit(f'No material on {empty}')
    for c in cols: c.asset_mark(); print('SADDLE', level, c.name, '|', len(c.objects) - 1, 'pieces', sum(len(o.data.polygons) for o in c.objects if o.type == 'MESH'), 'faces')
    save(f'{NAME} - {level}')
