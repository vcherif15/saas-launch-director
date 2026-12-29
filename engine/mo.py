"""Director's console.
  mo.py check film.py              geometry, words, rhythm (seconds, no render)
  mo.py sheet film.py [--at 1,2.5] one labelled tile per rest frame, or chosen times -> OUT/sheet.jpg
  mo.py cuts film.py               5 frames across every cut -> OUT/cuts.jpg
  mo.py mix film.py                music + effects + voice -> OUT/mix.wav
  mo.py render film.py [--from 0 --to 5 --scale 1 --name teaser]  -> OUT/NAME.mp4, then all gates
  mo.py pack film.py               After Effects hand-off folder
  mo.py selftest                   proves every gate can fail
OUT is <film folder>/out/<film name>."""
import sys, os, argparse, importlib.util, json, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *; import gates, sound
from concurrent.futures import ProcessPoolExecutor
def load(p):
    s = importlib.util.spec_from_file_location('film_' + os.path.basename(p)[:-3].replace('-', '_'), p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.film
def tile(a):
    p, t, w, lab = a; f = load(p); im = f.frame(int(round(t * FPS)), w / W, mb=False); import cv2; im = cv2.cvtColor(im, cv2.COLOR_RGBA2BGR); cv2.rectangle(im, (0, 0), (11 * len(lab) + 10, 22), (0, 0, 0), -1); cv2.putText(im, lab, (5, 16), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 255, 255), 1, cv2.LINE_AA); return im
def grid(p, items, cols, w, out_):
    import cv2
    with ProcessPoolExecutor(os.cpu_count()) as ex: im = list(ex.map(tile, [(p, t, w, l) for t, l in items]))
    while len(im) % cols: im.append(np.zeros_like(im[0]))
    cv2.imwrite(out_, np.vstack([np.hstack(im[i:i + cols]) for i in range(0, len(im), cols)]), [1, 86]); print(out_)
def chunk(a):
    p, n0, n1, sc, o = a; f = load(p); w, h = int(W * sc), int(H * sc); q = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-threads', '2', '-pix_fmt', 'yuv420p', o], stdin=subprocess.PIPE); g = np.random.default_rng(7).normal(0, .9, (h + 64, w + 64, 1)).astype(np.float32)
    for n in range(n0, n1): dx, dy = int(rnd(n, 1) * 64), int(rnd(n, 2) * 64); im = f.frame(n, sc).astype(np.float32); im[..., :3] += g[dy:dy + h, dx:dx + w]; q.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())     # dither: no banding in soft grounds
    q.stdin.close(); return q.wait()
def main():
    A = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter); A.add_argument('cmd'); A.add_argument('film', nargs='?'); A.add_argument('--at'); A.add_argument('--from', dest='a', type=float); A.add_argument('--to', dest='b', type=float); A.add_argument('--scale', type=float, default=1); A.add_argument('--name', default='preview'); A.add_argument('--cols', type=int, default=4); o = A.parse_args()
    if o.cmd == 'selftest': import selftest; sys.exit(selftest.run())
    p = os.path.abspath(o.film); f = load(p); O = os.path.join(os.path.dirname(p), 'out', os.path.basename(p)[:-3]); os.makedirs(O, exist_ok=True)
    if o.cmd == 'check': sys.exit(gates.show(gates.geometry(f)) > 0)
    if o.cmd == 'sheet': grid(p, [(float(x), x) for x in o.at.split(',')] if o.at else [(s['t0'] + s.get('rest', s['dur'] * .62), f"{s['name']} {s['t0']:.1f}-{s['t1']:.1f}") for s in f.scenes], o.cols, 480, O + '/sheet.jpg')
    if o.cmd == 'cuts': grid(p, [(clamp(s['t0'] + d, 0, f.dur - .05), f"{s['name']} {s['by']} {d:+.2f}") for s in f.scenes[1:] for d in (-.27, -.1, 0, .1, .27)], 5, 340, O + '/cuts.jpg')
    if o.cmd == 'mix': sound.mix(f, O); gates.show(gates.audio(f, O))
    if o.cmd == 'render':
        a, b = (o.a or 0), min(o.b or f.dur, f.dur); n0, n1 = round(a * FPS), round(b * FPS); c = os.cpu_count(); st = max(6, min(24, (n1 - n0) // c + 1)); jobs = [(p, i, min(i + st, n1), o.scale, f'{O}/_{i:05d}.mp4') for i in range(n0, n1, st)]
        with ProcessPoolExecutor(c) as ex: assert not any(ex.map(chunk, jobs))
        open(O + '/_l.txt', 'w').write(''.join(f"file '{j[4]}'\n" for j in jobs)); sound.mix(f, O); v = f'{O}/{o.name}.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', O + '/_l.txt', '-ss', str(n0 / FPS), '-t', str((n1 - n0) / FPS), '-i', O + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', v], check=True); [os.remove(j[4]) for j in jobs]; os.remove(O + '/_l.txt'); print(v)
        R = gates.geometry(f) + gates.picture(f, v, a) + gates.audio(f, O, a, b); json.dump([[str(y) for y in x] for x in R], open(f'{O}/{o.name}-gates.json', 'w'), indent=1); gates.show(R)
    if o.cmd == 'pack': import pack; pack.run(f, O)
if __name__ == '__main__': main()
