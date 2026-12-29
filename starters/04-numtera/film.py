"""04 learned-once starter, 5 s: pain cards, stop, approve once.
Demo product "Recall", demo data."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Recall starter', ink='#131a16', accent='#0f766e', ground='#f3f5f2')
film.music = dict(mood='warm', bpm=107, drop=1.8, breaks=[(3.4, 4.2)], end=4.3, seed=5)

@film.scene(2.05, 'pain', kind='type', subject='Same question again', rest=1.3)
def _(s, t):
    s.cam.push = 45 * t
    cards = [('Ticket 1042', -620, -300, -800), ('Ticket 1043', 640, -280, 620),
             ('Ticket 1044', -660, 320, 520), ('Ticket 1045', 620, 340, -500)]
    for i, (n, x, y, z) in enumerate(cards):
        a = .15 + .3 * i; e = spring(t, a, 1.9, .72)
        window(s, n, 360, 240, n, 'chat', 'chat', x=x * lerp(1.3, 1, e), y=y * lerp(1.3, 1, e),
               z=z, rz=(rnd(n) - .5) * 8, op=clamp((t - a) * 8))
        s.sfx(a + .04, 'card', on=n, gain=.8, pan=x / 900)
    s.pic('still', A + 'shop.mp4', 420, 270, clip=True, x=0, y=-390, z=-900, op=.55)
    dot(s, 0, 190, 20, z=300, col='#0f766e')
    s.text('Same question again', 96, mode='type', t0=.15, stag=.04)
    for i in range(0, 20, 4): s.sfx(.17 + i * .04, 'key', on='Same question again', inside=True, gain=.7)

@film.scene(1.15, 'stop', by='iris', d=.35, carry='dot', kind='type', subject='Learn it once', rest=.95)
def _(s, t):
    s.ground = ('#17352f', '#0d2420'); s.cam.push = 60 * t
    s.text('Learn it once', 150, mode='rise', t0=.05, ink='#f2f7f4', accent='#5eead4', stag=.1)
    dot(s, 0, 190, 20 * spring(t, .5, 2.2, .65), col='#5eead4')
    s.prop('clay', P + 'clay-cube.png', 240, x=840, y=440, z=730, rz=drift(t, 7, 5))
    s.sfx(.02, 'thump', on='Learn it once'); s.sfx(.52, 'pop', on='dot', gain=.8)

@film.scene(1.8, 'approve', by='fall', d=.45, carry='dot', kind='proof', subject='steps', rest=1.35)
def _(s, t):
    s.cam.push = 30 * t; s.cam.ry = drift(t, 2, 6)
    steps(s, [('Answer approved', 'saved'), ('Next ticket', 'auto')], 620, y=-40, z=120,
          t0=.35, gap=.4, title='Recall, demo', op=seg(t, .15, .15))
    x, y = path(t, [(.3, 720, 400), (.95, 210, -120)]); pointer(s, x, y, click=.95, op=seg(t, .3, .15))
    dot(s, 0, lerp(190, -330, io(seg(t, 0, .6), 3)), 20, z=300, col='#0f766e')
    s.prop('folder', P + 'folder.png', 260, x=-820, y=430, z=700, rz=drift(t, 5, 6))
    s.sfx(.95, 'click', on='pointer'); s.sfx(1.15, 'done', on='steps', gain=.85)
