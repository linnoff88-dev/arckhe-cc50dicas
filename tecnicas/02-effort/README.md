# 02 · Esforço de raciocínio (Effort)

Nível 1 — Configure direito · básico · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/02-effort.html

## Resumo rápido
O effort controla quanto o modelo pensa em cada passo. Mais esforço não é sempre melhor: gasta mais tempo e mais uso, e em tarefa simples não melhora o resultado.

## Qual problema resolve
Você deixa tudo no máximo achando que fica melhor, e um e-mail simples demora, consome sua cota e às vezes sai pior, porque o modelo pensou demais.

## Como funciona
Os níveis são low, medium, high, xhigh e max (varia por modelo). Fable 5.2, Opus 5.5, Sonnet 5.5 e Haiku 5.5 começam em medium. Segundo a Anthropic, o Opus 5.5 em medium iguala ou supera o Opus 5 em high em código e trabalho de conhecimento. A palavra ultrathink sobe o esforço só para aquele turno.

## Como usar
1. Comece em medium (o padrão).
2. Suba para high ou xhigh só em problema difícil, base de código grande ou decisão de arquitetura.
3. Desça para low em tarefa mecânica e repetitiva.
4. Veja o nível atual com /effort status.

**Escolher o nível na sessão**

```text
/effort high
```

**Ver o nível em uso**

```text
/effort status
```

**Fixar ao abrir**

```bash
claude --effort low
```

## Exemplo prático
Renomear 40 arquivos seguindo um padrão em low; investigar um bug intermitente de concorrência em xhigh.

## Antes e depois
- **Antes:** Tudo no máximo, lento e caro, ou tudo no mínimo e raso.
- **Depois:** Esforço casado com a tarefa, com resposta mais rápida no simples e mais profunda no difícil.

## Benefícios
- Economiza tempo e uso do plano.
- Evita o "pensou demais" em tarefa simples.

## Riscos e limitações
- max é lento e usa muito mais tokens; a Anthropic indica para problemas abertos raros.
- Uma organização pode limitar o nível máximo (maxEffortLevel).

## Compatibilidade
Modelos com suporte a effort (tabela na página de configuração de modelo). Níveis acima do suportado caem para o mais alto disponível.

## Resultado do teste
**documentado** — Comandos e padrões conferidos na documentação em 05/12/2026; esta sessão roda com níveis de effort ajustados.

## Referências
- [Model configuration — Adjust effort level](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- [Prompting Claude Fable 5.2 — effort](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
