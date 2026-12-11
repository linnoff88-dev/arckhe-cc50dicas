# 12 · Pergunte até ter certeza (Ask until 95% sure)

Nível 2 — Comunique melhor · básico · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/12-pergunte-ate-ter-certeza.html

## Resumo rápido
Termine pedidos maiores mandando o Claude te entrevistar antes de construir. Ele encontra as partes que você ainda não decidiu.

## Qual problema resolve
O Claude constrói rápido uma coisa que não era o que você queria, porque o pedido tinha buracos.

## Como funciona
As boas práticas da Anthropic sugerem: quando você ainda não sabe exatamente o que quer, peça para o Claude te entrevistar até conseguir escrever a especificação e salvá-la em arquivo. O Claude faz as perguntas com a ferramenta de perguntas ao usuário.

## Como usar
1. Descreva a ideia como estiver.
2. Peça a entrevista e o arquivo de especificação no final.
3. Responda; revise o SPEC.md; só então mande construir, de preferência numa sessão limpa.

**Final de pedido**

```text
Me faça perguntas até ter 95% de certeza do que eu quero. Depois escreva a especificação em SPEC.md e espere meu ok.
```

## Exemplo prático
"Quero limitar requisições na API pública." O Claude pergunta por usuário ou por IP, o limite, o que acontece ao estourar e quem fica de fora, e grava tudo no SPEC.md.

## Antes e depois
- **Antes:** Construção rápida da coisa errada.
- **Depois:** Especificação clara antes da primeira linha de código.

## Benefícios
- Menos retrabalho.
- Decisões registradas em arquivo.

## Riscos e limitações
- Em tarefa trivial vira burocracia; use em pedido maior.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**documentado** — Padrão "Interview me until you could write the spec" nas boas práticas, conferido em 05/12/2026.

## Referências
- [Best practices — let Claude interview you](https://code.claude.com/docs/en/best-practices)
