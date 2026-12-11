# 23 · Entrega até o pull request pronto (/ship)

Nível 3 — Gerencie como um funcionário · intermediário · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/23-ship.html

## Resumo rápido
/ship abre o pull request no GitHub, revisa a mudança e fica de olho: corrige checagens que falham, responde comentários e resolve conflitos. O merge fica com você.

## Qual problema resolve
Depois de "terminar", ainda tem commit, push, PR, CI quebrando e comentários de revisão para responder.

## Como funciona
/ship abre o PR se não houver, revisa com /code-review e inicia uma vigília: trata checagens falhando, conflitos e comentários, empurrando correções. Quando está pronto, você faz o merge. /steward faz só a vigília num PR já aberto.

## Como usar
1. Confira com git status que só o que deve ir está na pasta, e que não há segredo nos arquivos.
2. Rode /ship.
3. Acompanhe; faça o merge quando estiver pronto.

**Abrir, revisar e vigiar o PR**

```text
/ship
```

**Só vigiar um PR já aberto**

```text
/steward
```

## Exemplo prático
O CI falha num teste de lint; o Claude corrige, empurra e responde ao comentário do revisor enquanto você faz outra coisa.

## Antes e depois
- **Antes:** Horas de ida e volta até o PR ficar verde.
- **Depois:** PR pronto para você aprovar.

## Benefícios
- Menos trabalho manual no fim da tarefa.

## Riscos e limitações
- O /ship pode commitar todos os arquivos não commitados; confira antes.
- Rode a vigília só onde você confia em quem pode dar push ou merge, porque essas pessoas podem acabar rodando programas na sua máquina com suas credenciais.

## Compatibilidade
Claude Code 2.1.330+, GitHub CLI 2.63+ logado, git 2.38+. Sem vigília no Windows nativo e em sessões em segundo plano.

## Resultado do teste
**documentado** — Requisitos e comportamento conferidos na página do /ship em 05/12/2026; não executado neste projeto (exigiria um PR real).

## Referências
- [Get a pull request ready with /ship and /steward](https://code.claude.com/docs/en/ship-command)
