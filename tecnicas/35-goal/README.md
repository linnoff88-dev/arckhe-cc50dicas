# 35 · Trabalhe até a meta (/goal)

Nível 4 — Escale sua operação · intermediário · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/35-goal.html

## Resumo rápido
Defina uma condição de pronto, como "todos os testes passam e o build está limpo", e o Claude continua trabalhando até cumprir. Um modelo separado confere a condição depois de cada turno.

## Qual problema resolve
O Claude para no meio e diz "pronto" quando ainda falta, e você precisa mandar continuar várias vezes.

## Como funciona
/goal registra a condição. Depois de cada turno, um modelo avaliador verifica se ela foi atingida; se não, o Claude começa outro turno. A meta se encerra quando é cumprida, quando o avaliador a julga impossível ou num erro que você precisa resolver. Um hook Stop faz algo parecido, mas fica no settings e vale para todas as sessões.

## Como usar
1. Escreva uma condição verificável (comando e resultado esperado).
2. Rode /goal com ela.
3. Combine com o modo auto para rodar sem aprovações.
4. Para encerrar antes, /goal clear.

**Meta verificável**

```text
/goal npm test passa sem falhas e npm run build termina sem erros nem avisos
```

**Cancelar**

```text
/goal clear
```

## Exemplo prático
Uma migração de 40 arquivos segue sozinha por uma hora até o último teste passar.

## Antes e depois
- **Antes:** "Continue" a cada 10 minutos.
- **Depois:** Trabalho contínuo até a condição real.

## Benefícios
- Tarefas longas sem supervisão constante.
- O pronto é decidido por um avaliador separado.

## Riscos e limitações
- Condição vaga ("ficar bom") gera execução longa e cara; use condição com comando.

## Compatibilidade
Claude Code atual.

## Resultado do teste
**usado** — /goal é usado nas execuções longas desta máquina; comportamento conferido na página goal em 05/12/2026.

## Referências
- [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal)
