# 40 · Hooks, automação determinística (Hooks)

Nível 5 — Engenharia e automação · intermediário · recurso nativo · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/40-hooks.html

## Resumo rápido
Hooks rodam comandos seus automaticamente em pontos do ciclo do Claude Code: antes de uma ferramenta, depois de uma edição, ao terminar. São regras que acontecem sempre, não "quase sempre".

## Qual problema resolve
Você escreveu "sempre rode o formatador" no CLAUDE.md e às vezes ele esquece.

## Como funciona
Eventos como PreToolUse, PostToolUse, Stop e SessionStart disparam comandos configurados no settings.json. Um PreToolUse que sai com código 2 bloqueia a ação e devolve o motivo ao Claude. As boas práticas resumem: se você vive reforçando uma linha do CLAUDE.md e ela ainda falha, ela é um hook.

## Como usar
1. Escolha a regra que precisa valer sempre.
2. Escolha o evento (antes da ação para bloquear, depois para formatar ou checar).
3. Configure no .claude/settings.json e teste.
4. Veja os hooks ativos com /hooks.

**.claude/settings.json**

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Write|Edit",
        "hooks": [{ "type": "command", "command": ".claude/hooks/bloqueia-env.sh" }] }
    ]
  }
}
```

**.claude/hooks/bloqueia-env.sh**

```bash
#!/bin/bash
f=$(jq -r '.tool_input.file_path // ""')
case "$f" in *.env) echo "Arquivo .env é protegido" >&2; exit 2;; esac
exit 0
```

## Exemplo prático
No teste desta produção, o Claude tentou criar config.env e recebeu "PreToolUse:Write hook error: … Bloqueado pelo hook: arquivo .env é protegido"; o arquivo não foi criado.

## Antes e depois
- **Antes:** Regra que depende da memória do modelo.
- **Depois:** Regra executada pelo sistema, toda vez.

## Benefícios
- Garantia determinística.
- Formatação, lint e checagens automáticas.

## Riscos e limitações
- Hook roda com suas permissões; trate como código e revise hooks de terceiros.
- Hook lento atrasa toda ação.

## Compatibilidade
Todas as versões atuais.

## Resultado do teste
**testado** — Teste real em 05/12/2026 com claude -p e hook PreToolUse (evidencias/40-hook.txt).

## Referências
- [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)
- [Hooks reference](https://code.claude.com/docs/en/hooks)
