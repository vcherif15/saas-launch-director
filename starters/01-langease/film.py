"""01 proof demo starter, 5 s: hook place, reveal card, proof rows.
Demo product "Verba", demo data. Full template: references/templates/01-langease.md"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Verba starter', ink='#14201a', accent='#1d7a4f', ground='#f2f4ef')
film.music = dict(mood='warm', drop=1.6, end=4.2, seed=11)

@film.scene(1.25, 'hook', kind='wall', subject='place', rest=1.0)
def _(s, t):
    s.cam.push = 55 * t
    s.add('place', W * 1.14, H * 1.14, lambda c, a, b: cover(c, video(A + 'shop.mp4', t + 2), a, b, zoom=1.05), z=-300, picture=True, role='ground', bleed=True)
    s.text('Your words, every language', 84, y=330, mode='rise', t0=.15, ink='#ffffff', accent='#bfe8cf')
    s.prop('ochre', P + 'knit-ochre.png', 300, x=-840, y=450, z=730, rz=drift(t, 6, 5))
    s.sfx(.15, 'shut', on='place', gain=.7)

@film.scene(1.65, 'reveal', by='card', kind='proof', subject='outputs', rest=1.2)
def _(s, t):
    s.cam.push = 30 * t; s.cam.ry = drift(t, 2, 6)
    e = out(seg(t, 0, .9), 5)
    s.frame(0, lerp(W, 620, e), x=lerp(0, -430, e), y=lerp(0, -60, e), z=0)
    steps(s, [('French', 'done'), ('Arabic', 'done'), ('Spanish', 'done')], 560,
          x=430, y=40, z=140, t0=.45, gap=.24, title='Verba, demo', op=seg(t, .3, .15), name='outputs')
    s.prop('key', P + 'key.png', 240, x=820, y=420, z=680, rz=drift(t, 6, 5))
    for i in range(3): s.sfx(.45 + .24 * i + .22, 'tick', on='outputs', inside=True)
    s.sfx(.05, 'air', on='frame', gain=.8)

@film.scene(2.1, 'proof', by='rack', d=.35, carry=('outputs', 'done-chip'), carry_at=1.45, kind='proof', subject='composer', rest=1.25)
def _(s, t):
    s.cam.push = 35 * t
    s.place('place', A + 'shop.mp4', blur=26, clip=True, wash=.45, tint='#f4f7f2')
    bx, by, R = composer(s, 'Translate the menu', 780, y=-120, z=120, t0=.1, send=1.25, stag=.032)
    x, y = path(t, [(.45, 700, 380), (1.15, bx, by + 8)]); pointer(s, x, y, click=1.25, op=seg(t, .45, .15))
    chip(s, 'done-chip', '3 languages ready', 'check', 430, 120, 300, op=spring(t, 1.3, 2.0, .7))
    for i in range(0, 18, 5): s.sfx(.14 + i * .032, 'key', on='composer', inside=True, gain=.75)
    s.sfx(1.25, 'click', on='pointer'); s.sfx(1.32, 'done', on='done-chip', gain=.8)
