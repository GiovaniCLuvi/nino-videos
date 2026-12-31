# fx.py arquivo < json-like python list de pares (stdin): troca exata, avisa se nao achou 1 vez
import sys, io
D = "/mnt/project-files/fabrica/estudio/motor/pecas/"; fn = D + sys.argv[1]; s = io.open(fn, encoding="utf-8").read(); prs = eval(sys.stdin.read())
for a, b in prs:
    n = s.count(a); s = s.replace(a, b) if n == 1 else s; n != 1 and print("!!", n, repr(a[:110]))
io.open(fn, "w", encoding="utf-8").write(s)
