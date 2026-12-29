"""Building blocks for film UI and objects. Real UI first: use pic() on a true
screenshot crop. These draw a clearly labelled demo when no screenshot exists."""
from core import *
ICON = dict(
 up='M12 19V5M5 12l7-7 7 7', plus='M12 5v14M5 12h14', check='M5 12.5l4.5 4.5L19 7.5', search='M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14M20 20l-4-4',
 mic='M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3M6 11a6 6 0 0 0 12 0M12 17v4', doc='M7 3h7l4 4v14H7zM14 3v4h4M10 12h5M10 16h5', image='M4 5h16v14H4zM4 16l5-5 4 4 2-2 5 5',
 bell='M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10 21h4', cal='M4 6h16v14H4zM4 10h16M8 3v4M16 3v4', mail='M3 6h18v12H3zM3 7l9 6 9-6', chat='M4 5h16v11H10l-4 4v-4H4z', card='M3 6h18v12H3zM3 10h18', users='M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 6.5M18 14.5a6.5 6.5 0 0 1 3.5 5.5',
 truck='M2 6h12v10H2zM14 9h4l4 4v3h-8zM6 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4M18 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4', play='M8 5l11 7-11 7z', bolt='M13 3L5 14h6l-1 7 8-11h-6z')
_p = {}
def svg(d):
    """SVG path data -> skia.Path (M L H V C A Z, both cases)."""
    import re
    P, x, y, x0, y0 = skia.Path(), 0., 0., 0., 0.
    for cmd, arg in re.findall(r'([MmLlHhVvCcAaZz])([^MmLlHhVvCcAaZz]*)', d):
        u = cmd.upper(); rel = cmd.islower()
        if u == 'Z': P.close(); x, y = x0, y0; continue
        n = [float(v) for v in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:e[-+]?\d+)?', arg)] if u != 'A' else [float(v) for g in re.findall(r'([-+]?(?:\d*\.\d+|\d+))[\s,]*([-+]?(?:\d*\.\d+|\d+))[\s,]*([-+]?(?:\d*\.\d+|\d+))[\s,]*([01])[\s,]*([01])[\s,]*([-+]?(?:\d*\.\d+|\d+))[\s,]*([-+]?(?:\d*\.\d+|\d+))', arg) for v in g]
        k = dict(M=2, L=2, H=1, V=1, C=6, A=7)[u]
        for i in range(0, len(n) - k + 1, k):
            a = n[i:i + k]; ox, oy = (x, y) if rel else (0, 0)
            if u == 'H': x = a[0] + ox; P.lineTo(x, y)
            elif u == 'V': y = a[0] + oy; P.lineTo(x, y)
            elif u == 'C': q = [a[j] + (ox if j % 2 == 0 else oy) for j in range(6)]; P.cubicTo(*q); x, y = q[4:]
            elif u == 'A': x, y = a[5] + ox, a[6] + oy; P.arcTo(a[0], a[1], a[2], skia.Path.kLarge_ArcSize if a[3] else skia.Path.kSmall_ArcSize, skia.PathDirection.kCW if a[4] else skia.PathDirection.kCCW, x, y)
            else:
                x, y = a[0] + ox, a[1] + oy
                if u == 'M' and i == 0: P.moveTo(x, y); x0, y0 = x, y
                else: P.lineTo(x, y)
    return P
def icon(c, name, x, y, size, col='#111111', sw=1.8, a=1.):
    if name not in _p: _p[name] = svg(ICON.get(name, name))
    c.save(); c.translate(x, y); c.scale(size / 24, size / 24); c.drawPath(_p[name], paint(col, a, stroke=sw)); c.restore()
def txt(c, s, x, y, size, col='#111111', face='InterTight-Medium', a=1., align='l'):
    g, xs, cl, adv, b, f = shape(s, face, size, -.006); x = x - adv / 2 if align == 'c' else x - adv if align == 'r' else x
    if g: tb = skia.TextBlobBuilder(); tb.allocRunPos(f, g, [skia.Point(q, 0) for q in xs]); c.drawTextBlob(tb.make(), x, y, paint(col, a))
    return adv
def rr(c, x, y, w, h, r, col, a=1., stroke=0): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), paint(col, a, stroke=stroke))
def bar(c, x, y, w, h, col='#e7e4df', a=1.): rr(c, x, y, w, h, h / 2, col, a)

def pointer(s, x, y, z=520, click=None, size=62, **k):
    """Arrow whose tip is at (x,y). click: time of the press (dips, never spins)."""
    P = svg('M3 2l7 19 2.8-8.2L21 10z'); q = 1. if click is None else 1 - .16 * math.exp(-((s.t - click) / .07) ** 2)
    def d(c, a, b): c.scale(a / 24, b / 24); c.drawPath(P, paint('#111111')); c.drawPath(P, paint('#ffffff', stroke=1.5))
    return s.add('pointer', size, size, d, x=x + size * .375, y=y + size * .41, z=z, scale=q, lift=60, radius=-1, flat=True, **k)
def press(t, at): return 1 - .045 * math.exp(-((t - at) / .06) ** 2)
def path(t, pts):
    """Pointer route [(time,x,y),...]: eased with a slight arc, arrives before it clicks."""
    for (a, x0, y0), (b, x1, y1) in zip(pts, pts[1:]):
        if t <= b:
            p = io(seg(t, a, b - a), 3); n = math.sin(math.pi * p) * .06; return lerp(x0, x1, p) - (y1 - y0) * n, lerp(y0, y1, p) + (x1 - x0) * n
    return pts[-1][1:]
def composer(s, text, w=800, x=0, y=0, z=0, t0=0., send=None, name='composer', h=None, stag=.045, **k):
    """Prompt field. The round button is the thread's home. Returns (layer, button x, button y)."""
    h = h or w * .15; u = s.t - t0; fs = h * .27; R = h * .27; bx, by = w / 2 - h * .5, 0
    def d(c, a, b):
        icon(c, 'plus', h * .33, h / 2 - h * .14, h * .28, '#6b6b6b', 1.6); n = typed(len(text), u, stag); g, xs, cl, adv, bb, f = shape(text[:n] or ' ', 'InterTight-Regular', fs, -.006)
        txt(c, text[:n], h * .82, h / 2 + fs * .35, fs, face='InterTight-Regular')
        if send is None or s.t < send: 
            if int(u * 2.2) % 2 == 0 or n < len(text): c.drawRect(skia.Rect.MakeXYWH(h * .82 + (adv if n else 0) + 4, h / 2 - fs * .55, 2.5, fs * 1.1), paint('#111111'))
        on = clamp(n / 3); q = press(s.t, send) ** 3 if send else 1
        c.drawCircle(w - h * .5, h / 2, R * q, paint(mix('#d9d6d1', '#0d0d0d', on))); icon(c, 'up', w - h * .5 - R * .55, h / 2 - R * .55, R * 1.1, '#ffffff', 2.4)
    s.card(name, w, h, d, r=h / 2, x=x, y=y, z=z, words=text, line='#e9e6e1', **k); return x + bx, y + by, R
def window(s, name, w, h, title, ic='doc', body='lines', src=None, r=16, tint='#f7f5f2', **k):
    """A small real-feeling document. body: lines | sheet | photo | chat | list."""
    def d(c, a, b):
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(a, b), r, r), True); th = 46; c.drawRect(skia.Rect.MakeWH(a, th), paint(tint)); icon(c, ic, 14, 13, 20, '#6d675f'); txt(c, title, 44, 30, 18, '#3a3631'); y = th
        if body == 'photo' and src: c.save(); c.translate(0, y); cover(c, src if isinstance(src, skia.Image) else img(src), a, b - y); c.restore()
        elif body == 'sheet':
            for i in range(int((b - y) / 34) + 1):
                c.drawRect(skia.Rect.MakeXYWH(0, y + i * 34, a, 1), paint('#e8e4de'))
                for j in range(4): bar(c, 16 + j * a / 4, y + i * 34 + 12, a / 4 * (.35 + .4 * rnd(name, i, j)), 10, '#cfe0d2' if j == 3 else '#e7e3dd')
            for j in range(1, 4): c.drawRect(skia.Rect.MakeXYWH(j * a / 4 + 4, y, 1, b), paint('#e8e4de'))
        elif body == 'chat':
            for i in range(int((b - y) / 60)): m = i % 2; bw = a * (.4 + .25 * rnd(name, i)); rr(c, a - bw - 16 if m else 16, y + 16 + i * 60, bw, 42, 21, '#e4ecf7' if m else '#efece7')
        else:
            for i in range(int((b - y) / 30)): bar(c, 20, y + 22 + i * 30, (a - 40) * (.45 + .5 * rnd(name, i)), 11, '#e3dfd8' if i else '#b9b2a8')
        c.restore()
    return s.card(name, w, h, d, r=r, picture=body == 'photo', **k)
def steps(s, rows, w=640, x=0, y=0, z=0, t0=0., gap=.32, title=None, name='steps', rh=78, **k):
    """Results, not promises: each row lands, then its tick draws."""
    h = rh * len(rows) + (rh * .95 if title else 0) + 26; top = rh * .95 if title else 13; u = s.t - t0
    def d(c, a, b):
        if title: txt(c, title, 34, rh * .66, 27, '#111111')
        for i, r in enumerate(rows):
            v = u - i * gap; e = out(seg(v, 0, .35))
            if e <= 0: continue
            yy = top + i * rh; p = out(seg(v, .22, .22)); c.saveLayerAlpha(None, int(255 * e)); c.translate(0, 16 * (1 - e)); c.drawRect(skia.Rect.MakeXYWH(34, yy, a - 68, 1), paint('#ebe8e3'))
            c.drawCircle(50, yy + rh / 2, 15, paint('#d5d1ca', stroke=2)); 
            if p > 0: c.drawCircle(50, yy + rh / 2, 16 * p, paint('#0d0d0d')); c.save(); c.clipRect(skia.Rect.MakeXYWH(38, yy, 24 * p, rh)); icon(c, 'check', 39.5, yy + rh / 2 - 10.5, 21, '#ffffff', 2.6); c.restore()
            txt(c, r[0], 86, yy + rh / 2 + 9, 26, '#1b1b1b'); 
            if len(r) > 1: txt(c, r[1], a - 36, yy + rh / 2 + 8, 22, '#8b857c', align='r')
            c.restore()
    return s.card(name, w, h, d, x=x, y=y, z=z, r=26, words='', **k)
def dot(s, x, y, r, z=0, col='#0d0d0d', name='dot', sx=1., **k):
    return s.add(name, 2 * r * sx, 2 * r, lambda c, a, b: c.drawOval(skia.Rect.MakeWH(a, b), paint(col)), x=x, y=y, z=z, role='thread', radius=r, flat=True, **k)
def mark(s, svg_d, size, x=0, y=0, z=0, col='#0d0d0d', name='mark', view=24, **k):
    P = svg(svg_d)
    return s.add(name, size, size, lambda c, a, b: (c.scale(a / view, b / view), c.drawPath(P, paint(col))), x=x, y=y, z=z, role=k.pop('role', 'logo'), radius=-1, **k)
def chip(s, name, label, ic, x, y, z, w=None, fs=24, col='#111111', fill='#ffffff', **k):
    adv = shape(label, 'InterTight-Medium', fs, -.006)[3]; h = fs * 2.3; w = w or adv + h * 1.25
    return s.card(name, w, h, lambda c, a, b: (icon(c, ic, h * .36, h * .27, h * .46, col), txt(c, label, h * .98, h / 2 + fs * .35, fs, col)), r=h * .3, x=x, y=y, z=z, fill=fill, **k)
