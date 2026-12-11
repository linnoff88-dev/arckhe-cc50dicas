# 22 · Revisão independente de código (/code-review and a second opinion)

Nível 3 — Gerencie como um funcionário · intermediário · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/22-code-review.html

## Resumo rápido
Quem escreveu não revisa. /code-review analisa suas mudanças procurando bugs, sem o viés da conversa em que o código nasceu. Para uma segunda opinião, use também outro modelo ou outra ferramenta.

## Qual problema resolve
A mesma conversa que escreveu o código acha que ele está certo.

## Como funciona
/code-review (alias /review) revisa as mudanças do seu branch, um PR ou um caminho, com níveis de low a max; --fix aplica as correções. /code-review ultra faz uma revisão profunda com vários agentes na nuvem. Uma ferramenta de outro fornecedor tende a achar coisas diferentes, porque erra de outro jeito.

## Como usar
1. Termine a mudança.
2. Rode /code-review no nível adequado.
3. Para mudança crítica, peça também uma revisão em outra ferramenta ou modelo.
4. Aplique com --fix o que fizer sentido.

**Revisar o branch atual**

```text
/code-review high
```

**Revisar e já corrigir**

```text
/code-review medium --fix
```

**Revisão profunda na nuvem (prévia de pesquisa)**

```text
/code-review ultra
```

## Exemplo prático
A revisão aponta que um laço trata a lista vazia de forma errada, coisa que a conversa original nunca questionou.

## Antes e depois
- **Antes:** O autor aprova o próprio código.
- **Depois:** Um revisor sem o viés da conversa.

## Benefícios
- Bugs pegos antes do merge.

## Riscos e limitações
- ultra é prévia de pesquisa, mais caro e roda na nuvem.
- Revisor também erra; achados precisam ser conferidos.

## Compatibilidade
/code-review no Claude Code atual. O modo ultra (ultrareview) é prévia de pesquisa, exige acesso a sessões na nuvem e pode mudar de preço e disponibilidade. Ferramentas de terceiros não foram testadas aqui.

## Resultado do teste
**documentado** — Comando e níveis conferidos em commands e code-review-local, 05/12/2026.

## Referências
- [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local)
- [Find bugs with ultrareview](https://code.claude.com/docs/en/ultrareview)
