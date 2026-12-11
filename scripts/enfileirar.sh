#!/usr/bin/env bash
# Põe os vídeos prontos na fila do yt-pub-x3 (nunca upload direto). Shorts sem capa própria (9:16).
# Uso:
#   scripts/enfileirar.sh shorts [N ...]   shorts no lives3 (sem N = todos os que têm MP4)
#   scripts/enfileirar.sh promo            promoção nos canais lives1, lives3, lives4, lives7 e lives8
# Registra o que entrou em videos/enfileirados.txt e não repete.
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
X3="$HOME/projetos/yt-pub-x3/yt-pub-x3"
REG="$RAIZ/videos/enfileirados.txt"; touch "$REG"
SITE="https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/"

entra() { # canal arquivo titulo descricao tags chave
  if grep -qxF "$6" "$REG"; then echo "já na fila: $6"; return; fi
  "$X3" enviar-arquivo "$2" --canal "$1" --titulo "$3" --descricao "$4" --tags "$5" --quando fila --sem-capa
  echo "$6" >> "$REG"
}

case "${1:-}" in
  shorts)
    shift
    for d in "$RAIZ"/videos/individuais/*/; do
      nome="$(basename "$d")"; n=$((10#${nome%%-*}))
      if [ $# -gt 0 ] && ! printf '%s\n' "$@" | grep -qx "$n"; then continue; fi
      mp4="$d/cc50dicas-$nome.mp4"; [ -s "$mp4" ] || { echo "sem MP4: $nome"; continue; }
      campo() { python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]])' "$d/post.json" "$1"; }
      entra lives3 "$mp4" "$(campo titulo)" "$(campo descricao)" "$(campo tags)" "lives3:$nome"
    done ;;
  promo)
    mp4="$RAIZ/videos/promo/cc50dicas-promo.mp4"
    seg=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$mp4")
    python3 -c "import sys; sys.exit(0 if float('$seg') < 30 else 1)" || { echo "promo tem ${seg}s (precisa < 30)"; exit 1; }
    tit="Ainda vigiando cada passo do Claude Code? #ClaudeCode"
    desc="Faça o Claude Code trabalhar sozinho, e certo: o método dos 5 níveis (configure, comunique, gerencie, escale e automatize). Cada técnica com o comando pronto e conferida na documentação oficial da Anthropic.

Manual grátis em português, inglês e espanhol, com PDF: $SITE

#ClaudeCode #IA #Programação #ARCKHÉ AI"
    for c in lives1 lives3 lives4 lives7 lives8; do
      entra "$c" "$mp4" "$tit" "$desc" "Claude Code,Anthropic,IA,programação,agentes,ARCKHÉ AI" "$c:promo"
    done ;;
  *) sed -n 2,6p "$0"; exit 1 ;;
esac
