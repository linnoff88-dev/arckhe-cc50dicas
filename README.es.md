# cc50dicas — Claude Code trabajando solo, y bien

[![cc50dicas](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un manual gratuito para quien usa Claude Code y quiere que trabaje más solo sin perder el control. Son 50 técnicas cortas en 5 niveles: configurar, comunicar, gestionar, escalar y automatizar. Cada técnica incluye el problema que resuelve, cómo funciona, el comando o prompt listo, los riesgos, la compatibilidad, el resultado de la prueba y las referencias. La base es la documentación oficial de Anthropic; varias técnicas se probaron de verdad en Claude Code 2.1.337, con la salida guardada en [`evidencias/`](evidencias/).

## 📖 Manual

- **Web (PT/EN/ES):** https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/
- 🎬 Vídeo completo: https://www.youtube.com/watch?v=cjLU4JhC0ms
- **PDF:** [português](pdf/cc50dicas-pt.pdf) · [english](pdf/cc50dicas-en.pdf) · [español](pdf/cc50dicas-es.pdf)
- **Capítulos en markdown:** [`tecnicas/`](tecnicas/) · **Biblioteca de prompts y comandos:** [`prompts/PROMPTS.md`](prompts/PROMPTS.md)

## Los 5 niveles

| Nivel | Técnicas | Qué cambia |
|---|---|---|
| 1 · Configura bien | 01–10 | Auto mode, effort, /clear y /rewind, auto-compact, reglas con motivo, prompt-audit, CLAUDE.md conciso, datos por MCP, retención de sesiones |
| 2 · Comunica mejor | 11–18 | Preguntar cómo funciona, entrevista antes de construir, tres planes, "sé ambicioso", dueño del código, aprender del error, "hazlo tú", artefactos |
| 3 · Gestiona como a un empleado | 19–29 | Brief, prueba del trabajo, ojos (imagen y navegador), /code-review, /ship, panel de revisores, prueba de intrusión en tu entorno, estados ocultos, reglas deny, skills verificadas, auditoría trimestral |
| 4 · Escala tu operación | 30–39 | Carpeta central, caché de prompt, mods, handoff, sesiones en segundo plano, /goal, ultracode y workflows, /advisor, modelo gerente, Projects |
| 5 · Ingeniería y automatización | 40–50 | Hooks, MCP, claude -p, salida JSON con schema, worktrees, contexto bajo demanda, observabilidad, reintento, sandbox, pruebas de regresión, autonomía supervisada |

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Descargar la documentación de Anthropic para contrastar (queda en `pesquisa/docs/`, con la fecha) | `curl` de las páginas `code.claude.com/docs/en/*.md` | 🧠 sesión |
| 2 | Probar en el terminal lo que se pueda demostrar y guardar la salida | `claude -p ... > evidencias/NN-*.txt` | 🧠 sesión · 🤖 `claude -p` |
| 3 | Escribir o actualizar la técnica en la base (fuente única) | editar `base/nivelN.yaml` | 🧠 sesión |
| 4 | Validar la base: campos, conteo por nivel, fuente Anthropic, términos prohibidos, enlaces | `python3 scripts/validar_base.py --links` | ⚙️ script |
| 5 | Traducir a EN y ES con el traductor central | `scripts/traduzir_base.sh [en es] [N...]` | 🤖 `arckhe-traduz` |
| 6 | Generar el sitio (PT/EN/ES), los capítulos en markdown y la biblioteca de prompts | `python3 scripts/gerar_site.py` | ⚙️ script |
| 7 | Generar los PDF | `scripts/gerar_pdf.sh` | ⚙️ script |
| 8 | Generar los guiones de los videos cortos (9:16) | `python3 scripts/gerar_roteiros.py [N...]` | ⚙️ script |
| 9 | Renderizar los shorts con la voz de Nei, subtítulos y banda sonora | `scripts/render_shorts.sh [N...]` (motor `cardshorts`, cupo de GPU) | ⚙️ script |
| 10 | Poner los videos en la cola del x3 (lives3) y la promoción en los canales de la promoción | `scripts/enfileirar.sh` | ⚙️ script |
| 11 | Publicar el sitio | `git push` (GitHub Pages) | ⚙️ git |
| 12 | Tarjeta en el portal y tema en Telegram ARCKHÉ AI.CCODE | skills `atualiza-portal` y `postar-telegram` | 🧠 sesión |

Cuando cambie una función de Claude Code: corrige la técnica en el paso 3 y vuelve a ejecutar los pasos 4 a 9 solo para ella. Nada se edita a mano fuera de `base/`.

## Estructura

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

## Fuentes

La base es la documentación oficial de Anthropic ([`FONTES.md`](FONTES.md)). Los números solo aparecen cuando están en una fuente de Anthropic con enlace. Los recursos experimentales, beta y en vista previa están marcados en cada técnica.

## Licencia

MIT. Contenido gratuito de [ARCKHÉ AI](https://linnoff88-dev.github.io/arckhe-cc50dicas).
