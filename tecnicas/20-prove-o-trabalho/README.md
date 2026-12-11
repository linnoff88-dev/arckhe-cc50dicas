# 20 · Faça ele provar o trabalho (Make it prove it)

Nível 3 — Gerencie como um funcionário · básico · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/20-prove-o-trabalho.html

## Resumo rápido
Não aceite "pronto" sem prova. Diga como você confere o trabalho e mande o Claude conferir sozinho e iterar antes de te entregar.

## Qual problema resolve
O Claude diz que terminou, você testa e metade não funciona.

## Como funciona
As boas práticas pedem para dar ao Claude um jeito de verificar o próprio trabalho: testes, comandos, captura de tela. O comando /verify faz o Claude compilar, rodar o app e observar o resultado, pegando o que testes e typecheck não pegam. Um hook Stop pode exigir a checagem antes de ele encerrar (técnica 40).

## Como usar
1. Escreva o seu critério de "está bom".
2. Dê o comando ou o jeito de conferir.
3. Peça para ele só dizer pronto com a prova.
4. Ao final, rode /verify.

**Pedido**

```text
Só diga que terminou depois de rodar os testes, abrir a página e conferir os 3 fluxos principais. Mostre a saída dos testes e o que você viu em cada fluxo.
```

**Rodar e observar o app**

```text
/verify
```

## Exemplo prático
Em vez de "corrigi o formulário", ele mostra o teste passando e a captura da mensagem de sucesso.

## Antes e depois
- **Antes:** Versão 1 que você precisa testar e devolver várias vezes.
- **Depois:** Entrega já conferida.

## Benefícios
- Menos idas e vindas.
- Confiança no "pronto".

## Riscos e limitações
- Verificação fraca dá falsa segurança; o critério tem que testar o que importa.

## Compatibilidade
/verify é skill embutida do Claude Code atual.

## Resultado do teste
**usado** — Este manual foi produzido com prova a cada passo (validador da base, testes reais em evidencias/).

## Referências
- [Best practices — give Claude a way to verify](https://code.claude.com/docs/en/best-practices)
- [Skills — run and verify your app](https://code.claude.com/docs/en/skills)
