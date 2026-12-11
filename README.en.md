# cc50dicas — Claude Code working on its own, and getting it right

[![cc50dicas](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free manual for people who use Claude Code and want it to work more on its own without losing control. It has 50 short techniques across 5 levels: configure, communicate, manage, scale, and automate. Each technique covers the problem it solves, how it works, the ready-to-use command or prompt, the risks, compatibility, the test result, and references. The basis is Anthropic's official documentation; several techniques were actually tested on Claude Code 2.1.337, with the output saved in [`evidencias/`](evidencias/).

## 📖 Manual

- **Web (PT/EN/ES):** https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/
- 🎬 Vídeo completo: https://www.youtube.com/watch?v=cjLU4JhC0ms
- **PDF:** [português](pdf/cc50dicas-pt.pdf) · [english](pdf/cc50dicas-en.pdf) · [español](pdf/cc50dicas-es.pdf)
- **Chapters in markdown:** [`tecnicas/`](tecnicas/) · **Prompt and command library:** [`prompts/PROMPTS.md`](prompts/PROMPTS.md)

## The 5 levels

| Level | Techniques | What changes |
|---|---|---|
| 1 · Configure it right | 01–10 | Auto mode, effort, /clear and /rewind, auto-compact, rules with reasons, prompt-audit, lean CLAUDE.md, data via MCP, session retention |
| 2 · Communicate better | 11–18 | Ask how it works, interview before building, three plans, "be ambitious", code owner, learn from the mistake, "you do it", artifacts |
| 3 · Manage it like an employee | 19–29 | Brief, proof of work, eyes (image and browser), /code-review, /ship, panel of reviewers, penetration test in your environment, hidden states, deny rules, verified skills, quarterly audit |
| 4 · Scale your operation | 30–39 | Central folder, prompt cache, mods, handoff, background sessions, /goal, ultracode and workflows, /advisor, manager model, Projects |
| 5 · Engineering and automation | 40–50 | Hooks, MCP, claude -p, JSON output with schema, worktrees, on-demand context, observability, retry, sandbox, regression tests, supervised autonomy |

## The process, from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Download Anthropic's documentation to check against (kept in `pesquisa/docs/`, with the date) | `curl` of the `code.claude.com/docs/en/*.md` pages | 🧠 session |
| 2 | Test in the terminal what can be proven and save the output | `claude -p ... > evidencias/NN-*.txt` | 🧠 session · 🤖 `claude -p` |
| 3 | Write or update the technique in the base (single source) | edit `base/nivelN.yaml` | 🧠 session |
| 4 | Validate the base: fields, count per level, Anthropic source, forbidden terms, links | `python3 scripts/validar_base.py --links` | ⚙️ script |
| 5 | Translate to EN and ES using the central translator | `scripts/traduzir_base.sh [en es] [N...]` | 🤖 `arckhe-traduz` |
| 6 | Generate the site (PT/EN/ES), the markdown chapters, and the prompt library | `python3 scripts/gerar_site.py` | ⚙️ script |
| 7 | Generate the PDFs | `scripts/gerar_pdf.sh` | ⚙️ script |
| 8 | Generate the short video scripts (9:16) | `python3 scripts/gerar_roteiros.py [N...]` | ⚙️ script |
| 9 | Render the shorts with Nei's voice, subtitles, and soundtrack | `scripts/render_shorts.sh [N...]` (`cardshorts` engine, GPU slot) | ⚙️ script |
| 10 | Put the videos in the x3 queue (lives3) and the promo on the promo channels | `scripts/enfileirar.sh` | ⚙️ script |
| 11 | Publish the site | `git push` (GitHub Pages) | ⚙️ git |
| 12 | Card on the portal and topic on Telegram ARCKHÉ AI.CCODE | skills `atualiza-portal` and `postar-telegram` | 🧠 session |

When a Claude Code feature changes: fix the technique in step 3 and rerun steps 4 to 9 only for it. Nothing is edited by hand outside `base/`.

## Structure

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

## Sources

The basis is Anthropic's official documentation ([`FONTES.md`](FONTES.md)). Numbers only appear when they are in an Anthropic source with a link. Experimental, beta, and preview features are marked in each technique.

## License

MIT. Free content from [ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-cc50dicas).
