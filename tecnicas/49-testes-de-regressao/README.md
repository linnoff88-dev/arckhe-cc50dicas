# 49 · Testes de regressão (Regression testing)

Nível 5 — Engenharia e automação · avançado · prática de engenharia · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/49-testes-de-regressao.html

## Resumo rápido
Guarde um conjunto fixo de tarefas com o resultado esperado e rode de novo sempre que mudar modelo, prompt, skill ou configuração. Você descobre se algo piorou antes de usar no trabalho de verdade.

## Qual problema resolve
Você atualiza uma skill e só semanas depois percebe que ela parou de fazer uma coisa que fazia.

## Como funciona
Cada caso é um pedido mais uma checagem automática (um teste, um comando, um campo do JSON). Com claude -p e saída estruturada, um script roda os casos e compara com a referência. A mudança só entra se a taxa de acerto não cair.

## Como usar
1. Escolha de 5 a 20 tarefas reais com resposta verificável.
2. Escreva a checagem de cada uma.
3. Rode antes e depois de cada mudança.
4. Guarde o histórico das notas.

**Um caso (casos/01.sh)**

```bash
r=$(claude -p "Quantos arquivos .py existem?" --output-format json \
  --json-schema '{"type":"object","properties":{"n":{"type":"integer"}},"required":["n"]}' \
  | jq '.structured_output.n')
[ "$r" = "1" ] && echo PASSOU || echo FALHOU
```

## Exemplo prático
Ao trocar de modelo, 18 de 20 casos passam; os 2 que falham mostram exatamente o que ajustar no prompt.

## Antes e depois
- **Antes:** Piora descoberta tarde, no uso real.
- **Depois:** Mudanças com prova de que não quebraram nada.

## Benefícios
- Atualizar modelo e skills com segurança.

## Riscos e limitações
- Respostas variam entre execuções; rode cada caso mais de uma vez nos pontos críticos.
- Cada rodada consome uso.

## Compatibilidade
Prática de engenharia; usa claude -p e saída estruturada.

## Resultado do teste
**documentado** — A suíte de regressão em si não foi rodada aqui. O caso do exemplo usa o mesmo mecanismo do teste real de saída estruturada (evidencias/43-structured-output.json).

## Referências
- [Run Claude Code programmatically](https://code.claude.com/docs/en/headless)
