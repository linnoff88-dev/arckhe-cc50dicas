# 19 · Brief como para um funcionário novo (Brief it like a new hire)

Nível 3 — Gerencie como um funcionário · básico · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/19-briefing-funcionario.html

## Resumo rápido
Dê ao Claude o que você daria a alguém no primeiro dia: a intenção, como é um bom resultado e exemplos, inclusive os ruins.

## Qual problema resolve
Você pede "escreva um post no meu estilo" e recebe um texto genérico que não parece seu.

## Como funciona
As boas práticas da Anthropic começam por "diga ao Claude o que ele não pode ver": a intenção, o contexto e o critério de sucesso. Exemplos bons e ruins mostram o alvo melhor que adjetivos.

## Como usar
1. Escreva o porquê da tarefa.
2. Descreva como é o bom resultado.
3. Junte exemplos que funcionaram e que fracassaram.
4. Peça para ele transformar isso num guia reutilizável (skill).

**Pedido**

```text
Na pasta exemplos/ estão meus 10 melhores posts e 5 que fracassaram. Compare os dois grupos, escreva um guia do meu estilo em estilo.md e use esse guia daqui em diante.
```

## Exemplo prático
Com os posts bons e ruins, o guia captura o tamanho das frases, o tipo de abertura e o que evitar.

## Antes e depois
- **Antes:** Texto genérico, várias rodadas de ajuste.
- **Depois:** Primeira versão perto do seu jeito.

## Benefícios
- Menos rodadas.
- Um guia reaproveitável.

## Riscos e limitações
- Exemplos ruins precisam estar marcados como ruins, senão viram modelo.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**documentado** — Prática das boas práticas oficiais ("tell Claude what it can't see"), conferida em 05/12/2026.

## Referências
- [Best practices](https://code.claude.com/docs/en/best-practices)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
