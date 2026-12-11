# 37 · Conselheiro nos momentos críticos (/advisor)

Nível 4 — Escale sua operação · intermediário · recurso nativo · experimental · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/37-advisor.html

## Resumo rápido
Trabalhe com um modelo do dia a dia e deixe um modelo mais forte ser consultado só nos momentos que importam: antes de escolher a abordagem, quando um erro se repete e antes de dizer que terminou.

## Qual problema resolve
Usar o modelo mais forte o tempo todo é caro; usar só o mais barato erra nas decisões difíceis.

## Como funciona
/advisor liga a ferramenta de conselheiro com o modelo escolhido (fable, opus, sonnet ou ID completo). O conselheiro recebe a conversa inteira, com todas as chamadas e resultados, e devolve orientação que o Claude aplica antes de seguir.

## Como usar
1. Ligue com o modelo que vai aconselhar.
2. Trabalhe normalmente; o Claude consulta nos pontos-chave.
3. Desligue com /advisor off.

**Ligar**

```text
/advisor opus
```

**Desligar**

```text
/advisor off
```

## Exemplo prático
Durante esta produção, o conselheiro foi consultado antes do plano e mudou a ordem do trabalho (piloto antes do lote).

## Antes e depois
- **Antes:** Pagar o modelo forte em todo turno, ou errar sem ele.
- **Depois:** Julgamento forte só quando importa.

## Benefícios
- Qualidade nas decisões com custo menor.

## Riscos e limitações
- Experimental; comportamento, preço e disponibilidade podem mudar.
- Cada consulta envia a conversa inteira e consome uso.

## Compatibilidade
Experimental. API da Anthropic, Claude Platform on AWS e Claude Models on Google Cloud (Anthropic managed); não disponível em Bedrock, Agent Platform do Google ou Foundry.

## Resultado do teste
**usado** — A ferramenta de conselheiro foi usada na produção deste manual; requisitos conferidos em advisor em 05/12/2026.

## Referências
- [Escalate hard decisions with the advisor tool](https://code.claude.com/docs/en/advisor)
