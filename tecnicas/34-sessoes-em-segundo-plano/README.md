# 34 · Sessões em segundo plano (Background sessions)

Nível 4 — Escale sua operação · intermediário · recurso nativo · prévia de pesquisa · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/34-sessoes-em-segundo-plano.html

## Resumo rápido
/background solta a sessão para continuar trabalhando sem ocupar o terminal, e a visão de agentes mostra tudo o que está rodando, o que espera você e o que terminou.

## Qual problema resolve
Cinco terminais abertos, cada um com uma tarefa, e você não sabe qual está esperando resposta.

## Como funciona
/background transforma a sessão atual num agente em segundo plano. claude agents abre a visão de agentes (em prévia de pesquisa). /fork copia a conversa para uma nova sessão em segundo plano. As sessões podem mandar mensagens umas às outras quando uma descobre algo que a outra precisa.

## Como usar
1. Comece a tarefa e, quando estiver encaminhada, rode /background.
2. Acompanhe tudo com claude agents.
3. Use /fork para testar um caminho alternativo sem perder o atual.

**Soltar a sessão atual**

```text
/background
```

**Ver todas as sessões**

```bash
claude agents
```

**Copiar a conversa para outra sessão**

```text
/fork tente a solução com cache em memória
```

## Exemplo prático
Uma sessão refatora, outra escreve testes, uma terceira atualiza a documentação; a visão de agentes mostra que só a segunda precisa de você.

## Antes e depois
- **Antes:** Terminais demais e atenção dividida.
- **Depois:** Um painel com o estado de cada sessão.

## Benefícios
- Mais trabalho em paralelo com menos troca de contexto.

## Riscos e limitações
- Sessões paralelas podem editar os mesmos arquivos; use worktrees (técnica 44).
- A visão de agentes está em prévia; atalhos e interface podem mudar.

## Compatibilidade
Visão de agentes em prévia de pesquisa; mensagens entre sessões a partir da 2.1.224 (macOS e Linux).

## Resultado do teste
**usado** — Mensagens entre sessões e agentes em segundo plano estão ativos nesta máquina; status conferido em agent-view.

## Referências
- [Manage multiple agents with agent view](https://code.claude.com/docs/en/agent-view)
- [Message your other Claude Code sessions](https://code.claude.com/docs/en/cross-session-messaging)
