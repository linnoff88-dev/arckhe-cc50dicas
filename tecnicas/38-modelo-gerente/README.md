# 38 · O modelo mais forte como gerente (The model as manager)

Nível 4 — Escale sua operação · avançado · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/38-modelo-gerente.html

## Resumo rápido
Coloque o modelo mais capaz só para orquestrar: planejar, distribuir tarefas para subagentes de modelos mais baratos, interpretar e verificar o que eles trazem. Ele não executa nada.

## Qual problema resolve
O modelo mais forte gasta seu limite lendo arquivos e rodando comandos que um modelo menor faria igual.

## Como funciona
Subagentes têm contexto próprio e podem rodar com outro modelo (campo model no arquivo do agente). A conversa principal recebe só os resultados, fica limpa e usa o modelo forte onde ele faz diferença: estratégia e verificação.

## Como usar
1. Abra a sessão com o modelo mais forte.
2. Use o prompt de gerente abaixo.
3. Defina subagentes com modelos menores para execução.

**Prompt de gerente**

```text
Você é o gerente deste projeto. Não escreva código, não pesquise e não execute nada diretamente. Seu trabalho é planejar, dividir em tarefas, mandar cada tarefa para um subagente, interpretar o que voltar e verificar. Me mostre o plano antes de começar.
```

**Subagente executor (.claude/agents/executor.md)**

```markdown
---
name: executor
description: Executa uma tarefa de código bem definida e devolve o resultado com a prova.
model: sonnet
---
Execute exatamente a tarefa recebida e mostre a prova de que funcionou.
```

## Exemplo prático
O gerente divide uma funcionalidade em 4 tarefas, manda para executores e confere cada entrega antes de juntar.

## Antes e depois
- **Antes:** O modelo caro fazendo trabalho braçal.
- **Depois:** Inteligência no comando, execução barata.

## Benefícios
- Usa melhor o limite do modelo forte.
- Conversa principal limpa.

## Riscos e limitações
- Em tarefa pequena, a orquestração custa mais que fazer direto.

## Compatibilidade
Subagentes com model em todas as versões atuais.

## Resultado do teste
**documentado** — Campo model de subagentes conferido em sub-agents em 05/12/2026.

## Referências
- [Create custom subagents](https://code.claude.com/docs/en/sub-agents)
- [Prompting Claude Fable 5.2 — subagents](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
