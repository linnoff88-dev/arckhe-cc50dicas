# Refazer um Short do cc50dicas com o avatar do Nei e imagens (Codex, conta inematec)

Ordem do Nei, 10/12/2026: "refazer amanhã todas as imagens e o texto sair um avatar, ou seja refazer todos eles pelo codex do inematec. coloque um vigia para executar isso isolado e me avisar antes de publicar algo."
Motivo (crítica do Nei, 10/12): os 50 Shorts saíram "sem o meu avatar e com qualidade muito ruim" — eram só cartões de texto em fundo preto (motor cardshorts).

Você é o Codex da conta inematec. Faça **um item só**: `{{ITEM}}`.

## Entrada
- Roteiro antigo: `~/projetos/arckhe-cc50dicas/videos/roteiros/{{ITEM}}.md` (fala por cena, título, página da técnica). Capítulo completo em `~/projetos/arckhe-cc50dicas/tecnicas/`.
- Vídeo antigo (só para referência do que NÃO fazer): `~/projetos/arckhe-cc50dicas/videos/individuais/{{ITEM}}/`.
- Modelo de um Short bom do lives3 com avatar: `~/projetos/explicavideos/textos/estudo-do-seu-jeito-short3/` (pedido.txt, regras.md, chamada.json).
- Regras de design: `~/projetos/arckhe-design/DESIGN.md`, `video/style.md`, `video/camera.md`, `memoria/correcoes.md`, `regras/chamada.md`.

## O que fazer
1. Na pasta de produção `{{PASTA}}`, escreva `pedido.txt` e `regras.md` no formato do modelo:
   - Short 9:16, canal `lives3` (ARCKHÉ AI FTD, público que quer aprender IA), perfil `viral`, reel_profile `tutorial`, marca "ARCKHÉ AI · CLAUDE CODE", selo "TÉCNICA NN · CC50DICAS", trilha `tech-otimista`, 1 bloco de fala de 650 a 900 caracteres (45–60 s).
   - **Avatar do Nei** (estúdio HeyGen, pela assinatura) em meia tela embaixo no gancho e depois no canto. Nunca tela cheia.
   - **Imagens de verdade em toda troca de cena**: print do Claude Code/terminal com o comando real da técnica, diagrama ou foto gerada pelo Codex `image_gen` (sem pessoas; robô só estilo Tesla Optimus; luz neutra, sem amarelado). Nada de tela só com texto.
   - Chamada D20: abre pela dor ou desejo de quem usa o Claude Code, em "você", com o nome da técnica. Fecho: pergunta de verdade + "o manual completo é grátis no arckhe ponto club, direto na internet". Sem pedir palavra, sem link.
   - `id` do pedido: `cc50dicas-{{ITEM}}-avatar-20261210`.
2. Grave em `{{PASTA}}/APROVADO_HEYGEN` a linha: `Nei 10/12/2026: "refazer todos eles" com avatar — estúdio HeyGen pela assinatura (CLAUDE.md: estúdio cria sem pedir), 1 bloco, ~1 min.`
3. Rode o encadeamento do explicavideos **sem publicar**:
   `cd {{PASTA}} && SEM_ENVIO=1 SEM_V3=1 MAXDUR=60 INEMA_IA_CONFIG_WIFI_VIGIA_SARAEV=$HOME/projetos/arckhe-cc50dicas/refazer-avatar/ia.yaml bash ~/projetos/wifi/vigia-saraev/roda_ev.sh {{PASTA}} {{PASTA}}/pedido.txt {{PASTA}}/regras.md 900 > {{PASTA}}/cadeia.log 2>&1`
   Se falhar, leia o log, corrija o menor problema (pedido, regras, material) e rode de novo. No máximo 3 tentativas.
4. Confira o MP4 final: 1080×1920, ≤ 60 s, avatar visível, imagem em cada cena, legenda certa, áudio ok (extraia 4 quadros e olhe).
5. Escreva `{{PASTA}}/RESULTADO.md` com: caminho do MP4, duração, título do YouTube proposto, descrição curta, os 4 quadros conferidos e o que ficou fraco. Última linha exatamente `PRONTO` ou `FALHOU: <motivo>`.

## Proibido (vale por cima de tudo)
- **Publicar qualquer coisa**: nada de `yt-pub-x3`, `yt-pubx`, Metricool, Telegram ou portal. Não mexa nas entregas pausadas do x3. O Nei aprova antes; o vigia avisa.
- API de modelo (OpenAI, Anthropic, OpenRouter): só assinatura. HeyGen pela API só para status e download.
- Modelo local novo, `git push`, apagar arquivos fora de `{{PASTA}}`.
- Trocar o plano do HeyGen ou aceitar oferta de troca de plano.
