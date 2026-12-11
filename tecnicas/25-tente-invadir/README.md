# 25 · Tente invadir (no seu ambiente) (Try to break in)

Nível 3 — Gerencie como um funcionário · avançado · técnica de prompt · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/25-tente-invadir.html

## Resumo rápido
Em vez de perguntar se o app é seguro, peça para o Claude tentar quebrá-lo, em ambiente de teste seu: usuários de teste diferentes tentando acessar dados uns dos outros, com prova de cada falha.

## Qual problema resolve
"Está seguro?" recebe um "parece seguro". O app feito às pressas tem falha de acesso que ninguém testou.

## Como funciona
Um teste adversarial controlado: subagentes logados como usuário A, usuário B e administrador tentam ações proibidas, como ler dados de B estando logado como A. Cada furo vem com a prova (requisição e resposta). /security-review analisa as mudanças do branch procurando injeção, problemas de autenticação e exposição de dados.

## Como usar
1. Suba o app em ambiente de teste, com dados falsos.
2. Crie usuários de teste.
3. Peça os ataques com prova e depois a correção.
4. Rode /security-review nas mudanças.

**Pedido (ambiente de teste seu)**

```text
No ambiente local de teste, crie três subagentes logados como usuario-a, usuario-b e admin. Tentem ler e alterar dados que não pertencem a cada um. Para cada falha, mostre a requisição e a resposta como prova. Depois corrija todas e repita o teste.
```

**Revisão de segurança do branch**

```text
/security-review
```

## Exemplo prático
O teste mostra que trocar o id na URL deixa o usuário A ver o pedido do usuário B. A correção vem com o teste repetido passando.

## Antes e depois
- **Antes:** Confiança sem teste.
- **Depois:** Falhas provadas e corrigidas.

## Benefícios
- Segurança verificada, não presumida.

## Riscos e limitações
- Só em sistemas seus ou com autorização por escrito, e nunca em produção com dados reais.

## Compatibilidade
Subagentes e /security-review no Claude Code atual (precisa de remote origin).

## Resultado do teste
**documentado** — Comando /security-review conferido na referência de comandos; teste adversarial não executado aqui por não haver app alvo.

## Referências
- [Commands — /security-review](https://code.claude.com/docs/en/commands)
- [Security](https://code.claude.com/docs/en/security)
