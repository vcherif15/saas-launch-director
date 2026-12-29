"""Scene graph, camera, text and compositor. Deterministic: frame = f(t).

Author in SCREEN pixels (origin = frame centre, 1920x1080). `z` is pure depth:
the engine compensates size and position so a layer rests exactly where you put
it, and z only buys what depth is for: parallax, focus blur, cast shadow.
z > 0 is nearer to the lens. Everything the gates measure is read from here.
"""
import math, os, subprocess, functools, tempfile
import numpy as np, skia
import uharfbuzz as hb

W, H, FPS, F = 1920, 1080, 30, 1700.0
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, 'fonts')

# ---------------------------------------------------------------- time
clamp = lambda v, a=0.0, b=1.0: a if v < a else b if v > b else v
lerp = lambda a, b, p: a + (b - a) * p
def seg(t, a, d): return clamp((t - a) / d) if d > 0 else float(t >= a)
def out(p, k=4): return 1 - (1 - clamp(p)) ** k
def inn(p, k=3): return clamp(p) ** k
def io(p, k=3):
    p = clamp(p); return .5 * (2 * p) ** k if p < .5 else 1 - .5 * (2 - 2 * p) ** k
def strike(t, a=0., d=.5):
    """The camera/type hit: ~55% of the move in 2 frames, long settle."""
    return out(seg(t, a, d), 7) if t > a else 0.
def spring(t, a=0., f=2.4, damp=.62):
    """Arrival with one small overshoot (~8%). Cards, buttons, props."""
    x = t - a
    if x <= 0: return 0.
    w = 2 * math.pi * f; wd = w * math.sqrt(1 - damp * damp)
    return 1 - math.exp(-damp * w * x) * (math.cos(wd * x) + damp * w / wd * math.sin(wd * x))
def drift(t, amp=1., per=7., ph=0.): return amp * math.sin(2 * math.pi * t / per + ph)
def keys(t, ks, e=io):
    """keys(t, [(0,a),(1.2,b)]) piecewise eased."""
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1: return lerp(v0, v1, e(seg(t, t0, t1 - t0)))
    return ks[-1][1]
def rnd(*k):
    """Stable pseudo-random in 0..1 from any key. Never use random()."""
    h = 2166136261
    for c in repr(k): h = ((h ^ ord(c)) * 16777619) & 0xffffffff
    h ^= h >> 13; h = (h * 1540483477) & 0xffffffff; h ^= h >> 15
    return h / 0xffffffff

# ---------------------------------------------------------------- colour
def rgb(c, a=1.):
    if isinstance(c, int): r, g, b = c >> 16 & 255, c >> 8 & 255, c & 255
    elif isinstance(c, str):
        c = c.lstrip('#'); c = c if len(c) > 3 else ''.join(x * 2 for x in c); r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
        return skia.Color4f(r / 255, g / 255, b / 255, a)
    else: return skia.Color4f(c.fR, c.fG, c.fB, c.fA * a)
    return skia.Color4f(r / 255, g / 255, b / 255, a)
def mix(a, b, p):
    a, b = rgb(a), rgb(b)
    return skia.Color4f(*(lerp(x, y, clamp(p)) for x, y in zip((a.fR, a.fG, a.fB, a.fA), (b.fR, b.fG, b.fB, b.fA))))
def paint(c='#000000', a=1., stroke=0, shader=None):
    p = skia.Paint(rgb(c, a)); p.setAntiAlias(True)
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if shader: p.setShader(shader)
    return p

# ---------------------------------------------------------------- media
@functools.lru_cache(None)
def img(path):
    i = skia.Image.open(path); assert i, path; return i
_vid = {}
def video(path, t, w=960):
    """Frame of a clip at t (loops). Clips are decoded once to a small cache."""
    d = os.path.join(tempfile.gettempdir(), 'launch-frames', '%08x-%d' % (int(rnd(os.path.abspath(path), os.path.getmtime(path)) * 0xffffffff), w))
    if path not in _vid:
        if not os.path.isdir(d):
            tmp = f'{d}.{os.getpid()}'; os.makedirs(tmp)
            subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-t', '12', '-vf', f'fps={FPS},scale={w}:-2', '-q:v', '3', tmp + '/%05d.jpg'], check=True)
            try: os.rename(tmp, d)
            except OSError: pass
        _vid[path] = sorted(os.listdir(d))
    f = _vid[path]; n = len(f); k = int(t * FPS) % max(1, 2 * n - 2)
    return _frame(os.path.join(d, f[k if k < n else 2 * n - 2 - k]))      # ping-pong: no jump at the loop
@functools.lru_cache(64)
def _frame(p): return skia.Image.open(p)

def cover(c, im, w, h, r=0, zoom=1., px=.5, py=.5, a=1., grade=None):
    """Draw an image/video frame to fill w x h. grade: (saturation, contrast, tint, amount)."""
    iw, ih = im.width(), im.height(); s = max(w / iw, h / ih) * zoom
    sw, sh = w / s, h / s; sx, sy = (iw - sw) * px, (ih - sh) * py
    p = paint(a=a)
    if grade:
        sat, con, tint, am = grade; q = rgb(tint); L = (.2126, .7152, .0722); m = []
        for i, tc in enumerate((q.fR, q.fG, q.fB)):
            row = [con * ((1 - sat) * L[j] + (sat if i == j else 0)) * (1 - am) + am * tc * L[j] * con for j in range(3)]
            m += row + [0, (1 - con) * .5]
        p.setColorFilter(skia.ColorFilters.Matrix(m + [0, 0, 0, 1, 0]))
    c.save()
    if r: c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(w, h), r, r), True)
    c.drawImageRect(im, skia.Rect.MakeXYWH(sx, sy, sw, sh), skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)
    c.restore()

# ---------------------------------------------------------------- type
@functools.lru_cache(None)
def _face(name):
    p = name if os.path.isabs(name) else os.path.join(FONTS, name + '.ttf')
    blob = hb.Blob.from_file_path(p); f = hb.Face(blob)
    return skia.Typeface.MakeFromFile(p), hb.Font(f), f.upem
@functools.lru_cache(4096)
def shape(text, face, size, track=0.):
    """Real shaping with kerning. -> glyphs, xs, char index per glyph, advance, ink rect."""
    tf, hf, upem = _face(face); b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(hf, b, {'kern': True, 'liga': True})
    k = size / upem; x = 0; g, xs, cl = [], [], []
    for i, p in zip(b.glyph_infos or [], b.glyph_positions or []):
        g.append(i.codepoint); xs.append(x + p.x_offset * k); cl.append(i.cluster); x += p.x_advance * k + track * size
    f = skia.Font(tf, size); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); f.setHinting(skia.FontHinting.kNone)
    bs = f.getBounds(g) if g else []
    ink = [1e9, 1e9, -1e9, -1e9]
    for r, gx in zip(bs, xs):
        if r.width() > 0: ink = [min(ink[0], gx + r.left()), min(ink[1], r.top()), max(ink[2], gx + r.right()), max(ink[3], r.bottom())]
    if ink[0] > ink[2]: ink = [0, 0, x, 0]
    return g, xs, cl, x - track * size, ink, f

def _words(text):
    w, k = [], 0
    for ch in text:
        if ch == ' ': k += 1
        w.append(k)
    return w

def draw_text(c, text, face, size, x, y, t=9., ink='#111111', accent=None, mode='none', track=0., stag=.055, dur=.42, soft=.10):
    """Baseline at (x,y), left aligned. Modes:
    none | rise (word: 26px up, blur out, accent cools to ink) | sweep (accent edge
    wipes L>R) | type (characters + caret) | strike (big to size) | spread (tracking opens)"""
    accent = accent or ink; n = len(text)
    if mode == 'spread': track += .16 * io(seg(t, 0, dur))
    g, xs, cl, adv, box, f = shape(text, face, size, round(track, 4))
    if not g: return
    def put(idx, p, dx=0, dy=0):
        if not idx: return
        tb = skia.TextBlobBuilder(); tb.allocRunPos(f, [g[i] for i in idx], [skia.Point(xs[i] + dx, dy) for i in idx]); c.drawTextBlob(tb.make(), x, y, p)
    hi = mix(ink, '#ffffff', soft) if rgb(ink).fR < .5 else mix(ink, '#000000', soft * .5)
    # the "barely there" gradient: ink to 10% lighter, travelling slowly across the line
    ph = .5 + .35 * math.sin(t * .9)
    def base(a=1.): return paint(ink, a, shader=skia.GradientShader.MakeLinear([skia.Point(x, y - size), skia.Point(x + max(adv, 1), y)], [rgb(ink).toColor(), hi.toColor(), rgb(ink).toColor()], [clamp(ph - .5), ph, clamp(ph + .5)]))
    allg = list(range(len(g)))
    if mode == 'sweep':
        p = out(seg(t, 0, dur + .03 * n), 2) * 1.5
        if p >= 1.49: put(allg, base()); return
        q = paint(shader=skia.GradientShader.MakeLinear([skia.Point(x, 0), skia.Point(x + max(adv, 1), 0)], [rgb(ink).toColor(), rgb(accent).toColor(), rgb(accent, 0).toColor()], [clamp(p - .5), clamp(p - .16), clamp(p)]))
        put(allg, q); return
    if mode == 'rise':
        ws = _words(text)
        for k in range(ws[-1] + 1):
            u = seg(t, k * stag, dur)
            if u <= 0: continue
            e = out(u, 4); idx = [i for i in allg if ws[cl[i]] == k]
            if u >= 1: put(idx, base()); continue
            p = paint(mix(accent, ink, io(u)), min(1, u * 3))
            b = 9 * (1 - e) * size / 90
            if b > .4: p.setImageFilter(skia.ImageFilters.Blur(b, b))
            put(idx, p, dy=26 * size / 90 * (1 - e))
        return
    if mode == 'type':
        k = typed(n, t, stag); put([i for i in allg if cl[i] < k], base())
        cx = xs[k] if k < len(xs) else adv
        if t < 0 or int((t) * 2.2) % 2 == 0 or k < n: c.drawRect(skia.Rect.MakeXYWH(x + cx + size * .04, y - size * .78, max(2, size * .045), size), paint(accent))
        return
    put(allg, base())

def typed(n, t, stag=.045):
    """Characters visible at t; human rhythm: uneven keys, short stop at word gaps."""
    k, x = 0, 0.
    while k < n:
        x += stag * (.65 + .7 * rnd('key', k));
        if x > t: break
        k += 1
    return k
def type_end(text, stag=.045): return sum(stag * (.65 + .7 * rnd('key', k)) for k in range(len(text)))

# ---------------------------------------------------------------- layers
def _T(x, y, z=0.): m = np.eye(4); m[:3, 3] = x, y, z; return m
def _S(k): return np.diag([k, k, k, 1.])
def _R(ax, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array({'x': [[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]], 'y': [[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]], 'z': [[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]}[ax], float)
def lens(d): m = np.eye(4); m[3, 2] = -1. / d; return m
def flat3(M): return skia.Matrix.MakeAll(*[float(M[i, j]) for i in (0, 1, 3) for j in (0, 1, 3)])      # the layer plane is z = 0
class Layer:
    __slots__ = 'name role x y z w h draw rx ry rz scale op blur lift radius words t0 fit picture bleed shadow far flat'.split()
    def __init__(L, **k):
        d = dict(role='ui', x=0, y=0, z=0, rx=0, ry=0, rz=0, scale=1, op=1, blur=0, lift=0, radius=0, words='', t0=0, fit=True, picture=False, bleed=False, shadow='#1a1410', far=False, flat=False)
        d.update(k)
        for a, v in d.items(): setattr(L, a, v)

class Camera:
    """x,y pan; push>0 moves in (px of depth); rx,ry,rz in degrees; focus z; ap aperture."""
    def __init__(C): C.x = C.y = C.push = C.rx = C.ry = C.rz = 0.; C.focus = 0.; C.ap = 11.
    def m(C):
        M = _T(W / 2, H / 2)
        M = M @ lens(F)
        for v, ax in ((C.rz, 'z'), (C.rx, 'x'), (C.ry, 'y')):
            if v: M = M @ _R(ax, v)
        return M @ _T(-C.x, -C.y, C.push)

class Scene:
    def __init__(s, film, i, t, dur): s.film, s.i, s.t, s.dur = film, i, t, dur; s.cam = Camera(); s.layers = []; s.cues = []; s.bg = None; s.ground = film.ground; s.light = None
    # -- generic
    def add(s, name, w, h, draw, **k): L = Layer(name=name, w=w, h=h, draw=draw, **k); s.layers.append(L); return L
    # -- type: x,y is the centre of the INK, so alignment is optical
    def text(s, txt, size, x=0, y=0, z=0, mode='rise', t0=0., face=None, ink=None, accent=None, align='c', track=None, name=None, stag=None, dur=.42, role='type', soft=.10, **k):
        face = face or s.film.face; ink = ink or s.film.ink; accent = accent or s.film.accent
        track = (-.022 if size > 60 else -.008) if track is None else track
        g, xs, cl, adv, b, f = shape(txt, face, size, round(track, 4)); w, h = b[2] - b[0], b[3] - b[1]
        ch = size * .73; pad = size * .25; t = s.t - t0
        X = x if align == 'c' else x + w / 2 if align == 'l' else x - w / 2
        def d(c, W_, H_): draw_text(c, txt, face, size, -b[0], H_ / 2 + ch / 2, t, ink, accent, mode, track, (.045 if mode == 'type' else .055) if stag is None else stag, dur, soft=soft)
        if mode == 'strike': k['scale'] = k.get('scale', 1) * lerp(2.6, 1, strike(t, 0, .45)); k['op'] = k.get('op', 1) * clamp(t * 12)
        if t < 0 and mode != 'none': k['op'] = 0
        return s.add(name or txt[:24], w, ch, d, x=X, y=y, z=z, role=role, words=txt, t0=t0, **k)
    # -- picture card
    def pic(s, name, src, w, h, r=18, zoom=1., px=.5, py=.5, grade=None, clip=False, vt=None, **k):
        im = video(src, vt if vt is not None else s.t) if clip else img(src)
        k.setdefault('lift', 120); k.setdefault('role', 'photo')
        return s.add(name, w, h, lambda c, a, b: cover(c, im, a, b, r, zoom, px, py, grade=grade), radius=r, picture=True, **k)
    # -- cut-out object (transparent PNG); shadow follows the silhouette
    def prop(s, name, src, w, **k):
        im = img(src); h = w * im.height() / im.width(); k.setdefault('lift', 160); k.setdefault('role', 'prop')
        return s.add(name, w, h, lambda c, a, b: c.drawImageRect(im, skia.Rect.MakeWH(a, b), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)), picture=True, radius=-1, **k)
    def card(s, name, w, h, draw=None, fill='#ffffff', r=22, line=None, **k):
        k.setdefault('lift', 110)
        def d(c, a, b):
            R = skia.RRect.MakeRectXY(skia.Rect.MakeWH(a, b), r, r); c.drawRRect(R, paint(fill))
            if line: c.drawRRect(R, paint(line, stroke=1.5))
            if draw: draw(c, a, b)
        return s.add(name, w, h, d, radius=r, **k)
    def place(s, name, src, blur=26, dim=.0, z=-1400, zoom=1.12, clip=False, tint='#ffffff', wash=0., **k):
        """A real place, out of focus, behind everything."""
        im = video(src, s.t) if clip else img(src)
        def d(c, a, b):
            cover(c, im, a, b, zoom=1)
            if wash: c.drawRect(skia.Rect.MakeWH(a, b), paint(tint, wash))
        s.add(name, W * zoom, H * zoom, d, z=z, blur=blur, role='ground', picture=True, bleed=True, far=True, flat=True, **k)
    def frame(s, k, w, r=28, t=None, **kw):
        """Another scene as a card inside this one (zoom-out reveal / dive)."""
        f = s.film; o = f.scenes[k]; tt = t if t is not None else f.now - o['t0']
        def d(c, a, b):
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(a, b), r * w / W if r else 0, r * w / W if r else 0), True); c.scale(a / W, b / H); f.paint_scene(c, k, tt); c.restore()
        kw.setdefault('lift', 160); kw.setdefault('role', 'frame'); return s.add('frame', w, w * H / W, d, radius=r * w / W, picture=True, **kw)
    def sfx(s, t, kind, on=None, gain=1., **k): s.cues.append(dict(t=t, kind=kind, on=on, gain=gain, **k))

class Film:
    def __init__(f, name, face='InterTight-Medium', ink='#111111', accent='#5b5b5b', ground='#f4f3f1', **k):
        f.name, f.face, f.ink, f.accent, f.ground = name, face, ink, accent, ground; f.scenes = []; f.threads = []; f.now = 0; f.opts = k
        f.music = f.voice = None; f.teaser = (0, 5)
    def scene(f, dur, name, by='cut', d=.4, at=(0, 0), carry=None, **meta):
        """by: how THIS scene enters. carry: name of the layer that crosses the cut."""
        def deco(fn):
            t0 = f.scenes[-1]['t1'] if f.scenes else 0.
            f.scenes.append(dict(name=name, fn=fn, t0=t0, t1=t0 + dur, dur=dur, by=by if f.scenes else 'open', d=0 if by in ('cut', 'match', 'card', 'dive') or not f.scenes else d, at=at, carry=carry, **meta)); return fn
        return deco
    def thread(f, fn): f.threads.append(fn); return fn
    @property
    def dur(f): return f.scenes[-1]['t1']
    def build(f, k, t):
        o = f.scenes[k]; s = Scene(f, k, t, o['dur']); o['fn'](s, t); return s
    # -------------------------------------------------- geometry
    def quad(f, s, L):
        C = s.cam; r = (F - L.z) / F if L.fit else 1.; k = r * L.scale
        M = C.m() @ _T(L.x * r, L.y * r, L.z)
        for v, ax in ((L.rz, 'z'), (L.rx, 'x'), (L.ry, 'y')):
            if v: M = M @ _R(ax, v)
        M = M @ _S(k) @ _T(-L.w / 2, -L.h / 2)
        A = M; q = []
        for x, y in ((0, 0), (L.w, 0), (L.w, L.h), (0, L.h)):
            v = A @ (x, y, 0, 1); w = max(v[3], .02); q.append((v[0] / w, v[1] / w))
        return M, np.array(q)
    def focus_blur(f, s, L):
        if L.role == 'ground': return L.blur
        return L.blur + (0 if L.flat else s.cam.ap * abs(L.z + s.cam.push - s.cam.focus) / 1000 if abs(L.z + s.cam.push - s.cam.focus) > 160 else 0)
    # -------------------------------------------------- drawing
    def paint_layer(f, c, s, L):
        if L.op <= .004 or L.scale <= .001: return
        M, q = f.quad(s, L); lo, hi = q.min(0), q.max(0)
        if hi[0] < -250 or hi[1] < -250 or lo[0] > W + 250 or lo[1] > H + 250: return
        b = f.focus_blur(s, L); scr = max(.05, (hi[0] - lo[0]) / max(1, L.w))
        def body(p=None):
            if p is not None: c.saveLayer(skia.Rect.MakeLTRB(*(lo - 80 - 3 * b), *(hi + 80 + 3 * b)), p)
            c.save(); c.concat(flat3(M)); L.draw(c, L.w, L.h); c.restore()
            if p is not None: c.restore()
        if L.lift and L.shadow:                       # shadow distance and softness ARE the plane gap
            g = L.lift; off, soft = g * .20 * scr, max(2., g * .20 * scr) + b
            if L.radius >= 0:
                p = paint(L.shadow, .20 * L.op); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, soft))
                p2 = paint(L.shadow, .10 * L.op); p2.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(1.2, 3 * scr + b)))
                for pp, o in ((p, off), (p2, 3 * scr)):
                    c.save(); c.translate(0, o); c.concat(flat3(M)); i = 6 if pp is p else 0
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(i, i, L.w - i, L.h - i), L.radius, L.radius), pp); c.restore()
            else:
                p = skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(0, off, soft, soft, rgb(L.shadow, .26 * L.op).toColor())); body(p)
        if b > .35 or L.op < .996:
            p = paint(a=clamp(L.op))
            if b > .35: p.setImageFilter(skia.ImageFilters.Blur(b, b))
            body(p)
        else: body()
    def paint_ground(f, c, s):
        g = s.ground; g = (g, mix(g, '#000000', .045)) if not isinstance(g, tuple) else g
        c.drawRect(skia.Rect.MakeWH(W, H), paint(shader=skia.GradientShader.MakeRadial(skia.Point(W * (.36 + .05 * math.sin(s.t * .5)), H * .26), W * .95, [rgb(g[0]).toColor(), rgb(g[1]).toColor()])))
        if s.light:   # one soft window-light band; (x, width, alpha)
            x, w, a = s.light; p = paint('#ffffff', a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
            c.save(); c.skew(-.45, 0); c.drawRect(skia.Rect.MakeXYWH(x, -100, w, H + 200), p); c.drawRect(skia.Rect.MakeXYWH(x + w * 1.25, -100, w * .5, H + 200), p); c.restore()
    def paint_scene(f, c, k, t):
        s = f.build(k, t); f.paint_ground(c, s)
        for L in sorted(s.layers, key=lambda L: L.z): f.paint_layer(c, s, L)
    def active(f, t):
        """-> (k, None) or (k_in, p) while scene k_in is entering over k_in-1."""
        for k, o in enumerate(f.scenes):
            if k and o['d'] and abs(t - o['t0']) < o['d'] / 2: return k, seg(t, o['t0'] - o['d'] / 2, o['d'])
        for k, o in enumerate(f.scenes):
            if t < o['t1'] - 1e-9: return k, None
        return len(f.scenes) - 1, None
    def paint(f, c, t):
        f.now = t; k, p = f.active(t); o = f.scenes[k]; u = t - o['t0']
        if p is None: f.paint_scene(c, k, u)
        else: TRANS[o['by']](f, c, k, t - f.scenes[k - 1]['t0'], u, p, o)
        if f.threads:
            s = Scene(f, -1, t, f.dur)
            for fn in f.threads: fn(s, t)
            for L in sorted(s.layers, key=lambda L: L.z): f.paint_layer(c, s, L)
    def layers(f, t):
        """[(scene, layer, quad, blur)] for the dominant scene plus threads."""
        f.now = t; k, p = f.active(t)
        if p is not None and p < .5: k -= 1
        s = f.build(k, t - f.scenes[k]['t0']); r = [(s, L) for L in s.layers]
        if f.threads:
            S = Scene(f, -1, t, f.dur)
            for fn in f.threads: fn(S, t)
            r += [(S, L) for L in S.layers]
        return k, [(s, L, f.quad(s, L)[1], f.focus_blur(s, L)) for s, L in r]
    def speed(f, t, dt):
        """Largest on-screen displacement (px) over dt, for adaptive motion blur."""
        k, p = f.active(t)
        if p is not None: return 90. if f.scenes[k]['by'] != 'iris' else 24.
        a = {L.name: q for _, L, q, b in f.layers(t)[1] if L.op > .05 and L.role != 'ground'}; f_ = f.layers(t + dt)[1]; m = 0
        for _, L, q, b in f_:
            if L.name in a and L.op > .05:
                d = np.abs(q - a[L.name]).max(); m = max(m, d if d < 900 else 0)
        return m
    def frame(f, n, scale=1., mb=True):
        t = n / FPS; w, h = int(W * scale), int(H * scale); sh = .5 / FPS
        v = f.speed(t, sh) * scale if mb else 0; k = int(clamp(math.ceil(v / 4), 1, 12)); acc = None
        S = skia.Surface(w, h); c = S.getCanvas()
        for i in range(k):
            c.save(); c.scale(scale, scale); f.paint(c, t + sh * i / k); c.restore(); a = S.toarray(colorType=skia.kRGBA_8888_ColorType)
            if k == 1: return a
            acc = a.astype(np.float32) if acc is None else acc + a
        return (acc / k + .5).astype(np.uint8)

# ---------------------------------------------------------------- transitions
def _in(f, c, k, u, x=0, y=0, s=1., a=1., blur=0, M=None):
    if a <= .003: return
    c.save()
    if a < 1 or blur > .4:
        p = paint(a=a)
        if blur > .4: p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
        c.saveLayer(skia.Rect.MakeWH(W, H), p)
    if M is not None: c.concat(flat3(M))
    if s != 1: c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-W / 2, -H / 2)
    c.translate(x, y); f.paint_scene(c, k, u)
    if a < 1 or blur > .4: c.restore()
    c.restore()
def _push(dx, dy):
    def fn(f, c, k, v, u, p, o): e = io(p, 4); _in(f, c, k - 1, v, -dx * W * e, -dy * H * e); c.save(); c.clipRect(skia.Rect.MakeWH(W, H)); c.save(); x, y = dx * W * (1 - e), dy * H * (1 - e); c.clipRect(skia.Rect.MakeXYWH(x, y, W, H)); _in(f, c, k, u, x, y); c.restore(); c.restore()
    return fn
def _through(f, c, k, v, u, p, o):
    e = io(p, 3); _in(f, c, k, u, s=lerp(.72, 1, out(p, 3))); _in(f, c, k - 1, v, s=1 + 2.4 * e * e, a=1 - seg(p, .35, .4), blur=16 * e)
def _iris(f, c, k, v, u, p, o):
    x, y = o['at']; x += W / 2; y += H / 2; R = math.hypot(max(x, W - x), max(y, H - y)) * 1.02
    _in(f, c, k - 1, v); c.save(); c.clipPath(skia.Path.Circle(x, y, max(o.get('r0', 6), R * io(p, 3))), True); _in(f, c, k, u); c.restore()
def _flip(f, c, k, v, u, p, o):
    e = io(p, 3); a = 180 * e; back = a > 90; f.paint_ground(c, f.build(k, u))
    M = _T(W / 2, H / 2) @ lens(2600) @ _R('y', a - 180 if back else a) @ _S(1 - .22 * math.sin(math.pi * e)) @ _T(-W / 2, -H / 2)
    c.save(); c.concat(flat3(M)); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(W, H), 60 * math.sin(math.pi * e), 60 * math.sin(math.pi * e)), True); f.paint_scene(c, k if back else k - 1, u if back else v); c.restore()
def _fall(f, c, k, v, u, p, o):
    e = inn(p, 2.4); _in(f, c, k, u, s=lerp(.9, 1, out(p, 3)))
    M = _T(W / 2, H * 1.02) @ lens(1900) @ _R('x', -86 * e) @ _T(-W / 2, -H * 1.02 + 260 * e)
    c.save(); c.concat(flat3(M)); f.paint_scene(c, k - 1, v); c.restore()
def _slats(f, c, k, v, u, p, o):
    _in(f, c, k - 1, v); n = 7
    for i in range(n):
        e = io(clamp((p * 1.6 - .6 * i / (n - 1))), 3); h = H * e
        if e > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(W * i / n, H - h if i % 2 else 0, W / n + 1, h)); _in(f, c, k, u); c.restore()
def _rack(f, c, k, v, u, p, o):
    """Focus pull: the old plane goes soft while the new one comes sharp."""
    _in(f, c, k - 1, v, blur=34 * out(p * 1.6, 2)); _in(f, c, k, u, a=io(seg(p, .25, .5)), blur=34 * (1 - out(seg(p, .3, .7), 2)), s=lerp(1.06, 1, out(p)))
TRANS = dict(left=_push(1, 0), right=_push(-1, 0), up=_push(0, 1), down=_push(0, -1), through=_through, iris=_iris, flip=_flip, fall=_fall, slats=_slats, rack=_rack)
