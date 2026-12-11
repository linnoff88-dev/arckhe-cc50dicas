# 03 · Limpar e voltar no contexto (/clear and /rewind)

Nível 1 — Configure direito · básico · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/03-clear-rewind.html

## Resumo rápido
Quando você já corrigiu o Claude duas vezes e ele continua errado, não corrija uma terceira. Limpe a conversa com /clear ou volte a um ponto anterior com /rewind e reescreva o pedido com o que aprendeu.

## Qual problema resolve
A conversa acumula tentativas erradas. O modelo relê esses erros a cada mensagem e tende a repeti-los.

## Como funciona
/clear começa do zero mantendo a memória do projeto (CLAUDE.md). /rewind (ou Esc duas vezes com o campo vazio) abre o menu de pontos de restauração: você pode voltar o código, a conversa ou os dois, ou resumir um trecho.

## Como usar
1. Depois de duas correções sem sucesso, pare.
2. Anote o que aprendeu (o que ele entendeu errado).
3. Rode /clear e mande um pedido novo já com essa informação, ou /rewind para o ponto antes do erro.
4. Se o erro revela uma regra que falta, grave no CLAUDE.md ou na skill (técnica 16).

**Começar limpo, nomeando a sessão que você deixa**

```text
/clear migracao-oauth
```

**Voltar a um ponto anterior (ou Esc Esc)**

```text
/rewind
```

## Exemplo prático
O Claude insiste em usar uma biblioteca que você não quer. Em vez de "não, já falei", rode /rewind até antes da escolha e peça já dizendo qual biblioteca usar e por quê.

## Antes e depois
- **Antes:** Cinco mensagens brigando com o mesmo erro.
- **Depois:** Um pedido limpo que já nasce com a correção.

## Benefícios
- Respostas melhores com contexto focado.
- Menos tokens gastos relendo tentativas falhas.

## Riscos e limitações
- /rewind só restaura arquivos editados pelo Claude, não efeitos externos (um deploy, um e-mail enviado).
- Os pontos de restauração somem na limpeza automática (cerca de 30 dias por padrão).

## Compatibilidade
Todas as versões atuais do Claude Code.

## Resultado do teste
**documentado** — Regra das "duas correções" consta nas boas práticas da Anthropic; comportamento do /rewind conferido na página de checkpointing.

## Referências
- [Best practices — course-correct early](https://code.claude.com/docs/en/best-practices)
- [Checkpointing](https://code.claude.com/docs/en/checkpointing)
