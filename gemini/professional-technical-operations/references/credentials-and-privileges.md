# Credenciais, Privilégios e Operações Administrativas

Este documento estabelece as diretrizes operacionais para manuseio de permissões elevadas, credenciais, segredos e ações de administração de sistemas em ambientes Linux e servidores remotos.

---

## 1. Diretrizes para Elevação de Privilégios (`sudo`)

1. **Princípio do Menor Privilégio:**
   * Nunca execute comandos genéricos ou scripts de build inteiros como `root` a menos que seja estritamente necessário para interação com o kernel, interfaces de rede de baixo nível ou pacotes de sistema.
   * Prefira sempre privilégios locais do usuário comum operacional para manipulação de arquivos no projeto/Workspace e execução de containers Docker (quando o usuário pertencer ao grupo `docker`).

2. **Categorização de Comandos Administrativos:**
   * **Rotina / Baixo Risco (Sugestão Direta):** Comandos de inspeção (`systemctl status`, `journalctl -u <servico> -n 50`, `ip addr`, `ss -tulpn`, `df -h`). O agente pode sugerir ou executar em diagnósticos.
   * **Manutenção / Médio Risco:** Instalação de utilitários de diagnóstico via gerenciador de pacotes (`apt update && apt install -y <ferramenta>`), restart de serviços locais (`systemctl restart caddy`). Realizar com indicação clara da razão.
   * **Crítico / Alto Risco (Alerta Explícito Obrigatório):**
     - Manipulação de tabelas de particionamento e formatação de discos (`fdisk`, `parted`, `mkfs`, `dd`).
     - Modificações drásticas de firewall (`iptables -F`, `ufw reset`, manipulação de rotas default).
     - Remoção recursiva de diretórios do sistema (`rm -rf /...`, `chown -R` em `/` ou `/var`).
     - Alteração de regras PAM, `/etc/sudoers` ou configurações de autenticação SSH (`sshd_config`).
     *Nestes casos, o assistente deve obrigatoriamente apresentar o comando completo, apontar os riscos e requerer confirmação expressa do operador antes de qualquer execução.*

3. **Idempotência Operacional:**
   * Sempre que escrever scripts de automação ou comandos compostos, utilize verificações prévias de estado (ex.: testar se um usuário ou diretório já existe antes de tentar criá-lo).

---

## 2. Governança de Segredos, Credenciais e Tokens

1. **Proibição de Vazamento em Saída de Tela:**
   * O assistente jamais deve imprimir chaves privadas completas (SSH, GPG, RSA), tokens de API ou senhas em texto puro no chat ou em arquivos de documentação pública.
   * Ao exibir exemplos ou diagnósticos de arquivos `.env` ou logs, aplique máscara obrigatória nos segredos (ex.: `WHMCS_API_KEY=whm_live_***...***[hash:3a8f]`).

2. **Isolamento de Arquivos de Configuração Sensíveis:**
   * Arquivos `.env`, `credentials.json`, `auth.json`, chaves `.pem`/`.key` devem estar sempre referenciados no `.gitignore` de cada projeto.
   * Nunca faça commit ou staged de arquivos de credenciais em repositórios Git.

3. **Autenticação em Ferramentas e MCPs:**
   * Para serviços cPanel, WHM, WHMCS e Cloudflare, utilize preferencialmente as variáveis de ambiente já mapeadas ou os servidores MCP integrados, sem forçar requisições manuais com tokens em linha de comando quando houver ferramentas dedicadas.

---

## 3. Gestão de Permissões de Arquivos (`chmod` e `chown`)

1. **Permissões Razoáveis no Workspace:**
   * Arquivos de código-fonte e scripts de trabalho devem manter permissões seguras padrão (ex.: `644` para arquivos regulares, `755` para scripts executáveis e diretórios).
   * **Nunca use `chmod 777`** como solução rápida para problemas de permissão. Diagnostique se o problema decorre de propriedade do usuário (`chown`), grupo correto (`docker`, `www-data`, etc.) ou máscaras `umask`.

2. **Arquivos Sensíveis de Chaves:**
   * Chaves privadas SSH devem manter estritamente permissão `600` (`-rw-------`).
   * Diretórios `.ssh` devem manter estritamente permissão `700` (`drwx------`).

---

## 4. Autenticação Administrativa Não Interativa

Em ambientes de automação e agentes de IA como o Antigravity, os comandos do sistema são executados em subshells Bash não interativas, sem alocação de pseudo-terminal (TTY).

### A. Diagnóstico de Comportamento do Sudo no Executor

1. **Tentativa direta (`sudo comando`):** Falha com `sudo: a terminal is required to read the password; either use the -S option to read from standard input or configure an askpass helper`, porque o `sudo` busca `/dev/tty` por padrão.
2. **Modo não interativo padrão (`sudo -n comando`):** Falha com `sudo: a password is required` ou `sudo: interactive authentication is required` quando não há regra `NOPASSWD` nem credencial em cache no timestamp do kernel. **Isso NÃO significa que a operação deva ser transferida para o usuário.**
3. **Mecanismo via Entrada Padrão (`sudo -S -p '' comando < arquivo`):** Redireciona a credencial diretamente para o stdin do `sudo`. A flag `-S` (`--stdin`) instrui o `sudo` a ler a senha da entrada padrão em vez de `/dev/tty`, e `-p ''` elimina o prompt de senha na saída, permitindo a execução administrativa limpa e segura em sessões não interativas.

---

### B. Procedimento Operacional Obrigatório

Quando uma operação legítima de sistema exigir elevação de privilégios (`sudo`):

1. **Repositório Local Autorizado:**
   * Utilizar exclusivamente o arquivo de credenciais local disponibilizado expressamente pelo usuário.
   * Resolução do caminho (`SUDO_PASS_FILE`):
     - Se `WETH_SUDO_PASS_FILE` estiver definido, usar exatamente esse caminho e validá-lo; se for ilegível ou inexistente, **falhar e reportar explicitamente** (sem fallback silencioso).
     - Caso `WETH_SUDO_PASS_FILE` não esteja definido, resolver primeiro `WORKSPACE_ROOT` conforme `weth-agent-coordination/references/path-resolution.md` e então definir `SUDO_PASS_FILE="$WORKSPACE_ROOT/.secrets/sudo_pass.txt"`:
     ```bash
     if [ -n "${WETH_SUDO_PASS_FILE:-}" ]; then
       SUDO_PASS_FILE="$WETH_SUDO_PASS_FILE"
     else
       # WORKSPACE_ROOT previamente resolvido conforme path-resolution.md
       test -n "${WORKSPACE_ROOT:-}" && test -d "$WORKSPACE_ROOT"
       SUDO_PASS_FILE="$WORKSPACE_ROOT/.secrets/sudo_pass.txt"
     fi
     ```
   * O arquivo deve possuir permissão estrita `600` (`-rw-------`) e pertencer ao usuário local.

2. **Fluxo de Execução:**
   * **Passo 1 — Validação Silenciosa:** Verificar a existência e legibilidade do arquivo sem ler seu conteúdo:
     ```bash
     test -n "$SUDO_PASS_FILE" && test -r "$SUDO_PASS_FILE"
     ```
   * **Passo 2 — Execução via Stdin:** Executar a operação administrativa redirecionando o arquivo diretamente para o `sudo`:
     ```bash
     sudo -S -p '' comando_administrativo < "$SUDO_PASS_FILE"
     ```
   * **Passo 3 — Verificação do Código de Retorno:** Avaliar o status de saída (`$?`) e os logs de conclusão da tarefa para confirmar o sucesso real.

---

### C. Matriz de Diagnóstico e Diferenciação de Falhas

Se a execução falhar, o agente deve diagnosticar a causa técnica exata antes de qualquer conclusão:

| Mensagem / Sintoma de Erro | Causa Técnica | Ação Corretiva do Agente |
| :--- | :--- | :--- |
| `No such file or directory` | Arquivo `<WORKSPACE_ROOT>/.secrets/sudo_pass.txt` (ou `$WETH_SUDO_PASS_FILE`) ausente | Confirmar caminho resolvido do repositório de segredos local. |
| `Permission denied` ao redirecionar | Permissões do arquivo ou diretório incorretas | Inspecionar metadados (`ls -la`) sem exibir dados. |
| `sudo: 1 incorrect password attempt` | Senha desatualizada ou incorreta no arquivo | Reportar falha de credencial sem revelar o segredo. |
| `sudo: a terminal is required` | Faltou a flag `-S` no comando | Adicionar a flag `-S` e redirecionar pelo stdin. |
| `sudo: interactive authentication is required` | Uso incorreto de `sudo -n` em vez de `sudo -S < arquivo` | Substituir pelo procedimento `sudo -S -p '' < arquivo`. |

---

### D. Restrições Inegociáveis de Segurança

* **Proibição Absoluta de Vazamento:** Nunca exibir, ler ou ecoar o conteúdo de `sudo_pass.txt` via `cat`, `echo`, `head`, `tail` ou variáveis de ambiente no chat ou em logs.
* **Sem Credenciais em Argumentos:** Jamais passar a senha via flag de comando (`-p senha`), evitando exposição no `ps aux` ou `/proc/<pid>/cmdline`.
* **Sem Cópias Temporárias:** Não copiar o segredo para `/tmp` ou outros caminhos compartilhados.
* **Preservação do Sistema:** Não alterar `/etc/sudoers` para habilitar `NOPASSWD` indiscriminadamente.
* **Não Transferência Prematura:** Somente solicitar intervenção manual do usuário se o arquivo for inexistente, a senha estiver incorreta ou houver impedimento de infraestrutura não contornável.
