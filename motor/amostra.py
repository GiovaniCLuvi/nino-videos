# amostra.py ID [ini passo n] -> /tmp/fr/am_ID.jpg : quadros com a fala embaixo, sem renderizar
import sys,os,glob; os.chdir('/mnt/project-files/fabrica/estudio/motor'); sys.path.insert(0,'.')
ID=sys.argv[1]; a=[float(x) for x in sys.argv[2:]]; sys.argv=['x']
import motor,base
from PIL import Image,ImageDraw,ImageFont
cab,fr,V=motor.video(glob.glob(f'roteiros/{ID}-*.ep')[0])
ini,passo,n=(a+[None]*3)[:3] if a else (0.15,None,36)
n=int(n or 36); passo=passo or (V.total-ini)/n
C=12; im=Image.new('RGB',(C*166,((n-1)//C+1)*316),'white'); d=ImageDraw.Draw(im); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',11)
surf,cr=base.novo_cr()
for i in range(n):
    t=ini+i*passo
    if t>=V.total: break
    V.quadro(cr,t); surf.flush()
    q=Image.frombuffer('RGBA',(1080,1920),bytes(surf.get_data()),'raw','BGRA',0,1).convert('RGB').resize((166,295))
    x,y=(i%C)*166,i//C*316; im.paste(q,(x,y)); s=' '.join(w for w,p,b in V.palavras if t-.7<=p<=t+.5); d.text((x+2,y+297),f'{t:.0f} {s}'[:29],fill='black',font=ft)
im.save(f'/tmp/fr/am_{ID}.jpg',quality=86)
