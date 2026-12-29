"""Where every part of the riding saddle goes. Imported by build.py.

Straps are laid out in the saddle's own measurements: a, along the horse's back or the ground, measured outwards from the spine, and a height above whatever is underneath. `saddle/source/saddle.py` turns those into positions. Everything is in metres.
"""
import math
from mathutils import Matrix, Vector

POSES = {'Riding saddle, on a horse': 0., 'Riding saddle, on the ground': 1.}   # name: the Saddle's Spread
SADDLE = dict(Seed=1, Creases=.6, Dirt=.45, Edge_wear=.6)
STIRRUP_X, GIRTH_X = .097, .030   # how far forward they are
LEATHER = dict(Width=.028, Thickness=.0035, Stitched=True, First_hole=.055, Hole_spacing=.025, Dirt=.45, Edge_wear=.7)
BILLET = dict(Width=.022, Thickness=.0030, First_hole=.045, Hole_spacing=.022, Holes=6, Edge_radius=.0009, Dirt=.5)
GIRTH = dict(Width=.076, Thickness=.0040, End_1='Square', End_2='Square', Stitched=True, Stitch_inset=.006, Crease=0., Dirt=.8)
BUCKLE = dict(Strap_width=.028, Length=.032, Bar_width=.0045, Tongue_width=.0036)
GIRTH_BUCKLE = dict(Strap_width=.022, Length=.028, Bar_width=.0045, Tongue_width=.0034)
IRON = dict(); EYE = .1503   # from the stirrup's origin to the middle of the bar its strap goes round
NAIL = dict(Shaft_shape='Round', End_1='Domed', End_2='None', Length=.005, Shaft_width=.0025, Size_1=.0145, Height_1=.0034, Taper=.2, Unevenness=.2, Hammer_marks=.1)
NAILS = (.146, .112), (-.070, .182)   # x and a


def smooth(points, n=6):   # a rounded path through (a, height) points
    p = [Vector(v) for v in points]; out = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]; steps = max(n, int((c - b).length / .004)); m0, m1 = (c - a) * .5, (d - b) * .5; far = (c - b).length
        m0, m1 = (m.normalized() * min(m.length, far) if m.length else m for m in (m0, m1))   # so it never overshoots
        for k in range(steps): t = k / steps; out.append(b * (2 * t ** 3 - 3 * t * t + 1) + m0 * (t ** 3 - 2 * t * t + t) + c * (3 * t * t - 2 * t ** 3) + m1 * (t ** 3 - t * t))
    return out + [p[-1]]


def loop(a, h, r, way, up):   # half a turn round a bar. way is +1 to go round its outer side, up is +1 to finish on top
    return [(a + way * r * math.sin(math.pi * i / 8), h - up * r * math.cos(math.pi * i / 8)) for i in range(9)]


def through(a, h, k, thick, way):   # a strap going through a buckle in the direction way, and where the tongue goes through it
    rb, rt, hx = k['Bar_width'] / 2, k['Tongue_width'] / 2, k['Length'] / 2; c = rb + thick / 2 + .0002; low, high = h - c, h + c + thick + .0003; f = (rb + rt + c) / (high - low)
    return [(a - way * (hx + .022), low), (a - way * hx, low), (a + way * hx, high)], (a - way * hx + way * 2 * hx * f, low + (high - low) * f), c


def cut(path, at, extra):   # ends a path a set distance after the tongue
    i = min(range(len(path)), key=lambda i: (path[i] - Vector(at)).length); left = extra
    for j in range(i, len(path) - 1):
        d = (path[j + 1] - path[j]).length
        if d >= left: return path[:j + 1] + [path[j].lerp(path[j + 1], left / d)]
        left -= d
    raise ValueError('The strap is too short')


def parts(ground, on):
    """Every strap, buckle, stirrup and nail. on(x, half width, side, what) gives a function from (a, height) to a position, resting on the flaps ('flaps'), on everything ('all'), hanging over everything ('over'), under the flaps ('under') or on the horse or ground ('base')."""
    out = []; T, t = LEATHER['Thickness'], BILLET['Thickness']; wide = lambda k: k['Width'] / 2
    def strap(name, where, path, **k): out.append((name, 'Leather strap', k, [where(a, h) for a, h in path], None))
    def solid(name, group, k, place, toward, a, h, base=(0, 0, 0)):   # X points towards +a or -a, and Z away from the saddle
        p = place(a, h); x = (place(a + .006 * toward, h) - place(a - .006 * toward, h)).normalized(); z = place(a, h + .01) - p; z = (z - x * z.dot(x)).normalized(); y = z.cross(x); m = Matrix((x, y, z)).transposed().to_4x4(); m.translation = p; out.append((name, group, k, None, m @ Matrix.Translation(base)))
    for side, tag in ((1, 'left'), (-1, 'right')):
        # stirrup strap: one long strap. It starts at its buckle, goes up over the bar under the skirt, down through the stirrup, and back up through the buckle
        flat = on(STIRRUP_X, wide(LEATHER), side, 'flaps'); hang = lambda a: 0. if ground else .040 * (lambda t: t * t * (3 - 2 * t))(min(max((a - .44) / .22, 0), 1)); w = lambda a, h, flat=flat, hang=hang: flat(a, h + hang(a)); hx = BUCKLE['Length'] / 2; a0, ab, ae = .137, .345, .62 if ground else .70; s0 = .0028; s1 = s0 + T + .0008
        sb = s0 + T + BUCKLE['Bar_width'] / 2 + T + .0008; go, hole, c = through(ab, sb, BUCKLE, T, -1); r = .0031 + T / 2 + .0003; heel = ab - hx
        path = [(heel - .046, s1 + .0002), (heel - .012, sb - c)] + loop(heel, sb, c, 1, 1) + [(heel - .025, s1 + T + .0010), (heel - .056, s1 + .0012), (.225, s1), (.17, s1)] + loop(a0, (s0 + s1) / 2, (s1 - s0) / 2, -1, -1) + [(.20, s0), (.35, s0), (.48, s0), (ae - .04, s0)] + loop(ae, s0 + r, r, 1, 1) + [(ae - .035, s0 + 1.5 * r), (ae - .09, s1), (ab + .06, s1)] + go + [(heel - .03, s1 + 2 * T + .0016), (heel - .065, s1 + T + .0012), (.20, s1 + T + .0012)]
        path = cut(smooth(path), hole, LEATHER['First_hole'] + LEATHER['Hole_spacing']); strap(f'stirrup strap, {tag}', w, path, Holes=9, **LEATHER); solid(f'stirrup buckle, {tag}', 'Metal buckle', BUCKLE, w, 1, ab, sb)
        eye = w(ae, s0 + r); x = Vector((1, 0, 0)); z = Vector((0, -side, (eye.z - .0275) / EYE)).normalized() if ground else (w(ae - .01, 0) - w(ae, 0)).normalized(); m = Matrix((x, z.cross(x), z)).transposed().to_4x4(); m.translation = eye; out.append((f'stirrup, {tag}', 'Metal stirrup', IRON, None, m @ Matrix.Translation((0, 0, -EYE))))
        # girth straps come out from under the flap, and go through the girth's buckles when it is done up
        k = GIRTH_BUCKLE; hx = k['Length'] / 2; ag = .530 if ground else .60; way = -1 if ground else 1; g = on(GIRTH_X, wide(GIRTH), side, 'over' if ground else 'base'); sb = .0057; go, hole, c = through(ag, sb, k, t, 1)
        for x, n in ((GIRTH_X + .0187, 'front'), (GIRTH_X - .0187, 'back')):
            u = on(x, wide(BILLET), side, 'under'); path = smooth([(.115, 0), (.25, 0), (.40, 0), (.47, 0)] + ([(.60, 0)] if ground else go + [(ag + hx + .03, .0132), (.80, .0132)]))
            if not ground: path = cut(path, hole, BILLET['First_hole'] + 2 * BILLET['Hole_spacing'])
            strap(f'girth strap, {tag} {n}', u, path, **BILLET)
            heel = ag + way * hx; at = lambda a, h, g=g, x=x: g(a, h) + Vector((x - GIRTH_X, 0, 0)); strap(f'girth loop, {tag} {n}', at, smooth([(heel + way * .058, .0016), (heel + way * .02, .0016)] + loop(heel, sb, c, -way, 1) + [(heel + way * .02, .0096), (heel + way * .058, .0096)]), Width=BILLET['Width'], Thickness=t, End_1='Rounded', End_2='Rounded', Stitched=True, Stitch_inset=.003, Edge_radius=.0009, Dirt=.5); solid(f'girth buckle, {tag} {n}', 'Metal buckle', k, at, -way, ag, sb)
        if side == 1: right = g
        for i, (x, a) in enumerate(NAILS): p = on(x, .003, side, 'all'); out.append((f'nail, {tag} {i + 1}', 'Metal fastener', NAIL, None, (p, a)))
    inner = ag + way * hx + way * .012; mid = .0056
    if ground: pts = [g(a, h) for a, h in smooth([(inner, mid), (inner - .06, mid), (inner - .10, .0030), (.12, .0030), (.0, .0030)])]; other = [right(a, h) for a, h in smooth([(inner, mid), (inner - .06, mid), (inner - .10, .0030), (.12, .0030), (.0, .0030)])]; pts = pts + other[-2::-1]
    else:   # round the belly
        l, r = ([w_(inner + .1 * i / 20, mid) for i in range(21)] for w_ in (g, right)); a, d = l[-1], r[-1]; ta, td = (l[-1] - l[-2]).normalized() * .27, (r[-1] - r[-2]).normalized() * .27; b, c = a + ta, d + td; pts = l[:-1] + [a * (1 - s) ** 3 + b * 3 * s * (1 - s) ** 2 + c * 3 * s * s * (1 - s) + d * s ** 3 for s in (i / 80 for i in range(81))] + r[-2::-1]
    out.append(('girth', 'Leather strap', GIRTH, pts, None)); return out
