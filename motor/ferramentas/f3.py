# f3.py modulo t0 t1 saida [n por corte] [largura] : quadros por corte, direto do modulo (gera o .ep antes)
import sys; sys.path[:0]=["/mnt/project-files/fabrica/estudio/motor","/mnt/project-files/fabrica/estudio/motor/pecas"]
import motor,motor_ref,base,importlib; from PIL import Image,ImageDraw; from multiprocessing import Pool
Z=importlib.import_module(sys.argv[1]); import palco
if hasattr(Z,"gera"): Z.gera()
cab,fr,V=motor.video(Z.EP)
Z=importlib.import_module(sys.argv[1])
t0,t1=float(sys.argv[2]),float(sys.argv[3]); n=int(sys.argv[5]) if len(sys.argv)>5 else 3; w=int(sys.argv[6]) if len(sys.argv)>6 else 270; h=w*16//9
F=sorted({p[0] for p in palco.PLANOS}|{a for v in palco.CORTES.values() for a,_ in v if a}|{V.total})
ts=[]
for a,b in zip(F,F[1:]):
    if t0-1e-3<=a<t1: ts+=[a+.02+(b-a-.05)*i/max(1,n-1) for i in range(n)]
import sys as _s; _s.path.append("/mnt/project-files/fabrica/estudio"); import legenda; from PIL import ImageFont
import glob; FT=ImageFont.truetype([f for f in glob.glob("/mnt/project-files/fabrica/fontes/*") if "redoka" in f][0],int(88*w/1080)); BL=legenda.blocos(V.palavras)
def leg(im,t):
    b=[k for k in BL if k[0][1]<=t]
    if not b or t>b[-1][-1][2]+.6: return im
    ImageDraw.Draw(im).text((w/2,1480*w/1080)," ".join(x[0].strip(".,;:") for x in b[-1]),font=FT,fill="white",stroke_width=max(1,int(8*w/1080)),stroke_fill="#1A1A30",anchor="ms"); return im
def q(t):
    s,cr=base.novo_cr()
    try: V.quadro(cr,t)
    except Exception:
        import traceback; traceback.print_exc()
    s.flush(); im=Image.frombuffer("RGBA",(1080,1920),bytes(s.get_data()),"raw","BGRA",0,1).convert("RGB").resize((w,h),Image.LANCZOS); leg(im,t); ImageDraw.Draw(im).text((4,4),f"{t:.2f}",fill=(255,0,0)); return im
if __name__=="__main__":
    with Pool(4) as p: ims=p.map(q,ts,chunksize=2)
    C=min(max(n*max(1,round(1900/w/n)),n),len(ims)); W=Image.new("RGB",(w*C,h*-(-len(ims)//C)))
    for k,im in enumerate(ims): W.paste(im,((k%C)*w,(k//C)*h))
    W.save(sys.argv[4],quality=88); print(len(ts),W.size)
