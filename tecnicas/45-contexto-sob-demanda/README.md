# 45 · Contexto sob demanda (Context on demand)

Nível 5 — Engenharia e automação · intermediário · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/45-contexto-sob-demanda.html

## Resumo rápido
Não carregue tudo em toda sessão. Skills, regras por caminho e subagentes trazem conhecimento só quando a tarefa precisa.

## Qual problema resolve
Manuais inteiros colados no CLAUDE.md, ocupando contexto até numa pergunta simples.

## Como funciona
De uma skill, o Claude vê o nome e a descrição em toda sessão, mas só lê o arquivo completo quando a tarefa pede. Regras em .claude/rules podem valer só para certos caminhos. Subagentes leem muito e devolvem só o resumo.

## Como usar
1. Tire do CLAUDE.md o conhecimento usado às vezes.
2. Transforme cada bloco numa skill com uma boa descrição.
3. Use regras com caminho para convenções de uma pasta só.
4. Confira o ganho com /context.

**Skill (.claude/skills/deploy/SKILL.md)**

```markdown
---
name: deploy
description: Passo a passo do deploy deste projeto. Use quando o pedido envolver publicar, subir ou fazer deploy.
---
1. Rode os testes...
```

**Medir o contexto**

```text
/context
```

## Exemplo prático
O guia de deploy de 300 linhas sai do CLAUDE.md e vira skill; só aparece quando você fala em publicar.

## Antes e depois
- **Antes:** Contexto cheio de coisa irrelevante.
- **Depois:** Conhecimento certo, na hora certa.

## Benefícios
- Mais espaço útil e atenção no que importa.

## Riscos e limitações
- Descrição ruim faz a skill não ser chamada; escreva quando usar.

## Compatibilidade
Todas as versões atuais.

## Resultado do teste
**documentado** — Ciclo de carregamento de skills conferido em skills e best-practices em 05/12/2026.

## Referências
- [Skills](https://code.claude.com/docs/en/skills)
- [How Claude remembers your project — rules](https://code.claude.com/docs/en/memory)
