"""06 orbiting shelf starter, 5 s: call, three swaps on the beat, name.
Depth and materials only, no reference content. Demo product "Orbit"."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Orbit starter', ink='#16181d', accent='#b4481f', ground='#ececee')
film.music = dict(mood='toy', bpm=75, drop=.8, end=4.2, seed=6)

@film.scene(1.35, 'call', kind='proof', subject='composer', rest=1.2)
def _(s, t):
    s.cam.push = 60 * t; s.cam.ry = drift(t, 3, 5)
    s.prop('ochre', P + 'knit-ochre.png', 420, x=-820, y=430, z=800, rz=drift(t, 7, 5))
    s.prop('clay', P + 'clay-cube.png', 300, x=830, y=-400, z=720, rz=18 * t)
    s.prop('grey', P + 'knit-grey.png', 240, x=760, y=450, z=-650)
    composer(s, 'Make my week lighter', 760, z=140, t0=.15, send=1.3, stag=.03)
    s.sfx(.1, 'pop', on='composer', gain=.8)
    for i in range(0, 20, 6): s.sfx(.19 + i * .03, 'key', on='composer', inside=True, gain=.65)
    s.sfx(1.3, 'pop', on='composer', gain=.85)

@film.scene(2.15, 'swaps', by='through', d=.4, carry=('composer', 'card0'), carry_at=.5, kind='proof', subject='card2', rest=1.8)
def _(s, t):
    s.cam.push = 25 * t; s.cam.ry = keys(t, [(0, -14), (.7, 0), (1.4, 14), (2.1, 0)])
    s.prop('ochre', P + 'knit-ochre.png', 420, x=-820, y=430, z=800, rz=drift(t, 7, 5))
    s.prop('clay', P + 'clay-cube.png', 300, x=830, y=-400, z=720, rz=18 * t)
    outs = [('Poster', 'image', 'photo'), ('Menu', 'doc', 'lines'), ('Invite', 'mail', 'chat')]
    for i, (n, ic, b) in enumerate(outs):
        a = .1 + .65 * i; e = spring(t, a, 2.0, .7); out_ = seg(t, a + .55, .18)
        window(s, f'card{i}', 560, 400, n + ', demo', ic, b,
               video(A + 'shop.mp4', t + 3) if b == 'photo' else None,
               x=(-260 if i % 2 == 0 else 260) * (1 - e) + (0 if i == 1 else 0), y=60 * (1 - e),
               z=160, ry=10 * (1 - e), scale=lerp(.82, 1, e) * (1 - .12 * out_), op=clamp((t - a) * 9) * (1 - out_))
        s.sfx(a + .04, ('wood', 'cloth', 'glass')[i], on=f'card{i}', gain=.85, pan=(-.4 if i % 2 == 0 else .4))
    dot(s, -235, 0, 24, z=520, col='#b4481f', op=seg(t, 1.7, .25))
    s.text('Three things, done', 66, y=400, mode='rise', t0=1.1, name='claim')

@film.scene(1.5, 'name', by='iris', d=.4, carry='dot', kind='logo', subject='Orbit', rest=.95)
def _(s, t):
    s.cam.push = 16 * t
    dot(s, -235, 0, 24 * spring(t, .15, 2.2, .65), col='#b4481f')
    s.text('Orbit', 132, x=40, mode='sweep', t0=.2, dur=.35)
    s.prop('grey', P + 'knit-grey.png', 230, x=830, y=440, z=720, rz=drift(t, 5, 6))
    s.sfx(.25, 'glass', on='Orbit'); s.sfx(.7, 'chord', on='dot', inside=True, gain=.75)
