# retile.py pasta : junta as folhas m*.jpg (5x3) em folhas 8x4 menores r*.jpg
import sys, glob
from PIL import Image
d=sys.argv[1]; ims=[]
for f in sorted(glob.glob(d+'/m*.jpg')):
    im=Image.open(f); w,h=im.width//5,im.height//3
    for j in range(3):
        for i in range(5): ims.append(im.crop((i*w,j*h,(i+1)*w,(j+1)*h)).resize((225,400),Image.LANCZOS))
while ims and max(ims[-1].convert('L').resize((8,8)).getdata())<6: ims.pop()
for k in range(0,len(ims),32):
    b=ims[k:k+32]; W=Image.new('RGB',(1800,400*-(-len(b)//8)))
    for n,x in enumerate(b): W.paste(x,(225*(n%8),400*(n//8)))
    W.save(f'{d}/r{k//32}.jpg',quality=86)
print(len(ims),'quadros')
