"""Atalho para as pecas chamarem pers()/peca() do motor que esta rodando (evita importar o motor duas vezes)."""
import sys


def _m():
    m = sys.modules.get("__main__")
    if m is None or not hasattr(m, "_uma_cena"):
        import motor as m
    return m


def pers(n): return _m().pers(n)
def peca(n): return _m().peca(n)
