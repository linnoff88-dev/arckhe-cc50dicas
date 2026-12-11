# 01 · Modo automático (Auto mode)

Nível 1 — Configure direito · básico · recurso nativo · estável · teste: usado

Página: https://linnoff88-dev.github.io/arckhe-cc50dicas/guia/t/01-auto-mode.html

## Resumo rápido
Em vez de você clicar em "permitir" a cada comando, um classificador revisa cada ação do Claude. O que é seguro roda; o que é irreversível, destrutivo ou fora do seu ambiente é bloqueado.

## Qual problema resolve
Você pede uma tarefa longa, sai para um café e volta para achar o Claude parado há 20 minutos esperando você aprovar um "ls". Ou, cansado de aprovar, você liga o modo que libera tudo e perde a rede de proteção.

## Como funciona
No modo auto, cada chamada de ferramenta passa por um classificador antes de rodar. Por padrão ele confia só na pasta de trabalho e nos remotes do repositório atual. O que ele julga arriscado é bloqueado e o Claude procura outro caminho. A partir da versão 2.1.283 o auto é o modo inicial das sessões interativas no terminal e no VS Code.

## Como usar
1. Na sessão, aperte Shift+Tab até o indicador mostrar "auto".
2. Ou abra já no modo com o comando abaixo.
3. Se o classificador barrar coisas normais do seu trabalho (o bucket do time, o GitHub da empresa), rode /auto-mode-setup para ele rascunhar as entradas de ambiente que você confia.

**Abrir já no modo auto**

```bash
claude --permission-mode auto
```

**Ensinar o que é normal no seu ambiente**

```text
/auto-mode-setup
```

## Exemplo prático
Peça "rode a suíte de testes, corrija o que falhar e me mostre o resumo". No modo auto o Claude lê, edita e roda os testes sem pedir licença; se tentar algo como apagar uma pasta fora do projeto, o classificador bloqueia.

## Antes e depois
- **Antes:** Dezenas de pedidos de aprovação por tarefa, ou tudo liberado sem proteção.
- **Depois:** O trabalho de rotina flui sozinho e as ações arriscadas continuam barradas.

## Benefícios
- Tarefas longas andam sem você na frente da tela.
- Mantém uma camada de proteção, ao contrário de liberar tudo.

## Riscos e limitações
- O classificador é um modelo e pode errar. Ações que nunca podem acontecer pedem trava determinística (técnica 27 e 48).
- Por padrão ele pode dar push no repositório em que você trabalha. Para exigir confirmação em push, use uma regra permissions.ask.

## Compatibilidade
Modo auto: Claude Code 2.1.228+ (2.1.233+ no Windows nativo); como modo inicial em todos os planos, 2.1.283+. /auto-mode-setup: 2.1.228+ em Pro, Max, Ultra e Team; 2.1.283+ em Enterprise ou com chave de API do Console. Precisa de modelo suportado; a organização pode desligar.

## Resultado do teste
**usado** — Esta produção inteira rodou com modos de permissão do Claude Code 2.1.337; /auto-mode-setup consta na referência de comandos.

## Referências
- [Choose a permission mode](https://code.claude.com/docs/en/permission-modes)
- [Configure auto mode](https://code.claude.com/docs/en/auto-mode-config)
