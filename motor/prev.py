import sys; sys.path.insert(0,'/mnt/project-files/fabrica/estudio/motor'); sys.argv=['x']
import motor, base, inspect
from PIL import Image, ImageDraw
from multiprocessing import Pool
import json
dur={}
def go(a):
    n,k=a
    import encena
    surf,cr=base.novo_cr()
    try:
        getattr(encena,n)()(cr,k*1.7,1.7); 
    except Exception as e:
        import traceback; return n,k,None,traceback.format_exc()[-600:]
    surf.flush(); return n,k,Image.frombuffer("RGBA",(1080,1920),bytes(surf.get_data()),"raw","BGRA",0,1).convert("RGB").resize((236,420)),''
if __name__=='__main__':
    import encena,re,os
    names=os.environ.get('N','').split() or [n for n in dir(encena) if re.match(os.environ.get('R','n'),n)]
    ks=[float(x) for x in os.environ.get("K","0,0.35,0.85").split(",")]
    with Pool(4) as p: R=p.map(go,[(n,k) for n in names for k in ks])
    err={r[0]:r[3] for r in R if r[3]}
    for n,e in err.items(): print(n,e)
    cols=9; import math
    for pg in range(math.ceil(len(R)/27)):
        B=R[pg*27:pg*27+27]; im=Image.new('RGB',(cols*236,3*420),'white'); d=ImageDraw.Draw(im)
        for i,(n,k,x,e) in enumerate(B):
            if x: im.paste(x,((i%cols)*236,i//cols*420)); d.text(((i%cols)*236+6,i//cols*420+4),n,fill='red')
        im.save(f'/tmp/fr/prev{pg}.jpg',quality=85)
    print(len(names))
