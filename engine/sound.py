"""Coded sound: effects from physical recipes, a fallback bed, and the mix.
Effects = exciter (what hits) x body (what rings) x air. Nothing is a beep:
partials are inharmonic, every hit gets noise, and `seed` changes each repeat."""
import numpy as np, subprocess, os, json, re
SR = 48000
def _t(d): return np.arange(int(d * SR)) / SR
def _rng(seed): return np.random.default_rng(abs(hash(('sfx', seed))) % 2**32 if isinstance(seed, (int, float)) else sum(ord(c) * 31**i for i, c in enumerate(seed)) % 2**32)
def band(x, lo, hi, soft=.35):
    """FFT band-pass with soft shoulders."""
    n = len(x); X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(n, 1 / SR) + 1e-3
    m = 1 / (1 + (lo / f) ** (2 / soft)) / (1 + (f / hi) ** (2 / soft)); return np.fft.irfft(X * (m[:, None] if x.ndim > 1 else m), n, axis=0)
def modal(d, f0, ratios, decays, amps, r, bend=0.):
    t = _t(d); y = 0
    for q, k, a in zip(ratios, decays, amps):
        f = f0 * q * (1 + r.uniform(-.012, .012)); y = y + a * np.sin(2 * np.pi * f * (t + bend * np.exp(-t * 60) / 60) + r.uniform(0, .4)) * np.exp(-t / k)
    return y
def hit(d, lo, hi, tau, r): t = _t(d); return band(r.standard_normal(len(t)), lo, hi) * np.exp(-t / tau)
def move(d, lo, hi, peak, r, shape=2.2):
    """Air: noise whose band sweeps up then down, loudest at `peak` (0..1)."""
    t = _t(d); n = r.standard_normal(len(t)); u = t / d; e = np.where(u < peak, (u / peak) ** shape, ((1 - u) / (1 - peak)) ** (shape * .8)); y = 0; K = 7
    for i in range(K):
        c = lo * (hi / lo) ** (i / (K - 1)); w = np.exp(-((i / (K - 1)) - (e * .9 + .05)) ** 2 / .045); y = y + band(n, c * .75, c * 1.35) * w
    return y * e
def fin(y, peak): y = np.asarray(y, float); n = min(96, len(y)); y[:n] *= np.linspace(0, 1, n); k = min(len(y), 1200); y[-k:] *= np.linspace(1, 0, k); return y / (np.abs(y).max() + 1e-9) * peak

# name: (function(rng), peak level) — levels are already balanced against each other
def _pad(a, n): return np.pad(a, (0, max(0, n - len(a))))[:n]
def _sum(*a): n = max(map(len, a)); return sum(_pad(x, n) for x in a)
KIT = {
 # touched things
 'click':  (lambda r: _sum(hit(.05, 1800, 5200, .0035, r), .55 * modal(.07, 1450, [1, 1.62], [.006, .004], [1, .5], r), .5 * np.concatenate([np.zeros(int(.052 * SR)), hit(.04, 1500, 4200, .003, r)])), .34),
 'key':    (lambda r: _sum(hit(.045, 900 * r.uniform(.85, 1.2), 3600, .005, r), .5 * modal(.06, 320 * r.uniform(.9, 1.15), [1, 2.3], [.012, .006], [1, .4], r)), .13),
 'tick':   (lambda r: _sum(hit(.03, 2600, 7000, .002, r), .35 * modal(.05, 2300 * r.uniform(.94, 1.07), [1, 1.47], [.007, .004], [1, .5], r)), .15),
 'switch': (lambda r: _sum(hit(.05, 700, 3200, .006, r), .7 * np.concatenate([np.zeros(int(.034 * SR)), modal(.06, 760, [1, 2.1], [.012, .006], [1, .4], r)])), .28),
 # arriving things
 'pop':    (lambda r: _sum(modal(.16, 300 * r.uniform(.88, 1.16), [1, 1.9], [.035, .014], [1, .25], r, bend=-.9), .22 * hit(.05, 900, 3000, .006, r)), .27),
 'card':   (lambda r: _sum(.8 * move(.16, 500, 2600, .55, r), np.concatenate([np.zeros(int(.085 * SR)), .9 * hit(.12, 160, 1300, .016, r)])), .25),
 'paper':  (lambda r: move(.26, 900, 5200, r.uniform(.3, .5), r, 1.3) * (1 + .7 * np.repeat(r.standard_normal(int(.26 * SR) // 240 + 1), 240)[:int(.26 * SR)]), .20),
 'wood':   (lambda r: _sum(modal(.22, 185 * r.uniform(.93, 1.08), [1, 2.76, 5.4], [.045, .018, .008], [1, .45, .2], r), .3 * hit(.04, 600, 2500, .006, r)), .34),
 'cloth':  (lambda r: move(.34, 250, 1500, .4, r, 1.4), .18),
 # moving through air
 'air':    (lambda r: move(.42, 260, 2200 * r.uniform(.8, 1.2), .58, r), .22),
 'whip':   (lambda r: move(.24, 400, 3600, .66, r, 3.), .24),
 'swell':  (lambda r: move(1.1, 120, 1600, .93, r, 2.6), .22),
 # weight
 'thump':  (lambda r: _sum(modal(.5, 58, [1, 1.5], [.13, .05], [1, .3], r, bend=2.2), .12 * hit(.05, 300, 1400, .008, r)), .52),
 'shut':   (lambda r: _sum(modal(.35, 92, [1, 2.2, 3.9], [.07, .03, .012], [1, .4, .2], r), .35 * hit(.09, 200, 1800, .014, r)), .42),
 # results
 'done':   (lambda r: _sum(modal(.5, 659, [1, 2.76], [.10, .03], [1, .12], r), np.concatenate([np.zeros(int(.07 * SR)), .8 * modal(.6, 988, [1, 2.76], [.14, .03], [1, .1], r)]), .2 * hit(.03, 1500, 4000, .004, r)), .17),
 'glass':  (lambda r: _sum(modal(.7, 1240 * r.uniform(.96, 1.05), [1, 2.32, 4.25], [.16, .07, .03], [1, .3, .12], r), .2 * hit(.02, 2500, 6000, .003, r)), .11),
 'chord':  (lambda r: sum(modal(2.2, f, [1, 2, 3.01], [.75, .35, .15], [1, .22, .06], r) for f in (130.8, 196, 246.9, 329.6)), .30),
}
AIR = {'air', 'whip', 'swell', 'cloth', 'paper', 'card'}          # only legal on something that moves
def sfx(kind, seed=0): f, p = KIT[kind]; return fin(f(_rng(f'{kind}{seed}')), p)

# ---------------------------------------------------------------- the coded bed
MOODS = {  # bpm, chords (midi roots + quality), brightness, drum pattern, lead density
 'warm':   (106, [(48, 'M9'), (45, 'm9'), (53, 'M9'), (55, 's')], .45, 'soft', .5),
 'drive':  (136, [(45, 'm9'), (53, 'M9'), (48, 'M9'), (55, 's')], .65, 'four', .7),
 'film':   (115, [(50, 'm9'), (46, 'M9'), (53, 'M9'), (48, 's')], .35, 'half', .35),
 'calm':   (86,  [(53, 'M9'), (52, 'm9'), (50, 'm9'), (48, 'M9')], .35, 'soft', .4),
 'bounce': (144, [(52, 'm9'), (48, 'M9'), (55, 'M9'), (50, 's')], .6, 'half', .6),
 'toy':    (75,  [(55, 'M9'), (52, 'm9'), (48, 'M9'), (50, 's')], .55, 'soft', .8),
}
CH = {'M9': (0, 7, 11, 14, 16), 'm9': (0, 7, 10, 14, 15), 's': (0, 7, 10, 12, 17)}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bed(mood, dur, drop=None, breaks=(), end=None, seed=1, bpm=None):
    """Intro without drums, drop on the turn, `breaks` = [(a,b)] drums out, resolve on `end`."""
    B, chords, br, drums, dens = MOODS[mood]; B = bpm or B; q = 60 / B; bar = 4 * q; r = _rng(f'bed{mood}{seed}'); N = int((dur + 3) * SR); L = np.zeros((N, 2)); D = np.zeros((N, 2)); drop = drop or 0; off = drop % bar if drop else 0; end = end or dur - 1.5
    side = np.ones(N)
    def put(buf, y, t, g=1., pan=0.):
        i = int(t * SR)
        if i < 0 or i >= N or t > dur + .5: return
        y = y[:N - i]; buf[i:i + len(y), 0] += y * g * (1 - max(0, pan)); buf[i:i + len(y), 1] += y * g * (1 + min(0, pan))
    out_ = lambda t: any(a <= t < b for a, b in breaks) or t >= end
    kick = _sum(modal(.32, 52, [1], [.09], [1], r, bend=3.), .06 * hit(.02, 1500, 5000, .004, r)); clap = hit(.18, 900, 4200, .035, r); shk = [hit(.05, 5200, 11000, .010 + .004 * i, r) for i in range(3)]
    k = -1 if off else 0
    while off + k * bar < dur:
        t0 = off + k * bar; root, qual = chords[k % 4]; full = t0 >= drop - .01
        for j, iv in enumerate(CH[qual]):                         # pad: slow detuned stack
            d = bar + .5; tt = _t(d); f = hz(root + iv); y = sum(np.sin(2 * np.pi * f * (1 + dt) * tt + r.uniform(0, 6)) + .35 * np.sin(4 * np.pi * f * (1 + dt) * tt) * br + .12 * np.sin(6 * np.pi * f * (1 - dt) * tt) * br for dt in (-.0022, .0004, .0027)); e = np.minimum(1, tt / .35) * np.minimum(1, (d - tt) / .5); put(L, y * e, t0, .030 if full else .024, r.uniform(-.5, .5))
        if full and not out_(t0): tt = _t(bar * .98); f = hz(root - 12); y = (np.sin(2 * np.pi * f * tt) + .25 * np.sin(4 * np.pi * f * tt)) * np.minimum(1, tt / .02) * np.minimum(1, (bar * .98 - tt) / .1); put(L, y, t0, .20)
        for s in range(16):                                       # plucks: soft mallet, motif repeats with one change
            tt0 = t0 + s * q / 4 + r.uniform(-.004, .006); hitn = rnd_(k % 2, s, seed) < dens * (.75 if full else .55)
            if hitn and s % 2 == 0 and tt0 >= 0 and tt0 < end:
                iv = CH[qual][int(rnd_(s, k % 2, seed + 3) * 5)]; n = root + 12 + iv + (12 if rnd_(s, seed) > .8 else 0); y = modal(.6, hz(n), [1, 2.0, 3.98], [.22, .09, .03], [1, .25 * br, .15 * br], r); put(L, y, tt0, .085 if full else .065, (.5 if s % 4 else -.4)); put(L, y, tt0 + q * .75, .025, (-.6 if s % 4 else .6))
            if full and tt0 < end and not out_(tt0):
                if drums != 'soft' or s % 2 == 0: put(D, shk[s % 3], tt0, (.055 if s % 4 == 2 else .028) * (1 + .2 * br), .25)
                if (drums == 'four' and s % 4 == 0) or (drums == 'half' and s in (0, 7, 10)) or (drums == 'soft' and s in (0, 10)):
                    put(D, kick, tt0, .50); i = int(max(0, tt0) * SR); m = int(.22 * SR); side[i:i + m] = np.minimum(side[i:i + m], np.linspace(.45, 1, len(side[i:i + m])))
                if s in (4, 12): put(D, clap, tt0, .10 if drums != 'soft' else .055, -.1)
        k += 1
    y = L * side[:, None] + D; root, _ = chords[0]
    for iv in (0, 7, 16, 23): put(y, modal(3., hz(root + iv), [1, 2, 3], [1.1, .5, .2], [1, .2, .05], r), end, .11)
    t = np.arange(N) / SR; y *= np.clip((dur + .15 - t) / .6, 0, 1)[:, None] * np.clip(t / .05, 0, 1)[:, None]
    wet = y.copy()                                                  # small room, keeps the bed from sounding dry
    for d, g in ((.031, .22), (.047, .18), (.071, .13), (.113, .09)): m = int(d * SR); wet[m:] += np.roll(y, 1, axis=1)[:-m] * g
    return band(wet, 32, 13500)[:int(dur * SR)] * .8
def rnd_(*k):
    from core import rnd; return rnd(*k)

# ---------------------------------------------------------------- mix
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True); return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)
def save(p, y):
    x = (np.clip(y, -1, 1) * 32767).astype('<i2').tobytes(); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ac', '2', '-ar', str(SR), '-i', '-', p], input=x, check=True)
def loud(p):
    e = subprocess.run(['ffmpeg', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-900:]
    return float(re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', e)[-1])
def cues(film):
    """Every cue on the film clock, with a different seed for every repeat."""
    r, n = [], {}
    for k, o in enumerate(film.scenes):
        film.now = o['t0']
        for c in film.build(k, 0.).cues:
            kd = c['kind']; n[kd] = n.get(kd, 0) + 1; r.append(dict(c, t=round(o['t0'] + c['t'], 4), scene=k, seed=n[kd]))
    return sorted(r, key=lambda c: c['t'])
def mix(film, outdir):
    n = int(film.dur * SR); fx = np.zeros((n, 2)); os.makedirs(outdir, exist_ok=True); cs = cues(film)
    for c in cs:
        y = sfx(c['kind'], c['seed']) * c['gain']; i = int(c['t'] * SR); y = y[:max(0, n - i)]; p = np.clip(c.get('pan', 0), -1, 1) * .5
        if i >= 0: fx[i:i + len(y), 0] += y * (1 - max(0, p)); fx[i:i + len(y), 1] += y * (1 + min(0, p))
    fx[int(.043 * SR):] += .10 * fx[:-int(.043 * SR), ::-1]          # a hint of the same room for every effect
    m = film.music; mu = np.zeros((n, 2))
    if m: y = bed(**{**m, 'dur': film.dur}) if isinstance(m, dict) else load(m)[:n]; mu[:len(y)] = y[:n]
    vo = np.zeros((n, 2)); v = film.voice
    if v:
        y = load(v['file']); i = int(v.get('at', 0) * SR); y = y[:n - i]; vo[i:i + len(y)] = y * (10 ** (-17 / 20) / (np.sqrt((y[np.abs(y) > .01] ** 2).mean()) + 1e-9))
        e = np.sqrt(np.convolve((vo[:, 0] ** 2)[::48], np.ones(200) / 200, 'same')); g = np.interp(np.arange(n), np.arange(len(e)) * 48, np.clip(e / .05, 0, 1)); mu *= (1 - .80 * g)[:, None]; fx *= (1 - .45 * g)[:, None]
    for nm, s in (('music', mu), ('effects', fx), ('voice', vo)): save(f'{outdir}/{nm}.wav', s)
    y = mu * film.opts.get('music_gain', .9) + fx * film.opts.get('sfx_gain', .9) + vo; p = f'{outdir}/mix.wav'; save(p, y / max(1, np.abs(y).max()))
    i, _ = loud(p); g = 10 ** ((-14.5 - i) / 20) / max(1, np.abs(y).max()); z = y * g; k = .82; a = np.abs(z); z = np.where(a > k, np.sign(z) * (k + (1 - k) * .55 * np.tanh((a - k) / (.55 * (1 - k)))), z); save(p, z * .97)
    json.dump(cs, open(f'{outdir}/cues.json', 'w'), indent=1); return p, cs
