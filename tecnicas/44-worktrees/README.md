# 44 · Worktrees, isolamento entre agentes (Git worktrees)

Nível 5 — Engenharia e automação · intermediário · recurso nativo · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/44-worktrees.html

## Resumo rápido
Cada sessão trabalha numa cópia própria do repositório (uma worktree, com branch próprio). Vários agentes no mesmo projeto sem sobrescrever o trabalho um do outro.

## Qual problema resolve
Duas sessões editam o mesmo arquivo ao mesmo tempo e uma apaga a mudança da outra.

## Como funciona
claude --worktree nome cria a worktree em .claude/worktrees/nome num branch worktree-nome e abre a sessão lá dentro. Subagentes também podem rodar isolados. Arquivos ignorados pelo git (como .env) não vêm junto; liste os necessários em .worktreeinclude.

## Como usar
1. Abra cada tarefa paralela numa worktree.
2. Liste em .worktreeinclude os arquivos ignorados que precisam ir junto.
3. Ao terminar, faça merge do branch e remova a worktree.

**Sessão isolada**

```bash
claude --worktree feature-login
```

**Ver as worktrees**

```bash
git worktree list
```

## Exemplo prático
No teste desta produção, claude -p --worktree teste-wt criou o arquivo só em .claude/worktrees/teste-wt, no branch worktree-teste-wt; o diretório principal ficou intacto.

## Antes e depois
- **Antes:** Sessões paralelas brigando pelos mesmos arquivos.
- **Depois:** Cada uma no seu branch, merge controlado.

## Benefícios
- Paralelismo seguro.

## Riscos e limitações
- Dependências precisam ser instaladas em cada worktree.
- Worktrees esquecidas ocupam disco.

## Compatibilidade
Repositórios git; a sessão interativa exige confiança na pasta.

## Resultado do teste
**testado** — Teste real em 05/12/2026 (evidencias/44-worktree.txt).

## Referências
- [Run parallel sessions with worktrees](https://code.claude.com/docs/en/worktrees)
