"""Grava o PT-BR no lugar do inglês nas tabelas de texto do jogo.

O jogo guarda os textos em ScriptableObjects (TextMessageTable, TextCommonTable, LoadMessage) dentro de
um bundle Addressables. Cada texto tem um slot por idioma; o português entra no slot "english".
A tradução vem em dados/traducao.json indexada pelo hash FNV-1a 64 da frase em inglês (UTF-16LE),
então o texto original do jogo não é distribuído: o instalador lê a frase na sua cópia, calcula o
hash e procura a tradução.
"""
import glob
import os

from .core import BUNDLES, carregar_dados

TABELAS = {"TextMessageTable", "TextCommonTable"}


def fnv1a64(s):
    h = 0xcbf29ce484222325
    for b in s.encode("utf-16-le"):
        h ^= b
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return f"{h:016x}"


def achar_bundle(game):
    achados = glob.glob(os.path.join(game, *BUNDLES.split("/"), "scriptableobject_assets_all_*.bundle"))
    if not achados:
        raise SystemExit("Não achei o arquivo de textos do jogo (scriptableobject_assets_all_*.bundle).")
    return BUNDLES + "/" + os.path.basename(achados[0])


def aplicar(bk, log=print):
    import UnityPy
    trad = carregar_dados("traducao.json")
    rel = achar_bundle(bk.game)
    orig = bk.original(rel)
    env = UnityPy.load(orig)
    trocados = faltando = 0

    def trocar(texto):
        nonlocal trocados, faltando
        if not texto or not texto.strip():
            return None
        pt = trad.get(fnv1a64(texto))
        if pt is None:
            faltando += 1
            return None
        trocados += 1
        return pt

    for o in env.objects:
        if o.type.name != "MonoBehaviour":
            continue
        try:
            classe = o.parse_as_object().m_Script.deref().parse_as_object().m_ClassName
        except Exception:
            continue
        if classe not in TABELAS and classe != "LoadMessage":
            continue
        arv = o.parse_as_dict()
        mudou = False
        if classe == "LoadMessage":
            for e in arv["list"]:
                pt = trocar(e["en"])
                if pt is not None:
                    e["en"] = pt; mudou = True
        else:
            for e in arv["datas"]:
                pt = trocar(e["texts"]["english"])
                if pt is not None:
                    e["texts"]["english"] = pt; mudou = True
                for ov in e.get("overrideTexts") or []:
                    pt = trocar(ov.get("english", ""))
                    if pt is not None:
                        ov["english"] = pt; mudou = True
        if mudou:
            o.save_typetree(arv)

    dados = env.file.save(packer="lz4")
    with open(bk.atual(rel), "wb") as f:
        f.write(dados)
    bk.registrar(rel)
    log(f"  {trocados} textos em português" + (f" ({faltando} sem tradução, ficam em inglês)" if faltando else ""))
