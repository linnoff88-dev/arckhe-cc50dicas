# 21 · Dê olhos a ele (Give it eyes)

Nível 3 — Gerencie como um funcionário · intermediário · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/21-de-olhos.html

## Resumo rápido
O Claude lê imagens. Para o que ele não vê direto, como um vídeo, dê um caminho: quadros extraídos, transcrição, captura de tela ou o navegador.

## Qual problema resolve
O Claude ajusta o layout "às cegas" e você precisa descrever o que está errado na tela.

## Como funciona
O Claude Code aceita imagens coladas ou por caminho e pode controlar o Chrome com a integração /chrome para navegar, clicar e capturar a tela. Vídeo vira quadros (ffmpeg) e áudio vira transcrição, que ele lê e compara.

## Como usar
1. Para tela, peça captura de tela antes e depois da mudança.
2. Para vídeo, extraia quadros a cada poucos segundos e a transcrição.
3. Peça para ele achar o que está fora do padrão e corrigir.

**Quadros de um vídeo (1 a cada 5 s, em grade)**

```bash
ffmpeg -i video.mp4 -vf "fps=1/5,scale=480:-1,tile=4x3" grade-%02d.jpg
```

**Conectar o navegador**

```text
/chrome
```

## Exemplo prático
Depois de renderizar um vídeo, o Claude olha a grade de quadros, acha uma legenda cortada no segundo 40 e corrige.

## Antes e depois
- **Antes:** Você descrevendo o problema visual.
- **Depois:** Ele vê, compara e corrige.

## Benefícios
- Ciclo de correção visual sem você.

## Riscos e limitações
- Imagens consomem contexto; prefira grades pequenas.

## Compatibilidade
Leitura de imagem em todas as versões atuais; integração com Chrome exige a extensão.

## Resultado do teste
**usado** — Os vídeos deste projeto foram conferidos por grades de quadros extraídas com ffmpeg.

## Referências
- [Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome)
- [Common workflows — work with images](https://code.claude.com/docs/en/common-workflows)
