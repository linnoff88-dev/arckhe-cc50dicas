#!/usr/bin/env python3
"""Roteiro do vídeo completo 16:9 com avatar (as 50 técnicas num vídeo só, lives3) para o motor v1 do explicavideos.
Fala de cada técnica = gancho + fala do short (já conferidas na voz). Grava:
  ~/projetos/output/explica-cc50dicas-completo/roteiro/pt.json
  ~/projetos/explicavideos/examples/cc50dicas-completo.json
Uso: python3 scripts/gerar_video_completo.py"""
import json
import pathlib
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gerar_roteiros import CORRECOES  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path.home() / "projetos/output/explica-cc50dicas-completo"
EV = pathlib.Path.home() / "projetos/explicavideos"
EXTENSO = ["um", "dois", "três", "quatro", "cinco"]
NIVEL_FALA = {
    1: "Nível um: configure direito. Antes de pedir qualquer coisa, deixe o Claude Code ajustado para o modelo de hoje. Cada item leva poucos minutos.",
    2: "Nível dois: comunique melhor. Com a configuração limpa, o que você escreve passa a fazer a maior diferença.",
    3: "Nível três: gerencie como um funcionário. Até aqui o Claude melhora enquanto você olha. Este nível é o que deixa você parar de olhar.",
    4: "Nível quatro: escale. Quando o Claude prova o próprio trabalho, você pode rodar muito mais dele ao mesmo tempo, e passa de usuário a gerente de várias sessões.",
    5: "Nível cinco: automatize. Agora o Claude Code entra em sistemas reais, com regras que não dependem do modelo, isolamento, medição e supervisão.",
}


def curto(s, n=110):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def codigo(t):
    blocos = [c for c in t.get("codigo") or [] if c["rotulo"].lower() != "antes"]  # o exemplo ruim nunca vai para a tela
    if not blocos:
        return None
    linhas = blocos[0]["texto"].rstrip().split("\n")
    return "\n".join(linhas[:9] + (["…"] if len(linhas) > 9 else []))


def main():
    niveis = [yaml.safe_load(open(f)) for f in sorted((RAIZ / "base").glob("nivel*.yaml"))]
    cenas = [
        {"chapter": "Abertura", "title": "Ainda vigiando cada passo do Claude Code?", "kind": "statement",
         "labels": ["Aprova comando por comando", "Corrige o mesmo erro de novo", "Refaz o que ele disse que estava pronto"],
         "takeaway": "O método dos 5 níveis: sozinho, e certo.", "source": "ARCKHÉ AI · manual cc50dicas", "svg": None,
         "speech": "Você ainda vigia cada passo do Claude Code? Aprova comando por comando, corrige o mesmo erro de novo, "
                   "refaz o que ele disse que estava pronto? Com o método dos cinco níveis, ele trabalha sozinho, e certo. "
                   "Aqui estão as cinquenta técnicas, uma por uma, do ajuste básico até a automação."},
        {"chapter": "Abertura", "title": "O método dos 5 níveis", "kind": "steps",
         "labels": ["Configure", "Comunique", "Gerencie", "Escale", "Automatize"],
         "takeaway": "Tudo conferido na documentação oficial da Anthropic.", "source": "docs.anthropic.com · code.claude.com", "svg": None,
         "speech": "São cinco níveis: configure, comunique, gerencie, escale e automatize. Cada técnica foi conferida na documentação "
                   "oficial da Anthropic, e o comando pronto de cada uma está no manual grátis no arckhe ponto club."},
    ]
    for d in niveis:
        nv = d["nivel"]
        cap = f"Nível {nv} · {d['titulo']}"
        cenas.append({"chapter": cap, "title": f"Nível {nv}: {d['titulo']}", "kind": "statement",
                      "labels": [t["pt"] for t in d["tecnicas"]][:6],
                      "takeaway": curto(d["ideia"]), "source": "ARCKHÉ AI · manual cc50dicas", "svg": None, "speech": NIVEL_FALA[nv]})
        for t in d["tecnicas"]:
            c = {"chapter": cap, "title": f"{t['n']:02d} · {t['pt']}", "kind": "terminal" if codigo(t) else "statement",
                 "labels": [], "takeaway": curto(t["depois"]),
                 "source": " · ".join(r["t"] for r in t["refs"][:2]), "svg": None,
                 "speech": f"{t['short']['gancho']} {t['short']['fala']}"}
            if codigo(t):
                c["code"] = codigo(t)
            else:
                c["labels"] = [curto(p, 60) for p in t["passos"][:4]]
            cenas.append(c)
    cenas.append({"chapter": "Fecho", "title": "Qual você testa primeiro?", "kind": "statement",
                  "labels": ["Manual grátis em PT · EN · ES", "Comando pronto com botão de copiar", "PDF para baixar"],
                  "takeaway": "ARCKHÉ AI · manual cc50dicas, grátis", "source": "arckhe", "svg": None,
                  "speech": "Essas são as cinquenta técnicas. Qual delas você já usa, e qual vai testar primeiro? "
                            "O manual completo, com o comando de cada uma, está grátis no arckhe ponto club, direto na internet."})
    (OUT / "roteiro").mkdir(parents=True, exist_ok=True)
    (OUT / "roteiro/pt.json").write_text(json.dumps(cenas, ensure_ascii=False, indent=1))
    cfg = {
        "id": "cc50dicas-completo",
        "title": "Claude Code sozinho, e certo: o método dos 5 níveis",
        "source_repo": str(OUT), "output": str(OUT / "v1"), "languages": ["pt"],
        "scene_files": {"pt": str(OUT / "roteiro/pt.json")},
        "template": "TEMPLATE-AVATAR16", "profile": str(pathlib.Path.home() / ".cache/inemaccbot/perfil-heygen"),
        "max_chars": 4400, "balanced_blocks": True, "hyperframes": "0.8.77", "transcriber": "whisper-local",
        "whisper_prompt": "Nei Maldaner, ARCKHÉ AI, Claude Code, Claude, Anthropic, CLAUDE.md, hooks, MCP, skills, subagentes, "
                          "worktree, sandbox, deny, ultracode, barra goal, barra advisor, claude traço p, arckhe ponto club.",
        "corrections": CORRECOES,
    }
    (EV / "examples/cc50dicas-completo.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2))
    total = sum(len(c["speech"]) for c in cenas)
    print(f"{len(cenas)} cenas, {total} caracteres (~{total / 1080:.1f} min)")


if __name__ == "__main__":
    main()
