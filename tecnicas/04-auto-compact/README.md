# 04 · Janela de compactação automática (Auto-compact window)

Nível 1 — Configure direito · intermediário · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/04-auto-compact.html

## Resumo rápido
A compactação resume a conversa quando ela enche. Você escolhe em que tamanho isso acontece. Nos modelos atuais de 1 milhão de tokens, o padrão "auto" já compacta perto de 400 mil.

> **Atenção:** Conselho antigo que ainda circula diz que o padrão é ~967 mil. Hoje isso só vale se você optar por 1M; o padrão auto compacta perto de 400 mil.

## Qual problema resolve
Sessões muito longas carregam tentativas antigas e ficam caras e confusas. Compactar cedo demais, por outro lado, faz perder detalhes que você ainda queria.

## Como funciona
O padrão auto é ajustado pela Anthropic por modelo; nos modelos de 1M ele é 400 mil (compacta por volta de 367 mil). Só se você escolher 1M a compactação vai para perto de 967 mil. /autocompact define a janela por modelo; a chave autoCompactWindow vale para todos; /compact com instruções compacta na hora, dizendo o que preservar.

## Como usar
1. Confira o que está em uso com /autocompact (sem argumento).
2. Para sessões longas sem supervisão, mantenha auto ou escolha um valor menor.
3. Antes de uma virada de assunto, rode /compact dizendo o que manter.

**Definir a janela do modelo atual**

```text
/autocompact 400k
```

**Para todos os modelos (~/.claude/settings.json)**

```json
{ "autoCompactWindow": 400000 }
```

**Compactar agora, guiando o resumo**

```text
/compact mantenha as decisões de arquitetura e a lista de pendências
```

## Exemplo prático
Numa execução de horas com /goal, uma janela de 400 mil evita que o modelo carregue centenas de tentativas antigas.

## Antes e depois
- **Antes:** Conversa arrastando todo o histórico até o limite.
- **Depois:** Sessões longas mais leves, com resumos no ponto certo.

## Benefícios
- Menos tokens por pedido em sessões longas.
- Menos "podridão de contexto" com tentativas velhas.

## Riscos e limitações
- Cada compactação perde detalhes. Grave decisões importantes em arquivo (técnica 33).
- CLAUDE_CODE_AUTO_COMPACT_WINDOW sem sufixo é lido em tokens (200 = 200 tokens).

## Compatibilidade
Claude Code atual; os valores padrão dependem do modelo.

## Resultado do teste
**usado** — Esta máquina usa autoCompactWindow 400000 nas settings. Padrões conferidos na documentação em 05/12/2026.

## Referências
- [Model configuration — auto-compact window](https://code.claude.com/docs/en/model-config)
- [Commands — /autocompact](https://code.claude.com/docs/en/commands)
