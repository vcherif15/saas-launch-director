"""ChatGPT 6.3 Alpha, 30 s. Unofficial concept film: skill test, demo content.
One true sentence: you say it once, and the work comes back finished. Thread: the black dot."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from core import *; from shots import *
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets') + '/'; P = os.path.join(ROOT, 'props') + '/'
LOGO = 'M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z'
INK = '#0d0d0d'; film = Film('ChatGPT 6.3 Alpha concept', ink=INK, accent='#c0702a', ground='#f5f3f0')
film.voice = dict(file=A + 'voice.wav', at=2.0); film.music = dict(mood='warm', drop=8.7, breaks=[(6.9, 8.7), (20.2, 21.4)], end=27.6, seed=4)
OLD = (0., 1.12, '#e9dcc2', .55)                      # 1902 grade

def poster(c, w, h, old=False, t=0.):
    cover(c, video(A + ('f1902.mp4' if old else 'shop.mp4'), t + (1 if old else 2.6)), w, h, zoom=1.25 if old else 1.1, grade=OLD if old else (1.05, 1.02, '#ffffff', 0))
    c.drawRect(skia.Rect.MakeWH(w, h * .30), paint('#efe5d0' if old else '#fbf4ea')); f = 'InstrumentSerif-Regular'
    txt(c, 'Opening', w * .075, h * .135, h * .125, '#2a211a' if old else '#b4481f', f); txt(c, 'night', w * .075, h * .248, h * .125, '#2a211a' if old else '#b4481f', f); txt(c, 'Demo', w * .93, h * .245, h * .03, '#7d6c5a', align='r')
def menu(c, w, h, old=False, t=0.):
    c.drawRect(skia.Rect.MakeWH(w, h), paint('#efe5d0' if old else '#fffdf9')); f = 'InstrumentSerif-Regular'; txt(c, 'Menu', w * .5, h * .17, h * .13, '#2a211a', f, align='c')
    for i, x in enumerate(('Red velvet', 'Lemon cream', 'Dark cocoa', 'King cake')): txt(c, x, w * .5, h * (.33 + .105 * i), h * .062, '#3c332b', f, align='c'); bar(c, w * .44, h * (.36 + .105 * i), w * .12, 1.5, '#d9cdbd')
    c.save(); c.translate(0, h * .74); cover(c, video(A + 'cake.mp4' if os.path.exists(A + 'cake.mp4') else A + 'dough.mp4', t), w, h * .26, grade=OLD if old else None); c.restore()
def reel(c, w, h, old=False, t=0.): cover(c, video(A + ('f1902.mp4' if old else 'hands.mp4'), t + (3 if old else 0)), w, h, zoom=1.15, grade=OLD if old else (1.1, 1.05, '#fff', 0)); c.drawCircle(w * .5, h * .5, h * .085, paint('#ffffff', .92)); icon(c, 'play', w * .5 - h * .045, h * .5 - h * .05, h * .1, INK, 2.2)
def sheet(s, name, fn, w, h, x, y, z=0, ry=0., t=0., r=14, **k):
    """A made thing: turns over when ry passes 90, and its back is the 1902 version."""
    old = ry > 90; k.setdefault('lift', 170)
    def d(c, a, b): c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(a, b), r, r), True); fn(c, a, b, old, t)
    return s.add(name, w, h, d, x=x, y=y, z=z, ry=ry - 180 if old else ry, radius=r, picture=True, role='photo', **k)
def place(s, wash=.42, blur=24): s.place('place', A + 'shop.mp4', blur=blur, clip=True, wash=wash, tint='#fbf6ef')

@film.scene(1.9, 'mark', kind='logo', subject='mark', rest=.9)
def _(s, t):
    g = io(seg(t, 1.2, .5)); e = strike(t, -.08, .6); s.cam.push = 60 * t
    mark(s, LOGO, 168, x=lerp(-196, -470, 0) * (1 - g), z=0, scale=lerp(1.9, 1, e) * lerp(1, .16, g), rz=-70 * (1 - e) + 200 * g, op=1 - seg(t, 1.6, .1))
    s.text('OpenAI', 118, x=112, mode='sweep', t0=.10, dur=.3, op=1 - seg(t, 1.22, .18), track=-.03)
    dot(s, 0, 0, 24 * out(seg(t, 1.5, .2)), op=seg(t, 1.5, .1)); s.sfx(.05, 'thump', on='mark', gain=.7); s.sfx(1.2, 'cloth', on='mark')
@film.scene(1.65, 'idea', by='match', carry='dot', kind='type', subject='You had one good idea', rest=1.2)
def _(s, t):
    s.ground = ('#ead9bd', '#dfc9a4')   # warm paper: scene 2 must not read as scene 1 again
    p = io(seg(t, .02, .95), 2); w = 1010; s.cam.push = 40 + 60 * t; X = lerp(0, w / 2 + 62, out(p, 1.2)) if t > .02 else 0
    s.prop('ochre', P + 'knit-ochre.png', 360, x=-835, y=445, z=720, rz=drift(t, 5, 6))
    s.text('You had one good idea', 112, x=-30, mode='sweep', t0=.05, dur=.35); dot(s, lerp(0, -w / 2 - 60, 0) + X, 0, 24 + 5 * math.sin(math.pi * p)); s.sfx(.04, 'cloth', on='dot', gain=.8)
TABS = [('Notes', 'doc', 'lines', -560, -250, 60, 330, 250), ('Budget', 'cal', 'sheet', 575, -235, 130, 380, 260), ('Ideas', 'image', 'photo', -640, 205, 640, 360, 290), ('Suppliers', 'mail', 'lines', 610, 235, 420, 330, 270), ('Group chat', 'chat', 'chat', -215, 335, -160, 330, 230), ('Draft 2', 'doc', 'lines', 255, -375, -420, 300, 230), ('Maps', 'search', 'photo', 225, 380, -300, 320, 230), ('Draft 3', 'doc', 'lines', -250, -390, -600, 280, 220), ('Quotes', 'card', 'sheet', 860, 30, -520, 300, 240), ('Later', 'cal', 'lines', -890, -30, -650, 300, 230), ('Invites', 'users', 'chat', 850, 455, 720, 330, 260)]
@film.scene(3.45, 'tabs', by='match', carry='dot', kind='wall', subject='Then came the tabs', rest=2.35)
def _(s, t):
    g = inn(seg(t, 2.78, .6), 2.2); s.cam.push = lerp(230, -120, io(seg(t, 0, 2.6), 2)) - 40 * t; s.cam.ry = drift(t, 2.2, 6); s.cam.rx = drift(t, 1.2, 5, 1)
    dx, dy = keys(t, [(.05, 567), (.55, 0)], out), keys(t, [(.05, 0), (.55, -128)], out); dy = lerp(dy, 0, io(seg(t, 2.7, .4))); dot(s, dx, dy, lerp(24, 40, g) * (1 + .10 * math.exp(-((t - 3.3) / .06) ** 2)), z=0)
    s.text('Then came the tabs', 92, mode='rise', t0=.08, op=1 - seg(t, 2.72, .2)); ks = ['card', 'paper', 'pop', 'card', 'wood', 'paper', 'card', 'pop', 'paper', 'wood', 'cloth']
    for i, (n, ic, b, x, y, z, w, h) in enumerate(TABS):
        a = .02 + 1.75 * (i / 10) ** .8; e = spring(t, a, 1.9, .7); q = inn(seg(t, 2.66 + .035 * (i % 5), .5), 2.4); k = 1 + .35 * (1 - e)
        window(s, n, w, h, n, ic, b, video(A + ('shop.mp4' if i == 2 else 'dough.mp4'), t + i) if b == 'photo' else None, x=lerp(x * k, dx, q), y=lerp(y * k + 90 * (1 - e), dy, q), z=lerp(z, 0, q), rz=lerp((rnd(n) - .5) * 9, 40, q) + 8 * (1 - e), scale=lerp(.8 + .2 * e, .04, q), op=clamp((t - a) * 9) * (1 - seg(q, .93, .07)))
        s.sfx(a + .05, ks[i], on=n, gain=.85, pan=x / 900)
    s.sfx(2.72, 'swell', on='Ideas', gain=.7)
@film.scene(1.7, 'once', by='iris', d=.36, carry='dot', kind='type', subject='Say it once', rest=1.0)
def _(s, t):
    s.ground = ('#191715', '#0c0b0a'); s.cam.push = -40 + 150 * t; s.text('Say it once', 176, y=0, mode='rise', t0=.02, ink='#f7f4ef', accent='#e9a15c', stag=.12); dot(s, 0, 0, 40, op=1 - seg(t, 0, .05), col='#0c0b0a'); s.sfx(.0, 'shut', on='dot', gain=.8)
@film.scene(2.35, 'title', by='through', d=.4, carry=('Say it once', 'ChatGPT'), kind='big', subject='ChatGPT', rest=.42)
def _(s, t):
    g = io(seg(t, .72, .5), 4); s.cam.push = 40 * t; s.cam.ry = drift(t, 2.5, 5); a = shape('ChatGPT', film.face, 430, -.022)[4]; w = a[2] - a[0]; k = 124 / 430; full = 1000
    s.text('ChatGPT', 430, x=lerp(0, -full / 2 + w * k / 2, g), mode='none', scale=lerp(lerp(1.35, 1, strike(t, 0, .5)), k, g), op=1); s.text('6.3 Alpha', 124, x=full / 2 - 250, mode='rise', t0=.98, stag=.12, name='version')
    for n, f, x, y, z, w_, a0, sp in (('ochre', 'knit-ochre', -800, 385, 760, 420, .05, 14), ('key', 'key', 735, -345, 520, 330, .12, -22), ('clay', 'clay-cube', 800, 400, 640, 300, .2, 30), ('grey', 'knit-grey', -560, -380, -700, 230, .26, 10)):
        e = spring(t, a0, 1.7, .72); s.prop(n, P + f + '.png', w_, x=x * lerp(1.5, 1, e), y=y * lerp(1.7, 1, e) + drift(t, 10, 4, x), z=z, rz=sp * (1 - e) + drift(t, 4, 6, y), op=clamp((t - a0) * 10))
    s.sfx(0, 'thump', on='ChatGPT'); s.sfx(.12, 'cloth', on='ochre'); s.sfx(.22, 'wood', on='key'); s.sfx(.72, 'air', on='ChatGPT', gain=.8); s.sfx(1.02, 'glass', on='version', gain=.7)
ASK = 'Plan opening night for my bakery'
def desk(s, t): s.cam.ry = drift(t, 1.5, 7); place(s); s.pic('near', A + 'dough.mp4', 460, 300, clip=True, x=-835, y=430, z=700, rz=-7)
@film.scene(2.0, 'ask', by='up', d=.42, kind='proof', subject='composer', rest=1.4)
def _(s, t):
    s.cam.push = 30 + 45 * t; desk(s, t); l, bx, by = composer(s, ASK, 800, t0=.12, send=1.62, stag=.034); x, y = path(t, [(.7, 760, 420), (1.45, bx, by + 8)]); pointer(s, x, y, click=1.62, op=seg(t, .7, .15))
    for i in range(0, 30, 3): s.sfx(.16 + i * .034, 'key', on='composer', inside=True, gain=.8 + .3 * rnd(i))
    s.sfx(1.62, 'click', on='pointer')
@film.scene(2.0, 'plan', by='match', carry='composer', kind='proof', subject='steps', rest=1.5)
def _(s, t):
    u = t + 2; s.cam.push = 30 + 45 * u; desk(s, u); e = out(seg(t, 0, .45), 5); composer(s, ASK, 800, y=-330 * e, t0=-9, send=0., scale=lerp(1, .74, e)); q = spring(t, .1, 1.9, .75)
    steps(s, [('Poster', 'made'), ('Menu', 'made'), ('Window film', 'made'), ('Invites', 'made')], 640, y=80 + 120 * (1 - q), z=140, t0=.34, gap=.26, title='Opening night', op=seg(t, .1, .12), lift=180); s.sfx(.0, 'air', on='composer', gain=.7)
    for i in range(4): s.sfx(.34 + .26 * i + .26, 'tick', on='steps', inside=True)
    s.sfx(.14, 'card', on='steps')
@film.scene(2.65, 'work', by='flip', d=.5, carry=('steps', 'poster'), kind='proof', subject='reel', rest=2.05)
def _(s, t):
    x = keys(t, [(.50, 0), (.98, 1150), (1.12, 1150), (1.62, 2350)], lambda p: io(p, 4)); s.cam.x = x + 26 * t; s.cam.push = lerp(140, 0, out(seg(t, 0, .7))) + 90 * math.sin(math.pi * seg(t, 1.62, 1.8)); s.cam.ry = keys(t, [(.5, -5), (.74, 6), (.98, 3), (1.12, 3), (1.37, 8), (1.62, -3)]); s.light = (300 - x * .15, 420, .5)
    sheet(s, 'poster', poster, 520, 740, 0, 0, ry=8 * (1 - seg(t, 0, .6)), t=t); sheet(s, 'menu', menu, 500, 700, 1150, 10, 60, ry=-6, t=t); sheet(s, 'reel', reel, 900, 540, 2350, 0, 0, ry=4, t=t, r=20)
    s.prop('ochre', P + 'knit-ochre.png', 380, x=620, y=430, z=720); s.prop('clay', P + 'clay-cube.png', 260, x=1740, y=-390, z=560, rz=20 * t); s.prop('grey', P + 'knit-grey.png', 200, x=520, y=-330, z=-800); s.prop('key', P + 'key.png', 300, x=2990, y=430, z=650, rz=-12 * t); s.pic('still', A + 'shop.mp4', 300, 380, clip=True, x=1750, y=250, z=-760); s.pic('still2', A + 'dough.mp4', 380, 260, clip=True, x=2920, y=-340, z=-700)
    s.sfx(.5, 'whip', on='poster', gain=.8); s.sfx(.96, 'paper', on='menu', gain=.9); s.sfx(1.16, 'air', on='menu', gain=.9, pan=-.4); s.sfx(1.60, 'shut', on='reel', gain=.7)
@film.scene(2.6, 'mind', by='fall', d=.5, carry=('reel', 'poster'), kind='proof', subject='composer', rest=2.2)
def _(s, t):
    s.cam.push = -30 + 34 * t; s.cam.ry = drift(t, 3, 7); s.light = (200 + 60 * t, 460, .5); T = 'Make it feel like 1902'
    for i, (n, fn, w, h, x, y, z) in enumerate((('poster', poster, 400, 570, 0, -95, 120), ('menu', menu, 330, 462, -520, -80, -40), ('reel', reel, 560, 336, 545, -80, -40))): a = 1.16 + .13 * i; sheet(s, n, fn, w, h, x, y, z, ry=180 * io(seg(t, a, .62), 3), scale=1 + .1 * math.sin(math.pi * seg(t, a, .62)), t=t)
    composer(s, T, 640, y=365, z=260, t0=.12, send=1.08, stag=.034, lift=170); s.prop('ochre', P + 'knit-ochre.png', 340, x=-880, y=430, z=780, rz=8 * t); s.prop('clay', P + 'clay-cube.png', 210, x=860, y=-420, z=620, rz=14 * t); s.prop('grey', P + 'knit-grey.png', 170, x=-820, y=-400, z=-800)
    for i in range(0, 20, 3): s.sfx(.16 + i * .034, 'key', on='composer', inside=True, gain=.8)
    s.sfx(1.08, 'click', on='composer', inside=True); s.sfx(1.2, 'paper', on='poster'); s.sfx(1.33, 'cloth', on='menu', pan=-.6); s.sfx(1.46, 'air', on='reel', pan=.6, gain=.8)
@film.scene(1.2, 'in', by='rack', d=.3, carry='composer', kind='type', subject='One sentence in', rest=.75)
def _(s, t):
    s.cam.push = 70 * t; s.text('One sentence in', 138, y=-30, mode='rise', t0=0, stag=.09); g = inn(seg(t, .55, .6), 2.5); composer(s, 'Make it feel like 1902', 640, y=lerp(300, 270, t), z=0, t0=-9, send=-5, scale=1 - .93 * g, op=1 - seg(t, 1.1, .08)); s.sfx(.6, 'cloth', on='composer')
@film.scene(1.75, 'out', by='slats', d=.42, kind='wall', subject='Opening night out', rest=.9)
def _(s, t):
    s.cam.push = 90 * t; s.add('footage', W * 1.16, H * 1.16, lambda c, a, b: (cover(c, video(A + 'shop.mp4', t + .5, 1080), a, b, zoom=1.02 + .03 * t, grade=(1.05, .9, '#c8a184', .35)), c.drawRect(skia.Rect.MakeWH(a, b), paint('#1a0f08', .34))), z=-300, picture=True, role='ground', bleed=True)
    s.text('Opening night out', 150, z=120, mode='rise', t0=.02, ink='#fffaf2', accent='#ffc78a', stag=.10); s.prop('ochre', P + 'knit-ochre.png', 360, x=-850, y=440, z=760, rz=10 * t); s.sfx(.02, 'thump', on='Opening night out', gain=.8)
@film.scene(2.85, 'wall', by='card', kind='wall', subject='title', rest=1.5)
def _(s, t):
    e = out(seg(t, 0, 1.25), 5); s.cam.ry = -9 * (1 - e) * seg(t, 0, .2) + drift(t, 2, 6); s.cam.push = -70 * t; f = s.frame(film.scenes.index(film.scenes[11 - 1]) , lerp(W, 470, e), x=lerp(0, -560, e), y=lerp(0, -250, e), z=0)
    C = [('poster', poster, 300, 427, 690, -230, 60, 0, 0), ('reel', reel, 480, 286, 630, 345, 260, 0, .5), ('menu', menu, 290, 410, -230, 330, -260, 0, 0), ('p2', poster, 300, 430, -700, 235, 420, 180, 0), ('r2', reel, 430, 262, 60, -355, -200, 180, 1), ('m2', menu, 260, 370, 335, 400, -520, 180, 0)]
    for i, (n, fn, w, h, x, y, z, ry, o) in enumerate(C): a = .12 + .09 * i; q = spring(t, a, 1.6, .75); sheet(s, n, fn, w, h, x * lerp(1.7, 1, q), y * lerp(1.7, 1, q), z, ry=ry + 14 * (1 - q), t=t + o, op=clamp((t - a) * 8))
    v = io(seg(t, 1.95, .7)); 
    for l in s.layers: l.op *= 1 - v; l.y += (1 if l.y > 0 else -1) * 160 * inn(v, 2)
    s.text('ChatGPT 6.3 Alpha', 104, z=0, mode='sweep', t0=.45, dur=.4, name='title', y=0); s.sfx(.02, 'air', on='frame'); s.sfx(.3, 'card', on='reel', pan=.5); s.sfx(.42, 'paper', on='menu', pan=-.4); s.sfx(.52, 'pop', on='p2', pan=-.6)
@film.scene(3.65, 'end', by='match', carry='title', kind='logo', subject='mark', rest=1.9)
def _(s, t):
    s.cam.push = -70 * 2.7 * (1 - out(seg(t, 0, .8))) + 9 * t; g = io(seg(t, .02, .5)); s.text('ChatGPT 6.3 Alpha', 104, y=lerp(0, 34, g), mode='none', name='title'); e = spring(t, .12, 1.8, .7)
    mark(s, LOGO, 124, y=-116, scale=lerp(.2, 1, e), rz=-90 * (1 - e) + 3 * t, op=clamp((t - .12) * 9)); s.text('Start with a sentence', 50, y=138, mode='rise', t0=.45, ink='#4a4641'); s.text('Unofficial concept film with demo content', 22, y=430, mode='rise', t0=.9, ink='#77716a', role='note', face='InterTight-Regular'); s.text('Footage: Sarah Stierch CC BY 4.0 / PortoBay Hotels CC BY 3.0 / Edwin S. Porter 1902', 18, y=466, mode='rise', t0=1.0, ink='#8b857d', role='note', face='InterTight-Regular')
    s.sfx(.14, 'glass', on='mark'); s.sfx(1.5, 'chord', on='mark', inside=True, gain=.8)
