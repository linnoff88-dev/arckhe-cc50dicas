# 11 · Pergunte ao Claude Code como ele funciona (Ask it how it works)

Nível 2 — Comunique melhor · básico · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/11-pergunte-como-funciona.html

## Resumo rápido
O Claude Code conhece a própria documentação. Quando um recurso parecer confuso, pergunte a ele e peça para configurar para você.

## Qual problema resolve
Você lê sobre hooks, MCP ou skills e não sabe por onde começar.

## Como funciona
O Claude Code tem um subagente embutido, claude-code-guide, que responde perguntas sobre os recursos do próprio Claude Code consultando a documentação oficial. Ele entra sozinho quando você pergunta "como faço X no Claude Code?".

## Como usar
1. Pergunte em linguagem normal sobre o recurso.
2. Peça um exemplo aplicado ao seu projeto.
3. Peça para ele fazer a configuração e explicar cada linha.

**Pergunta**

```text
Como funcionam os hooks do Claude Code? Leia a documentação oficial, me explique em 5 linhas e configure um que rode o lint depois de cada edição neste projeto.
```

## Exemplo prático
Em vez de ler a referência inteira de hooks, você pede e recebe o settings.json pronto, com a explicação.

## Antes e depois
- **Antes:** Horas lendo documentação genérica.
- **Depois:** Explicação aplicada ao seu caso e a configuração feita.

## Benefícios
- Aprendizado na prática, no seu projeto.
- A documentação oficial como fonte, não memória do modelo.

## Riscos e limitações
- Peça sempre que ele leia a documentação atual; recursos mudam a cada versão.

## Compatibilidade
Claude Code atual (subagente embutido claude-code-guide).

## Resultado do teste
**usado** — O subagente claude-code-guide consta na lista de subagentes embutidos e esteve disponível nesta sessão.

## Referências
- [Create custom subagents — built-in subagents](https://code.claude.com/docs/en/sub-agents)
- [Documentation index (llms.txt)](https://code.claude.com/docs/llms.txt)
