# parte.py folha.jpg n : corta a folha em n pedacos de linhas inteiras (cada um cabe na tela sem encolher)
import sys; from PIL import Image
im=Image.open(sys.argv[1]); n=int(sys.argv[2]); h=384; L=im.size[1]//h; k=-(-L//n)
for i in range(n):
    if i*k<L: im.crop((0,i*k*h,im.size[0],min(L,(i+1)*k)*h)).save(sys.argv[1].replace(".jpg",f"_{i+1}.jpg"),quality=88)
print(L,k)
