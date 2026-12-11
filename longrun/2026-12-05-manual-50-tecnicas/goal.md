# Goal — cc50dicas: Claude Code, 50 técnicas (manual + vídeos)

Pedido do Nei (05/12/2026), citado: "monte um conteudo neste projeto e publique no portal e arckhe.ccode 50 dias fundamentais do claude code […] vc pode publicar os videos no lives3 e a promocao do kit lives1,lives3,lives4 e lives7 e lives8 a promocao com menos de 30 segundos. os videos todos vao para filas do x3, nao cite as fontes do video e sim a base da antropic"

## Travas
- Fonte = documentação da Anthropic (code.claude.com/docs, platform.claude.com/docs). Nunca citar o vídeo de origem, o autor, as pessoas que ele cita, os mods/skills dele nem o patrocinador.
- Número só com fonte Anthropic linkada; senão sai.
- Chamada D20: inventário ("50 dicas") nunca é a chamada.
- Publicação: vídeos → fila do x3 (lives3); promo < 30 s → lives1, lives3, lives4, lives7, lives8. Sem upload direto.
- Sem API paga; tradução por `arckhe-traduz`; voz local do Nei.

## Critério de pronto (comando → saída esperada)
1. `python3 scripts/validar_base.py` → `50 técnicas OK, 0 erros` (todos os 12 campos, 5 níveis 10/8/11/10/11, toda técnica com ≥1 referência anthropic.com/claude.com, nenhum termo proibido do vídeo).
2. `python3 scripts/gerar_site.py && ls guia/index.html guia/en/index.html guia/es/index.html guia/t/*.html | wc -l` → ≥ 53.
3. `grep -ril -E "hdFfDdPXRVk|Clay|Herc|Grill Me|Cache Keeper|Goal Meter|Lance Martin|Boris|Willison|Pocock|Lydia" guia tecnicas pdf` → vazio.
4. `ls pdf/*.pdf` → PT e EN.
5. `curl -sI https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/` → 200.
6. Portal: commit no repo portal com o card; Telegram: tópico no ARCKHÉ AI.CCODE com link.
7. Vídeos: `./yt-pub-x3 fila` mostra os itens cc50dicas em lives3 e a promo (ffprobe < 30 s) em lives1/3/4/7/8.
