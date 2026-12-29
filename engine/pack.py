"""After Effects hand-off: every layer as a PNG with baked 3D keyframes, scene plates, stems, build.jsx.
Type that writes itself and live UI arrive as their rest frame; the scene plate shows the intended motion."""
from core import *; import json, shutil
def run(f, O):
    D = O + '/ae'; shutil.rmtree(D, ignore_errors=True); os.makedirs(D + '/layers'); comps = []
    for k, o in enumerate(f.scenes):
        n = int(o['dur'] * FPS); R = {}; r = o.get('rest', o['dur'] * .62)
        for i in range(0, n + 1, 2):
            u = min(i / FPS, o['dur'] - 1e-3); f.now = o['t0'] + u; s = f.build(k, u)
            for L in s.layers:
                q = (F - L.z) / F; e = R.setdefault(L.name, dict(name=L.name, z=L.z, keys=[])); e['keys'].append([u, W / 2 + (L.x - s.cam.x) * q, H / 2 + (L.y - s.cam.y) * q, -(L.z + s.cam.push), 50 * q * L.scale, L.rx, L.ry, L.rz, L.op * 100, round(f.focus_blur(s, L), 2)])
                if 'png' not in e or abs(u - r) < 1 / FPS:
                    m = 20; S = skia.Surface(int(L.w * 2 + 2 * m), int(L.h * 2 + 2 * m)); c = S.getCanvas(); c.translate(m, m); c.scale(2, 2); L.draw(c, L.w, L.h); p = f'layers/{k:02d}_{re_(L.name)}.png'; S.makeImageSnapshot().save(f'{D}/{p}', skia.kPNG); e['png'] = p
        comps.append(dict(name=f"{k:02d} {o['name']}", t0=o['t0'], dur=o['dur'], by=o['by'], layers=sorted(R.values(), key=lambda x: x['z'])))
    for x in ('music', 'effects', 'voice', 'mix'):
        if os.path.exists(f'{O}/{x}.wav'): shutil.copy(f'{O}/{x}.wav', D)
    if os.path.exists(O + '/preview.mp4'): shutil.copy(O + '/preview.mp4', D)
    open(D + '/build.jsx', 'w').write('var D=' + json.dumps(dict(name=f.name, w=W, h=H, fps=FPS, dur=f.dur, F=F, comps=comps)) + ''';
(function(){app.beginUndoGroup("build");var base=File($.fileName).parent.fsName+"/";function imp(p){return app.project.importFile(new ImportOptions(File(base+p)));}
var M=app.project.items.addComp(D.name,D.w,D.h,1,D.dur,D.fps);
for(var i=0;i<D.comps.length;i++){var c=D.comps[i],C=app.project.items.addComp(c.name,D.w,D.h,1,c.dur,D.fps);var cam=C.layers.addCamera("cam",[D.w/2,D.h/2]);cam.autoOrient=AutoOrientType.NO_AUTO_ORIENT;cam.property("Position").setValue([D.w/2,D.h/2,-D.F]);cam.property("Zoom").setValue(D.F);
for(var j=0;j<c.layers.length;j++){var l=c.layers[j],a=C.layers.add(imp(l.png));a.name=l.name;a.threeDLayer=true;a.motionBlur=true;var b=a.property("Effects").addProperty("ADBE Gaussian Blur 2");var T=[],P=[],S=[],X=[],Y=[],Z=[],O=[],B=[];for(var k=0;k<l.keys.length;k++){var q=l.keys[k];T.push(q[0]);P.push([q[1],q[2],q[3]]);S.push([q[4],q[4],q[4]]);X.push(q[5]);Y.push(q[6]);Z.push(q[7]);O.push(q[8]);B.push(q[9]*2);}
a.property("Position").setValuesAtTimes(T,P);a.property("Scale").setValuesAtTimes(T,S);a.property("X Rotation").setValuesAtTimes(T,X);a.property("Y Rotation").setValuesAtTimes(T,Y);a.property("Z Rotation").setValuesAtTimes(T,Z);a.property("Opacity").setValuesAtTimes(T,O);b.property(1).setValuesAtTimes(T,B);a.inPoint=T[0];}
C.motionBlur=true;var m=M.layers.add(C);m.startTime=c.t0;m.property("Marker").setValueAtTime(c.t0,new MarkerValue("enters by: "+c.by));}
var A=["music.wav","effects.wav","voice.wav"];for(var n=0;n<A.length;n++)if(File(base+A[n]).exists)M.layers.add(imp(A[n]));app.endUndoGroup();})();''')
    shutil.make_archive(O + '/ae-pack', 'zip', D); print(O + '/ae-pack.zip')
def re_(s): return ''.join(c if c.isalnum() else '-' for c in s)[:32]
