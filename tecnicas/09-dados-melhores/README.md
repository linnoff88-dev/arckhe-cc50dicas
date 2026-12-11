# 09 · Dados melhores, resultado melhor (Better data)

Nível 1 — Configure direito · intermediário · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/09-dados-melhores.html

## Resumo rápido
O Claude é tão bom quanto os dados que alcança. Em vez de deixá-lo garimpar na busca web, conecte fontes de dados confiáveis por MCP: banco, CRM, planilha, base de pesquisa.

## Qual problema resolve
Você pede uma lista de clientes potenciais e o Claude passa meia hora em buscas na web, voltando com dados rasos e desatualizados.

## Como funciona
Conectores MCP dão ao Claude acesso direto a ferramentas e bases de dados. O diretório de conectores da Anthropic lista servidores revisados; qualquer servidor remoto entra com claude mcp add. Com a fonte certa, o Claude consulta, cruza e enriquece dados em vez de adivinhar.

## Como usar
1. Liste de onde vêm os dados que você mais pede (CRM, banco, planilha, API pública).
2. Procure o conector no diretório ou no fornecedor da ferramenta.
3. Adicione com claude mcp add e teste com /mcp.
4. Peça o trabalho citando a fonte ("use o conector X para…").

**Adicionar um servidor MCP remoto**

```bash
claude mcp add --transport http minha-base https://exemplo.com/mcp
```

**Ver e reconectar servidores**

```text
/mcp
```

## Exemplo prático
Ligado ao banco de dados de vendas (somente leitura), o Claude lista os clientes sem compra há 90 dias e cruza com a planilha de contatos.

## Antes e depois
- **Antes:** Busca web lenta, dados rasos.
- **Depois:** Consulta direta na fonte, dados atuais e conferíveis.

## Benefícios
- Resultados verificáveis.
- Menos tempo e menos tokens em busca.

## Riscos e limitações
- Fonte paga pode cobrar por consulta; confira o custo antes de lote grande.
- Dê ao conector o menor acesso possível (somente leitura quando der).
- Dados pessoais exigem base legal (LGPD) para coleta e uso.

## Compatibilidade
Claude Code com MCP (todas as versões atuais).

## Resultado do teste
**usado** — Esta produção usou conectores MCP; comando de adição conferido na documentação de MCP em 05/12/2026.

## Referências
- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp)
