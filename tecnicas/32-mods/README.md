# 32 · Mods do Claude Code (Mods)

Nível 4 — Escale sua operação · avançado · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/32-mods.html

## Resumo rápido
Mods são plugins que mudam como o próprio Claude Code se comporta e aparece: painéis, comandos e regras sobre chamadas de ferramenta. Você pode pedir para o Claude escrever um.

## Qual problema resolve
Você queria ver algo que o Claude Code não mostra, como quanto falta para o cache expirar ou o progresso de uma meta.

## Como funciona
Um mod é feito de manipuladores em JavaScript ou TypeScript que o Claude Code chama quando algo acontece: uma chamada de ferramenta, um prompt enviado, um trecho da tela sendo desenhado. O manipulador observa, altera ou assume o evento. A skill /plugin-authoring é a referência que o Claude usa para escrever o mod.

## Como usar
1. Descreva o que você quer ver ou controlar.
2. Peça para o Claude criar o mod.
3. Recarregue e valide; ajuste.
4. Antes de instalar mod de terceiros, revise o que ele pode fazer.

**Pedido**

```text
Crie um mod que mostre num painel o tempo desde a última mensagem desta sessão e avise quando passar de 50 minutos.
```

**Referência para escrever mods**

```text
/plugin-authoring
```

## Exemplo prático
Um painel lateral que mostra quanto tempo falta para o cache esfriar e um aviso antes disso.

## Antes e depois
- **Antes:** Ferramenta do jeito que veio.
- **Depois:** Claude Code ajustado ao seu fluxo.

## Benefícios
- Visibilidade e controles sob medida.

## Riscos e limitações
- Mod roda dentro do Claude Code; revise mods de terceiros como código.

## Compatibilidade
Claude Code atual com suporte a mods (consulte a página de mods).

## Resultado do teste
**documentado** — Conceito e skill /plugin-authoring conferidos em 05/12/2026; nenhum mod criado neste projeto.

## Referências
- [Mods overview](https://code.claude.com/docs/en/plugins/mods/overview)
- [Create a mod](https://code.claude.com/docs/en/plugins/mods/create)
