import cv2,sys,numpy as np
v=sys.argv[1];c=cv2.VideoCapture(v);p=None;L=[];cut=0
while 1:
    o,f=c.read()
    if not o:break
    g=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(144,256),interpolation=cv2.INTER_AREA).astype(np.int16)
    if p is not None:
        d=np.abs(g-p);L.append(((d>8).mean()*100,d.mean()))
    p=g
a=np.array(L);cut=a[:,1]>22;s=a[~cut,0]
print(v.split('/')[-1],'dur',round(len(a)/30,1),'trocas/min',round(cut.sum()/(len(a)/1800),1),'| dentro da cena: mediana %pix',round(np.median(s),2),'media',round(s.mean(),2),'| quadros quase parados(<0.3%)',round((s<.3).mean()*100,1),'%')
