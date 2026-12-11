# 06 · Quando divergir, o código vence (The code wins)

Nível 1 — Configure direito · básico · técnica de prompt · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/06-codigo-vence.html

## Resumo rápido
Instruções envelhecem e o código muda. Diga ao Claude o que fazer quando os dois discordarem: seguir o código e avisar você da diferença.

## Qual problema resolve
O CLAUDE.md diz que o projeto usa uma biblioteca que já foi trocada. O Claude percebe a contradição, mas segue o arquivo velho e escreve código no padrão antigo.

## Como funciona
A documentação de memória avisa que, quando duas instruções se contradizem, o Claude pode escolher uma de forma arbitrária. Uma linha explícita de desempate tira a ambiguidade, e o pedido de aviso faz você corrigir a instrução velha.

## Como usar
1. Adicione a linha abaixo ao seu CLAUDE.md global (~/.claude/CLAUDE.md).
2. Quando o Claude avisar uma divergência, corrija a instrução na hora.
3. Rode /doctor prompt-audit de tempos em tempos para achar o resto (técnica 7).

**Linha para o CLAUDE.md global**

```markdown
- Quando esta instrução e o código existente discordarem, siga o código e me avise da diferença para eu atualizar a instrução.
```

## Exemplo prático
O CLAUDE.md fala em "npm test", mas o projeto virou Python. Com a linha, o Claude roda pytest e escreve "o CLAUDE.md cita npm test, mas não há package.json".

## Antes e depois
- **Antes:** Código novo no padrão que o projeto abandonou.
- **Depois:** Código no padrão real, mais um aviso para limpar a instrução.

## Benefícios
- Evita retrabalho causado por documentação velha.
- Transforma cada divergência em correção da instrução.

## Riscos e limitações
- Em projeto com código legado proposital ("não copie o padrão de src/legacy"), deixe isso escrito; aí a instrução é a exceção.

## Compatibilidade
Qualquer versão; é uma instrução de texto.

## Resultado do teste
**testado** — No teste de 05/12/2026 o prompt-audit apontou a linha "npm test" de um projeto Python como desatualizada (evidencias/07-prompt-audit.txt).

## Referências
- [How Claude remembers your project — consistency](https://code.claude.com/docs/en/memory)
