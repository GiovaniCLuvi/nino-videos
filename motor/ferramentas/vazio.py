"""vazio.py video modulo -> imagens com menos detalhe (candidatas a cenario pobre)"""
import sys, subprocess, os, numpy as np
R='/mnt/project-files/fabrica/estudio'; sys.path[:0]=[R+'/motor',R+'/motor/pecas',R]; os.chdir(R+'/motor'); import motor
from importlib import import_module
vid,mod=sys.argv[1],sys.argv[2]; sys.argv=sys.argv[:1]
for n in ("encena","natal","linha","vivo"):
    try: import_module(n)
    except Exception: pass
import_module(mod); import palco as PA
ts=sorted({round(p[0],3) for p in PA.PLANOS}|{round(c[0],3) for k in PA.CORTES.values() for c in k})+[71.75]
q=[(a+.7*(b-a),next(p[3] for p in reversed(PA.PLANOS) if p[0]<=a+1e-3)) for a,b in zip(ts,ts[1:])]
sel='+'.join(f'eq(n,{round(t*30)})' for t,_ in q)
r=subprocess.run(["ffmpeg","-v","error","-i",vid,"-vf",f"select='{sel}',scale=216:384","-vsync","0","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
A=np.frombuffer(r,np.uint8).reshape(-1,384,216).astype(float)
e=[(np.abs(np.diff(x,axis=0))[:, :-1]+np.abs(np.diff(x,axis=1))[:-1,:]>18).mean() for x in A]
for v,(t,n) in sorted(zip(e,q))[:28]: print(f"{v:.3f} {t:.2f} {n}")
print("mediana",round(float(np.median(e)),3))
