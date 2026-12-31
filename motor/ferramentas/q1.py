# q1.py modulo saida largura t1 t2 ... : quadros soltos em tamanho maior (olhar um detalhe)
import sys; sys.path[:0]=["/mnt/project-files/fabrica/estudio/motor","/mnt/project-files/fabrica/estudio/motor/pecas"]
import motor,base,importlib; from PIL import Image,ImageDraw; from multiprocessing import Pool
Z=importlib.import_module(sys.argv[1]); Z.gera() if hasattr(Z,"gera") else 0
cab,fr,V=motor.video(Z.EP); w=int(sys.argv[3]); h=w*16//9; ts=[float(a) for a in sys.argv[4:]]
def q(t):
    s,cr=base.novo_cr()
    try: V.quadro(cr,t)
    except Exception:
        import traceback; traceback.print_exc()
    s.flush(); im=Image.frombuffer("RGBA",(1080,1920),bytes(s.get_data()),"raw","BGRA",0,1).convert("RGB").resize((w,h),Image.LANCZOS); ImageDraw.Draw(im).text((4,4),f"{t:.2f}",fill=(255,0,0)); return im
if __name__=="__main__":
    with Pool(4) as p: ims=p.map(q,ts,chunksize=1)
    C=min(len(ims),max(1,1900//w)); W=Image.new("RGB",(w*C,h*-(-len(ims)//C)))
    for k,im in enumerate(ims): W.paste(im,((k%C)*w,(k//C)*h))
    W.save(sys.argv[2],quality=90); print(W.size)
