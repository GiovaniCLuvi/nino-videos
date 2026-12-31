# quieto.py video.mp4 modulo roteiro.ep : quais planos ficam parados demais e quais mexem mais
import cv2,sys,numpy as np
sys.path[:0]=["/mnt/project-files/fabrica/estudio/motor","/mnt/project-files/fabrica/estudio/motor/pecas"]
c=cv2.VideoCapture(sys.argv[1]);p=None;L=[]
while 1:
    o,f=c.read()
    if not o:break
    g=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(144,256),interpolation=cv2.INTER_AREA).astype(np.int16)
    if p is not None: d=np.abs(g-p);L.append(((d>8).mean()*100,d.mean()))
    p=g
a=np.array(L); np.save("mov3.npy",a)
import motor,motor_ref; motor.video(sys.argv[3])
import importlib,palco; importlib.import_module(sys.argv[2])
P=palco.PLANOS; fim=[p[0] for p in P[1:]]+[71.75]; R=[]
for q,b in zip(P,fim):
    i,j=int(q[0]*30)+1,int(b*30)-1; s=a[i:j]; s=s[s[:,1]<22]
    if len(s): R.append((np.median(s[:,0]),(s[:,0]<.3).mean()*100,q[0],q[3],b-q[0]))
print("PARADOS"); [print(f"{t:6.2f} {n:16s} dura {d:.2f}  mediana {m:5.2f}%  parado {z:3.0f}%") for m,z,t,n,d in sorted(R,key=lambda r:(-r[1],r[0]))[:34]]
