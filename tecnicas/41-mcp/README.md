# 41 · MCP, conectando ferramentas (MCP)

Nível 5 — Engenharia e automação · intermediário · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/41-mcp.html

## Resumo rápido
O MCP é o padrão aberto que liga o Claude Code a bancos de dados, APIs, navegadores e serviços. Um comando adiciona o servidor e as ferramentas dele aparecem para o Claude.

## Qual problema resolve
Você copia e cola dados do Notion, do banco e do monitoramento para dentro da conversa.

## Como funciona
Servidores MCP expõem ferramentas e recursos. Remotos usam HTTP; locais rodam como processo. A configuração fica no escopo local, do projeto (.mcp.json, compartilhável) ou do usuário. /mcp lista, autentica e reconecta.

## Como usar
1. Adicione o servidor.
2. Autentique em /mcp se ele pedir.
3. Peça tarefas usando a ferramenta.
4. Para o time, versione o .mcp.json do projeto (sem segredos).

**Servidor remoto**

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

**Listar servidores**

```bash
claude mcp list
```

## Exemplo prático
Com o servidor do seu banco (somente leitura), "quais clientes cancelaram este mês e por quê?" vira uma consulta direta.

## Antes e depois
- **Antes:** Copiar e colar entre sistemas.
- **Depois:** O Claude consulta e age direto na ferramenta.

## Benefícios
- Integração padrão com centenas de serviços.

## Riscos e limitações
- Servidor de terceiro pode trazer conteúdo não confiável (injeção); use os revisados e dê acesso mínimo.
- Muitas ferramentas pesam no contexto.

## Compatibilidade
Todas as versões atuais.

## Resultado do teste
**usado** — Esta produção usou servidores MCP; comandos conferidos em mcp em 05/12/2026.

## Referências
- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp)
