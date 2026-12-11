#!/usr/bin/env python3
"""Gera o roteiro da promoção do manual (9:16, menos de 30 s) para o cardshorts: videos/promo/roteiro.yaml."""
import pathlib
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gerar_roteiros import ESTILO  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
NIVEIS = [("1", "Configure", "#FACC15"), ("2", "Comunique", "#38BDF8"), ("3", "Gerencie", "#A78BFA"),
          ("4", "Escale", "#34D399"), ("5", "Automatize", "#FB7185")]
ROD = '<div class="rod"><span>MANUAL GRÁTIS</span><b>ARCKHÉ AI</b></div>'


def card(c, corpo):
    return f'<section class="card cc" style="--c:{c}"><div class="glow"></div>{ESTILO}{corpo}{ROD}</section>'


def main():
    niveis = "".join(f'<div style="display:flex;align-items:center;gap:34px;margin:26px 0"><span class="nn" style="background:{c};font-size:84px;padding:0 30px">{n}</span>'
                     f'<span style="font-family:Sora;font-weight:800;font-size:92px;color:{c}">{t}</span></div>' for n, t, c in NIVEIS)
    cenas = [
        {"fala": "Ainda vigia cada passo do Claude Code? Com o método dos cinco níveis, ele trabalha sozinho, e certo.",
         "html": card("#FACC15", '<div style="position:absolute;left:70px;right:70px;top:330px"><h1 style="font-size:112px">Ainda <span class="y">vigiando</span> cada passo do Claude Code?</h1>'
                      '<div style="margin-top:70px;font-family:Sora;font-weight:800;font-size:58px;color:#9a9aa6">O MÉTODO DOS 5 NÍVEIS</div>'
                      '<div style="font-family:Sora;font-weight:800;font-size:96px;color:#FACC15;margin-top:6px">Sozinho. E certo.</div></div>')},
        {"fala": "Configure, comunique, gerencie, escale e automatize.",
         "html": card("#FACC15", f'<div style="position:absolute;left:70px;right:70px;top:300px">{niveis}</div>')},
        {"fala": "Cada técnica vem com o comando pronto, conferida na documentação da Anthropic.",
         "html": card("#4ade80", '<div class="term" style="top:380px"><div class="bar"><i></i><i></i><i></i><span>claude code</span></div>'
                      '<pre><span class="p">›</span> /effort\n<span class="p">›</span> /rewind\n<span class="p">›</span> /code-review\n<span class="p">›</span> claude -p --output-format json</pre></div>'
                      '<div class="selo" style="top:1080px;font-size:26px;color:#4ade80;border-color:#4ade80">CONFERIDO NA DOCUMENTAÇÃO DA ANTHROPIC</div>')},
        {"fala": "O manual completo é grátis no arckhe ponto club, direto na internet.",
         "html": card("#FACC15", '<div style="position:absolute;left:70px;right:70px;top:460px"><div style="font-family:Sora;font-weight:800;font-size:64px;color:#9a9aa6">MANUAL COMPLETO, GRÁTIS</div>'
                      '<div style="font-family:Sora;font-weight:800;font-size:128px;color:#FACC15;margin-top:20px">ARCKHÉ AI</div>'
                      '<div style="font-family:Sora;font-size:52px;color:#9a9aa6;margin-top:30px">PT · EN · ES · PDF</div></div>')},
    ]
    r = {"titulo": "Promo cc50dicas", "saida": "cc50dicas-promo.mp4", "estilo": "versus", "max_seg": 29, "legenda": True,
         "cor_legenda": "#FACC15", "legenda_margem": 430, "legenda_do_roteiro": True, "musica": True, "voz": {"ref": "nei"},
         "correcoes": {"enema": "arckhe", "cloud": "Claude", "claud": "Claude", "antropik": "Anthropic", "antropic": "Anthropic", "entropic": "Anthropic", "anthropique": "Anthropic", "antrópico": "Anthropic", "cloudmd": "CLAUDE.md"}, "cenas": cenas}
    pasta = RAIZ / "videos" / "promo"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "roteiro.yaml").write_text("# Gerado por scripts/gerar_promo.py. Não edite aqui.\n" +
                                        yaml.safe_dump(r, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
    print(pasta / "roteiro.yaml")


if __name__ == "__main__":
    main()
