# 29 · Auditoria trimestral (Quarterly audit)

Nível 3 — Gerencie como um funcionário · intermediário · prática de engenharia · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/29-auditoria-trimestral.html

## Resumo rápido
Os modelos e o Claude Code mudam rápido. A cada trimestre, faça backup da sua configuração e uma revisão completa: o que ainda é necessário, o que pesa no contexto, o que ficou velho.

## Qual problema resolve
Regras e skills de seis meses atrás continuam carregando em toda sessão, escritas para outro modelo.

## Como funciona
Junte as ferramentas nativas: /doctor (checkup de instalação e configuração), /doctor prompt-audit (instruções), /context (o que ocupa o contexto), /skill-doctor (skills pouco usadas) e /insights (padrões das sessões). Peça um relatório único com o que cortar.

## Como usar
1. Copie ~/.claude e as pastas .claude dos projetos para um lugar seguro.
2. Rode as checagens.
3. Peça o relatório e aplique os cortes.
4. Marque a próxima auditoria.

**Checagens**

```text
/doctor
/doctor prompt-audit
/context all
/skill-doctor
/insights
```

## Exemplo prático
A auditoria acha 12 skills que não foram usadas no trimestre e um hook que duplica uma regra do settings.

## Antes e depois
- **Antes:** Configuração crescendo sem controle.
- **Depois:** Configuração enxuta e atual.

## Benefícios
- Menos tokens gastos.
- Comportamento mais previsível.

## Riscos e limitações
- Corte com backup; algumas regras existem por um motivo raro.

## Compatibilidade
Comandos do Claude Code atual.

## Resultado do teste
**documentado** — Comandos conferidos na referência em 05/12/2026; /doctor prompt-audit testado (técnica 7).

## Referências
- [Debug your configuration](https://code.claude.com/docs/en/debug-your-config)
- [Commands](https://code.claude.com/docs/en/commands)
