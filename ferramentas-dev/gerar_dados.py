"""Gera dados/traducao.json (hash FNV-1a 64 da frase em inglês -> português) a partir do projeto de tradução.

Uso: python ferramentas-dev/gerar_dados.py "<pasta do projeto We Love Katamari REROLL+>"
O projeto tem lotes/_indice.json ([idx, inglês]) e traduzido.json ({idx: português}).
"""
import json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from wlkpt.patch import fnv1a64

proj = sys.argv[1]
ind = json.load(open(os.path.join(proj, "lotes", "_indice.json"), encoding="utf-8"))
tr = json.load(open(os.path.join(proj, "traduzido.json"), encoding="utf-8"))
out = {}
for idx, en in ind:
    pt = tr.get(str(idx))
    if pt is not None and en.strip():
        out[fnv1a64(en)] = pt
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados", "traducao.json")
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
print(len(out), "textos ->", os.path.normpath(dst))
