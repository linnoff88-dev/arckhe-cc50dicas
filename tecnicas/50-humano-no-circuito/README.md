# 50 · Autonomia supervisionada (Human-in-the-loop)

Nível 5 — Engenharia e automação · intermediário · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/50-humano-no-circuito.html

## Resumo rápido
Defina o que a IA decide sozinha, o que precisa da sua aprovação e quando ela deve parar. Autonomia com pontos de controle claros.

## Qual problema resolve
Ou você aprova tudo e vira gargalo, ou libera tudo e descobre o estrago depois.

## Como funciona
O Claude Code tem várias camadas: modos de permissão (manual, acceptEdits, plan, auto), regras allow, ask e deny, hooks que podem barrar ou pedir confirmação, e a ferramenta de perguntas, com a qual o Claude te pergunta antes de decidir. A configuração do modo auto sugere um ponto humano para push e pull request com permissions.ask.

## Como usar
1. Liste as ações em três grupos - sozinho, com aprovação, nunca.
2. Sozinho - allow ou modo auto.
3. Com aprovação - ask.
4. Nunca - deny, hook ou credencial sem permissão.
5. Escreva também quando parar e chamar você (falta de dado, decisão de negócio, custo).

**.claude/settings.json**

```json
{
  "permissions": {
    "allow": ["Bash(npm test *)", "Edit"],
    "ask": ["Bash(git push *)", "Bash(npm publish *)"],
    "deny": ["Bash(rm -rf *)"]
  }
}
```

**Linha para o CLAUDE.md**

```markdown
- Pare e me pergunte quando a próxima ação gastar dinheiro, apagar dados ou depender de uma decisão de negócio.
```

## Exemplo prático
O agente testa e corrige sozinho, pede confirmação antes do push e não consegue apagar pastas.

## Antes e depois
- **Antes:** Tudo ou nada.
- **Depois:** Autonomia graduada e previsível.

## Benefícios
- Velocidade no rotineiro, controle no crítico.

## Riscos e limitações
- Pedidos de aprovação demais viram clique automático; deixe o ask só no que importa.

## Compatibilidade
Todas as versões atuais.

## Resultado do teste
**documentado** — A camada deny foi testada (técnica 27) e o hook de bloqueio também (técnica 40); allow e ask conferidos em permissions.

## Referências
- [Configure permissions](https://code.claude.com/docs/en/permissions)
- [Configure auto mode — add a human checkpoint](https://code.claude.com/docs/en/auto-mode-config)
