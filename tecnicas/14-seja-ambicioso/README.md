# 14 · Seja ambicioso (Be ambitious)

Nível 2 — Comunique melhor · básico · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/14-seja-ambicioso.html

## Resumo rápido
O Claude tende a ler o pedido de forma conservadora e construir o mínimo que atende. A expressão "be ambitious", com a descrição do que é bom, libera a versão completa.

## Qual problema resolve
Você pede "a página de configurações" e recebe um formulário sem estados de vazio, de erro nem salvamento.

## Como funciona
As boas práticas da Anthropic dizem que "be ambitious" ainda ajuda: o Claude não vê o quanto você esperava, então entrega o menor resultado que satisfaz. Dizer como é o bom (estados vazios, erros, fluxo de salvar) define o alvo.

## Como usar
1. Diga "seja ambicioso" (ou "be ambitious").
2. Liste o que o resultado bom precisa ter.
3. Diga como você vai conferir.

**Pedido**

```text
Crie a página de configurações. Seja ambicioso, com estados vazio e de erro, validação, salvamento funcionando de ponta a ponta e mensagens claras. Teste cada estado antes de dizer que terminou.
```

## Exemplo prático
O mesmo pedido, com a lista do que é bom, sai com loading, erro de rede, campo inválido e confirmação de salvamento.

## Antes e depois
- **Antes:** O mínimo que tecnicamente funciona.
- **Depois:** A versão completa que você imaginava.

## Benefícios
- Menos rodadas de "faltou isso".
- Mais trabalho delegado de uma vez.

## Riscos e limitações
- Mais escopo = mais tempo e tokens; não use em correção pontual.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**documentado** — Frase citada nas boas práticas oficiais, conferida em 05/12/2026.

## Referências
- [Best practices — be ambitious](https://code.claude.com/docs/en/best-practices)
