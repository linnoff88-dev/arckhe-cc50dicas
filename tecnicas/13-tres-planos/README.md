# 13 · Três planos diferentes (Three plans)

Nível 2 — Comunique melhor · intermediário · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/13-tres-planos.html

## Resumo rápido
Antes de executar, peça três planos de ângulos diferentes e pergunte qual tem mais chance de dar certo e por quê.

## Qual problema resolve
O primeiro plano parece bom só porque é o único que você viu.

## Como funciona
No modo plano (Shift+Tab ou /plan) o Claude analisa sem editar. Pedir alternativas com pontos de vista diferentes obriga a comparar riscos, custos e trade-offs em vez de seguir o primeiro caminho.

## Como usar
1. Entre no modo plano.
2. Peça três abordagens com ângulos distintos (mais simples, mais robusta, mais barata, por exemplo).
3. Peça a comparação e a recomendação com motivo.
4. Execute a escolhida.

**Entrar no modo plano já com a tarefa**

```text
/plan migrar o login para OAuth
```

**Pedido de alternativas**

```text
Proponha 3 planos com ângulos diferentes (o mais simples, o mais robusto e o que muda menos código). Compare riscos e esforço e diga qual tem mais chance de dar certo e por quê.
```

## Exemplo prático
Para uma migração de banco, aparecem "migração em uma janela", "duas escritas em paralelo" e "por tabela". A comparação mostra o risco de cada um.

## Antes e depois
- **Antes:** Seguir o primeiro plano.
- **Depois:** Escolha consciente entre alternativas.

## Benefícios
- Decisões melhores em mudanças grandes.
- Os riscos aparecem antes do código.

## Riscos e limitações
- Gasta mais tokens; reserve para decisões que custam caro se der errado.

## Compatibilidade
Qualquer versão (modo plano é nativo).

## Resultado do teste
**documentado** — Modo plano conferido em permission-modes e commands (/plan), 05/12/2026.

## Referências
- [Plan mode](https://code.claude.com/docs/en/permission-modes)
- [Common workflows](https://code.claude.com/docs/en/common-workflows)
