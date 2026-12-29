"""08 fifteen-to-one starter, 5 s: big word shrinks, chips sprawl, dot opens.
Demo product "Oneplace", demo data, no unsourced number."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Oneplace starter', ink='#1a1214', accent='#be123c', ground='#f8f3f2')
film.music = dict(mood='calm', bpm=90, drop=2.9, breaks=[(2.45, 2.9)], end=4.25, seed=4)

@film.scene(1.3, 'scale', kind='type', subject='Every tool', rest=1.2)
def _(s, t):
    s.ground = ('#7f1d2d', '#641624'); s.cam.push = 30 * t
    g = io(seg(t, .35, .8), 3)
    s.text('Every', 300, x=lerp(-260, -430, g), y=lerp(0, -40, g), mode='none',
           scale=lerp(1, .42, g), ink='#fff7f5', name='Every')
    s.text('tool you pay for', 126, x=150, y=-40, mode='rise', t0=.3, stag=.09,
           ink='#fff7f5', accent='#fda4af', name='Every tool')
    s.prop('clay', P + 'clay-cube.png', 260, x=840, y=440, z=730, rz=drift(t, 7, 5))
    s.sfx(.05, 'thump', on='Every', gain=.8); s.sfx(.8, 'pop', on='Every tool', gain=.8)

@film.scene(2.05, 'sprawl', by='left', d=.4, carry=('Every tool', 'apart'), carry_at=.9, kind='wall', subject='c4', rest=1.45)
def _(s, t):
    s.cam.push = -90 * t; s.cam.ry = drift(t, 2.5, 6)
    tools = [('Mail', 'mail', -640, -320, 620), ('Docs', 'doc', 620, -340, 80),
             ('Chat', 'chat', -700, 60, -80), ('Files', 'image', 690, 90, 560),
             ('Bills', 'card', -430, 360, -700), ('Calls', 'users', 460, 370, -650),
             ('Tasks', 'check', 0, -400, 200), ('Notes', 'doc', -60, 420, 300)]
    for i, (n, ic, x, y, z) in enumerate(tools):
        a = .1 + .16 * i; e = spring(t, a, 1.9, .72)
        chip(s, f'c{i}', n, ic, x * lerp(1.3, 1, e), y * lerp(1.3, 1, e), z, fs=30,
             rz=(rnd(n) - .5) * 10, op=clamp((t - a) * 9))
        if i < 5: s.sfx(a + .04, ('tick', 'pop', 'card', 'paper', 'wood')[i], on=f'c{i}', gain=.8, pan=x / 900)
    s.text('All of them, apart', 76, mode='rise', t0=.55, name='apart')
    dot(s, 0, 150, 16 * spring(t, 1.35, 2.2, .65), z=400, col='#be123c')
    s.sfx(1.38, 'pop', on='dot', gain=.8)

@film.scene(1.65, 'one', by='iris', d=.4, at=(0, 150), carry='dot', kind='logo', subject='Oneplace', rest=1.15)
def _(s, t):
    s.ground = ('#f6ded9', '#eecfc8'); s.cam.push = 20 * t
    dot(s, lerp(0, -330, io(seg(t, 0, .65), 3)), lerp(150, 0, io(seg(t, 0, .65), 3)),
        lerp(16, 24, seg(t, 0, .65)), z=300, col='#be123c')
    s.text('Oneplace', 118, x=60, mode='sweep', t0=.3, dur=.35)
    s.text('Everything in one place', 48, y=150, mode='rise', t0=.4, ink='#5b4a4e', name='line')
    s.prop('ochre', P + 'knit-ochre.png', 240, x=840, y=450, z=720, rz=drift(t, 5, 6))
    s.sfx(.35, 'glass', on='Oneplace'); s.sfx(.85, 'chord', on='dot', inside=True, gain=.75)
