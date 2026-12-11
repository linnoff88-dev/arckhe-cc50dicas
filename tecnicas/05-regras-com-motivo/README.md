# 05 · Proibições com motivo (Don'ts with reasons)

Nível 1 — Configure direito · básico · técnica de prompt · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/05-regras-com-motivo.html

## Resumo rápido
Os modelos atuais levam "nunca" ao pé da letra e aplicam ênfase em CAIXA ALTA além da conta. Escreva cada regra com o motivo, ou diga o que fazer no lugar.

## Qual problema resolve
"NUNCA apague arquivos" faz o Claude travar até em limpeza legítima de arquivo temporário que ele mesmo criou.

## Como funciona
O guia de prompting do Fable 5.2 diz que o modelo trata instrução com "nunca" como absoluta e sugere escrever "peça aprovação antes de apagar arquivos" em vez de "nunca apague arquivos". As boas práticas também pedem para trocar "CRITICAL: You MUST" por linguagem normal. O que não pode acontecer de jeito nenhum vai para permissão ou hook, não para o texto.

## Como usar
1. Releia suas regras procurando NUNCA, SEMPRE, IMPORTANTE e exclamação.
2. Reescreva cada uma com o motivo ou com a alternativa.
3. O que é proibição absoluta vira regra deny (técnica 27) ou hook (técnica 40).

**Antes**

```markdown
- IMPORTANTE!!! NUNCA apague arquivos.
```

**Depois**

```markdown
- Peça aprovação antes de apagar arquivos fora de /tmp: outras sessões usam esta pasta.
```

## Exemplo prático
No teste desta produção, o /doctor prompt-audit apontou exatamente uma linha "IMPORTANTE!!! NUNCA, JAMAIS apague arquivos" e sugeriu trocar por regra com motivo mais trava de permissão.

## Antes e depois
- **Antes:** Regras gritadas, aplicadas fora de contexto.
- **Depois:** Regras com escopo e motivo; travas reais no lugar certo.

## Benefícios
- O modelo entende quando a regra se aplica.
- Menos comportamento travado em tarefas normais.

## Riscos e limitações
- Regra suavizada demais pode ser ignorada; se precisa valer 100%, ela não é texto, é trava.

## Compatibilidade
Vale para qualquer modelo recente; a recomendação é explícita para Fable 5.2 e Opus 4.5+.

## Resultado do teste
**testado** — Teste em 05/12/2026 com /doctor prompt-audit sobre um CLAUDE.md com regra gritada (evidencias/07-prompt-audit.txt).

## Referências
- [Prompting Claude Fable 5.2 — be explicit about exceptions](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- [Prompting best practices — soften aggressive language](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Best practices — enforce rules that can't have exceptions](https://code.claude.com/docs/en/best-practices)
