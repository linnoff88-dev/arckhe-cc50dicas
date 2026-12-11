# 43 · Saída estruturada em JSON (Structured output)

Nível 5 — Engenharia e automação · intermediário · recurso nativo · estável · teste: testado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/43-saida-estruturada.html

## Resumo rápido
Peça a resposta num formato JSON definido por você, validado por um schema. Outro programa consegue ler sem adivinhar.

## Qual problema resolve
Seu script quebra porque o Claude respondeu "Claro! Aqui está:" antes dos dados.

## Como funciona
Com --output-format json e --json-schema, a resposta traz os metadados (sessão, uso, custo) e o resultado no campo structured_output, conforme o schema. No Agent SDK, o mesmo vale com JSON Schema, Zod ou Pydantic.

## Como usar
1. Escreva o schema com os campos obrigatórios.
2. Rode claude -p com as duas opções.
3. Leia o campo structured_output.

**Pedido com schema**

```bash
claude -p "Quantos arquivos .py existem e qual a linguagem?" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"linguagem":{"type":"string"},"arquivos":{"type":"integer"}},"required":["linguagem","arquivos"]}'
```

**Ler o resultado**

```bash
... | jq '.structured_output'
```

## Exemplo prático
No teste desta produção, o campo structured_output voltou {"linguagem": "Python", "arquivos": 1}, junto com o custo e o número de turnos.

## Antes e depois
- **Antes:** Texto livre e parser frágil.
- **Depois:** Dados previsíveis para integrar.

## Benefícios
- Integração confiável com outros sistemas.
- Custo de cada execução disponível no JSON.

## Riscos e limitações
- Schema mal desenhado força respostas vazias; inclua campo para "não encontrado".

## Compatibilidade
Todas as versões atuais em modo -p.

## Resultado do teste
**testado** — Teste real em 05/12/2026 (evidencias/43-structured-output.json).

## Referências
- [Run Claude Code programmatically — structured output](https://code.claude.com/docs/en/headless)
- [Get structured output from agents](https://code.claude.com/docs/en/agent-sdk/structured-outputs)
