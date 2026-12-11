# cc50dicas — Claude Code trabalhando sozinho, e certo

[![cc50dicas](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um manual gratuito para quem usa o Claude Code e quer que ele trabalhe mais sozinho sem perder o controle. São 50 técnicas curtas em 5 níveis: configurar, comunicar, gerenciar, escalar e automatizar. Cada técnica traz o problema que resolve, como funciona, o comando ou prompt pronto, os riscos, a compatibilidade, o resultado do teste e as referências. A base é a documentação oficial da Anthropic; várias técnicas foram testadas de verdade no Claude Code 2.1.337, com a saída guardada em [`evidencias/`](evidencias/).

## 📖 Manual

- **Web (PT/EN/ES):** https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/
- 🎬 Vídeo completo: https://www.youtube.com/watch?v=cjLU4JhC0ms
- **PDF:** [português](pdf/cc50dicas-pt.pdf) · [english](pdf/cc50dicas-en.pdf) · [español](pdf/cc50dicas-es.pdf)
- **Capítulos em markdown:** [`tecnicas/`](tecnicas/) · **Biblioteca de prompts e comandos:** [`prompts/PROMPTS.md`](prompts/PROMPTS.md)

## Os 5 níveis

| Nível | Técnicas | O que muda |
|---|---|---|
| 1 · Configure direito | 01–10 | Auto mode, effort, /clear e /rewind, auto-compact, regras com motivo, prompt-audit, CLAUDE.md enxuto, dados por MCP, retenção de sessões |
| 2 · Comunique melhor | 11–18 | Perguntar como funciona, entrevista antes de construir, três planos, "seja ambicioso", dono do código, aprender com o erro, "faça você", artefatos |
| 3 · Gerencie como um funcionário | 19–29 | Brief, prova do trabalho, olhos (imagem e navegador), /code-review, /ship, painel de revisores, teste de invasão no seu ambiente, estados escondidos, regras deny, skills conferidas, auditoria trimestral |
| 4 · Escale sua operação | 30–39 | Pasta central, cache de prompt, mods, handoff, sessões em segundo plano, /goal, ultracode e workflows, /advisor, modelo gerente, Projects |
| 5 · Engenharia e automação | 40–50 | Hooks, MCP, claude -p, saída JSON com schema, worktrees, contexto sob demanda, observabilidade, retentativa, sandbox, testes de regressão, autonomia supervisionada |

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Baixar a documentação da Anthropic para conferir (fica em `pesquisa/docs/`, com a data) | `curl` das páginas `code.claude.com/docs/en/*.md` | 🧠 sessão |
| 2 | Testar no terminal o que dá para provar e guardar a saída | `claude -p ... > evidencias/NN-*.txt` | 🧠 sessão · 🤖 `claude -p` |
| 3 | Escrever ou atualizar a técnica na base (fonte única) | editar `base/nivelN.yaml` | 🧠 sessão |
| 4 | Validar a base: campos, contagem por nível, fonte Anthropic, termos proibidos, links | `python3 scripts/validar_base.py --links` | ⚙️ script |
| 5 | Traduzir para EN e ES pelo tradutor central | `scripts/traduzir_base.sh [en es] [N...]` | 🤖 `arckhe-traduz` |
| 6 | Gerar o site (PT/EN/ES), os capítulos em markdown e a biblioteca de prompts | `python3 scripts/gerar_site.py` | ⚙️ script |
| 7 | Gerar os PDFs | `scripts/gerar_pdf.sh` | ⚙️ script |
| 8 | Gerar os roteiros dos vídeos curtos (9:16) | `python3 scripts/gerar_roteiros.py [N...]` | ⚙️ script |
| 9 | Renderizar os shorts com a voz do Nei, legenda e trilha | `scripts/render_shorts.sh [N...]` (motor `cardshorts`, vaga de GPU) | ⚙️ script |
| 10 | Pôr os vídeos na fila do x3 (lives3) e a promoção nos canais da promoção | `scripts/enfileirar.sh` | ⚙️ script |
| 11 | Publicar o site | `git push` (GitHub Pages) | ⚙️ git |
| 12 | Card no portal e tópico no Telegram ARCKHÉ AI.CCODE | skills `atualiza-portal` e `postar-telegram` | 🧠 sessão |

Quando um recurso do Claude Code mudar: corrija a técnica no passo 3 e rode de novo os passos 4 a 9 só para ela. Nada é editado à mão fora de `base/`.

## Estrutura

```
base/            fonte única: nivel1..5.yaml (PT), en/, es/, rotulos.yaml
guia/            site gerado (PT na raiz, en/, es/, t/ = capítulos, assets/)
tecnicas/        um capítulo em markdown por técnica (gerado)
prompts/         biblioteca de prompts e comandos (gerada)
pdf/             manual completo em PDF (gerado)
evidencias/      saída real dos testes
pesquisa/docs/   cópia datada da documentação consultada
videos/          roteiros, individuais/ (9:16), principal/, niveis/, promo/
scripts/         validar, traduzir, gerar site, PDF, roteiros, render e fila
```

## Fontes

A base é a documentação oficial da Anthropic ([`FONTES.md`](FONTES.md)). Números só aparecem quando estão numa fonte da Anthropic com link. Recursos experimentais, beta e em prévia estão marcados em cada técnica.

## Licença

MIT. Conteúdo gratuito do [ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-cc50dicas).
