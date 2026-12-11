#!/usr/bin/env python3
"""Retraduz só as técnicas indicadas (inteiras) para EN e ES pelo arckhe-traduz e troca no base/<lang>/nivelN.yaml.
Uso: python3 scripts/traduzir_tecnicas.py N [N ...]
Preserva as outras técnicas do nível (inclusive correções manuais)."""
import concurrent.futures as cf
import pathlib
import subprocess
import sys

import yaml

RAIZ = pathlib.Path(__file__).resolve().parent.parent
NOME = {"en": "inglês (en-US)", "es": "espanhol (neutro latino-americano)"}
REGRAS = """Traduza o YAML abaixo (uma técnica) do português para {lang}.
Regras:
- Devolva SOMENTE o YAML traduzido, sem cercas de código e sem comentário.
- Mesma estrutura, mesmas chaves (em português), mesma ordem.
- NÃO traduza: slug, en, tipo, status, n, dificuldade, estado, u (URLs), lang, comandos, flags, caminhos, chaves JSON, código e nomes de produtos (Claude Code, MCP, Opus, Fable, Sonnet, Haiku).
- O campo "pt" recebe o nome da técnica no idioma de destino.
- Em "short", fala natural para narração, curta, com o mesmo sentido.
- Valores com ": " vão entre aspas duplas.

"""


def localizar(n):
    for arq in sorted((RAIZ / "base").glob("nivel*.yaml")):
        for t in yaml.safe_load(arq.read_text())["tecnicas"]:
            if t["n"] == n:
                return arq.name, t
    raise SystemExit(f"técnica {n} não existe")


def traduzir(lang, t):
    erro = None
    for _ in range(3):
        try:
            return _traduzir(lang, t)
        except Exception as e:  # tradução com estrutura quebrada: tenta de novo
            erro = e
    raise SystemExit(f"{lang} {t['n']}: {erro}")


def _traduzir(lang, t):
    pedido = REGRAS.format(lang=NOME[lang]) + yaml.safe_dump(t, allow_unicode=True, sort_keys=False, width=1000)
    out = subprocess.run(["arckhe-traduz"], input=pedido, capture_output=True, text=True, timeout=900).stdout.strip()
    out = out.removeprefix("```yaml").removeprefix("```").removesuffix("```").strip()
    novo = yaml.safe_load(out)
    if isinstance(novo, list):
        novo = novo[0]
    assert novo["n"] == t["n"] and set(novo) == set(t), f"estrutura mudou: {set(novo) ^ set(t)}"
    return novo


def main():
    ns = [int(x) for x in sys.argv[1:]]
    tarefas = {}
    with cf.ThreadPoolExecutor(6) as ex:
        for n in ns:
            arq, t = localizar(n)
            for lang in ("en", "es"):
                tarefas[ex.submit(traduzir, lang, t)] = (lang, arq, n)
        res = {}
        for f in cf.as_completed(tarefas):
            lang, arq, n = tarefas[f]
            res[(lang, arq, n)] = f.result()
            print("ok", lang, n, flush=True)
    for (lang, arq, n), novo in res.items():
        p = RAIZ / "base" / lang / arq
        d = yaml.safe_load(p.read_text())
        velho = next((x for x in d["tecnicas"] if x["n"] == n), None)
        _, pt = localizar(n)
        if velho:  # código que o tradutor devolveu igual ao PT mantém a tradução feita antes (correção manual)
            for i, c in enumerate(novo.get("codigo", [])):
                if i < len(velho["codigo"]) and i < len(pt["codigo"]) and c["texto"] == pt["codigo"][i]["texto"] \
                        and velho["codigo"][i]["texto"] != pt["codigo"][i]["texto"]:
                    c["texto"] = velho["codigo"][i]["texto"]
        d["tecnicas"] = [novo if x["n"] == n else x for x in d["tecnicas"]]
        p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=120))


if __name__ == "__main__":
    main()
