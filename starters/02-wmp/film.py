"""02 beat-cut launch starter, 5 s: tiny claims, giant word, module screen.
No voice, cuts on the beat. Demo product "Northbeam", demo data."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _common import *
film = Film('Northbeam starter', ink='#101418', accent='#c2410c', ground='#f6f4ef')
film.music = dict(mood='drive', drop=1.5, end=4.3, seed=7)

@film.scene(1.35, 'claims', kind='type', subject='claim', rest=1.15)
def _(s, t):
    s.cam.push = 25 * t
    for i, w in enumerate(('Every route', 'Every depot', 'One screen')):
        s.text(w, 44, y=-90 + 90 * i, mode='rise', t0=.12 + .38 * i, stag=.07,
               name='claim' if i == 2 else f'claim{i}', ink='#3c4249' if i < 2 else '#101418')
    s.prop('clay', P + 'clay-cube.png', 220, x=830, y=430, z=700, rz=drift(t, 8, 5))
    s.sfx(.12, 'tick', on='claim0'); s.sfx(.5, 'tick', on='claim1'); s.sfx(.88, 'pop', on='claim')

@film.scene(1.55, 'name', by='through', d=.35, carry=('claim', 'Northbeam'), carry_at=.2, kind='big', subject='Northbeam', rest=.8)
def _(s, t):
    s.cam.push = 40 * t
    s.text('Northbeam', 330, mode='strike', t0=0, name='Northbeam')
    s.prop('ochre', P + 'knit-ochre.png', 300, x=-840, y=430, z=740, rz=drift(t, 6, 5))
    s.prop('grey', P + 'knit-grey.png', 200, x=800, y=-400, z=-700)
    s.sfx(.02, 'thump', on='Northbeam'); s.sfx(.3, 'wood', on='ochre', gain=.8)

@film.scene(2.1, 'module', by='flip', d=.45, carry=('Northbeam', 'screen'), carry_at=.2, kind='proof', subject='screen', rest=1.4)
def _(s, t):
    s.cam.push = 30 * t; s.cam.ry = lerp(12, 2, out(seg(t, 0, 1.1), 3))
    window(s, 'screen', 980, 600, 'Routes today, demo', 'truck', 'sheet', x=-90, y=0, z=60, ry=6)
    chip(s, 'alert', 'Depot 4 delayed', 'bell', 620, -300, 420, op=spring(t, .8, 2.0, .7))
    x, y = path(t, [(.5, 760, 420), (1.3, 180, 120)]); pointer(s, x, y, click=1.3, op=seg(t, .5, .15))
    s.prop('ochre', P + 'knit-ochre.png', 300, x=-700, y=400, z=740, rz=drift(t, 6, 5))
    s.sfx(.1, 'card', on='screen'); s.sfx(.82, 'pop', on='alert'); s.sfx(1.3, 'click', on='pointer')
