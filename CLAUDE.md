# cc50dicas

- Commits: autor `linnoff88-dev <linnoff88-dev@gmail.com>` (conta linnoff88-dev).
- Fonte única: `base/nivelN.yaml`. Tudo em `guia/`, `tecnicas/`, `prompts/`, `pdf/` e `videos/roteiros/` é gerado; não edite à mão.
- Fonte das técnicas = documentação da Anthropic. Não citar o vídeo que inspirou a lista, o autor, as pessoas citadas nele, os mods ou skills dele nem o patrocinador (o validador barra).
- Número só com fonte Anthropic linkada.
- Depois de mudar a base: `python3 scripts/validar_base.py --links` → `scripts/traduzir_base.sh` (só o nível mudado) → `python3 scripts/gerar_site.py` → `scripts/gerar_pdf.sh`.
- Vídeos: voz local do Nei pelo `cardshorts`, sempre dentro de `fila-vaga gpu`. Publicação só pela fila do x3.
