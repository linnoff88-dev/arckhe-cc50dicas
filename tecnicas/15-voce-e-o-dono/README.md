# 15 · Você é o dono do código (You are the owner)

Nível 2 — Comunique melhor · intermediário · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/15-voce-e-o-dono.html

## Resumo rápido
Uma frase do guia oficial de prompting faz o modelo cuidar do código como dono: juntar duplicações e manter o desenho em ordem.

## Qual problema resolve
O Claude adiciona código novo ao lado do antigo em vez de reaproveitar, e o projeto vai acumulando cópias.

## Como funciona
Segundo o guia de prompting do Fable 5.2, nos testes da Anthropic em tarefas pequenas o modelo consolidou código duplicado em menos de 10% das vezes sem a frase e em cerca de 75% com ela. Ela também aumenta tokens e mudanças que você não pediu.

## Como usar
1. Use a frase em projetos seus, quando quiser qualidade de longo prazo.
2. Deixe de fora quando o código é de outra pessoa ou você quer mudança mínima.

**Frase (no prompt ou no CLAUDE.md do projeto)**

```text
Você é o dono e mantenedor de longo prazo desta base de código, e o desenho dela é decisão sua.
```

## Exemplo prático
Ao corrigir um bug em uma de três funções quase iguais, o Claude cria uma função única e ajusta as três chamadas.

## Antes e depois
- **Antes:** Remendo local, duplicação crescendo.
- **Depois:** Código consolidado e mais fácil de manter.

## Benefícios
- Menos duplicação e dívida técnica.

## Riscos e limitações
- Mudanças além do pedido. Mesmo com "sem refatorações extras" no prompt, a Anthropic mediu consolidação em mais da metade das execuções.
- Mais tokens.

## Compatibilidade
Medido com Fable 5.2; vale testar no seu modelo.

## Resultado do teste
**documentado** — Números do guia oficial de prompting do Fable 5.2, conferidos em 05/12/2026. Não reproduzidos aqui.

## Referências
- [Prompting Claude Fable 5.2 — code ownership](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
