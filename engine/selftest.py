"""A deliberately bad film. If a geometry or sound gate passes it, that gate is broken."""
from core import *; import gates, sound, tempfile, json
def run():
    f = Film('bad'); 
    for i in range(5):
        @f.scene(1., f's{i}', by='left', kind='big', subject='Unlock seamless growth, speed, scale and so much more.')
        def s(s, t):
            s.text('Unlock seamless growth, speed, scale and so much more.', 130, 0, 0, mode='none'); s.text('tiny', 14, 300, 20, mode='none'); s.sfx(.5, 'air'); s.sfx(.6, 'whip', on='tiny')
    f2 = Film('small');  f2.scene(1., 'a', kind='proof', subject='x')(lambda s, t: s.text('x', 40, mode='none'))
    R = gates.geometry(f); d = tempfile.mkdtemp(); f.music = None; f.opts['sfx_gain'] = .9; sound.mix(f, d); R += gates.audio(f, d)[:3]; R += [r for r in gates.geometry(f2) if r[0].startswith('subject')]
    ok = [r[0] for r in R if r[1] and not r[0].startswith('subject')]; print('gates that failed the bad film:', sum(not r[1] for r in R)); print('SELFTEST', 'OK' if not ok else f'BROKEN GATES: {ok}'); return bool(ok)
