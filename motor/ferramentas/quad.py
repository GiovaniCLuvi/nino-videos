# quad.py video saida largura colunas t1 t2 ... : quadros exatos do video, grandes
import sys,subprocess,os
from PIL import Image,ImageDraw
v,o,w,c=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); ts=[float(x) for x in sys.argv[5:]]
from concurrent.futures import ThreadPoolExecutor
def g(t):
    p=f"/tmp/q_{os.getpid()}_{t:.3f}.png"; subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.3f}","-i",v,"-frames:v","1","-vf",f"scale={w}:-1",p]); im=Image.open(p).convert("RGB"); ImageDraw.Draw(im).text((6,6),f"{t:.2f}",fill=(255,0,0)); os.remove(p); return im
with ThreadPoolExecutor(4) as e: L=list(e.map(g,ts))
h=L[0].size[1]; W=Image.new("RGB",(w*c,h*-(-len(L)//c)))
for k,im in enumerate(L): W.paste(im,((k%c)*w,(k//c)*h))
W.save(o,quality=90); print(W.size)
