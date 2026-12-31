# lupa.py video modulo prefixo [largura=380] [colunas=5] [linhas=3] [t0 t1] : 2 quadros grandes por corte (30% e 85%), para achar defeito de desenho
import sys,subprocess,os,importlib; sys.path[:0]=["/mnt/project-files/fabrica/estudio/motor","/mnt/project-files/fabrica/estudio/motor/pecas"]
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
import motor,motor_ref,base,palco
Z=importlib.import_module(sys.argv[2]); cab,fr,V=motor.video(Z.EP)
v,o=sys.argv[1],sys.argv[3]; w=int(sys.argv[4]) if len(sys.argv)>4 else 380; c=int(sys.argv[5]) if len(sys.argv)>5 else 5; l=int(sys.argv[6]) if len(sys.argv)>6 else 3
t0,t1=(float(sys.argv[7]),float(sys.argv[8])) if len(sys.argv)>8 else (0,999)
F=sorted({p[0] for p in palco.PLANOS}|{a for q in palco.CORTES.values() for a,_ in q if a}|{V.total}); ts=[]
for a,b in zip(F,F[1:]):
    if t0<=a<t1: ts+=[a+(b-a)*.6] if b-a<.42 else [a+(b-a)*.28,a+(b-a)*.86]
def g(t):
    p=f"/tmp/l_{os.getpid()}_{t:.3f}.png"; subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.3f}","-i",v,"-frames:v","1","-vf",f"scale={w}:-1",p]); im=Image.open(p).convert("RGB"); ImageDraw.Draw(im).text((6,6),f"{t:.2f}",fill=(255,0,0)); os.remove(p); return im
with ThreadPoolExecutor(6) as e: L=list(e.map(g,ts))
h=L[0].size[1]; n=c*l
for s in range(0,len(L),n):
    S=L[s:s+n]; W=Image.new("RGB",(w*c,h*-(-len(S)//c)))
    for k,im in enumerate(S): W.paste(im,((k%c)*w,(k//c)*h))
    W.save(f"{o}{s//n:02d}.jpg",quality=88)
print(len(ts),"quadros",-(-len(L)//n),"folhas")
