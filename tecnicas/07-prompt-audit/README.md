# 07 · Auditoria das instruções (/doctor prompt-audit)

Nível 1 — Configure direito · básico · recurso nativo · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/07-prompt-audit.html

## Resumo rápido
Um comando que lê seu CLAUDE.md, skills, agentes e regras e aponta o que foi escrito para modelos antigos, o que cita arquivo que não existe e o que se contradiz, com a correção proposta em diff.

## Qual problema resolve
Você acumulou meses de instruções. Algumas foram escritas para modelos que precisavam de grito; outras apontam para arquivos apagados. Tudo isso custa contexto e piora o resultado.

## Como funciona
/doctor prompt-audit usa a skill embutida /claude-api. Por padrão cobre CLAUDE.md, CLAUDE.local.md, AGENTS.md e as regras, skills, comandos, subagentes e estilos em .claude/ e ~/.claude/. Gera um relatório com propostas; nada muda até você pedir para aplicar. /doctor sem argumento faz o checkup de instalação e configuração.

## Como usar
1. Rode o comando na pasta do projeto.
2. Leia a tabela de achados e o diff proposto.
3. Peça para aplicar só o que fizer sentido.

**Auditar tudo**

```text
/doctor prompt-audit
```

**Auditar um arquivo ou pasta**

```text
/doctor prompt-audit .claude/skills/deploy
```

## Exemplo prático
Num CLAUDE.md de teste com 4 defeitos plantados (regra gritada, comando npm num projeto Python, arquivo inexistente e pedido de "escreva todo o raciocínio"), a auditoria achou os 4 e propôs um diff para cada.

## Antes e depois
- **Antes:** Instruções velhas pesando em toda sessão.
- **Depois:** Arquivo enxuto, atual e sem contradição.

## Benefícios
- Menos contexto gasto, melhor obediência.
- Encontra referências quebradas que você não veria.

## Riscos e limitações
- Não lê settings nem hooks; a auditoria das travas é outra.
- Some se a skill /claude-api estiver desligada (skillOverrides ou disableBundledSkills).

## Compatibilidade
Claude Code 2.1.283 ou superior.

## Resultado do teste
**testado** — Rodado em 05/12/2026 com claude -p "/doctor prompt-audit CLAUDE.md" em Claude Code 2.1.337; 4 de 4 defeitos encontrados (evidencias/07-prompt-audit.txt).

## Referências
- [Audit your instruction files](https://code.claude.com/docs/en/memory#audit-your-instruction-files)
- [Skills — /doctor](https://code.claude.com/docs/en/skills)
