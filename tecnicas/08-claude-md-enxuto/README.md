# 08 · CLAUDE.md enxuto (Lean CLAUDE.md)

Nível 1 — Configure direito · básico · prática de engenharia · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/08-claude-md-enxuto.html

## Resumo rápido
O CLAUDE.md entra em toda sessão. Guarde nele só o que o Claude não descobre lendo o código: como testar, armadilhas, decisões que não estão no repositório e o que você já corrigiu duas vezes.

## Qual problema resolve
Um CLAUDE.md de 600 linhas descrevendo pastas e stack. Cada linha rouba um pouco de atenção em toda tarefa, e a regra que importa se perde no meio.

## Como funciona
A Anthropic recomenda: comandos exatos de teste, typecheck e lint; lugares onde o código engana; decisões fora do repositório; o que você já corrigiu duas vezes. A orientação de memória sugere ficar abaixo de 200 linhas. Preferência pessoal vai para CLAUDE.local.md; conhecimento usado às vezes vai para skill, que carrega sob demanda.

## Como usar
1. Gere uma base com /init se não tiver.
2. Corte o que o Claude aprende lendo o código (estrutura de pastas, stack).
3. Mantenha comandos, armadilhas e decisões.
4. Confira o que carregou com /context all.

**Um CLAUDE.md que passa no teste**

```markdown
# Comandos
- Testar um arquivo: pytest tests/test_api.py
- Lint: ruff check .

# Armadilhas
- src/legacy/ ainda roda, mas não copie o padrão dele.
- Testes de integração precisam de DATABASE_URL (veja .env.example).

# Onde ficam as coisas
- Identidade visual: ~/marca/DESIGN.md
```

## Exemplo prático
Trocar 5 parágrafos sobre a arquitetura por uma linha apontando para docs/adr/ e deixar o Claude ler quando precisar.

## Antes e depois
- **Antes:** Arquivo enorme, regra importante ignorada.
- **Depois:** Arquivo curto onde cada linha é usada.

## Benefícios
- Menos contexto fixo por sessão.
- Regras importantes ficam visíveis.

## Riscos e limitações
- Enxugar demais tira a armadilha que só você conhece. Corte descrição, não aviso.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**documentado** — Critérios conferidos em "Keep CLAUDE.md short" nas boas práticas, 05/12/2026.

## Referências
- [Best practices — Keep CLAUDE.md short](https://code.claude.com/docs/en/best-practices)
- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
