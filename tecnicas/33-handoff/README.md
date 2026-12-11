# 33 · Passagem de bastão entre sessões (Session handoff)

Nível 4 — Escale sua operação · básico · prática de engenharia · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/33-handoff.html

## Resumo rápido
Antes de limpar uma sessão longa, peça um bilhete com o que foi feito, o que foi decidido e o que falta. A sessão nova começa com as conclusões, sem as tentativas falhas.

## Qual problema resolve
Você limpa a conversa e perde as decisões; ou não limpa e arrasta 300 mil tokens de tentativas.

## Como funciona
Um arquivo de handoff é um resumo escrito por você e pelo Claude, em arquivo, que sobrevive ao /clear. Diferente da compactação automática, você decide o que fica. /rename e /resume ajudam a voltar a uma sessão pelo nome.

## Como usar
1. Peça o bilhete no formato abaixo, salvo em arquivo.
2. Rode /clear.
3. Comece a sessão nova lendo o bilhete.

**Pedido do bilhete**

```text
Escreva HANDOFF.md com - objetivo, o que foi feito, decisões tomadas e por quê, o que está pela metade, próxima ação exata e dúvidas em aberto. Sem as tentativas que falharam.
```

**Começo da sessão nova**

```text
Leia HANDOFF.md e continue da próxima ação.
```

## Exemplo prático
Depois de uma tarde de depuração, o bilhete tem 30 linhas; a sessão nova começa leve e já sabe o que foi descartado.

## Antes e depois
- **Antes:** Contexto perdido ou contexto inchado.
- **Depois:** Continuidade com contexto limpo.

## Benefícios
- Sessões novas rápidas e focadas.
- Decisões registradas.

## Riscos e limitações
- Bilhete incompleto perde decisão; releia antes de limpar.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**usado** — Prática usada na máquina onde este manual foi produzido.

## Referências
- [Manage sessions](https://code.claude.com/docs/en/sessions)
- [Best practices — manage context](https://code.claude.com/docs/en/best-practices)
