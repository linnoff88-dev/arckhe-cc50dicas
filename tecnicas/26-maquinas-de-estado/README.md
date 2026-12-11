# 26 · Estados escondidos do app (Implicit state machines)

Nível 3 — Gerencie como um funcionário · avançado · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/26-maquinas-de-estado.html

## Resumo rápido
Todo app tem modos: carregando, vazio, erro, meio do pagamento. Muitos bugs moram nos estados que ninguém planejou. Peça ao Claude para achá-los e melhorá-los.

## Qual problema resolve
O usuário volta na página no meio do pagamento e o carrinho some, porque esse caminho nunca foi pensado.

## Como funciona
Uma máquina de estados implícita é um conjunto de variáveis e condições que, juntas, definem um modo sem que ninguém tenha desenhado as transições. O Claude lê o código, lista os estados e as transições possíveis e aponta as impossíveis ou mal tratadas.

## Como usar
1. Peça o mapa dos estados implícitos.
2. Peça um diagrama das transições.
3. Escolha o que corrigir, com testes que provem o comportamento.

**Pedido**

```text
Encontre todas as máquinas de estado implícitas deste app. Para cada uma, liste os estados, as transições e os caminhos não tratados. Proponha melhorias para usuários, desenvolvedores e agentes sem quebrar nada, com testes.
```

## Exemplo prático
Aparece o estado "pagamento enviado, sem resposta do banco", que travava a tela. Vira um estado explícito com mensagem e nova tentativa.

## Antes e depois
- **Antes:** Bugs em caminhos raros, difíceis de reproduzir.
- **Depois:** Estados nomeados, testados e previsíveis.

## Benefícios
- Menos bugs de borda.

## Riscos e limitações
- Refatoração ampla; faça em branch com testes.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**documentado** — Técnica de prompting; sem número de resultado a citar.

## Referências
- [Common workflows](https://code.claude.com/docs/en/common-workflows)
