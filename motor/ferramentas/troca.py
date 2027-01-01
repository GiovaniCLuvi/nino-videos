"""troca.py: troca o corpo inteiro de uma funcao (do 'def nome(' ate a proxima linha em branco dupla) num arquivo."""
import re
def troca(arq, nome, novo):
    s=open(arq).read(); m=re.search(r"^def "+nome+r"\(.*?(?=\n\n\n)", s, re.S|re.M); assert m, nome
    s=s[:m.start()]+novo.strip("\n")+s[m.end():]; open(arq,"w").write(s)
def sub(arq, a, b, n=1):
    s=open(arq).read(); assert s.count(a)==n,(s.count(a),a[:120]); open(arq,"w").write(s.replace(a,b))
def trocapl(arq, nome, novo):
    """troca o plano inteiro: a linha @pl(...) e a funcao."""
    s=open(arq).read(); m=re.search(r"^@pl\([^\n]*\ndef "+nome+r"\(.*?(?=\n\n\n)", s, re.S|re.M); assert m, nome
    s=s[:m.start()]+novo.strip("\n")+s[m.end():]; open(arq,"w").write(s)
