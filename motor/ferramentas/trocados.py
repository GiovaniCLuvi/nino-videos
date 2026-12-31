"""trocados.py antes.py depois.py : lista os numeros que o reloja2 trocou em lugares que nao parecem tempo (pra conferir a mao)."""
import re, sys
a, b = (open(p).read() for p in sys.argv[1:3]); R = re.compile(r'(?<![\w.#-])\d+\.\d+(?![\w.])')
A, B = list(R.finditer(a)), list(R.finditer(b)); 
if len(A) != len(B): print('!! quantidade diferente', len(A), len(B))
n = 0
for x, y in zip(A, B):
    if x.group() == y.group(): continue
    n += 1; pre = a[max(0, x.start() - 46):x.start()]; pos = a[x.end():x.end() + 22]
    lin = a.count('\n', 0, x.start()) + 1
    if re.search(r'(\bT\(|@pl\()$', pre): continue
    if re.search(r'cortes=\[[^\]]*$', a[max(0, x.start() - 400):x.start()].split('\n')[-1]) and re.search(r'\($', pre): continue
    if re.search(r'\b(k01|ek|es|eo|pop_|bate_|sobe_|pulo_|janela|entre|vai|ease)\(\w+, (\d+\.\d+, )?$', pre): continue
    if re.search(r'\bt\s*(<|>|<=|>=|-)\s*$', pre): continue
    if re.search(r':-\d+@$', pre): continue
    if re.search(r'(<|<=)\s*$', pre) or re.match(r'\s*(<=?)\s*t\b', pos): continue
    print(f'{lin}: ...{pre.strip()}[{x.group()} -> {y.group()}]{pos.strip()}'.replace('\n', ' / '))
print(n, 'trocados')
