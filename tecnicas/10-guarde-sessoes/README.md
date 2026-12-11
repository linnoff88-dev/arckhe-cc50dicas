# 10 · Guarde suas sessões (Keep your sessions)

Nível 1 — Configure direito · intermediário · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/10-guarde-sessoes.html

## Resumo rápido
O Claude Code apaga o histórico local das sessões depois de 30 dias. Aumente esse prazo e use o histórico para descobrir o que você vive repetindo.

## Qual problema resolve
Você explica a mesma regra toda semana e nem percebe. Quando quer investigar, o histórico do mês passado já foi apagado.

## Como funciona
A chave cleanupPeriodDays no settings.json define a retenção (padrão 30 dias). As transcrições ficam em ~/.claude/projects. O comando /insights gera um relatório HTML das suas sessões recentes: projetos, uso, onde as coisas dão errado e recursos para experimentar.

## Como usar
1. Aumente a retenção no settings.json.
2. Uma vez por mês, rode /insights.
3. Peça ao Claude para ler as últimas sessões e listar o que você precisou explicar mais de uma vez.
4. Transforme cada repetição em regra ou skill.

**Reter 180 dias (~/.claude/settings.json)**

```json
{ "cleanupPeriodDays": 180 }
```

**Relatório das sessões**

```text
/insights
```

**Pedido de análise**

```text
Leia minhas sessões dos últimos 30 dias em ~/.claude/projects e liste o que eu expliquei mais de uma vez. Para cada item, proponha uma regra curta ou uma skill.
```

## Exemplo prático
A análise mostra que você pediu sete vezes para não sobrescrever o trabalho de outra sessão. Isso vira uma linha de regra.

## Antes e depois
- **Antes:** Repetição invisível, histórico perdido.
- **Depois:** Padrões descobertos e transformados em regra.

## Benefícios
- Menos re-explicação.
- Base para melhorar skills e instruções.

## Riscos e limitações
- Transcrições guardam tudo, inclusive segredos colados. Proteja a pasta e não envie o histórico a terceiros.
- Mais dias = mais espaço em disco.

## Compatibilidade
Qualquer versão atual; /insights não existe em sessões na nuvem.

## Resultado do teste
**usado** — Esta máquina indexa e busca o histórico de sessões; chave e comando conferidos na documentação em 05/12/2026.

## Referências
- [Manage sessions — retention](https://code.claude.com/docs/en/sessions)
- [Commands — /insights](https://code.claude.com/docs/en/commands)
