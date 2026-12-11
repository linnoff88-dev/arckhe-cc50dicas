# 17 · Não, faça você (No, you go do it)

Nível 2 — Comunique melhor · básico · técnica de prompt · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/17-va-voce-fazer.html

## Resumo rápido
Quando o Claude te devolver uma lista de passos para você executar, peça para ele mesmo executar. Muitas vezes ele consegue.

## Qual problema resolve
"Agora instale o pacote, crie a pasta e rode o script." Você vira o executor do assistente.

## Como funciona
O Claude Code roda comandos, edita arquivos e usa ferramentas dentro das permissões da sessão. O que ele não consegue (um login interativo, um clique num site seu) você faz com o prefixo ! na própria sessão, e a saída fica na conversa.

## Como usar
1. Responda "faça você".
2. Se ele travar numa permissão, decida se libera.
3. Para comando interativo seu, use ! comando na sessão.

**Resposta**

```text
Não, faça você. Rode os passos, confira o resultado e só me chame se precisar de algo que só eu posso fazer.
```

**Comando que só você pode rodar (na sessão)**

```text
! gh auth login
```

## Exemplo prático
Ele sugere "instale o ffmpeg e rode o script". Com "faça você", ele instala, roda, lê o erro e corrige.

## Antes e depois
- **Antes:** Você copiando comandos do chat para o terminal.
- **Depois:** Você só decide; ele executa.

## Benefícios
- Menos trabalho manual e menos erro de cópia.

## Riscos e limitações
- Instalação de pacotes e ações externas pedem atenção; o modo de permissão define o que ele faz sozinho.

## Compatibilidade
Qualquer versão.

## Resultado do teste
**usado** — Prática usada nesta produção; prefixo ! descrito no modo interativo.

## Referências
- [Interactive mode](https://code.claude.com/docs/en/interactive-mode)
