"""03 start-with-a-dot starter, 5 s: typed line, shape wave, name.
Demo product "Period." style motif is the dot; product here is "Dotwork"."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Dotwork starter', ink='#111111', accent='#2456c8', ground='#f7f6f3')
film.music = dict(mood='film', drop=1.7, end=4.2, seed=3)

@film.scene(1.3, 'line', kind='type', subject='Start with a dot', rest=1.25)
def _(s, t):
    s.cam.push = 30 * t
    s.text('Start with a dot', 104, x=-70, mode='type', t0=.1, stag=.05)
    dot(s, 430, 0, 26 * spring(t, .95, 2.2, .65), col='#2456c8')
    for i in range(0, 16, 4): s.sfx(.12 + i * .05, 'key', on='Start with a dot', inside=True, gain=.7)
    s.sfx(.98, 'pop', on='dot')

@film.scene(2.1, 'wave', by='match', carry='dot', kind='wall', subject='wave', rest=1.35)
def _(s, t):
    s.cam.push = 70 * t
    clips = [('shop.mp4', -560, -230), ('hands.mp4', 40, -250), ('dough.mp4', 600, -210),
             ('f1902.mp4', -420, 270), ('shop.mp4', 330, 212)]
    for i, (src, x, y) in enumerate(clips):
        a = .08 + .3 * i; e = spring(t, a, 2.0, .72)
        s.pic(f'still{i}', A + src, 460, 300, clip=True, x=x * lerp(1.25, 1, e), y=y * lerp(1.25, 1, e),
              z=-200 + 130 * i, rz=(rnd(i) - .5) * 7, op=clamp((t - a) * 8), vt=t + i * 1.3)
        s.sfx(a + .03, ('shut', 'cloth', 'wood', 'paper', 'glass')[i], on=f'still{i}', gain=.75, pan=x / 900)
    dot(s, 430, 0, 26, z=520, col='#2456c8', name='dot')
    s.text('Every era had one', 64, y=415, mode='rise', t0=.9, name='wave')

@film.scene(1.6, 'name', by='iris', d=.4, at=(430, 0), carry='dot', kind='logo', subject='Dotwork', rest=1.0)
def _(s, t):
    s.cam.push = 18 * t
    dot(s, lerp(430, 318, io(seg(t, 0, .7), 3)), 0, lerp(26, 17, seg(t, 0, .7)), col='#2456c8')
    s.text('Dotwork', 118, x=-40, mode='sweep', t0=.25, dur=.35)
    s.prop('grey', P + 'knit-grey.png', 210, x=-830, y=440, z=700, rz=drift(t, 5, 6))
    s.sfx(.3, 'glass', on='Dotwork'); s.sfx(.75, 'chord', on='dot', inside=True, gain=.75)
