"""Footage and pictures: find, fetch with a size cap, record the licence, cut out.
  media.py find "kneading dough"          Wikimedia Commons clips with licence and size
  media.py get URL out.mp4 [--start 3 --len 6 --cap 50 --licence "CC BY 4.0" --by "Name"]
  media.py cutout photo.png out.png       plain-background photo -> transparent object
Any direct URL works for `get` (own footage, a stock site's download link). No rights, no clip."""
import sys, os, json, subprocess, urllib.request, urllib.parse, argparse, re
UA = {'User-Agent': 'media-fetch/1.0'}
def find(q, cap=50):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', format='json', generator='search', gsrsearch=f'{q} filetype:video', gsrnamespace=6, gsrlimit=20, prop='imageinfo', iiprop='url|size|extmetadata'))
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
    if 'error' in d: sys.exit(d['error']['info'])
    for p in d.get('query', {}).get('pages', {}).values():
        v = p['imageinfo'][0]; m = v['extmetadata']; mb = v['size'] / 1e6
        if mb <= cap: print(f"{mb:5.1f} MB {v.get('duration', 0):6.1f}s {v['width']}x{v['height']} | {m.get('LicenseShortName', {}).get('value')} | {re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', ''))[:40]} | {v['url'].split('?')[0]}")
def get(url, out, cap=50, start=0, len_=8, licence='UNKNOWN', by='UNKNOWN'):
    raw = out + '.part'; n = 0
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(raw, 'wb') as f:
        if int(r.headers.get('Content-Length') or 0) > cap * 1e6: sys.exit(f'refused: over {cap} MB')
        while b := r.read(1 << 16):
            n += len(b)
            if n > cap * 1e6: f.close(); os.remove(raw); sys.exit(f'refused: over {cap} MB')
            f.write(b)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(start), '-t', str(len_), '-i', raw, '-an', '-vf', "scale='min(1280,iw)':-2,fps=30", '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', out], check=True); os.remove(raw)
    p = os.path.join(os.path.dirname(out) or '.', 'LICENCES.json'); L = json.load(open(p)) if os.path.exists(p) else {}
    L[os.path.basename(out)] = dict(source=url, licence=licence, by=by, taken=f'{start}s +{len_}s'); json.dump(L, open(p, 'w'), indent=1, ensure_ascii=False); print('ok', out, f'{n / 1e6:.1f} MB')
def cutout(src, out):
    """GrabCut seeded by distance from the border colour; fringe pulled back 1px and decontaminated."""
    import cv2, numpy as np
    a = cv2.imread(src, cv2.IMREAD_UNCHANGED)[:, :, :3]; h, w = a.shape[:2]; bd = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)]); bg = np.median(bd, 0)
    lab = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(float); lb = cv2.cvtColor(np.uint8([[bg]]), cv2.COLOR_BGR2LAB)[0, 0].astype(float); d = np.sqrt((((lab - lb) * (.6, 1.6, 1.6)) ** 2).sum(2))
    m = np.where(d > 40, cv2.GC_FGD, np.where(d > 14, cv2.GC_PR_FGD, cv2.GC_BGD)).astype(np.uint8); cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK)
    k = np.uint8((m == 1) | (m == 3)); n, l, st, _ = cv2.connectedComponentsWithStats(k); k = np.uint8(l == 1 + st[1:, 4].argmax()); f = cv2.copyMakeBorder(k, 1, 1, 1, 1, cv2.BORDER_CONSTANT); cv2.floodFill(f, None, (0, 0), 2); k = np.uint8(f[1:-1, 1:-1] != 2)
    al = cv2.GaussianBlur(cv2.erode(k, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.1); al3 = np.maximum(al, .05)[:, :, None]; c = np.clip((a - bg * (1 - al3)) / al3, 0, 255); c = np.where(al3 > .97, a, c)
    y, x = np.where(al > .02); y0, y1, x0, x1 = max(0, y.min() - 4), y.max() + 5, max(0, x.min() - 4), x.max() + 5
    cv2.imwrite(out, np.dstack([c, al * 255]).astype(np.uint8)[y0:y1, x0:x1]); print('ok', out, f'object fills {k.mean() * 100:.0f}% of source')
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('a'); p.add_argument('b', nargs='?'); p.add_argument('--cap', type=float, default=50); p.add_argument('--start', type=float, default=0); p.add_argument('--len', type=float, default=8); p.add_argument('--licence', default='UNKNOWN'); p.add_argument('--by', default='UNKNOWN'); o = p.parse_args()
    if o.cmd == 'find': find(o.a, o.cap)
    elif o.cmd == 'get': get(o.a, o.b, o.cap, o.start, o.len, o.licence, o.by)
    elif o.cmd == 'cutout': cutout(o.a, o.b)
