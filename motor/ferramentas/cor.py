# cor.py video... : volume, cor e brilho de cada video em uma linha. Meta do Nino: croma 68 a 86, sat 37 ou mais, -14 LUFS, pico ate -1
import sys, subprocess, re, numpy as np
def cor(f, n=60):
    d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    r = subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps={n/d:.4f},scale=216:384:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    a = np.frombuffer(r,np.uint8).reshape(-1,384,216,3).astype(float)
    R,G,B = a[...,0],a[...,1],a[...,2]; mx,mn = a.max(-1),a.min(-1); sat = np.where(mx>0,(mx-mn)/np.maximum(mx,1),0); Y = .2126*R+.7152*G+.0722*B
    rg,yb = R-G,.5*(R+G)-B; cf = np.array([np.hypot(rg[i].std(),yb[i].std())+.3*np.hypot(rg[i].mean(),yb[i].mean()) for i in range(len(a))])
    cro = (mx-mn)
    return dict(brilho=Y.mean(),sat=100*sat.mean(),croma=cro.mean(),cores=cf.mean(),p5=np.percentile(Y,5),p95=np.percentile(Y,95),contraste=np.mean([y.std() for y in Y]))
def som(f):
    t = subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    g = lambda k: float(re.findall(k+r'\s*(-?[\d.]+)',t)[-1]); return dict(I=g('I:'),LRA=g('LRA:'),pico=g('Peak:'))
for f in sys.argv[1:]:
    c,s = cor(f),som(f); print(f"{f.split('/')[-1][:34]:34s} brilho {c['brilho']:5.1f} sat {c['sat']:4.1f} croma {c['croma']:5.1f} cores {c['cores']:5.1f} contraste {c['contraste']:4.1f} p5 {c['p5']:5.1f} p95 {c['p95']:5.1f} | {s['I']:5.1f} LUFS LRA {s['LRA']:4.1f} pico {s['pico']:5.1f}")
