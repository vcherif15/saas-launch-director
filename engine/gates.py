"""Gates that measure. Each returns (name, ok, measured, limit). Geometry comes from
the scene graph (exact), pictures and sound from the rendered files."""
from core import *
import re, sound, json
RANGE = dict(proof=(28, 62), relief=(24, 50), type=(6, 62), logo=(4, 26), wall=(0, 1e9), big=(62, 1e9))
def box(q): return q[:, 0].min(), q[:, 1].min(), q[:, 0].max(), q[:, 1].max()
def inter(a, b): w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1]); return max(0, w) * max(0, h)
def area(a): return max(1, (a[2] - a[0]) * (a[3] - a[1]))
def geometry(f):
    R = []; S = f.scenes; rest = [o['t0'] + o.get('rest', o['dur'] * .62) for o in S]; bigs = []; ov = []; mg = []; sc = []; pl = []; pic = 0; small = []
    for k, o in enumerate(S):
        kind = o.get('kind', 'proof'); _, L = f.layers(rest[k]); vis = [(l, q, b) for s, l, q, b in L if l.op > .5]
        sub = [q for l, q, b in vis if l.name == o.get('subject')]
        if sub: w = (box(sub[0])[2] - box(sub[0])[0]) / W * 100; lo, hi = RANGE[kind]; sc.append((o['name'], round(float(w), 1), bool(lo <= w <= hi), f'{lo}-{hi if hi < 999 else "free"}'))
        else: sc.append((o['name'], None, False, 'subject layer not visible at rest'))
        if kind == 'big': bigs.append(o['name'])
        zs = sorted({round(l.z) for l, q, b in vis if inter(box(q), (0, 0, W, H)) > 200}); cl = [z for i, z in enumerate(zs) if i == 0 or z - zs[i - 1] >= 180]; n = len(cl) + (0 if any(l.role == 'ground' for l, _, _ in vis) else 1); bl = [b for _, _, b in vis]; need = 2 if kind in ('type', 'logo') else 3
        pl.append((o['name'], n, round(max(bl, default=0) - min(bl, default=0), 1), n >= need and (need == 2 or max(bl, default=0) - min(bl, default=0) >= 3)))
        pic += any(l.picture for l, _, _ in vis)
        for u in (rest[k], lerp(rest[k], o['t1'] - .3, .6)):
            _, L = f.layers(u); vis = [(l, box(q), b) for s, l, q, b in L if l.op > .6]; ty = [v for v in vis if v[0].role in ('type', 'note')]
            for i, (l, a, b) in enumerate(ty):
                if not l.bleed and (a[0] < W * .05 - 1 or a[2] > W * .95 + 1 or a[1] < H * .05 - 1 or a[3] > H * .95 + 1): mg.append(f"{o['name']}:{l.name}")
                if (a[3] - a[1]) / H * 100 < (1.0 if l.role == 'note' else 1.9): small.append(f"{l.name} {(a[3] - a[1]) / H * 100:.1f}%")
                for m, c, _ in ty[i + 1:]:
                    if inter(a, c) / min(area(a), area(c)) > .08: ov.append(f"{o['name']}: {l.name} x {m.name}")
                for m, c, _ in vis:
                    if m.role not in ('type', 'note', 'ground', 'thread') and m.z > l.z and m.name != 'pointer' and inter(a, c) / area(a) > .12: ov.append(f"{o['name']}: {m.name} covers {l.name}")
    R.append(('subject scale % of width', all(x[2] for x in sc), {x[0]: x[1] for x in sc if x[2]} | {x[0] + ' !!': f'{x[1]} want {x[3]}' for x in sc if not x[2]}, 'by scene kind')); R.append(('too-big moments', len(bigs) <= 1, len(bigs), '<= 1'))
    R.append(('text margins', not mg, sorted(set(mg)) or 0, '0 text boxes outside 5%')); R.append(('text collisions', not ov, sorted(set(ov)) or 0, '0 overlaps > 8%, 0 covered > 12%')); R.append(('smallest film text', not small, sorted(set(small)) or 'ok', '>= 1.9% of height (note 1.0%)'))
    R.append(('depth planes / blur spread px', all(x[3] for x in pl), {x[0] + ('' if x[3] else ' !!'): f'{x[1]}p {x[2]}px' for x in pl}, '3 planes and 3px (type/logo 2)')); R.append(('scenes with a picture', pic / len(S) >= .5, f'{pic}/{len(S)}', '>= 50%'))
    # words over time
    T = {}; step = .1
    for i in range(int(f.dur / step)):
        t = i * step; k, L = f.layers(t); 
        for s, l, q, b in L:
            if l.role == 'type' and l.words and l.op > .6 and b < 4: T.setdefault((k, l.words), 0); T[k, l.words] += step
    bad = [f'"{w}" {d:.1f}s' for (k, w), d in T.items() if d + .25 < .2 * len(w.split()) + .35]; R.append(('read time', not bad, bad or 'ok', '0.2 s/word + 0.35 s'))
    bad = [w for k, w in T if len(w.split()) > 7]; R.append(('words per line', not bad, bad or max((len(w.split()) for k, w in T), default=0), '<= 7'))
    bad = [w for k, w in T if re.search(r'\.$|\.\.\.|…|^\s*[-–—].*[-–—]\s*$|(\w+,\s*){2,}|[\U0001F300-\U0001FAFF]|(?i:seamless|unlock|elevate|world-class|introducing|supercharge|game.chang)', w)]; R.append(('banned wording', not bad, bad or 0, 'no final stop, dots, dashes, lists, emoji, stock words'))
    d = [o['dur'] for o in S]; cv = np.std(d) / np.mean(d); run = any(max(d[i:i + 3]) - min(d[i:i + 3]) < .1 for i in range(len(d) - 2)); R.append(('scene rhythm', (cv >= .18 and not run) or len(S) < 3, f'spread {cv:.2f}, {len(S)} scenes', 'spread >= 0.18, no 3 equal in a row'))
    b = [o['by'] for o in S[1:]]; top = max((b.count(x) for x in b), default=0) / max(1, len(b)); same = any(x == y != 'match' for x, y in zip(b, b[1:])); R.append(('transition variety', len(b) < 3 or (top <= .4 and not same), f'{len(set(b))} kinds, top {top:.0%}', 'top <= 40%, never twice running (match excepted)'))
    lost = []
    for k, o in enumerate(S[1:], 1):
        nm = o['carry']
        if o['by'] in ('card', 'dive'): continue
        if not nm: lost.append(o['name'] + ' (none)'); continue
        n0, n1 = nm if isinstance(nm, tuple) else (nm, nm)          # (a, b): a becomes b in the same place
        def at(j, u, nm): f.now = S[j]['t0'] + u; s = f.build(j, u); th = Scene(f, -1, f.now, f.dur); [fn(th, f.now) for fn in f.threads]; L = [l for l in s.layers + th.layers if l.name == nm and l.op > .3]; return f.quad(s, L[0])[1].mean(0) if L else None
        a, c = at(k - 1, S[k - 1]['dur'] - 1 / FPS, n0), at(k, o.get('carry_at', 0.), n1)
        if a is None or c is None: lost.append(f"{o['name']} ({nm} missing)")
        elif np.hypot(*(a - c)) > .12 * W: lost.append(f"{o['name']} ({nm} jumps {np.hypot(*(a - c)) / W:.0%})")
    R.append(('something crosses the cut', len(lost) <= .34 * max(1, len(S) - 1), f'{len(S) - 1 - len(lost)}/{len(S) - 1} cuts; without: {lost}', '>= 66% of cuts, layer moves <= 12%'))
    return R
def picture(f, mp4, t0=0.):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', 'scale=192:108', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True); a = np.frombuffer(r.stdout, np.uint8).reshape(-1, 108, 192, 3).astype(np.float32); n = len(a); R = []
    g = a.mean(3); df = np.abs(np.diff(g, axis=0)).mean((1, 2)); hold = f.scenes[-1]['t1'] - 1.6 - t0; still = best = at = 0
    for i, x in enumerate(df): still = still + 1 if x < .02 and i / FPS < hold else 0; (best, at) = (still, i) if still > best else (best, at)
    R.append(('longest freeze', best <= 12, f'{best} frames (t={at / FPS + t0:.1f}s)', '<= 12 before the end hold')); em = g.std((1, 2)) < 2.2; e = m = 0; at = 0
    for i, x in enumerate(em): e = e + 1 if x else 0; (m, at) = (e, i) if e > m else (m, at)
    R.append(('longest empty frame run', m <= 3, f'{m} frames (t={at / FPS + t0:.1f}s)', '<= 3')); import cv2
    hs = np.stack([cv2.cvtColor(x.astype(np.uint8), cv2.COLOR_RGB2HSV) for x in a[::6]]); h, s, v = hs[..., 0] * 2., hs[..., 1] / 255., hs[..., 2] / 255.; share = ((h > 215) & (h < 300) & (s > .4) & (v < .6) & (v > .08)).mean() * 100
    R.append(('navy / purple ground', share <= 3, f'{share:.1f}%', '<= 3% of pixels')); al = []; pv = None
    for k, o in enumerate(f.scenes):
        i = int((o['t0'] + o.get('rest', o['dur'] * .62) - t0) * FPS)
        if not 0 <= i < n: pv = None; continue
        x = cv2.GaussianBlur(a[i], (0, 0), 4)
        if pv is not None: d = np.abs(x - pv).mean(); al += [f"{f.scenes[k - 1]['name']}~{o['name']} {d:.1f}"] if d < 5 else []
        pv = x
    R.append(('neighbours too alike', not al, al or 'ok', 'mean difference >= 5/255')); return R
def audio(f, d, t0=0., t1=None):
    cs = json.load(open(d + '/cues.json')); R = []; t1 = t1 or f.dur; cs = [c for c in cs if t0 <= c['t'] < t1]; bad = []; airb = []
    for c in cs:
        if not c.get('on'): bad.append(f"{c['kind']}@{c['t']:.2f} (no layer named)"); continue
        def st(t): return next(((q, l.op) for s, l, q, b in f.layers(clamp(t, 0, f.dur - .001))[1] if l.name == c['on']), None)
        a, z = st(c['t'] - .10), st(c['t'] + (.35 if c['kind'] in sound.AIR else .14))
        if z is None and a is None: bad.append(f"{c['kind']}@{c['t']:.2f} ({c['on']} absent)"); continue
        mv = 999 if a is None or z is None else np.abs(a[0] - z[0]).max(); dop = 1 if a is None or z is None else abs(a[1] - z[1])
        if c['kind'] in sound.AIR and mv < 40: airb.append(f"{c['kind']}@{c['t']:.2f} moves {mv:.0f}px")
        elif mv < .8 and dop < .1 and not c.get('inside'): bad.append(f"{c['kind']}@{c['t']:.2f} ({c['on']} did not change)")
    R.append(('every sound has its action', not bad, bad or f'{len(cs)} cues', 'named layer changes within 0.1 s')); R.append(('air only when something travels', not airb, airb or 'ok', '>= 40 px')); ks = [c['kind'] for c in cs]; top = max(set(ks), key=ks.count) if ks else ''; R.append(('sound variety', len(ks) < 5 or ks.count(top) / len(ks) <= .4, f'{len(set(ks))} kinds, top {top} {ks.count(top)}/{len(ks)}', 'one kind <= 40%'))
    i, p = sound.loud(d + '/mix.wav'); R.append(('loudness', -16 <= i <= -13, f'{i} LUFS', '-16 to -13')); R.append(('true peak', p <= -1, f'{p} dBTP', '<= -1.0'))
    if f.voice:
        v, m, x = (sound.load(f'{d}/{n}.wav') for n in ('voice', 'music', 'effects')); k = np.abs(v[:, 0]) > .02; k = np.convolve(k[::480], np.ones(20), 'same') > 0; r = lambda y: np.sqrt((y[::, 0][:len(k) * 480].reshape(-1, 480) ** 2).mean(1)); n = min(len(k), len(v) // 480); k = k[:n]; q = 20 * np.log10(np.sqrt((r(v[:n * 480])[k] ** 2).mean()) / (np.sqrt((r((m + x)[:n * 480])[k] ** 2).mean()) + 1e-9)); R.append(('voice above bed', q >= 8, f'{q:.1f} dB', '>= 8 dB'))
    return R
def show(R):
    for n, ok, m, l in R: print(f"{'PASS' if ok else 'FAIL'}  {n}: {m}   [{l}]")
    b = sum(not r[1] for r in R); print(f'-- {len(R) - b} pass, {b} fail'); return b
