#!/usr/bin/env bash
# roda.sh — vigia isolado do refazer dos 50 Shorts do cc50dicas com avatar e imagens (Nei, 10/12/2026).
# Cada técnica: o Codex da conta inematec (CODEX_HOME=~/.codex-tec) segue o BRIEF.md para aquele item,
# produz o Short SEM publicar e grava RESULTADO.md (última linha PRONTO ou FALHOU).
# Avisa no v3: início, piloto pronto (1º item), a cada 10, limite de uso, e o fim pedindo aprovação.
# NUNCA publica: quem põe na fila do x3 é a sessão com o Nei, depois do OK dele.
# Uso: roda.sh [item ...]   (sem argumentos = todas as técnicas de videos/roteiros, em ordem)
set -uo pipefail
export PATH="$HOME/.npm-global/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin" DISPLAY="${DISPLAY:-:99}"
export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
unset OPENAI_API_KEY ANTHROPIC_API_KEY
export CODEX_HOME="$HOME/.codex-tec"
AQUI=$(cd "$(dirname "$0")" && pwd)
CC=$HOME/projetos/cc50dicas
SAIDA=$HOME/projetos/output/cc50dicas-avatar
AVISA=$HOME/projetos/wifi/scripts/avisa-v3.sh
LOG=$AQUI/vigia.log
mkdir -p "$SAIDA"
exec 9>"$AQUI/.lock"; flock -n 9 || { echo "já rodando"; exit 0; }
log(){ echo "$(date '+%F %H:%M:%S') $*" | tee -a "$LOG"; }
avisa(){ bash "$AVISA" "$1" >/dev/null 2>&1 || log "aviso v3 falhou: $1"; }
pronto(){ [ -f "$1/RESULTADO.md" ] && [ "$(tail -1 "$1/RESULTADO.md")" = "PRONTO" ]; }

if [ $# -gt 0 ]; then ITENS=("$@"); else
  mapfile -t ITENS < <(ls "$CC/videos/roteiros" | sed 's/\.md$//' | sort); fi
TOTAL=${#ITENS[@]}; FEITOS=0; FALHAS=(); PILOTO=
for i in "${ITENS[@]}"; do pronto "$SAIDA/$i" && FEITOS=$((FEITOS+1)); done
log "início: $TOTAL itens, $FEITOS já prontos"
avisa "🎬 cc50dicas: começou o refazer dos Shorts com o seu avatar e imagens, pelo Codex da conta inematec ($FEITOS de $TOTAL já prontos). Nada será publicado: no fim eu peço a sua aprovação aqui. Parar: systemctl --user stop cc50dicas-refazer.service"

for ITEM in "${ITENS[@]}"; do
  P="$SAIDA/$ITEM"; mkdir -p "$P"
  pronto "$P" && continue
  for TENT in 1 2 3 4 5 6; do
    sed -e "s#{{ITEM}}#$ITEM#g" -e "s#{{PASTA}}#$P#g" "$AQUI/BRIEF.md" > "$P/codex-pedido.md"
    log "$ITEM: codex (tentativa $TENT)"
    timeout 14400 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox \
      -C "$P" -o "$P/codex-resposta.md" - < "$P/codex-pedido.md" >> "$P/codex.log" 2>&1
    if grep -q "hit your usage limit" <(tail -20 "$P/codex.log"); then
      QUANDO=$(grep -o "try again at [^.]*" "$P/codex.log" | tail -1)
      log "$ITEM: limite de uso do Codex inematec ($QUANDO) — espero 1 h"
      avisa "⏸️ cc50dicas: o Codex da conta inematec bateu o limite de uso ($QUANDO). O vigia espera e continua sozinho. Feitos: $FEITOS de $TOTAL."
      sleep 3600; continue
    fi
    break
  done
  if pronto "$P"; then
    FEITOS=$((FEITOS+1)); MP4=$(grep -o '/[^ `]*\.mp4' "$P/RESULTADO.md" | head -1)
    log "$ITEM: PRONTO $MP4"
    if [ -z "$PILOTO" ]; then PILOTO=1
      avisa "👀 cc50dicas: o 1º Short refeito ficou pronto ($ITEM): $MP4 — confira. Se não estiver bom, pare o vigia (systemctl --user stop cc50dicas-refazer.service) antes de ele gastar avatar nos outros. Nada foi publicado."
    elif [ $((FEITOS % 10)) = 0 ]; then
      avisa "🎬 cc50dicas: $FEITOS de $TOTAL Shorts refeitos (nada publicado)."
    fi
  else
    FALHAS+=("$ITEM"); log "$ITEM: FALHOU — $(tail -1 "$P/RESULTADO.md" 2>/dev/null)"
  fi
done

LISTA="$SAIDA/LISTA.md"
{ echo "# cc50dicas refeitos com avatar ($(date '+%d/%m %H:%M'))"; echo
  for ITEM in "${ITENS[@]}"; do
    if pronto "$SAIDA/$ITEM"; then echo "- ✅ $ITEM — $(grep -o '/[^ `]*\.mp4' "$SAIDA/$ITEM/RESULTADO.md" | head -1)"
    else echo "- ❌ $ITEM — $(tail -1 "$SAIDA/$ITEM/RESULTADO.md" 2>/dev/null || echo 'sem resultado')"; fi
  done; } > "$LISTA"
log "fim: $FEITOS de $TOTAL prontos, ${#FALHAS[@]} falharam"
avisa "✅ cc50dicas: terminei o refazer — $FEITOS de $TOTAL Shorts prontos com avatar e imagens, ${#FALHAS[@]} falharam${FALHAS:+ (${FALHAS[*]})}. NADA foi publicado. Lista: $LISTA. Responda aprovando para eu trocar os vídeos pausados na fila do x3 do lives3 (e FTD) pelos novos."
