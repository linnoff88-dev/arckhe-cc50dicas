# 47 · Retentativa inteligente (Smart retry)

Nível 5 — Engenharia e automação · avançado · prática de engenharia · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/47-retentativa-inteligente.html

## Resumo rápido
Nem toda falha merece nova tentativa. Separe falha temporária (rede, sobrecarga), permanente (credencial errada, arquivo ausente) e repetitiva (mesmo erro de novo), e trate cada uma de um jeito.

## Qual problema resolve
Uma rotina tenta de novo 50 vezes um erro de senha errada, gastando tempo e uso sem chance de dar certo.

## Como funciona
O Claude Code já repete pedidos à API que falham (padrão 10 vezes, ajustável por CLAUDE_CODE_MAX_RETRIES), com espera crescente em sobrecarga. Em volta dele, seu script decide: retentar o temporário com espera, parar e avisar no permanente, e trocar de abordagem quando o mesmo erro volta.

## Como usar
1. Classifique os erros da sua rotina em temporário, permanente e repetitivo.
2. Temporário - nova tentativa com espera crescente e teto.
3. Permanente - pare e avise.
4. Repetitivo - pare depois de 2 ou 3 iguais e registre.

**Envoltório com teto e espera**

```bash
for i in 1 2 3; do
  timeout 600 claude -p "$PEDIDO" --max-turns 20 --output-format json > saida.json && break
  echo "tentativa $i falhou" >&2; sleep $((i * 60))
done
```

## Exemplo prático
Uma rotina noturna que falha por rede tenta de novo em 1, 2 e 3 minutos; uma falha de login para na hora e manda aviso.

## Antes e depois
- **Antes:** Repetição cega ou desistência na primeira falha.
- **Depois:** Cada falha tratada pelo tipo.

## Benefícios
- Menos desperdício e rotinas mais confiáveis.

## Riscos e limitações
- Retentar ação com efeito externo (enviar, publicar) pode duplicar; torne a ação idempotente.

## Compatibilidade
Prática de engenharia em volta de qualquer versão; CLAUDE_CODE_MAX_RETRIES documentado.

## Resultado do teste
**documentado** — Variável e padrão conferidos em env-vars em 05/12/2026.

## Referências
- [Environment variables](https://code.claude.com/docs/en/env-vars)
- [Error reference](https://code.claude.com/docs/en/errors)
