"""07 pile-up starter, 5 s: bubbles pile, question, carry the folder in.
Demo product "Inboxly", demo messages. Start here: fastest template."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Inboxly starter', ink='#14181f', accent='#1d4ed8', ground='#f5f6f8', sfx_gain=.8)
film.music = dict(mood='bounce', bpm=144, drop=2.6, breaks=[(3.3, 4.15)], end=4.3, seed=8)

@film.scene(2.05, 'pile', kind='wall', subject='b5', rest=1.55)
def _(s, t):
    s.cam.push = 130 * t
    msgs = [('Where is the file', -430, -300, -200), ('Client moved the call', 380, -330, 150),
            ('Invoice again please', -520, -40, 420), ('Any update on this', 470, 30, -350),
            ('URGENT need it today', -120, 300, 650), ('One more change', 560, 330, 60)]
    for i, (m, x, y, z) in enumerate(msgs):
        a = .12 + .26 * i; e = spring(t, a, 2.0, .68)
        chip(s, f'b{i}', m, 'chat', x * lerp(1.35, 1, e), y * lerp(1.35, 1, e) + 70 * (1 - e), z,
             fs=30, rz=lerp(-12, -8, e) if i % 2 == 0 else lerp(9, 6, e), op=clamp((t - a) * 9))
        s.sfx(a + .04, ('pop', 'card', 'paper', 'wood', 'pop', 'cloth')[i], on=f'b{i}', gain=.85, pan=x / 900)
    dot(s, 0, -430, 18, z=300, col='#1d4ed8')

@film.scene(1.15, 'question', by='down', d=.4, carry='dot', kind='type', subject='Too much arriving', rest=.95)
def _(s, t):
    s.cam.push = 30 * t
    s.text('Too much arriving', 118, mode='rise', t0=.08, stag=.09)
    dot(s, 0, -430 + 560 * io(seg(t, .1, .7), 3), 18, z=300, col='#1d4ed8')
    s.prop('grey', P + 'knit-grey.png', 220, x=-840, y=450, z=720, rz=drift(t, 5, 6))
    s.prop('folder', P + 'folder.png', 300, x=-760, y=380, z=620, op=seg(t, .55, .3))
    s.sfx(.1, 'cloth', on='Too much arriving', gain=.8); s.sfx(.55, 'pop', on='dot', gain=.8)

@film.scene(1.8, 'carry', by='match', carry='dot', kind='proof', subject='steps', rest=1.45)
def _(s, t):
    s.cam.push = 28 * t; s.cam.rx = lerp(16, 0, out(seg(t, .55, .8), 3))
    steps(s, [('Sorted', '12'), ('Answered', '9'), ('Filed', '12')], 660, y=60, z=80,
          t0=.75, gap=.3, title='Inboxly, demo', op=seg(t, .45, .18), lift=180)
    fx, fy = path(t, [(.05, -640, 340), (.85, -180, -160), (1.05, -180, -160)])
    s.prop('folder', P + 'folder.png', 300, x=fx, y=fy, z=620, rz=drift(t, 4, 5),
           scale=lerp(1, .55, io(seg(t, .85, .35), 3)))
    x, y = path(t, [(.05, -520, 430), (.85, -90, -70)]); pointer(s, x, y, click=1.05, op=seg(t, .05, .15))
    dot(s, 0, 130, 18, z=300, col='#1d4ed8', op=1 - seg(t, .8, .2))
    s.sfx(1.05, 'thump', on='folder', gain=.8)
    for i in range(3): s.sfx(.75 + .3 * i + .24, 'tick', on='steps', inside=True)
