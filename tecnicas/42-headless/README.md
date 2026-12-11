# 42 · Modo sem interface (Headless mode)

Nível 5 — Engenharia e automação · intermediário · recurso nativo · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/42-headless.html

## Resumo rápido
claude -p roda o Claude Code sem a tela interativa: num script, num agendador ou num pipeline. Você manda a tarefa, ele executa e devolve o resultado.

## Qual problema resolve
Tarefas repetitivas (revisar relatórios toda manhã, triagem de issues) dependem de você abrir o terminal.

## Como funciona
O modo print (-p) executa um pedido e encerra. --allowedTools define o que pode rodar sem pedir; --output-format json devolve metadados como custo e sessão; --max-turns limita turnos. --bare pula a descoberta de hooks, skills, MCP e CLAUDE.md para iniciar mais rápido.

## Como usar
1. Teste o pedido de forma interativa primeiro.
2. Passe para claude -p com as ferramentas permitidas.
3. Agende (cron, systemd, CI) com timeout.

**Execução simples**

```bash
claude -p "Resuma os erros do log de hoje em 5 linhas" --allowedTools "Read,Bash(grep *)"
```

**Com limite de turnos e saída JSON**

```bash
claude -p "Revise CHANGELOG.md" --max-turns 5 --output-format json
```

## Exemplo prático
Um agendamento às 7h roda claude -p sobre os logs da noite e grava o resumo num arquivo.

## Antes e depois
- **Antes:** Tarefa que só acontece se você lembrar.
- **Depois:** Rotina automática.

## Benefícios
- Automação de tarefas recorrentes.

## Riscos e limitações
- Sem --bare, claude -p roda os hooks e conecta os MCP do projeto mesmo em pasta não confiável, sem perguntar. Cuidado com repositórios de terceiros.
- Sempre com timeout e limite de turnos.
- O modo --bare não usa o login da assinatura; ele exige ANTHROPIC_API_KEY (cobrança por API). Na assinatura, rode sem --bare e limite o que o repositório pode carregar.

## Compatibilidade
Todas as versões atuais. --bare exige ANTHROPIC_API_KEY: não funciona só com o login do Pro, Max ou Team.

## Resultado do teste
**testado** — Todos os testes desta produção foram feitos com claude -p em Claude Code 2.1.337 (pasta evidencias/).

## Referências
- [Run Claude Code programmatically](https://code.claude.com/docs/en/headless)
- [CLI reference](https://code.claude.com/docs/en/cli-reference)
