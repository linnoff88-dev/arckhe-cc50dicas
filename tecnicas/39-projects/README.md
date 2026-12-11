# 39 · Projetos com threads (Claude Code Projects)

Nível 4 — Escale sua operação · intermediário · recurso nativo · beta · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/39-projects.html

## Resumo rápido
Uma conversa principal recebe todo o trabalho de uma frente e abre uma thread para cada tarefa, rodando em paralelo. Você conversa com um lugar só.

## Qual problema resolve
Gerenciar 20 sessões separadas cansa; você perde o que está esperando por você.

## Como funciona
Um projeto é uma conversa contínua onde o Claude coordena uma sequência de tarefas. Cada tarefa vira uma thread, que é uma sessão na nuvem (ou no seu computador, se você permitir) e segue rodando com o notebook fechado. As threads começam com as instruções do projeto; o painel Overview mostra o que terminou e o que espera resposta.

## Como usar
1. Abra Projects na barra lateral do claude.ai/code ou do app desktop.
2. Dê as instruções do projeto uma vez.
3. Mande tarefas na conversa; o Claude abre as threads.
4. Acompanhe pelo Overview, inclusive pelo celular.

**Pedido na conversa do projeto**

```text
Três tarefas - corrigir o bug do login (#142), atualizar as dependências e escrever testes do módulo de pagamento. Abra uma thread para cada e me avise quando houver PR para revisar.
```

## Exemplo prático
Você cola três relatos de bug; o projeto abre três threads e avisa quando cada PR está pronto.

## Antes e depois
- **Antes:** Muitas sessões para vigiar.
- **Depois:** Uma conversa que delega e informa.

## Benefícios
- Menos troca de contexto.
- Threads continuam com o computador desligado.

## Riscos e limitações
- Em beta, recursos e interface podem mudar.
- Threads na nuvem precisam de acesso ao repositório.

## Compatibilidade
Beta pública nos planos Pro, Max, Ultra, Team e Enterprise.

## Resultado do teste
**documentado** — Disponibilidade conferida em claude-projects em 05/12/2026; não usado neste projeto.

## Referências
- [Let Claude coordinate ongoing work with Projects](https://code.claude.com/docs/en/claude-projects)
