# vaos2.py vivoNN limite total : espacos entre trocas de imagem, contando os cortes de dentro (T(x) - 1e-3)
import re,sys
s=open(f"/mnt/project-files/fabrica/estudio/motor/pecas/{sys.argv[1]}.py").read(); lim=float(sys.argv[2]); tot=float(sys.argv[3])
bl=re.split(r"\n@pl\(",s)[1:]; cs=[]
for b in bl:
    ini=float(re.match(r"\s*([\d.]+)",b).group(1)); nome=re.search(r"def (\w+)",b).group(1); cs.append((ini,nome))
    cab=b[:b.index("def ")]; m=re.search(r"cortes=\[(.*)\]",cab,re.S)
    if m: cs+= [(float(x),nome) for x in re.findall(r"\(\s*(\d+\.\d+)\s*,\s*(?:\(|None|lambda)",m.group(1))]
    cs+=[(float(x),nome) for x in re.findall(r"T\((\d+\.\d+)\)\s*-\s*1e-3",b)]
    if re.search(r"\bet = \(\(",b): cs+=[(float(x),nome) for x in re.findall(r"\((\d+\.\d+), \"(?:dia|chuva|noite|poente)\"",b)]
u=sorted({round(a,2):n for a,n in cs}.items()); u=[(a,n) for i,(a,n) in enumerate(u) if i==0 or a-u[i-1][0]>.12]
print(len(bl),"planos",len(u),"trocas de imagem,",round(len(u)/tot*60,1),"por minuto")
for (a,n),(b,_) in zip(u,u[1:]+[(tot,"fim")]):
    if b-a>lim: print(f"{a:6.2f} -> {b:6.2f}  {b-a:.2f}s  {n}")
