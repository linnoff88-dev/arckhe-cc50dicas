# 16 · Pergunte por que ele não achou (Ask why it missed)

Nível 2 — Comunique melhor · básico · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/16-por-que-nao-achou.html

## Resumo rápido
Quando o Claude erra algo que deveria acertar, pergunte o caminho que ele fez e transforme a resposta numa regra. O erro acontece uma vez só.

## Qual problema resolve
Você aponta onde estava a informação e na semana seguinte o Claude erra igual.

## Como funciona
O Claude consegue refazer o raciocínio e dizer onde procurou e por que não achou. A correção vira uma linha no CLAUDE.md ou na skill. O Claude Code também tem memória automática, que guarda aprendizados entre sessões (veja /memory).

## Como usar
1. Pergunte por que ele não encontrou sem você apontar.
2. Peça a menor regra que teria evitado o erro.
3. Grave numa seção "Aprendizados" do CLAUDE.md, uma linha por lição.

**Pergunta**

```text
Por que você não encontrou isso sem eu dizer onde olhar? Refaça o caminho e proponha a menor regra para o CLAUDE.md que evitaria esse erro.
```

## Exemplo prático
Ele procurou o logo em /assets, mas a marca fica em ~/marca. Vira a linha: "Identidade visual e logos: ~/marca/".

## Antes e depois
- **Antes:** O mesmo erro toda semana.
- **Depois:** Um mapa de onde as coisas ficam, crescendo a cada erro.

## Benefícios
- Cada erro melhora o sistema.

## Riscos e limitações
- Regras demais incham o CLAUDE.md; revise na auditoria (técnica 29).

## Compatibilidade
Qualquer versão.

## Resultado do teste
**documentado** — Prática; memória automática e /memory conferidos na documentação em 05/12/2026.

## Referências
- [How Claude remembers your project — auto memory](https://code.claude.com/docs/en/memory)
