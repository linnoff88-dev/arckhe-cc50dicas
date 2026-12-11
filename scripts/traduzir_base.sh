#!/usr/bin/env bash
# Traduz base/nivelN.yaml para base/en/ e base/es/ pelo tradutor central arckhe-traduz (assinatura).
# Uso: scripts/traduzir_base.sh [en|es] [N ...]   (sem argumentos: en e es, níveis 1-5)
set -uo pipefail
cd "$(dirname "$0")/.."
LANGS="${1:-en es}"; shift || true
NIVEIS="${*:-1 2 3 4 5}"
declare -A NOME=([en]="inglês (en-US)" [es]="espanhol (neutro latino-americano)")
for l in $LANGS; do
  mkdir -p "base/$l"
  for n in $NIVEIS; do
    (
      { cat <<EOF
Traduza o arquivo YAML abaixo do português para ${NOME[$l]}.
Regras:
- Devolva SOMENTE o YAML traduzido, sem cercas de código e sem comentário antes ou depois.
- Mantenha exatamente a mesma estrutura, as mesmas chaves (nomes das chaves continuam em português), a mesma ordem e a mesma indentação.
- NÃO traduza: valores de slug, en, tipo, status, n, nivel, dificuldade, cor, estado, u (URLs), lang, nem nomes de comandos, flags, caminhos, variáveis, chaves JSON, código bash/json e nomes de produtos (Claude Code, MCP, Opus, Fable, Sonnet, Haiku).
- Traduza os textos em prosa, inclusive os prompts de exemplo dentro de "texto" quando o rótulo for Pedido, Pergunta, Resposta, Frase, Linha, Prompt ou similar, e o texto de exemplo dentro de blocos markdown.
- O campo "pt" recebe o nome da técnica no idioma de destino. O campo "titulo" também.
- Nos campos de "short", escreva fala natural para narração, curta, com o mesmo sentido.
- Preserve aspas e escapes para o YAML continuar válido. Se um valor traduzido tiver ": " e não estiver entre aspas ou em bloco ">-", coloque-o entre aspas duplas.

EOF
        cat "base/nivel$n.yaml"; } | arckhe-traduz -o "base/$l/nivel$n.yaml.tmp" \
        && sed -e '/^```/d' "base/$l/nivel$n.yaml.tmp" > "base/$l/nivel$n.yaml" && rm -f "base/$l/nivel$n.yaml.tmp" \
        && python3 -c "import yaml,sys; d=yaml.safe_load(open('base/$l/nivel$n.yaml')); assert len(d['tecnicas'])>0" \
        && echo "ok $l $n" || echo "FALHOU $l $n"
    ) &
  done
done
wait
