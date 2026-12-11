# 27 · Regras de bloqueio (Deny rules)

Nível 3 — Gerencie como um funcionário · intermediário · recurso nativo · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/27-regras-deny.html

## Resumo rápido
Se um agente pode tocar em algo, assuma que um dia vai tocar. O que nunca pode acontecer não vai no prompt: vai numa regra deny ou numa credencial que não permite a ação.

## Qual problema resolve
O agente tem acesso à ferramenta de e-mail e manda uma mensagem que ninguém pediu para uma lista inteira.

## Como funciona
Regras de permissão no settings.json bloqueiam ferramentas ou padrões de comando de forma determinística, sem depender do modelo. Um nome de ferramenta sozinho tira a ferramenta do contexto. Credenciais com escopo limitado (só rascunho, só leitura, arquivar em vez de apagar) completam a proteção.

## Como usar
1. Liste as ações irreversíveis do seu ambiente.
2. Bloqueie com deny; o que precisa de você vai para ask.
3. Troque credenciais amplas por credenciais com escopo mínimo.
4. Teste pedindo a ação bloqueada e confira a mensagem.

**.claude/settings.json**

```json
{
  "permissions": {
    "deny": ["Bash(rm -rf *)", "Read(./.env)", "Bash(git push --force *)"],
    "ask": ["Bash(git push *)"]
  }
}
```

## Exemplo prático
No teste desta produção, com deny em "Bash(git log *)", o Claude respondeu "Permission to use Bash with command git log --oneline has been denied." e não rodou o comando.

## Antes e depois
- **Antes:** Proibição escrita no prompt, cumprida "quase sempre".
- **Depois:** Bloqueio que não depende do modelo.

## Benefícios
- Segurança determinística.

## Riscos e limitações
- Um deny não pega o mesmo programa chamado por outro caminho ou dentro de sh -c; combine com o sandbox (técnica 48) com allowUnsandboxedCommands false.

## Compatibilidade
Todas as versões atuais.

## Resultado do teste
**testado** — Teste real em 05/12/2026 com claude -p e --settings contendo deny (evidencias/27-deny-rule.txt).

## Referências
- [Configure permissions](https://code.claude.com/docs/en/permissions)
