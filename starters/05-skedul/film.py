"""05 question-to-plan starter, 5 s: giant word, ask, plan rows.
Demo product "Dayline", demo data."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Dayline starter', ink='#14161c', accent='#b45309', ground='#f7f4ee')
film.music = dict(mood='calm', drop=1.6, end=4.25, seed=9)

@film.scene(1.3, 'word', kind='big', subject='When', rest=1.05)
def _(s, t):
    s.cam.push = 35 * t
    s.text('When', 480, mode='strike', t0=0, name='When')
    s.prop('ochre', P + 'knit-ochre.png', 300, x=840, y=440, z=730, rz=drift(t, 6, 5))
    s.prop('grey', P + 'knit-grey.png', 190, x=-810, y=-400, z=-700)
    s.sfx(.02, 'air', on='When', gain=.85); s.sfx(.35, 'wood', on='ochre', gain=.75)

@film.scene(1.65, 'ask', by='through', d=.4, carry=('When', 'brand'), carry_at=.55, kind='proof', subject='composer', rest=1.3)
def _(s, t):
    s.cam.push = 30 * t
    s.place('place', A + 'shop.mp4', blur=28, clip=True, wash=.5, tint='#faf5ec')
    bx, by, R = composer(s, 'Plan my launch week', 820, z=120, t0=.12, send=1.35, stag=.032)
    x, y = path(t, [(.55, 740, 400), (1.25, bx, by + 8)]); pointer(s, x, y, click=1.35, op=seg(t, .55, .15))
    s.text('Dayline', 54, y=-180, mode='rise', t0=.2, name='brand')
    for i in range(0, 19, 5): s.sfx(.16 + i * .032, 'key', on='composer', inside=True, gain=.75)
    s.sfx(1.35, 'click', on='pointer')

@film.scene(2.05, 'plan', by='match', carry='composer', kind='proof', subject='steps', rest=1.3)
def _(s, t):
    s.cam.push = 30 * t; s.cam.ry = drift(t, 2.5, 6)
    e = out(seg(t, 0, .45), 5)
    composer(s, 'Plan my launch week', 820, y=-345 * e, z=80, t0=-9, send=0., scale=lerp(1, .72, e))
    steps(s, [('Draft the post', 'Mon'), ('Book the studio', 'Tue'), ('Ship it', 'Fri')], 640,
          y=90, z=160, t0=.35, gap=.28, title='Launch week, demo', op=seg(t, .12, .12), lift=180)
    s.prop('key', P + 'key.png', 230, x=-830, y=440, z=700, rz=drift(t, 6, 5))
    s.sfx(.02, 'air', on='composer', gain=.7)
    for i in range(3): s.sfx(.35 + .28 * i + .24, 'wood', on='steps', inside=True, gain=.8)
