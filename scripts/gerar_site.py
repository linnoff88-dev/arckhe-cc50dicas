#!/usr/bin/env python3
"""Gera tudo a partir da base estruturada (base/ e base/en, base/es):

  guia/index.html, guia/en/index.html, guia/es/index.html   página inicial com índice e busca
  guia/t/NN-slug.html (e en/t, es/t)                        um capítulo por técnica
  guia/imprimir.html (e en/, es/)                           versão completa para PDF
  tecnicas/NN-slug/README.md                                capítulo em markdown (PT)
  prompts/PROMPTS.md                                        biblioteca de prompts e comandos (PT)

Uso: python3 scripts/gerar_site.py
"""
import html
import json
import pathlib
import re

import yaml

RAIZ = pathlib.Path(__file__).resolve().parent.parent
REPO = "https://github.com/linnoff88-dev/arckhe-cc50dicas"
SITE = "https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/"
ATUALIZADO = "05/12/2026"
ATUALIZADO_ISO = "2026-12-05"
VERSAO_CC = "2.1.337"
VIDEO_PRINCIPAL = {"pt": "cjLU4JhC0ms", "en": "", "es": ""}  # id do YouTube quando publicado

UI = {
 "pt": {
  "lang": "pt-BR", "title": "Claude Code trabalhando sozinho, e certo: manual grátis em 5 níveis",
  "desc": "Manual gratuito de Claude Code: configurar, conversar, gerenciar, escalar e automatizar. Cada técnica conferida na documentação da Anthropic, com comandos e prompts prontos.",
  "chip": "Manual grátis · método dos 5 níveis",
  "h1": 'Faça o Claude Code trabalhar sozinho, <span class="amb">e certo</span>.',
  "lead": "Você ainda aprova comando por comando e corrige o mesmo erro toda semana? Aqui está o caminho, do ajuste básico ao comando de vários agentes, conferido na documentação da Anthropic e testado no terminal.",
  "cta1": "Começar pelo nível 1", "cta2": "Ver no GitHub",
  "resumo_t": "Em resumo",
  "resumo": "Este é um manual gratuito para quem já usa o Claude Code, ou está começando, e quer que ele trabalhe mais sozinho sem perder o controle. São técnicas curtas, organizadas em 5 níveis: configurar, comunicar, gerenciar, escalar e automatizar. Cada uma explica o problema que resolve, como funciona, o comando ou prompt pronto para copiar, os riscos e em que versão funciona. Tudo foi conferido na documentação oficial da Anthropic; várias foram testadas de verdade no Claude Code {v}.",
  "video_t": "O vídeo", "video_s": "Os 5 níveis em um vídeo, com demonstrações. Cada técnica também tem um vídeo curto.",
  "video_em_breve": "O vídeo está na fila de publicação e entra aqui assim que sair.",
  "niveis_t": "Os 5 níveis", "niveis_s": "Cada nível prepara o seguinte. Se você está começando, siga a ordem; se já usa há tempo, vá direto ao que dói.",
  "indice_t": "Todas as técnicas", "indice_s": "Busque pelo nome, pelo problema ou pelo comando.",
  "busca": "Buscar técnica, problema ou comando…", "todos": "Todos", "nada": "Nenhuma técnica encontrada.",
  "como_t": "Como ler cada técnica", "como_s": "Todo capítulo tem as mesmas 12 partes, para você achar rápido o que precisa.",
  "partes": ["Nome", "Resumo rápido", "Qual problema resolve", "Como funciona", "Como usar", "Exemplo prático", "Antes e depois", "Benefícios", "Riscos e limitações", "Compatibilidade", "Resultado do teste", "Referências"],
  "selos_t": "O que os selos dizem",
  "selos": [("testado", "Testado: rodamos no Claude Code {v} e a prova está na pasta evidencias do repositório."), ("usado", "Usado: o recurso foi usado na produção deste manual."), ("documentado", "Documentado: conferido na documentação oficial, sem teste próprio.")],
  "fontes_t": "Fontes", "fontes_s": "A base é a documentação oficial da Anthropic. Números só aparecem quando estão numa fonte da Anthropic com link.",
  "fontes_li": ["Documentação do Claude Code (code.claude.com/docs)", "Guias de prompting da Anthropic (platform.claude.com/docs)", "Testes próprios no Claude Code {v}, com a saída guardada no repositório"],
  "pdf": "Baixar o manual em PDF", "atualizado": "Atualizado em", "tecnicas": "técnicas",
  "dif": {1: "básico", 2: "intermediário", 3: "avançado"},
  "tipo": {"nativo": "recurso nativo", "prompt": "técnica de prompt", "pratica": "prática de engenharia", "externo": "ferramenta externa"},
  "status": {"estavel": "estável", "beta": "beta", "previa": "prévia de pesquisa", "experimental": "experimental"},
  "teste": {"testado": "testado", "usado": "usado", "documentado": "documentado"},
  "copiar": "copiar", "copiado": "copiado", "antes": "Antes", "depois": "Depois", "atencao": "Atenção",
  "evidencia": "Ver a evidência", "voltar": "Todas as técnicas", "anterior": "Anterior", "proxima": "Próxima",
  "nivel": "Nível", "tec": "Técnica", "fim": "O manual é grátis no arckhe, direto na internet. Qual dessas você vai aplicar primeiro?",
  "imprimir_t": "Claude Code: manual completo em 5 níveis",
 },
 "en": {
  "lang": "en", "title": "Claude Code working on its own, and getting it right: a free 5-level manual",
  "desc": "Free Claude Code manual: set up, communicate, manage, scale and automate. Every technique checked against Anthropic's documentation, with ready-to-copy commands and prompts.",
  "chip": "Free manual · the 5-level method",
  "h1": 'Get Claude Code working on its own, <span class="amb">and getting it right</span>.',
  "lead": "Still approving one command at a time and fixing the same mistake every week? Here is the path, from basic setup to running many agents, checked against Anthropic's documentation and tested in the terminal.",
  "cta1": "Start at level 1", "cta2": "View on GitHub",
  "resumo_t": "In short",
  "resumo": "This is a free manual for people who already use Claude Code, or are starting, and want it to do more on its own without losing control. The techniques are short and grouped in 5 levels: set up, communicate, manage, scale and automate. Each one explains the problem it solves, how it works, the command or prompt ready to copy, the risks and which version supports it. Everything was checked against Anthropic's official documentation; many were actually tested in Claude Code {v}.",
  "video_t": "The video", "video_s": "The 5 levels in one video, with demos. Each technique also has a short video.",
  "video_em_breve": "The video is in the publishing queue and will appear here once it is out.",
  "niveis_t": "The 5 levels", "niveis_s": "Each level prepares the next. If you are starting, follow the order; if you have used it for a while, go straight to what hurts.",
  "indice_t": "All techniques", "indice_s": "Search by name, problem or command.",
  "busca": "Search technique, problem or command…", "todos": "All", "nada": "No technique found.",
  "como_t": "How to read each technique", "como_s": "Every chapter has the same 12 parts, so you can find what you need fast.",
  "partes": ["Name", "Quick summary", "What problem it solves", "How it works", "How to use it", "Practical example", "Before and after", "Benefits", "Risks and limits", "Compatibility", "Test result", "References"],
  "selos_t": "What the badges mean",
  "selos": [("testado", "Tested: we ran it in Claude Code {v} and the proof is in the repository's evidencias folder."), ("usado", "Used: the feature was used to produce this manual."), ("documentado", "Documented: checked against the official documentation, not tested by us.")],
  "fontes_t": "Sources", "fontes_s": "The base is Anthropic's official documentation. Numbers only appear when they come from a linked Anthropic source.",
  "fontes_li": ["Claude Code documentation (code.claude.com/docs)", "Anthropic prompting guides (platform.claude.com/docs)", "Our own tests in Claude Code {v}, with the output kept in the repository"],
  "pdf": "Download the PDF manual", "atualizado": "Updated on", "tecnicas": "techniques",
  "dif": {1: "basic", 2: "intermediate", 3: "advanced"},
  "tipo": {"nativo": "native feature", "prompt": "prompting technique", "pratica": "engineering practice", "externo": "external tool"},
  "status": {"estavel": "stable", "beta": "beta", "previa": "research preview", "experimental": "experimental"},
  "teste": {"testado": "tested", "usado": "used", "documentado": "documented"},
  "copiar": "copy", "copiado": "copied", "antes": "Before", "depois": "After", "atencao": "Heads-up",
  "evidencia": "See the evidence", "voltar": "All techniques", "anterior": "Previous", "proxima": "Next",
  "nivel": "Level", "tec": "Technique", "fim": "The manual is free at arckhe, right on the web. Which one will you apply first?",
  "imprimir_t": "Claude Code: the complete 5-level manual",
 },
 "es": {
  "lang": "es", "title": "Claude Code trabajando solo, y bien: manual gratis en 5 niveles",
  "desc": "Manual gratuito de Claude Code: configurar, comunicar, gestionar, escalar y automatizar. Cada técnica verificada en la documentación de Anthropic, con comandos y prompts listos.",
  "chip": "Manual gratis · el método de los 5 niveles",
  "h1": 'Haz que Claude Code trabaje solo, <span class="amb">y bien</span>.',
  "lead": "¿Todavía apruebas comando por comando y corriges el mismo error cada semana? Aquí está el camino, del ajuste básico a dirigir varios agentes, verificado en la documentación de Anthropic y probado en la terminal.",
  "cta1": "Empezar por el nivel 1", "cta2": "Ver en GitHub",
  "resumo_t": "En resumen",
  "resumo": "Este es un manual gratuito para quien ya usa Claude Code, o está empezando, y quiere que trabaje más solo sin perder el control. Son técnicas cortas, organizadas en 5 niveles: configurar, comunicar, gestionar, escalar y automatizar. Cada una explica el problema que resuelve, cómo funciona, el comando o prompt listo para copiar, los riesgos y en qué versión funciona. Todo fue verificado en la documentación oficial de Anthropic; varias se probaron de verdad en Claude Code {v}.",
  "video_t": "El video", "video_s": "Los 5 niveles en un video, con demostraciones. Cada técnica también tiene un video corto.",
  "video_em_breve": "El video está en la cola de publicación y aparecerá aquí en cuanto salga.",
  "niveis_t": "Los 5 niveles", "niveis_s": "Cada nivel prepara el siguiente. Si estás empezando, sigue el orden; si ya lo usas hace tiempo, ve directo a lo que duele.",
  "indice_t": "Todas las técnicas", "indice_s": "Busca por nombre, problema o comando.",
  "busca": "Buscar técnica, problema o comando…", "todos": "Todos", "nada": "No se encontró ninguna técnica.",
  "como_t": "Cómo leer cada técnica", "como_s": "Cada capítulo tiene las mismas 12 partes, para que encuentres rápido lo que necesitas.",
  "partes": ["Nombre", "Resumen rápido", "Qué problema resuelve", "Cómo funciona", "Cómo usarla", "Ejemplo práctico", "Antes y después", "Beneficios", "Riesgos y límites", "Compatibilidad", "Resultado de la prueba", "Referencias"],
  "selos_t": "Qué dicen las etiquetas",
  "selos": [("testado", "Probado: lo ejecutamos en Claude Code {v} y la prueba está en la carpeta evidencias del repositorio."), ("usado", "Usado: la función se usó en la producción de este manual."), ("documentado", "Documentado: verificado en la documentación oficial, sin prueba propia.")],
  "fontes_t": "Fuentes", "fontes_s": "La base es la documentación oficial de Anthropic. Los números solo aparecen cuando vienen de una fuente de Anthropic con enlace.",
  "fontes_li": ["Documentación de Claude Code (code.claude.com/docs)", "Guías de prompting de Anthropic (platform.claude.com/docs)", "Pruebas propias en Claude Code {v}, con la salida guardada en el repositorio"],
  "pdf": "Descargar el manual en PDF", "atualizado": "Actualizado el", "tecnicas": "técnicas",
  "dif": {1: "básico", 2: "intermedio", 3: "avanzado"},
  "tipo": {"nativo": "función nativa", "prompt": "técnica de prompt", "pratica": "práctica de ingeniería", "externo": "herramienta externa"},
  "status": {"estavel": "estable", "beta": "beta", "previa": "vista previa", "experimental": "experimental"},
  "teste": {"testado": "probado", "usado": "usado", "documentado": "documentado"},
  "copiar": "copiar", "copiado": "copiado", "antes": "Antes", "depois": "Después", "atencao": "Atención",
  "evidencia": "Ver la evidencia", "voltar": "Todas las técnicas", "anterior": "Anterior", "proxima": "Siguiente",
  "nivel": "Nivel", "tec": "Técnica", "fim": "El manual es gratis en arckhe, directo en internet. ¿Cuál vas a aplicar primero?",
  "imprimir_t": "Claude Code: manual completo en 5 niveles",
 },
}

CSS = r"""
:root{--bg:#0c0c10;--bg2:#14141b;--card:#16161e;--line:#272730;--txt:#e9e9ee;--mut:#9a9aa6;--amb:#FACC15;--amb2:#fde68a;--sky:#38bdf8;--pro:#cbd5e1;color-scheme:dark}
body.light{--bg:#f6f7f9;--bg2:#eceef2;--card:#fff;--line:#e1e3ea;--txt:#1a1a22;--mut:#5b5b68;--amb:#a16207;--amb2:#854d0e;--sky:#0369a1;--pro:#b45309;color-scheme:light}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.65 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:Sora,sans-serif;line-height:1.15;margin:0}
a{color:var(--amb);text-decoration:none}a:hover{text-decoration:underline}
code,pre{font-family:"JetBrains Mono",monospace}
:not(pre)>code{overflow-wrap:anywhere}
.wrap{max-width:1160px;margin:0 auto;padding:0 22px}.narrow{max-width:820px}
.mut{color:var(--mut)}.amb{color:var(--amb)}
.chip{display:inline-block;font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--amb);font-weight:600;font-family:Sora}
nav{position:sticky;top:0;z-index:30;backdrop-filter:blur(12px);background:rgba(12,12,16,.82);border-bottom:1px solid var(--line)}
body.light nav{background:rgba(246,247,249,.86)}
nav .wrap{display:flex;align-items:center;gap:18px;height:60px}
nav .brand{display:flex;align-items:center;gap:8px;font-family:Sora;font-weight:800;letter-spacing:-.02em;color:var(--amb)}
nav .sep{color:var(--mut);opacity:.45}
nav .arckhe{color:var(--sky);font-weight:600;font-size:.88rem;font-family:Sora}
nav .pro{color:var(--pro);font-weight:600;font-size:.88rem;font-family:Sora}
nav .clubpro{display:inline-flex;align-items:center;gap:6px}
nav .links{margin-left:auto;display:flex;align-items:center;gap:16px;font-size:.92rem}
nav .links a.sec{color:var(--mut)}nav .links a.sec:hover{color:var(--txt)}
.lang{display:inline-flex;gap:2px;font-family:Sora;font-size:.78rem}
.lang a{color:var(--mut);padding:.2em .45em;border-radius:6px}.lang a.on{color:var(--amb);background:rgba(250,204,21,.12)}
.tgl{background:var(--bg2);border:1px solid var(--line);color:var(--txt);width:38px;height:38px;border-radius:10px;cursor:pointer;font-size:1.05rem}
.btn{display:inline-block;background:var(--amb);color:#1a1206;font-weight:600;padding:.6em 1.05em;border-radius:10px;font-family:Sora}
body.light .btn{color:#fff}
.btn:hover{text-decoration:none;filter:brightness(1.05)}
.btn.ghost{background:transparent;color:var(--txt);border:1px solid var(--line)}
@media(max-width:860px){nav .links a.sec{display:none}}
@media(max-width:560px){nav .wrap{gap:8px;padding:8px 14px;height:auto;flex-wrap:wrap}nav .links{gap:8px;margin-left:0;width:100%;justify-content:space-between}nav .btn{padding:.45em .7em;font-size:.82rem}}
.hero{position:relative;overflow:hidden;border-bottom:1px solid var(--line)}
.hero .glow{position:absolute;inset:-40% -20% auto auto;width:70%;height:600px;background:radial-gradient(closest-side,rgba(250,204,21,.18),transparent 70%);pointer-events:none}
.hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;padding:70px 22px}
.hero h1{font-size:clamp(2.1rem,5vw,3.4rem);font-weight:800;letter-spacing:-.025em}
.hero p.lead{font-size:1.16rem;color:var(--mut);margin:1.1em 0 1.6em;max-width:40ch}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap}
.hero figure{margin:0;border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:0 30px 80px -30px #000}
.hero figure img{width:100%;height:auto;display:block}
@media(max-width:780px){.hero .wrap{grid-template-columns:1fr;padding:44px 22px}}
.resumo{padding:36px 0;border-bottom:1px solid var(--line)}
.resumo p{font-size:1.1rem;line-height:1.7;max-width:76ch;margin:.55em 0 0}
.resumo figure{margin:22px 0 0;border-radius:14px;overflow:hidden;border:1px solid var(--line)}.resumo figure img{width:100%;display:block}
section{padding:58px 0;border-bottom:1px solid var(--line)}
section h2{font-size:clamp(1.5rem,3.4vw,2.1rem);font-weight:800;letter-spacing:-.02em}
section .sub{color:var(--mut);margin:.6em 0 1.8em;max-width:66ch}
.grid{display:grid;gap:14px}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g5{grid-template-columns:repeat(5,1fr)}
@media(max-width:980px){.g5{grid-template-columns:repeat(2,1fr)}}
@media(max-width:820px){.g3{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.g2,.g3,.g5{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;min-width:0}
.card h3{font-size:1.02rem;margin-bottom:.35em}.card p{color:var(--mut);font-size:.92rem;margin:0}
a.card{color:var(--txt);display:block;transition:border-color .15s}a.card:hover{border-color:var(--amb);text-decoration:none}
.nv{border-top:4px solid var(--c)}.nv .k{font-family:Sora;font-weight:800;color:var(--c);font-size:.8rem;letter-spacing:.12em;text-transform:uppercase}
.tc .top{display:flex;align-items:center;gap:10px;margin-bottom:.5em}
.tc .nn{font-family:Sora;font-weight:800;font-size:1.05rem;color:#0c0c10;background:var(--c);border-radius:8px;min-width:38px;height:30px;display:inline-flex;align-items:center;justify-content:center}
.tc .en{font-size:.78rem;color:var(--mut)}
.badges{display:flex;flex-wrap:wrap;gap:6px;margin-top:.7em}
.bd{font-size:.72rem;border:1px solid var(--line);border-radius:999px;padding:.12em .6em;color:var(--mut);font-family:Sora}
.bd.testado{color:#4ade80;border-color:rgba(74,222,128,.4)}.bd.usado{color:var(--sky);border-color:rgba(56,189,248,.4)}
.bd.beta,.bd.previa,.bd.experimental{color:#fb923c;border-color:rgba(251,146,60,.45)}
body.light .bd.testado{color:#15803d}body.light .bd.beta,body.light .bd.previa,body.light .bd.experimental{color:#c2410c}
.busca{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:18px}
.busca input{flex:1 1 280px;background:var(--card);border:1px solid var(--line);color:var(--txt);border-radius:10px;padding:.7em .9em;font-size:1rem}
.busca button{background:var(--card);border:1px solid var(--line);color:var(--mut);border-radius:999px;padding:.4em .9em;font-family:Sora;font-size:.82rem;cursor:pointer}
.busca button.on{color:#0c0c10;background:var(--amb);border-color:var(--amb)}
.vazio{display:none;color:var(--mut)}
.video{position:relative;padding-top:56.25%;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#000}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.aviso{background:var(--card);border:1px dashed var(--line);border-radius:14px;padding:22px;color:var(--mut)}
ul.lst{margin:.4em 0 0;padding-left:1.2em}ul.lst li{margin:.25em 0}
footer{padding:42px 0;text-align:center;color:var(--mut);font-size:.9rem}
.pill{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:.3em .8em;font-size:.78rem;color:var(--mut);margin:0 4px}
/* capítulo */
.cap-hero{padding:46px 0 28px;border-bottom:1px solid var(--line)}
.cap-hero .crumb{font-size:.85rem;color:var(--mut)}.cap-hero .crumb a{color:var(--mut)}
.cap-hero h1{font-size:clamp(1.9rem,4.6vw,2.8rem);font-weight:800;letter-spacing:-.02em;margin:.25em 0 .15em}
.cap-hero .en{color:var(--mut);font-family:Sora}
.cap-hero .nn{display:inline-flex;font-family:Sora;font-weight:800;color:#0c0c10;background:var(--c);border-radius:10px;padding:.15em .55em;font-size:1rem}
.bloco{padding:26px 0;border-bottom:1px solid var(--line)}
.bloco h2,.bloco h3{font-size:1.25rem;margin-bottom:.6em;display:flex;gap:10px;align-items:baseline}
.bloco h2 .i,.bloco h3 .i{font-size:.8rem;color:var(--c);font-family:Sora}
.bloco p{margin:.35em 0}
.resumo-cap{font-size:1.15rem;line-height:1.65}
.callout{background:rgba(250,204,21,.08);border-left:4px solid var(--amb);border-radius:8px;padding:12px 16px;margin:10px 0}
.ad{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:620px){.ad{grid-template-columns:1fr}}
.ad .card h3{font-size:.85rem;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.ad .card.dep{border-color:var(--c)}.ad .card.dep h3{color:var(--c)}
.ad .card p{color:var(--txt);font-size:1rem}
ol.passos{padding-left:1.3em}ol.passos li{margin:.35em 0}
.cod{margin:14px 0}.cod .rot{display:flex;justify-content:space-between;align-items:center;font-size:.82rem;color:var(--mut);margin-bottom:6px;gap:10px}
.cod button{background:var(--bg2);border:1px solid var(--line);color:var(--txt);border-radius:8px;padding:.25em .7em;font-size:.78rem;cursor:pointer;font-family:Sora;flex:0 0 auto}
.cod button:hover{border-color:var(--amb)}
pre{background:#0a0a0e;border:1px solid var(--line);border-radius:12px;padding:14px 16px;overflow:auto;font-size:.86rem;line-height:1.55;color:#d6d6e0;margin:0;white-space:pre-wrap;word-break:break-word}
body.light pre{background:#0e0e14;color:#d6d6e0}
.pn{display:flex;justify-content:space-between;gap:12px;padding:28px 0;flex-wrap:wrap}
.pn a{max-width:48%}
.fim{padding:26px 0;color:var(--mut)}
@page{margin:14mm 12mm}
@media print{:root{color-scheme:light}html,body{background:#fff!important}.cap-hero .en,.mut,.bd{color:#555!important}nav,.cod button,.pn,.tgl,.busca{display:none!important}body{background:#fff;color:#111}.card,.callout{border-color:#ccc}pre{background:#f4f4f4;color:#111;border-color:#ccc}a{color:#111}.bloco{break-inside:avoid-page}.cap{break-before:page}}
"""

JS_TEMA = """(function(){var K='cc50dicas-theme',b=document.body,t=document.getElementById('themeToggle');if(!t)return;
if(localStorage.getItem(K)==='light'){b.classList.add('light');t.textContent='☀️'}
t.addEventListener('click',function(){var l=b.classList.toggle('light');t.textContent=l?'☀️':'🌙';localStorage.setItem(K,l?'light':'dark')})})();
document.querySelectorAll('.cod button').forEach(function(b){b.addEventListener('click',function(){var p=b.closest('.cod').querySelector('pre');
navigator.clipboard.writeText(p.innerText).then(function(){var o=b.textContent;b.textContent=b.dataset.ok;setTimeout(function(){b.textContent=o},1400)})})});"""

JS_BUSCA = """(function(){if(!document.getElementById('q'))return;var q=document.getElementById('q'),bs=document.querySelectorAll('.busca button'),cs=document.querySelectorAll('#lista a.card'),vz=document.querySelector('.vazio'),nv='0';
function f(){var t=(q.value||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,''),n=0;cs.forEach(function(c){var ok=(nv==='0'||c.dataset.nv===nv)&&(!t||c.dataset.s.indexOf(t)>=0);c.style.display=ok?'':'none';if(ok)n++});vz.style.display=n?'none':'block'}
q.addEventListener('input',f);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on')});b.classList.add('on');nv=b.dataset.nv;f()})});
var h=location.hash.match(/^#nivel-(\\d)$/);if(h){var b=document.querySelector('.busca button[data-nv="'+h[1]+'"]');if(b)b.click()}})();"""


def e(s):
    return html.escape(str(s), quote=True)


def norm(s):
    import unicodedata
    return unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()


_rot = RAIZ / "base" / "rotulos.yaml"
ROTULOS = yaml.safe_load(_rot.read_text(encoding="utf-8")) if _rot.exists() else {}


def carregar(lang):
    pasta = RAIZ / "base" if lang == "pt" else RAIZ / "base" / lang
    pt = {}
    for arq in sorted((RAIZ / "base").glob("nivel*.yaml")):
        d = yaml.safe_load(arq.read_text(encoding="utf-8"))
        pt[d["nivel"]] = d
    niveis = []
    for num in sorted(pt):
        arq = pasta / f"nivel{num}.yaml"
        d = yaml.safe_load(arq.read_text(encoding="utf-8")) if arq.exists() else pt[num]
        # campos estruturais sempre do PT (fonte)
        d["nivel"] = num
        d["cor"] = pt[num]["cor"]
        d.setdefault("titulo_en", pt[num].get("titulo_en"))
        por_n = {t["n"]: t for t in pt[num]["tecnicas"]}
        for t in d["tecnicas"]:
            base = por_n[t["n"]]
            if lang != "pt":
                for c, cb in zip(t["codigo"], base["codigo"]):
                    if cb["rotulo"] in ROTULOS:
                        c["rotulo"] = ROTULOS[cb["rotulo"]][lang]
            for k in ("slug", "en", "dificuldade", "tipo", "status", "refs"):
                t[k] = base[k]
            t.setdefault("teste", {})["estado"] = base["teste"]["estado"]
            t["_nivel"] = num
            t["_cor"] = pt[num]["cor"]
        niveis.append(d)
    return niveis


def nav(L, prefixo, lang, ancora_niveis):
    ui = UI[lang]
    langs = {"pt": ("PT", ""), "en": ("EN", "en/"), "es": ("ES", "es/")}
    raiz_guia = prefixo  # caminho relativo até guia/
    return f"""<nav><div class="wrap">
  <a class="brand" href="{raiz_guia}{langs[lang][1]}index.html">⚡ cc50dicas</a>
  <span class="sep">|</span>
  <span class="clubpro"><a class="arckhe" href="https://linnoff88-dev.github.io/arckhe-cc50dicas" target="_blank" rel="noopener">ARCKHÉ AI</a></span>
  <div class="links">
    <a class="sec" href="{ancora_niveis}#niveis">{e(ui['niveis_t'])}</a>
    <a class="sec" href="{ancora_niveis}#indice">{e(ui['indice_t'])}</a>
    <a class="sec" href="{raiz_guia}../pdf/cc50dicas-{lang}.pdf">PDF</a>
    <span class="lang">{''.join(f'<a{" class=on" if k == lang else ""} href="{L[k]}">{v[0]}</a>' for k, v in langs.items())}</span>
    <button class="tgl" id="themeToggle" aria-label="tema" title="tema">🌙</button>
    <a class="btn" href="{REPO}" target="_blank" rel="noopener">GitHub</a>
  </div>
</div></nav>"""


def cabeca(lang, titulo, desc, canon, alt, extra=""):
    return f"""<!DOCTYPE html>
<html lang="{UI[lang]['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{alt}
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}assets/banner.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
{extra}
</head>
<body>
"""


def badges(t, ui):
    est = t["teste"]["estado"]
    st = t["status"]
    out = [f'<span class="bd">{e(ui["dif"][t["dificuldade"]])}</span>',
           f'<span class="bd">{e(ui["tipo"][t["tipo"]])}</span>']
    if st != "estavel":
        out.append(f'<span class="bd {st}">{e(ui["status"][st])}</span>')
    out.append(f'<span class="bd {est}">{e(ui["teste"][est])}</span>')
    return '<div class="badges">' + "".join(out) + "</div>"


def nome_arq(t):
    return f"{t['n']:02d}-{t['slug']}.html"


def link_evidencia(nota, ui):
    m = re.findall(r"evidencias/[\w.\-]+", nota or "")
    return " ".join(f'<a href="{REPO}/blob/main/{x}" target="_blank" rel="noopener">{e(ui["evidencia"])}: {e(x.split("/")[-1])}</a>' for x in dict.fromkeys(m))


def bloco_codigo(c, ui):
    return (f'<div class="cod"><div class="rot"><span>{e(c["rotulo"])}</span>'
            f'<button type="button" data-ok="{e(ui["copiado"])}">{e(ui["copiar"])}</button></div>'
            f'<pre><code>{e(c["texto"])}</code></pre></div>')


def corpo_tecnica(t, ui, nivel_titulo, h="h2"):
    P = ui["partes"]
    sec = []

    def b(i, conteudo):
        sec.append(f'<div class="bloco"><{h}><span class="i">{i:02d}</span>{e(P[i - 1])}</{h}>{conteudo}</div>')

    b(2, f'<p class="resumo-cap">{e(t["resumo"])}</p>' + (f'<div class="callout"><strong>{e(ui["atencao"])}:</strong> {e(t["atencao"])}</div>' if t.get("atencao") else ""))
    b(3, f'<p>{e(t["problema"])}</p>')
    b(4, f'<p>{e(t["como_funciona"])}</p>')
    passos = "".join(f"<li>{e(p)}</li>" for p in t["passos"])
    codigos = "".join(bloco_codigo(c, ui) for c in t["codigo"])
    b(5, f'<ol class="passos">{passos}</ol>{codigos}')
    b(6, f'<p>{e(t["exemplo"])}</p>')
    b(7, f'<div class="ad"><div class="card"><h3>{e(ui["antes"])}</h3><p>{e(t["antes"])}</p></div>'
         f'<div class="card dep"><h3>{e(ui["depois"])}</h3><p>{e(t["depois"])}</p></div></div>')
    b(8, '<ul class="lst">' + "".join(f"<li>{e(x)}</li>" for x in t["beneficios"]) + "</ul>")
    b(9, '<ul class="lst">' + "".join(f"<li>{e(x)}</li>" for x in t["riscos"]) + "</ul>")
    b(10, f'<p>{e(t["compat"])}</p><p class="mut">{e(ui["tipo"][t["tipo"]])} · {e(ui["status"][t["status"]])}</p>')
    ev = link_evidencia(t["teste"].get("nota"), ui)
    b(11, f'<p><span class="bd {t["teste"]["estado"]}">{e(ui["teste"][t["teste"]["estado"]])}</span> {e(t["teste"]["nota"])}</p>' + (f"<p>{ev}</p>" if ev else ""))
    b(12, '<ul class="lst">' + "".join(f'<li><a href="{e(r["u"])}" target="_blank" rel="noopener">{e(r["t"])}</a></li>' for r in t["refs"]) + "</ul>")
    return "".join(sec)


def gerar_capitulos(lang, niveis, dest):
    ui = UI[lang]
    todas = [t for nv in niveis for t in nv["tecnicas"]]
    tit_nv = {nv["nivel"]: nv["titulo"] for nv in niveis}
    (dest / "t").mkdir(parents=True, exist_ok=True)
    pre = "../" if lang == "pt" else "../../"
    for i, t in enumerate(todas):
        arq = nome_arq(t)
        L = {"pt": f"{pre}t/{arq}", "en": f"{pre}en/t/{arq}", "es": f"{pre}es/t/{arq}"}
        alt = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{"" if k == "pt" else k + "/"}t/{arq}">' for k in ("pt", "en", "es"))
        titulo = f'{t["n"]:02d} · {t["pt"]} — Claude Code | cc50dicas'
        canon = f'{SITE}{"" if lang == "pt" else lang + "/"}t/{arq}'
        partes = [cabeca(lang, titulo, t["resumo"], canon, alt),
                  nav(L, pre, lang, "../index.html"),
                  f'<main style="--c:{t["_cor"]}"><div class="wrap narrow">',
                  f'<div class="cap-hero"><div class="crumb"><a href="../index.html#indice">{e(ui["voltar"])}</a> · {e(ui["nivel"])} {t["_nivel"]} — {e(tit_nv[t["_nivel"]])}</div>',
                  f'<h1><span class="nn">{t["n"]:02d}</span> {e(t["pt"])}</h1><div class="en">{e(t["en"])}</div>{badges(t, ui)}</div>',
                  corpo_tecnica(t, ui, tit_nv[t["_nivel"]]),
                  f'<p class="fim">{e(ui["fim"])} <a href="https://linnoff88-dev.github.io/arckhe-cc50dicas">arckhe</a> · {e(ui["atualizado"])} {ATUALIZADO}</p>',
                  '<div class="pn">']
        if i > 0:
            a = todas[i - 1]
            partes.append(f'<a class="btn ghost" href="{nome_arq(a)}">← {a["n"]:02d} {e(a["pt"])}</a>')
        else:
            partes.append("<span></span>")
        if i < len(todas) - 1:
            p = todas[i + 1]
            partes.append(f'<a class="btn" href="{nome_arq(p)}">{p["n"]:02d} {e(p["pt"])} →</a>')
        partes.append("</div></div></main>")
        partes.append(f'<footer><div class="wrap"><p>cc50dicas · <a href="{REPO}">linnoff88-dev/cc50dicas</a> · <a href="https://linnoff88-dev.github.io/arckhe-cc50dicas">ARCKHÉ AI</a></p></div></footer>')
        partes.append(f"<script>{JS_TEMA}</script></body></html>")
        (dest / "t" / arq).write_text("\n".join(partes), encoding="utf-8")


def gerar_index(lang, niveis, dest):
    ui = UI[lang]
    todas = [t for nv in niveis for t in nv["tecnicas"]]
    pre = "" if lang == "pt" else "../"
    L = {"pt": f"{pre}index.html", "en": f"{pre}en/index.html", "es": f"{pre}es/index.html"}
    alt = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{"" if k == "pt" else k + "/"}">' for k in ("pt", "en", "es"))
    alt += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'
    canon = f'{SITE}{"" if lang == "pt" else lang + "/"}'
    sfx = "" if lang == "pt" else f"-{lang}"
    banner = f"{pre}assets/banner{sfx}.jpg"
    grade = f"{pre}assets/banner-grade{sfx}.jpg"
    v = VIDEO_PRINCIPAL.get(lang) or VIDEO_PRINCIPAL.get("pt")
    if v:
        video = f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v}" title="{e(ui["video_t"])}" allowfullscreen loading="lazy"></iframe></div>'
    else:
        video = f'<!-- VIDEO: vídeo principal cc50dicas (16:9) entra aqui quando publicado --><div class="aviso">{e(ui["video_em_breve"])}</div>'
    cards_nv = "".join(
        f'<a class="card nv" style="--c:{nv["cor"]}" href="#nivel-{nv["nivel"]}" onclick="setTimeout(function(){{document.querySelector(\'.busca button[data-nv=&quot;{nv["nivel"]}&quot;]\').click();document.getElementById(\'indice\').scrollIntoView()}},0);return false;">'
        f'<div class="k">{e(ui["nivel"])} {nv["nivel"]} · {len(nv["tecnicas"])} {e(ui["tecnicas"])}</div><h3 style="margin-top:.35em">{e(nv["titulo"])}</h3><p>{e(nv["ideia"])}</p></a>'
        for nv in niveis)
    botoes = f'<button class="on" data-nv="0">{e(ui["todos"])}</button>' + "".join(
        f'<button data-nv="{nv["nivel"]}">{nv["nivel"]} · {e(nv["titulo"])}</button>' for nv in niveis)
    cards_t = "".join(
        f'<a class="card tc" style="--c:{t["_cor"]}" data-nv="{t["_nivel"]}" data-s="{e(norm(" ".join([t["pt"], t["en"], t["resumo"], t["problema"], " ".join(c["texto"] for c in t["codigo"])])))}" href="t/{nome_arq(t)}">'
        f'<div class="top"><span class="nn">{t["n"]:02d}</span><span class="en">{e(t["en"])}</span></div>'
        f'<h3>{e(t["pt"])}</h3><p>{e(t["resumo"])}</p>{badges(t, ui)}</a>' for t in todas)
    partes_li = "".join(f'<div class="card"><div class="k mut" style="font-family:Sora;font-size:.8rem">{i:02d}</div><h3>{e(p)}</h3></div>' for i, p in enumerate(ui["partes"], 1))
    selos = "".join(f'<li><span class="bd {k}">{e(ui["teste"][k])}</span> {e(s.format(v=VERSAO_CC))}</li>' for k, s in ui["selos"])
    fontes = "".join(f"<li>{e(s.format(v=VERSAO_CC))}</li>" for s in ui["fontes_li"])
    pdf = f"{pre}../pdf/cc50dicas-{lang}.pdf"
    html_ = [cabeca(lang, ui["title"], ui["desc"], canon, alt),
             nav(L, pre, lang, ""),
             f"""<header class="hero" id="top"><div class="glow"></div><div class="wrap">
<div><span class="chip">{e(ui['chip'])}</span><h1 style="margin-top:.35em">{ui['h1']}</h1><p class="lead">{e(ui['lead'])}</p>
<div class="cta"><a class="btn" href="t/{nome_arq(todas[0])}">{e(ui['cta1'])}</a><a class="btn ghost" href="{pdf}">{e(ui['pdf'])}</a><a class="btn ghost" href="{REPO}" target="_blank" rel="noopener">{e(ui['cta2'])}</a></div></div>
<figure><img src="{banner}" alt="{e(ui['title'])}" width="1400" height="788"></figure></div></header>
<div class="resumo" id="resumo"><div class="wrap"><span class="chip">{e(ui['resumo_t'])}</span><p>{e(ui['resumo'].format(v=VERSAO_CC))}</p>
<figure><img src="{grade}" alt="{e(ui['niveis_t'])}" loading="lazy"></figure></div></div>
{f'<section id="video"><div class="wrap"><h2>{e(ui["video_t"])}</h2><p class="sub">{e(ui["video_s"])}</p>{video}</div></section>' if v else '<!-- VIDEO: seção do vídeo principal entra quando VIDEO_PRINCIPAL tiver o id -->'}
<section id="niveis"><div class="wrap"><h2>{e(ui['niveis_t'])}</h2><p class="sub">{e(ui['niveis_s'])}</p><div class="grid g5">{cards_nv}</div></div></section>
<section id="indice"><div class="wrap"><h2>{e(ui['indice_t'])}</h2><p class="sub">{e(ui['indice_s'])}</p>
<div class="busca"><input id="q" type="search" placeholder="{e(ui['busca'])}" aria-label="{e(ui['busca'])}">{botoes}</div>
<div class="grid g3" id="lista">{cards_t}</div><p class="vazio">{e(ui['nada'])}</p></div></section>
<section id="como"><div class="wrap"><h2>{e(ui['como_t'])}</h2><p class="sub">{e(ui['como_s'])}</p><div class="grid g3">{partes_li}</div>
<h3 style="margin-top:2em">{e(ui['selos_t'])}</h3><ul class="lst">{selos}</ul></div></section>
<section id="fontes"><div class="wrap"><h2>{e(ui['fontes_t'])}</h2><p class="sub">{e(ui['fontes_s'])}</p><ul class="lst">{fontes}</ul>
<p style="margin-top:1.4em"><a class="btn" href="{pdf}">{e(ui['pdf'])}</a></p><p class="mut">{e(ui['atualizado'])} {ATUALIZADO} · Claude Code {VERSAO_CC}</p></div></section>""",
             f'<footer><div class="wrap"><div class="pill">Claude Code</div><div class="pill">PT · EN · ES</div><div class="pill">PDF</div>'
             f'<p style="margin-top:18px">cc50dicas · <a href="{REPO}">linnoff88-dev/cc50dicas</a> · <a href="https://linnoff88-dev.github.io/arckhe-cc50dicas">ARCKHÉ AI</a></p></div></footer>',
             f"<script>{JS_TEMA}{JS_BUSCA}</script></body></html>"]
    (dest / "index.html").write_text("\n".join(html_), encoding="utf-8")


def gerar_impressao(lang, niveis, dest):
    ui = UI[lang]
    partes = [cabeca(lang, ui["imprimir_t"], ui["desc"], SITE, ""), f'<main><div class="wrap narrow">',
              f'<div class="cap-hero"><span class="chip">{e(ui["chip"])}</span><h1>{e(ui["imprimir_t"])}</h1>'
              f'<p class="lead mut">{e(ui["resumo"].format(v=VERSAO_CC))}</p><p class="mut">{e(ui["atualizado"])} {ATUALIZADO} · {SITE}</p></div>']
    for nv in niveis:
        partes.append(f'<div class="cap" style="--c:{nv["cor"]}"><div class="cap-hero"><span class="chip" style="color:{nv["cor"]}">{e(ui["nivel"])} {nv["nivel"]}</span><h1>{e(nv["titulo"])}</h1><p>{e(nv["ideia"])}</p></div></div>')
        for t in nv["tecnicas"]:
            partes.append(f'<div class="cap" style="--c:{t["_cor"]}"><div class="cap-hero"><h1><span class="nn">{t["n"]:02d}</span> {e(t["pt"])}</h1><div class="en">{e(t["en"])}</div>{badges(t, ui)}</div>{corpo_tecnica(t, ui, nv["titulo"], h="h3")}</div>')
    partes.append(f'<p class="fim">{e(ui["fim"])} arckhe</p></div></main></body></html>')
    (dest / "imprimir.html").write_text("\n".join(partes), encoding="utf-8")


def gerar_markdown(niveis):
    biblioteca = ["# Biblioteca de prompts e comandos — Claude Code em 5 níveis", "",
                  f"Gerada da base em {ATUALIZADO}. Cada bloco vem de um capítulo; o link leva ao capítulo completo.", ""]
    for nv in niveis:
        biblioteca += [f"## Nível {nv['nivel']} — {nv['titulo']}", ""]
        for t in nv["tecnicas"]:
            pasta = RAIZ / "tecnicas" / f"{t['n']:02d}-{t['slug']}"
            pasta.mkdir(parents=True, exist_ok=True)
            md = [f"# {t['n']:02d} · {t['pt']} ({t['en']})", "",
                  f"Nível {nv['nivel']} — {nv['titulo']} · {UI['pt']['dif'][t['dificuldade']]} · {UI['pt']['tipo'][t['tipo']]} · {UI['pt']['status'][t['status']]} · teste: {t['teste']['estado']}", "",
                  f"Página: {SITE}t/{nome_arq(t)}", "",
                  "## Resumo rápido", t["resumo"], ""]
            if t.get("atencao"):
                md += [f"> **Atenção:** {t['atencao']}", ""]
            md += ["## Qual problema resolve", t["problema"], "", "## Como funciona", t["como_funciona"], "", "## Como usar"]
            md += [f"{i}. {p}" for i, p in enumerate(t["passos"], 1)] + [""]
            for c in t["codigo"]:
                md += [f"**{c['rotulo']}**", "", f"```{c.get('lang', 'text')}", c["texto"], "```", ""]
            md += ["## Exemplo prático", t["exemplo"], "", "## Antes e depois", f"- **Antes:** {t['antes']}", f"- **Depois:** {t['depois']}", "",
                   "## Benefícios"] + [f"- {x}" for x in t["beneficios"]] + ["", "## Riscos e limitações"] + [f"- {x}" for x in t["riscos"]]
            md += ["", "## Compatibilidade", t["compat"], "", "## Resultado do teste", f"**{t['teste']['estado']}** — {t['teste']['nota']}", "", "## Referências"]
            md += [f"- [{r['t']}]({r['u']})" for r in t["refs"]] + [""]
            (pasta / "README.md").write_text("\n".join(md), encoding="utf-8")
            biblioteca += [f"### {t['n']:02d} · {t['pt']}", f"[capítulo](../tecnicas/{t['n']:02d}-{t['slug']}/README.md)", ""]
            for c in t["codigo"]:
                biblioteca += [f"**{c['rotulo']}**", "", f"```{c.get('lang', 'text')}", c["texto"], "```", ""]
    (RAIZ / "prompts").mkdir(exist_ok=True)
    (RAIZ / "prompts" / "PROMPTS.md").write_text("\n".join(biblioteca), encoding="utf-8")


def main():
    total = 0
    for lang in ("pt", "en", "es"):
        niveis = carregar(lang)
        dest = RAIZ / "guia" if lang == "pt" else RAIZ / "guia" / lang
        dest.mkdir(parents=True, exist_ok=True)
        gerar_index(lang, niveis, dest)
        gerar_capitulos(lang, niveis, dest)
        gerar_impressao(lang, niveis, dest)
        total += 1 + sum(len(nv["tecnicas"]) for nv in niveis)
        if lang == "pt":
            gerar_markdown(niveis)
            dados = [{"n": t["n"], "slug": t["slug"], "pt": t["pt"], "en": t["en"], "nivel": nv["nivel"]} for nv in niveis for t in nv["tecnicas"]]
            (RAIZ / "guia" / "assets").mkdir(exist_ok=True)
            (RAIZ / "guia" / "assets" / "tecnicas.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"páginas geradas: {total} (+ 3 versões para impressão)")


if __name__ == "__main__":
    main()
