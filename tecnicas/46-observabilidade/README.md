# 46 · Observabilidade (Observability)

Nível 5 — Engenharia e automação · avançado · recurso nativo · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/46-observabilidade.html

## Resumo rápido
Meça consumo, duração, erros e ferramentas usadas. Sem medição, você não sabe o que melhorar nem quanto custa.

## Qual problema resolve
A conta do mês veio alta e ninguém sabe qual rotina gastou.

## Como funciona
O Claude Code exporta métricas, eventos e, opcionalmente, rastros por OpenTelemetry, ligados por variáveis de ambiente. Na sessão, /usage mostra custo, limites e estatísticas, e /context mostra o uso do contexto. Em claude -p, a saída JSON traz total_cost_usd por execução.

## Como usar
1. Para uso pessoal, comece com /usage e o custo do JSON nas rotinas.
2. Para time, ligue a telemetria e mande para seu coletor.
3. Crie alertas para custo e erro fora do normal.

**Ligar telemetria**

```bash
export CLAUDE_CODE_ENABLE_TELEMETRY=1
export OTEL_METRICS_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
```

**Custo de uma rotina**

```bash
claude -p "..." --output-format json | jq '.total_cost_usd'
```

## Exemplo prático
No teste de saída estruturada desta produção, o JSON trouxe total_cost_usd e num_turns da execução, prontos para um registro.

## Antes e depois
- **Antes:** Gasto e falhas invisíveis.
- **Depois:** Números para decidir.

## Benefícios
- Controle de custo e detecção de problema.

## Riscos e limitações
- Telemetria pode carregar conteúdo sensível conforme a configuração; revise o que é exportado.

## Compatibilidade
OpenTelemetry nas versões atuais.

## Resultado do teste
**testado** — total_cost_usd e num_turns lidos do JSON real em 05/12/2026 (evidencias/43-structured-output.json); telemetria OTel documentada, não ligada aqui.

## Referências
- [Monitoring (OpenTelemetry)](https://code.claude.com/docs/en/monitoring-usage)
- [Manage costs effectively](https://code.claude.com/docs/en/costs)
