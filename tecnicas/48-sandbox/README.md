# 48 · Sandbox, isolamento de segurança (Sandboxing)

Nível 5 — Engenharia e automação · avançado · recurso nativo · estável · teste: documentado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/48-sandbox.html

## Resumo rápido
O sandbox limita onde os comandos do Claude podem escrever e quais endereços de rede alcançam. A leitura continua liberada em quase toda a máquina, inclusive credenciais, até você bloquear com denyRead; e, por padrão, um comando que falha no sandbox pode tentar de novo fora dele.

## Qual problema resolve
Um comando inesperado escreve fora do projeto, lê suas credenciais ou manda dados para um site desconhecido.

## Como funciona
O sandbox do Bash usa o Seatbelt no macOS e o bubblewrap no Linux, com base no pacote aberto sandbox-runtime da Anthropic. Vem desligado; /sandbox liga e configura. Para isolar tudo, rode o Claude Code dentro de contêiner, dev container ou máquina virtual.

## Como usar
1. Rode /sandbox e siga a configuração.
2. Libere só as pastas e domínios necessários e bloqueie a leitura das credenciais pelos comandos (denyRead).
3. O sandbox cobre só os comandos do shell. Para a ferramenta Read do próprio Claude, some uma regra deny como Read(~/.ssh/**) (técnica 27).
4. Para tarefas de risco (código de terceiros), use um contêiner.

**Ligar e configurar**

```text
/sandbox
```

**No settings.json**

```json
{ "sandbox": { "enabled": true, "allowUnsandboxedCommands": false, "filesystem": { "denyRead": ["~/.ssh", "~/.aws"] } } }
```

## Exemplo prático
Com o sandbox, um script que tenta acessar um domínio fora da lista é barrado na rede.

## Antes e depois
- **Antes:** Comandos com o mesmo acesso que você.
- **Depois:** Escrita e rede presas a uma fronteira definida; segredos protegidos com denyRead nos comandos e deny Read nas ferramentas do Claude.

## Benefícios
- Camada de defesa que não depende do modelo.
- Permite liberar mais autonomia com menos risco.

## Riscos e limitações
- Pode quebrar ferramentas que precisam de acesso amplo; ajuste a fronteira.
- Ligar só o enabled não protege segredos contra leitura nem impede a nova tentativa fora do sandbox; use denyRead (ou a opção blockReadsOutsideWorkingDirectories das permissões) e allowUnsandboxedCommands false.
- denyRead não barra as ferramentas Read, Edit, Write e WebFetch do Claude; elas seguem as regras de permissão. Proteja segredos também com deny Read(~/.ssh/**).

## Compatibilidade
macOS e Linux/WSL2 (Linux precisa de bubblewrap e socat).

## Resultado do teste
**documentado** — Mecanismo conferido em sandboxing e sandbox-environments em 05/12/2026; não ligado nesta máquina.

## Referências
- [Configure the sandboxed Bash tool](https://code.claude.com/docs/en/sandboxing)
- [Choose a sandbox environment](https://code.claude.com/docs/en/sandbox-environments)
