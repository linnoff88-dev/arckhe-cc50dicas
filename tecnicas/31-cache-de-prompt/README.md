# 31 · Cache de prompt (Prompt cache)

Nível 4 — Escale sua operação · intermediário · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/31-cache-de-prompt.html

## Resumo rápido
Cada mensagem reenvia a conversa inteira; o cache é o que torna isso barato. Ele expira depois de um tempo parado, e a volta custa caro. Saber disso muda como você pausa e troca de modelo.

## Qual problema resolve
Você volta de uma pausa longa numa conversa enorme e a primeira resposta demora e consome muito mais.

## Como funciona
Na assinatura, dentro do uso incluído, a conversa principal usa cache de uma hora; com API ou créditos extras, cinco minutos. Cada pedido que acerta o cache renova o prazo. Depois de expirar, o próximo pedido reprocessa tudo. Trocar de modelo também gera um turno sem cache. /rewind aproveita o cache do ponto anterior.

## Como usar
1. Em conversa longa, evite pausas maiores que o prazo do cache; se for parar, faça um handoff (técnica 33).
2. Evite trocar de modelo no meio de uma conversa longa.
3. Separe assuntos com /clear em vez de esticar uma sessão única.

**Ver uso e custo da sessão**

```text
/usage
```

## Exemplo prático
Uma conversa de 300 mil tokens retomada depois de duas horas paga o reprocessamento inteiro; retomada em 20 minutos, aproveita o cache na assinatura (prazo de uma hora); com API o prazo é de cinco minutos.

## Antes e depois
- **Antes:** Turnos lentos e caros sem saber por quê.
- **Depois:** Pausas e trocas planejadas.

## Benefícios
- Menos consumo do plano em sessões longas.

## Riscos e limitações
- Manter cache vivo artificialmente também gasta; vale para conversas que você vai mesmo continuar.

## Compatibilidade
Prazos variam por tipo de conta (tabela na página de prompt caching).

## Resultado do teste
**documentado** — Prazos conferidos em prompt-caching em 05/12/2026.

## Referências
- [How Claude Code uses prompt caching](https://code.claude.com/docs/en/prompt-caching)
