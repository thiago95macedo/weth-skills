---
name: workspace-infrastructure
description: >-
  Administra, inspeciona e valida a infraestrutura local de desenvolvimento WETH no host Ubuntu (Docker Engine, Caddy HTTPS, DNS local *.test, inventário e templates). Use esta skill sempre que precisar verificar o status dos serviços core, auditar redes/portas, validar o inventário de projetos, instanciar templates oficiais ou avaliar impactos antes de propor qualquer alteração na infraestrutura.
---

# WETH Workspace Infrastructure — Guia Operacional do Agente

Esta skill capacita o Antigravity a administrar a infraestrutura compartilhada de desenvolvimento WETH, respeitar suas convenções de isolamento e governança, e avaliar impactos antes de propor ou executar qualquer alteração.

**Escopo de ativação e resolução de caminhos:** Aplica-se **exclusivamente** quando `<WORKSPACE_ROOT>/infraestrutura/` existe e a demanda envolve a infraestrutura compartilhada (Docker, Caddy, DNS `*.test`, `dados/` ou inventário). Projetos isolados sem vínculo com essa infraestrutura **não** dependem dela. Resolva `<WORKSPACE_ROOT>` dinamicamente conforme `weth-agent-coordination/references/path-resolution.md` (não assuma caminho fixo de usuário/máquina).

---

## 1. Princípios Inegociáveis de Arquitetura

O agente deve operar sempre sob as seguintes diretrizes fundamentais:

1. **Separação Estrita de Escopo:** A infraestrutura geral (`<WORKSPACE_ROOT>/infraestrutura/`) é estável e independente dos projetos (`<WORKSPACE_ROOT>/clientes/`). Projetos individuais só são manipulados sob ordem expressa do usuário.
2. **Publicação de Portas (Loopback vs Zero Binds em Aplicações):** Publicações de portas no host são exclusivas dos serviços centrais compartilhados (`weth_proxy` em `127.0.0.1:80/443` e `weth_dns` em `127.0.0.1:5300`). Containers de aplicações, bancos de dados e caches operam com `host_bind: none`. Binds em interfaces públicas (`0.0.0.0`) são terminantemente proibidos.
3. **Rede de Borda vs Redes Privadas de Projeto:**
   - A rede bridge `weth_proxy_net` é compartilhada entre o Caddy e os containers web das aplicações como uma **exceção arquitetural intencional de borda** para viabilizar o encaminhamento de tráfego HTTP.
   - Bancos de dados relacionais (MariaDB, MySQL, PostgreSQL) e instâncias de cache (Redis) **NUNCA** são conectados à `weth_proxy_net`. Eles operam exclusivamente na rede privada de seu respectivo projeto (`<projeto>_backend_net`).
4. **Política de Egress Liberado (Conectividade Externa, Não Bloqueio):** As redes Docker bridge mantêm acesso de saída aberto para a internet para downloads de pacotes (`composer`, `npm`) e chamadas de APIs externas. Essa saída liberada **não é uma barreira de segurança nem impede operações externas**, exigindo que chamadas acidentais a provedores reais sejam prevenidas na configuração de ambiente do projeto.
5. **Zero Poluição de `/etc/hosts`:** O domínio wildcard `*.test` é resolvido exclusivamente via interface virtual `weth0` e `systemd-resolved`.
6. **Persistência Determinística:** Todo volume de dados persistente deve residir estritamente em `<WORKSPACE_ROOT>/dados/<projeto>/`, com permissões `0700` para diretórios de bancos de dados e chaves criptográficas.
7. **Imutabilidade de Imagens:** Todas as imagens Docker devem especificar tags completas e digests criptográficos imutáveis (`sha256`). Tags flutuantes (`latest`, `alpine`, `:8`) são proibidas.

---

## 2. Mapa Rápido da Infraestrutura

Todos os caminhos abaixo são relativos a `<WORKSPACE_ROOT>` (validado com `test -d "$WORKSPACE_ROOT/infraestrutura"`):

| Componente | Localização Relativa | Detalhes Técnicos |
| :--- | :--- | :--- |
| **Compose Core** | `infraestrutura/docker-compose.yml` | Containers `weth_dns` e `weth_proxy`. |
| **Rede de Borda** | `weth_proxy_net` (Docker Bridge) | Rede de ingresso compartilhada para containers web. |
| **DNS Local** | `infraestrutura/dns/` | `dnsmasq` escutando em `127.0.0.1:5300:53`. |
| **Rota DNS Host** | `/etc/systemd/system/weth-dns-route.service` | Interface `weth0` (`10.254.254.1/24`), escopo `~test`. |
| **Proxy & TLS** | `infraestrutura/proxy/` | Caddy v2.9.1 (`127.0.0.1:80/443`), `admin off`. |
| **Vhosts Caddy** | `infraestrutura/proxy/sites/*.caddy` | Roteamento HTTPS para `<projeto>.test`. |
| **Certificados PKI**| `dados/caddy` | Permissões restritas (`0700`/`0600`). |
| **Templates** | `infraestrutura/templates/` | `php-apache`, `nextjs`, `node-api`. |
| **Inventário** | `infraestrutura/inventory/projects.yaml` | Registro canônico validado por `schema.json`. |
| **Auditor** | `infraestrutura/scripts/validate-inventory.py` | Script de validação contínua da governança. |

---

## 3. Procedimentos Operacionais de Inspeção (Read-Only)

O agente pode executar estes comandos autonomamente para diagnosticar o estado da infraestrutura sem necessidade de consulta prévia:

### 3.1 Verificar Status dos Serviços Centrais
```bash
# 1. Checar containers core em execução
docker ps --filter "name=weth_"

# 2. Checar integridade da unidade systemd de rota DNS
systemctl is-active weth-dns-route.service

# 3. Checar link virtual weth0 e escopo do resolvedor
resolvectl status weth0
```

### 3.2 Testar Resolução DNS e Conectividade HTTPS
```bash
# Testar resolução DNS do domínio core (deve responder 127.0.0.1 em < 5ms)
resolvectl query weth.test

# Testar handshake TLS e resposta HTTP do Caddy
curl -Iv https://weth.test
```

### 3.3 Auditar o Inventário Canônico
```bash
# Executar o validador autônomo de consistência (com WORKSPACE_ROOT resolvido)
python3 "$WORKSPACE_ROOT/infraestrutura/scripts/validate-inventory.py"
```

### 3.4 Inspecionar Logs da Infraestrutura
```bash
# Logs do Proxy Caddy (emissão de certificados, tráfego e eventuais 502)
docker logs weth_proxy --tail 50

# Logs do Resolvedor DNS
docker logs weth_dns --tail 50
```

---

## 4. Avaliação de Impacto e Regras de Autorização

Antes de propor ou executar qualquer alteração na infraestrutura ou registrar um novo serviço, preencha o checklist completo em [references/impact-matrix.md](references/impact-matrix.md) (categorias: Borda/Caddy, Redes/Portas, Persistência/Volumes, DNS/Host e Runtimes/Imagens).

* **Permitido autonomamente:** Diagnóstico, leitura de logs, testes `curl` locais, execução de `validate-inventory.py`, inspeções de DOM/screenshot com Chrome DevTools MCP.
* **Exige aprovação formal prévia:** Subir containers permanentes, adicionar vhosts no Caddy, criar redes Docker globais, alterar arquivos em `infraestrutura/inventory/` ou `infraestrutura/proxy/`.
* **Veto inegociável:** `docker system prune -a`, `docker volume prune`, deletar `<WORKSPACE_ROOT>/dados/`, bind em `0.0.0.0`, expor segredos/senhas em logs ou commit.

---

## 5. Procedimento Padrão para Instanciar Novos Projetos

Quando o usuário solicitar a instanciação de um novo projeto a partir dos templates oficiais (com `<WORKSPACE_ROOT>` validado):

### Passo 1: Reserva no Inventário e Validação
1. Abrir `<WORKSPACE_ROOT>/infraestrutura/inventory/projects.yaml`.
2. Adicionar o novo bloco com identificador único, domínio `<projeto>.test`, rede privada `<projeto>_backend_net`, upstream Caddy e `host_bind: none`.
3. Executar `python3 "$WORKSPACE_ROOT/infraestrutura/scripts/validate-inventory.py"` e certificar-se de que a validação retorna **100% APROVADO**.

### Passo 2: Copiar o Template Homologado
1. Copiar `<WORKSPACE_ROOT>/infraestrutura/templates/<stack>/` para `<WORKSPACE_ROOT>/clientes/<cliente>/<projeto>/`.
2. Criar o arquivo `.env` local a partir de `.env.example`, preenchendo as variáveis (`PROJECT_ID`, credenciais locais geradas).

### Passo 3: Configurar o Vhost do Caddy
1. Criar o arquivo de rota em `<WORKSPACE_ROOT>/infraestrutura/proxy/sites/<projeto>.caddy`:
   ```caddy
   <projeto>.test {
       import local_tls
       reverse_proxy <projeto>-app:<porta>
   }
   ```
2. Aplicar a nova rota com reinício controlado do Caddy:
   ```bash
   docker restart weth_proxy
   ```
   *(Nota: Como o Caddy opera com `admin off`, não utilize `caddy reload`; o reinício seguro do container leva < 0.5s e preserva a integridade de todos os certificados).*

### Passo 4: Subida e Homologação
1. Subir os containers do projeto em seu próprio diretório via `docker compose up -d`.
2. Validar o acesso com `curl -Iv https://<projeto>.test`.
3. Validar a renderização com o Chrome DevTools MCP (`navigate_page` / `take_screenshot`).

---

## 6. Documentação de Apoio e Referências

* 📄 [Matriz Detalhada de Avaliação de Impacto](references/impact-matrix.md)
* 🧭 [Protocolo Dinâmico de Resolução de Caminhos](../weth-agent-coordination/references/path-resolution.md)
* 📘 Documentação da infraestrutura em `<WORKSPACE_ROOT>/infraestrutura/`: `docs/consolidated-infrastructure.md`, `AGENTS.md`, `docs/networking.md`, `docs/conventions.md`, `docs/templates-guide.md`
