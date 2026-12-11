# 24 · Painel de revisores (A review panel)

Nível 3 — Gerencie como um funcionário · intermediário · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/24-painel-revisao.html

## Resumo rápido
Crie subagentes com pontos de vista diferentes (seu cliente ideal, um cético, um concorrente e alguém que não é seu público) e peça que cada um critique a ideia ou o produto.

## Qual problema resolve
Todo mundo à sua volta pensa como você, e os furos passam.

## Como funciona
Subagentes rodam com contexto próprio e instruções próprias, definidos em .claude/agents/. Cada um recebe uma persona e devolve a crítica; a conversa principal junta as conclusões. O revisor de fora do público pega o que a bolha não vê.

## Como usar
1. Crie um subagente por persona (ou peça ao Claude para criar com /agents).
2. Mande o mesmo material para todos.
3. Peça um resumo com os pontos em que eles concordam e discordam.

**Subagente (.claude/agents/cetico.md)**

```markdown
---
name: cetico
description: Revisor cético. Use para atacar uma proposta e listar o que pode dar errado.
---
Você é um investidor cético. Liste os 5 pontos mais fracos da proposta, com o motivo de cada um.
```

**Pedido**

```text
Mande esta landing page para os subagentes cliente-ideal, cetico, concorrente e fora-do-publico. Junte as críticas e diga onde eles concordam.
```

## Exemplo prático
O revisor "fora do público" diz que não entende a primeira frase, problema que os outros três não viram.

## Antes e depois
- **Antes:** Opinião única e enviesada.
- **Depois:** Críticas de ângulos diferentes antes de lançar.

## Benefícios
- Furos encontrados cedo.

## Riscos e limitações
- Personas são simulação, não pesquisa com pessoas reais.

## Compatibilidade
Subagentes em todas as versões atuais.

## Resultado do teste
**usado** — Revisão independente por agente novo foi usada no guia deste projeto.

## Referências
- [Create custom subagents](https://code.claude.com/docs/en/sub-agents)
