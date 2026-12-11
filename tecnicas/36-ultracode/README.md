# 36 · Divida e rode em paralelo (Ultracode and workflows)

Nível 4 — Escale sua operação · avançado · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/36-ultracode.html

## Resumo rápido
Para trabalho grande e divisível, peça um workflow: o Claude escreve um roteiro que distribui a tarefa entre muitos subagentes em paralelo. A palavra ultracode no pedido ativa isso.

## Qual problema resolve
Auditar 200 endpoints ou migrar 300 arquivos numa conversa só é lento e lota o contexto.

## Como funciona
Um workflow dinâmico é um script JavaScript que orquestra muitos subagentes de uma vez; roda em segundo plano enquanto a sessão fica livre. Inclua ultracode no pedido para uma tarefa, ou /effort ultracode para o Claude planejar workflow em toda tarefa substantiva. /workflows mostra o progresso.

## Como usar
1. Escolha uma tarefa que se divide em partes independentes.
2. Peça com ultracode, dizendo como dividir e como conferir.
3. Acompanhe em /workflows.

**Pedido**

```text
ultracode: audite cada endpoint em src/routes/ procurando falta de checagem de autenticação. Um agente por arquivo, e um agente final que confere os achados.
```

**Ver o progresso**

```text
/workflows
```

## Exemplo prático
Uma auditoria de autenticação em src/routes/: cada arquivo de rota vai para um agente, e um agente final confere e junta os achados num relatório só.

## Antes e depois
- **Antes:** Uma conversa enorme e lenta.
- **Depois:** Partes em paralelo, contexto principal limpo.

## Benefícios
- Velocidade em tarefas grandes.
- Cada agente com contexto focado.

## Riscos e limitações
- Muitos agentes = muito uso do plano. Teste com uma parte antes de rodar tudo.

## Compatibilidade
Planos pagos e acesso à API; no Pro, ative em /config.

## Resultado do teste
**documentado** — Palavra-chave e requisitos conferidos em workflows em 05/12/2026.

## Referências
- [Orchestrate subagents at scale with dynamic workflows](https://code.claude.com/docs/en/workflows)
- [Run agents in parallel](https://code.claude.com/docs/en/agents)
