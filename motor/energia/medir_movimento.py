import sys, subprocess, numpy as np, json
W,H=144,256
def frames(p):
    pr=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    while True:
        b=pr.stdout.read(W*H)
        if len(b)<W*H: break
        yield np.frombuffer(b,np.uint8).astype(np.int16)
def an(p):
    prev=None; d=[]; area=[]
    for f in frames(p):
        if prev is not None:
            a=np.abs(f-prev); d.append(a.mean()); area.append((a>12).mean())
        prev=f
    d=np.array(d); area=np.array(area); n=len(d)
    cut=d>25
    # time between cuts
    ci=np.where(cut)[0]
    gaps=np.diff(ci)/30 if len(ci)>1 else np.array([0])
    # longest stretch with ~no motion (area<0.3%)
    still=area<0.003
    runs=[];r=0
    for s in still:
        if s: r+=1
        else:
            if r: runs.append(r); r=0
    if r: runs.append(r)
    runs=np.array(runs or [0])/30
    # per second: fraction of seconds where moving area >2% on avg
    secs=n//30
    sec_area=np.array([area[i*30:(i+1)*30].mean() for i in range(secs)])
    return dict(arq=p.split('/')[-1],dur=round(n/30,1),
      quadros_iguais_pct=round(100*(d<0.3).mean(),1),
      quadros_parados_pct=round(100*still.mean(),1),
      area_mexendo_media_pct=round(100*area[~cut].mean(),2),
      cortes_por_min=round(cut.sum()/(n/30)*60,1),
      seg_entre_cortes_mediana=round(float(np.median(gaps)),2),
      maior_trecho_parado_s=round(float(runs.max()),2),
      trechos_parados_maior_1s=int((runs>=1).sum()),
      seg_com_pouco_movimento_pct=round(100*(sec_area<0.01).mean(),1))
for p in sys.argv[1:]:
    print(json.dumps(an(p),ensure_ascii=False),flush=True)
