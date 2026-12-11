#!/usr/bin/env python3
"""Gera, da base, os roteiros dos vídeos curtos (9:16) no formato do motor cardshorts.

Saída por técnica:
  videos/individuais/NN-slug/roteiro.yaml   roteiro do cardshorts (5 cenas, voz do Nei, legenda)
  videos/individuais/NN-slug/post.json      título e descrição para o YouTube (fila do x3)
  videos/roteiros/NN-slug.md                roteiro legível (fala + o que aparece na tela)

Uso: python3 scripts/gerar_roteiros.py [N ...]
"""
import html
import json
import pathlib
import re
import sys

import yaml

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/"
VERSAO_CC = "2.1.337"
# Configuração exata usada no teste, quando difere do exemplo da base (a tela da prova tem de bater com o resultado).
PROVA_CODIGO = {27: (".claude/settings.json do teste", '{\n  "permissions": {\n    "deny": ["Bash(git log *)"]\n  }\n}')}
# Saída real dos testes (pasta evidencias/), mostrada na cena da prova.
PROVA = {
    5: "IMPORTANTE!!! NUNCA… → regra com motivo + trava (prompt-audit)",
    6: "npm test num projeto Python → apontado como desatualizado",
    7: "4 achados · diff proposto (não aplicado)",
    27: "Permission to use Bash with command git log --oneline has been denied.",
    40: "PreToolUse:Write hook error: Bloqueado pelo hook: arquivo .env é protegido",
    42: '{"structured_output": {"linguagem": "Python", "arquivos": 1}}',
    43: '{"linguagem": "Python", "arquivos": 1}',
    44: ".claude/worktrees/teste-wt  [worktree-teste-wt]",
    46: '"total_cost_usd": 0.43, "num_turns": 4',
    49: "PASSOU",
    50: "Permission … has been denied. · Bloqueado pelo hook",
}

ESTILO = """<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@600;800&display=block');
.cc{position:absolute;inset:0;background:#0c0c10;color:#e9e9ee;font-family:Inter,sans-serif}
.cc .glow{position:absolute;right:-300px;top:-300px;width:1100px;height:1100px;border-radius:50%;background:radial-gradient(closest-side,var(--c),transparent 70%);opacity:.22}
.cc .topo{position:absolute;left:70px;right:70px;top:110px;display:flex;justify-content:space-between;align-items:center;font-family:Sora;font-weight:800;font-size:34px;letter-spacing:4px;color:var(--c)}
.cc .topo .m{color:#9a9aa6;letter-spacing:2px;font-size:30px}
.cc .nn{font-family:Sora;font-weight:800;color:#0c0c10;background:var(--c);border-radius:22px;display:inline-block;padding:6px 30px;font-size:120px;line-height:1.1}
.cc h1{font-family:Sora;font-weight:800;letter-spacing:-2px;line-height:1.05}
.cc .y{color:#FACC15}.cc .k{color:var(--c)}
.cc .rod{position:absolute;left:70px;right:70px;bottom:70px;display:flex;justify-content:space-between;font-family:Sora;font-weight:800;font-size:30px;color:#9a9aa6}
.cc .rod b{color:#FACC15}
.cc .term{position:absolute;left:60px;right:60px;background:#0a0a0e;border:3px solid #272730;border-radius:30px;overflow:hidden;box-shadow:0 40px 90px -30px #000}
.cc .term .bar{height:70px;background:#16161e;display:flex;align-items:center;gap:16px;padding:0 30px}
.cc .term .bar i{width:22px;height:22px;border-radius:50%;background:#3a3a46;display:block}
.cc .term .bar span{margin-left:18px;color:#9a9aa6;font-size:28px;font-family:'JetBrains Mono',monospace}
.cc .term pre{margin:0;padding:34px 36px;font-family:'JetBrains Mono',monospace;font-size:40px;line-height:1.45;color:#e9e9ee;white-space:pre-wrap;word-break:break-word}
.cc .term pre .p{color:var(--c)}
.cc .selo{position:absolute;left:70px;font-family:Sora;font-weight:800;font-size:36px;padding:14px 26px;border-radius:16px;border:4px solid;display:inline-block}
.cc .chip{display:inline-block;font-family:Sora;font-weight:800;font-size:30px;letter-spacing:2px;border:3px solid #272730;border-radius:999px;padding:8px 24px;color:#9a9aa6;margin:0 12px 12px 0}
.cc .box{position:absolute;left:60px;right:60px;border-radius:30px;padding:40px 44px;background:#16161e;border:3px solid #272730}
.cc .box .r{font-family:Sora;font-weight:800;font-size:32px;letter-spacing:4px;margin-bottom:16px}
.cc .box p{font-size:58px;line-height:1.25;font-weight:600}
</style>"""


CORRECOES = {"enema": "arckhe", "cloud": "Claude", "claud": "Claude", "antropik": "Anthropic", "antropic": "Anthropic", "entropic": "Anthropic", "anthropique": "Anthropic", "antrópico": "Anthropic", "clóvis": "Claude", "cláudio": "Claude", "nino": "deny", "dinai": "deny", "cloudmd": "CLAUDE.md", "claudemd": "CLAUDE.md", "comit": "commit", "chip": "ship"}  # palavra ouvida errada pelo Whisper → grafia certa

def e(s):
    return html.escape(str(s))


def frases(texto):
    partes = re.split(r"(?<=[.?!:])\s+", texto.strip())
    return [p for p in partes if p]


def em_tres(texto):
    fs = frases(texto)
    if len(fs) < 3:
        fs = re.split(r"(?<=,)\s+", texto.strip())
    alvo = len(texto) / 3
    grupos, atual = [], ""
    for f in fs:
        if atual and len(atual) >= alvo * 0.8 and len(grupos) < 2:
            grupos.append(atual.strip())
            atual = ""
        atual += " " + f
    grupos.append(atual.strip())
    while len(grupos) < 3:  # parte o maior
        g = max(range(len(grupos)), key=lambda i: len(grupos[i]))
        ws = grupos[g].split()
        meio = len(ws) // 2
        grupos[g:g + 1] = [" ".join(ws[:meio]), " ".join(ws[meio:])]
    return grupos[:3]


def destaque(gancho):
    """Manchete do quadro 0: a frase de gancho, com as 2 palavras mais longas em amarelo."""
    ws = gancho.split()
    longas = sorted({w.strip(".,?!") for w in ws if len(w.strip(".,?!")) >= 6}, key=len, reverse=True)[:2]
    out = []
    for w in ws:
        base = w.strip(".,?!")
        out.append(f'<span class="y">{e(w)}</span>' if base in longas else e(w))
    return " ".join(out)


def tam_titulo(txt, maxi=118, mini=70):
    n = len(txt)
    return max(mini, min(maxi, int(maxi * (40 / max(n, 40)) ** 0.5)))


def term(codigo, max_linhas=9):
    linhas = []
    for c in codigo[:2]:
        for ln in c["texto"].splitlines():
            linhas.append(ln)
        linhas.append("")
    linhas = [l for l in linhas][:max_linhas]
    while linhas and not linhas[-1]:
        linhas.pop()
    out = []
    for ln in linhas:
        # cada palavra inteira numa linha só: "--force" não quebra no hífen
        txt = re.sub(r"\S+", lambda m: f'<span style="white-space:nowrap">{m.group(0)}</span>', e(ln))
        if ln.startswith(("/", "claude", "ffmpeg", "!")):
            out.append(f'<span class="p">›</span> {txt}')
        else:
            out.append(txt)
    return "\n".join(out)


def cenas(t, nv):
    c = nv["cor"]
    topo = f'<div class="topo"><span>NÍVEL {nv["nivel"]} · {e(nv["titulo"].upper())}</span><span class="m">CLAUDE CODE</span></div>'
    rod = '<div class="rod"><span>MANUAL GRÁTIS</span><b>ARCKHÉ AI</b></div>'
    g = t["short"]["gancho"]
    b, cc, d = em_tres(t["short"]["fala"])
    testado = t["teste"]["estado"] == "testado"
    prova = PROVA.get(t["n"]) if testado else None
    selo = (f'<div class="selo" style="position:static;color:#4ade80;border-color:#4ade80;align-self:flex-start">TESTADO NO CLAUDE CODE {VERSAO_CC}</div>' if testado else
            '<div class="selo" style="position:static;color:#9a9aa6;border-color:#3a3a46;align-self:flex-start">CONFERIDO NA DOCUMENTAÇÃO DA ANTHROPIC</div>')
    if prova:
        selo = (f'<div class="term" style="position:static;border-color:#4ade80"><div class="bar"><span style="color:#4ade80;margin:0">resultado real</span></div>'
                f'<pre style="color:#4ade80;font-size:36px">{e(prova)}</pre></div>') + selo
    tipo = {"nativo": "RECURSO NATIVO", "prompt": "PROMPT", "pratica": "PRÁTICA", "externo": "EXTERNO"}[t["tipo"]]
    status = {"estavel": "", "beta": "BETA", "previa": "PRÉVIA", "experimental": "EXPERIMENTAL"}[t["status"]]
    rot = t["codigo"][0]["rotulo"]
    codigo = t["codigo"]
    if prova and t["n"] in PROVA_CODIGO:
        rot, txt = PROVA_CODIGO[t["n"]]
        codigo = [{"texto": txt}]
    return [
        {"fala": g, "html": f'<section class="card cc" style="--c:{c}"><div class="glow"></div>{ESTILO}{topo}'
            f'<div style="position:absolute;left:70px;right:70px;top:330px"><span class="nn">{t["n"]:02d}</span>'
            f'<h1 style="margin-top:70px;font-size:{tam_titulo(g, 140, 84)}px">{destaque(g)}</h1>'
            f'<div style="margin-top:56px;font-family:Sora;font-weight:800;font-size:52px" class="k">→ {e(t["pt"])}</div></div>{rod}</section>'},
        {"fala": b, "html": f'<section class="card cc" style="--c:{c}"><div class="glow"></div>{ESTILO}{topo}'
            f'<div style="position:absolute;left:70px;right:70px;top:480px"><div class="r" style="font-family:Sora;font-weight:800;font-size:44px;letter-spacing:5px;color:#9a9aa6">A TÉCNICA</div>'
            f'<h1 class="k" style="font-size:{tam_titulo(t["pt"], 150, 96)}px;margin:24px 0 18px">{e(t["pt"])}</h1>'
            f'<div style="font-family:Sora;font-size:44px;color:#9a9aa6;margin-bottom:50px">{e(t["en"])}</div>'
            f'<span class="chip">{tipo}</span>{f"<span class=chip style=color:#fb923c>{status}</span>" if status else ""}'
            f'</div>{rod}</section>'},
        {"fala": cc, "html": f'<section class="card cc" style="--c:{c}"><div class="glow"></div>{ESTILO}{topo}'
            f'<div style="position:absolute;left:70px;top:250px;font-family:Sora;font-weight:800;font-size:40px;letter-spacing:4px;color:#9a9aa6">{e(rot.upper())}</div>'
            f'<div style="position:absolute;left:60px;right:60px;top:330px;display:flex;flex-direction:column;gap:40px">'
            f'<div class="term" style="position:static"><div class="bar"><i></i><i></i><i></i><span>claude code</span></div><pre>{term(codigo)}</pre></div>'
            f'{selo}</div>{rod}</section>'},
        {"fala": d, "html": f'<section class="card cc" style="--c:{c}"><div class="glow"></div>{ESTILO}{topo}'
            f'<div class="box" style="top:330px"><div class="r" style="color:#f87171">ANTES</div><p>{e(t["antes"])}</p></div>'
            f'<div class="box" style="top:840px;border-color:{c}"><div class="r" style="color:{c}">DEPOIS</div><p>{e(t["depois"])}</p></div>{rod}</section>'},
        {"fala": "Você já usa isso? O manual completo é grátis no arckhe ponto club, direto na internet.",
         "html": f'<section class="card cc" style="--c:{c}"><div class="glow"></div>{ESTILO}{topo}'
            f'<div style="position:absolute;left:70px;right:70px;top:460px"><h1 style="font-size:150px">VOCÊ JÁ<br>USA <span class="k">ISSO?</span></h1>'
            f'<div style="margin-top:80px;font-family:Sora;font-weight:800;font-size:56px;color:#9a9aa6">MANUAL COMPLETO, GRÁTIS</div>'
            f'<div style="font-family:Sora;font-weight:800;font-size:110px;color:#FACC15;margin-top:10px">ARCKHÉ AI</div></div></section>'},
    ]


def gerar(filtro):
    todas = []
    for arq in sorted((RAIZ / "base").glob("nivel*.yaml")):
        nv = yaml.safe_load(arq.read_text(encoding="utf-8"))
        for t in nv["tecnicas"]:
            todas.append((t, nv))
    (RAIZ / "videos" / "roteiros").mkdir(parents=True, exist_ok=True)
    feitos = 0
    for t, nv in todas:
        if filtro and t["n"] not in filtro:
            continue
        nome = f"{t['n']:02d}-{t['slug']}"
        pasta = RAIZ / "videos" / "individuais" / nome
        pasta.mkdir(parents=True, exist_ok=True)
        cs = cenas(t, nv)
        roteiro = {"titulo": f"{t['n']:02d} {t['pt']}", "saida": f"cc50dicas-{nome}.mp4", "estilo": "versus",
                   "max_seg": 90, "legenda": True, "cor_legenda": "#FACC15", "legenda_margem": 430, "legenda_do_roteiro": True, "musica": True, "voz": {"ref": "nei"},
                   "correcoes": CORRECOES,
                   "cenas": cs}
        (pasta / "roteiro.yaml").write_text("# Gerado por scripts/gerar_roteiros.py a partir da base. Não edite aqui.\n" +
                                            yaml.safe_dump(roteiro, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
        url = f"{SITE}t/{nome}.html"
        titulo = t["short"]["gancho"].rstrip(".")
        if len(titulo) > 88:
            titulo = titulo[:85].rsplit(" ", 1)[0] + "…"
        titulo = f"{titulo} #ClaudeCode"
        refs = "\n".join(f"- {r['t']}: {r['u']}" for r in t["refs"])
        desc = (f"{t['resumo']}\n\nTécnica {t['n']:02d}: {t['pt']} ({t['en']}).\n"
                f"Manual grátis, com o comando pronto para copiar: {url}\n\n"
                f"Base: documentação oficial da Anthropic\n{refs}\n\n#ClaudeCode #IA #Programação #ARCKHÉ AI")
        (pasta / "post.json").write_text(json.dumps({"titulo": titulo, "descricao": desc, "tags": "Claude Code,Anthropic,IA,programação,agentes,ARCKHÉ AI",
                                                     "url": url}, ensure_ascii=False, indent=1), encoding="utf-8")
        md = [f"# Short {t['n']:02d} — {t['pt']}", "", f"Título: {titulo}", f"Página: {url}", "", "| Cena | Fala | Tela |", "|---|---|---|"]
        telas = ["Número + manchete (gancho)", "Nome da técnica", "Terminal com o comando real" + (" + selo TESTADO" if t["teste"]["estado"] == "testado" else ""), "Antes × depois", "Convite + ARCKHÉ AI"]
        for i, (c, tela) in enumerate(zip(cs, telas), 1):
            md.append(f"| {i} | {c['fala']} | {tela} |")
        (RAIZ / "videos" / "roteiros" / f"{nome}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        feitos += 1
    print(f"roteiros gerados: {feitos}")


if __name__ == "__main__":
    gerar({int(x) for x in sys.argv[1:]})
