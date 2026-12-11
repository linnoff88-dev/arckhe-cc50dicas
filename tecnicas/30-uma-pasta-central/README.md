# 30 · Uma pasta central (One home folder)

Nível 4 — Escale sua operação · intermediário · prática de engenharia · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/30-uma-pasta-central.html

## Resumo rápido
Guarde skills, agentes, configurações e projetos em um lugar só, versionado no git. Em qualquer máquina, um pull traz tudo.

## Qual problema resolve
Cada computador tem uma versão diferente das suas skills e regras, e você não sabe qual é a certa.

## Como funciona
O Claude Code lê configurações em dois escopos: usuário (~/.claude) e projeto (.claude no repositório). Colocar o que é pessoal num repositório git e o que é do projeto no próprio projeto dá uma fonte única, com histórico.

## Como usar
1. Crie um repositório privado para sua base (skills, agentes, regras, documentos de referência).
2. Ligue as pastas do ~/.claude a ele (ou copie com um script).
3. Dados de cliente ficam em projeto separado.
4. Em outra máquina, clone e rode o mesmo script.

**Estrutura sugerida**

```text
minha-base/
├── skills/
├── agents/
├── CLAUDE.md
├── referencias/
└── projetos/
```

## Exemplo prático
No notebook novo, um git clone e um script de link deixam o Claude Code igual ao do desktop.

## Antes e depois
- **Antes:** Configurações divergentes entre máquinas.
- **Depois:** Uma fonte única com histórico.

## Benefícios
- Portabilidade e histórico de mudanças.

## Riscos e limitações
- Nunca versione segredos (.env, tokens); use .gitignore.
- Dados de clientes em projeto separado e privado.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**usado** — Prática usada na máquina onde este manual foi feito; escopos conferidos em claude-directory.

## Referências
- [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory)
- [Settings](https://code.claude.com/docs/en/settings)
