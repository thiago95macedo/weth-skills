---
name: workspace-infrastructure
description: >-
  Administra, inspeciona e valida a infraestrutura local de desenvolvimento WETH no host Ubuntu (Docker Engine, Caddy HTTPS, DNS local *.test, inventário e templates). Use esta skill sempre que precisar verificar o status dos serviços core, auditar redes/portas, validar o inventário de projetos, instanciar templates oficiais ou avaliar impactos antes de propor qualquer alteração na infraestrutura.
---

# WETH Workspace Infrastructure — Guia Operacional do Agente

Esta skill capacita o Antigravity a administrar a infraestrutura de desenvolvimento WETH, respeitar rigorosamente suas convenções de isolamento e governança, e avaliar impactos antes de propor ou executar qualquer alteração.

---

## 1. Princípios Inegociáveis de Arquitetura

O agente deve operar sempre sob as seguintes diretrizes fundamentais:

1. **Separação Estrita de Escopo:** A infraestrutura geral (`infraestrutura/`) é estável e independente dos projetos (`clientes/`). Projetos individuais só são manipulados sob ordem expressa do usuário.
2. **Publicação de Portas (Loopback vs Zero Binds em Aplicações):** Publicações de portas no host são exclusivas dos serviços centrais compartilhados (`weth_proxy` em `127.0.0.1:80/443` e `weth_dns` em `127.0.0.1:5300`). Containers de aplicações, bancos de dados e caches operam com `host_bind: none`. Binds em interfaces públicas (`0.0.0.0`) são terminantemente proibidos.
3. **Rede de Borda vs Redes Privadas de Projeto:**
   - A rede bridge `weth_proxy_net` é compartilhada entre o Caddy e os containers web das aplicações como uma **exceção arquitetural intencional de borda** para viabilizar o encaminhamento de tráfego HTTP.
   - Bancos de dados relacionais (MariaDB, MySQL, PostgreSQL) e instâncias de cache (Redis) **NUNCA** são conectados à `weth_proxy_net`. Eles operam exclusivamente na rede privada de seu respectivo projeto (`<projeto>_backend_net`).
4. **Política de Egress Liberado (Conectividade Externa, Não Bloqueio):** As redes Docker bridge mantêm acesso de saída aberto para a internet para downloads de pacotes (`composer`, `npm`) e chamadas de APIs externas. Essa saída liberada **não é uma barreira de segurança nem impede operações externas**, exigindo que chamadas acidentais a provedores reais sejam prevenidas na configuração de ambiente do projeto.
5. **Zero Poluição de `/etc/hosts`:** O domínio wildcard `*.test` é resolvido exclusivamente via interface virtual `weth0` e `systemd-resolved`.
6. **Persistência Determinística:** Todo volume de dados persistente deve residir estritamente em `/home/arcanus/Workspace/dados/<projeto>/`, com permissões `0700` para diretórios de bancos de dados e chaves criptográficas.
7. **Imutabilidade de Imagens:** Todas as imagens Docker devem especificar tags completas e digests criptográficos imutáveis (`sha256`). Tags flutuantes (`latest`, `alpine`, `:8`) são proibidas.

---

## 2. Mapa Rápido da Infraestrutura

| Componente | Localização do Recurso | Detalhes Técnicos |
| :--- | :--- | :--- |
| **Compose Core** | [`infraestrutura/docker-compose.yml`](file:///home/arcanus/Workspace/infraestrutura/docker-compose.yml) | Containers `weth_dns` e `weth_proxy`. |
| **Rede de Borda** | `weth_proxy_net` (Docker Bridge) | Rede de ingresso compartilhada para containers web. |
| **DNS Local** | [`infraestrutura/dns/`](file:///home/arcanus/Workspace/infraestrutura/dns/) | `dnsmasq` escutando em `127.0.0.1:5300:53`. |
| **Rota DNS Host** | `/etc/systemd/system/weth-dns-route.service` | Interface `weth0` (`10.254.254.1/24`), escopo `~test`. |
| **Proxy & TLS** | [`infraestrutura/proxy/`](file:///home/arcanus/Workspace/infraestrutura/proxy/) | Caddy v2.9.1 (`127.0.0.1:80/443`), `admin off`. |
| **Vhosts Caddy** | [`infraestrutura/proxy/sites/*.caddy`](file:///home/arcanus/Workspace/infraestrutura/proxy/sites/) | Roteamento HTTPS para `<projeto>.test`. |
| **Certificados PKI**| [`/home/arcanus/Workspace/dados/caddy`](file:///home/arcanus/Workspace/dados/caddy) | Permissões restritas (`0700`/`0600`). |
| **Templates** | [`infraestrutura/templates/`](file:///home/arcanus/Workspace/infraestrutura/templates/) | `php-apache`, `nextjs`, `node-api`. |
| **Inventário** | [`infraestrutura/inventory/projects.yaml`](file:///home/arcanus/Workspace/infraestrutura/inventory/projects.yaml) | Registro canônico validado por `schema.json`. |
| **Auditor** | [`infraestrutura/scripts/validate-inventory.py`](file:///home/arcanus/Workspace/infraestrutura/scripts/validate-inventory.py) | Script de validação contínua da governança. |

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
# Executar o validador autônomo de consistência
python3 /home/arcanus/Workspace/infraestrutura/scripts/validate-inventory.py
```

### 3.4 Inspecionar Logs da Infraestrutura
```bash
# Logs do Proxy Caddy (emissão de certificados, tráfego e eventuais 502)
docker logs weth_proxy --tail 50

# Logs do Resolvedor DNS
docker logs weth_dns --tail 50
```

---

## 4. Matriz de Avaliação de Impacto Prévia

Antes de propor ou executar qualquer alteração na infraestrutura ou registrar um novo serviço, o agente **DEVE** avaliar os impactos de acordo com as seguintes categorias (consulte o checklist completo em [references/impact-matrix.md](./references/impact-matrix.md)):

```mermaid
flowchart TD
    REQ["Demanda / Proposta de Alteração"] --> CHK1{"1. Rede & Portas:\nExiste bind 0.0.0.0?\nBanco em weth_proxy_net?"}
    CHK1 -- Sim --> BLOCK1["VETO ABSOLUTO: Corrigir arquitetura para host_bind: none e rede privada."]
    CHK1 -- Não --> CHK2{"2. Rota Caddy:\nDomínio único?\nUpstream alias correto?"}
    CHK2 -- Não --> BLOCK2["CORREÇÃO: Garantir domínio único e alias no Compose."]
    CHK2 -- Sim --> CHK3{"3. Persistência:\nVolume sob /home/arcanus/Workspace/dados/<projeto>?\nPermissões 0700/0750?"}
    CHK3 -- Não --> BLOCK3["CORREÇÃO: Ajustar caminho do volume na partição dados/."]
    CHK3 -- Sim --> CHK4{"4. Runtime:\nDigest imutável sha256?\nZero pacotes no host?"}
    CHK4 -- Não --> BLOCK4["CORREÇÃO: Fixar tag oficial e digest criptográfico."]
    CHK4 -- Sim --> PLAN["Apresentar Plano Detalhado de Impacto ao Usuário antes de Executar."]
```

### Regras Mandatórias de Autorização
* **Permitido autonomamente:** Diagnóstico, leitura de logs, testes `curl` locais, inspeções de DOM/screenshot com Chrome DevTools MCP.
* **Exige aprovação formal prévia:** Subir containers permanentes, adicionar vhosts no Caddy, criar redes Docker globais, alterar arquivos em `inventory/` ou `proxy/`.
* **Veto inegociável:** `docker system prune -a`, `docker volume prune`, deletar `/home/arcanus/Workspace/dados/`, bind em `0.0.0.0`, expor segredos/senhas em logs ou commit.

---

## 5. Procedimento Padrão para Instanciar Novos Projetos

Quando o usuário solicitar a instanciação de um novo projeto a partir dos templates oficiais, siga estritamente estas etapas:

### Passo 1: Reserva no Inventário e Validação
1. Abrir [`infraestrutura/inventory/projects.yaml`](file:///home/arcanus/Workspace/infraestrutura/inventory/projects.yaml).
2. Adicionar o novo bloco com identificador único, domínio `<projeto>.test`, rede privada `<projeto>_backend_net`, upstream Caddy e `host_bind: none`.
3. Executar `python3 infraestrutura/scripts/validate-inventory.py` e certificar-se de que a validação retorna **100% APROVADO**.

### Passo 2: Copiar o Template Homologado
1. Copiar o diretório do template selecionado em [`infraestrutura/templates/<stack>/`](file:///home/arcanus/Workspace/infraestrutura/templates/) para o diretório de destino em `clientes/<cliente>/<projeto>/`.
2. Criar o arquivo `.env` local a partir de `.env.example`, preenchendo as variáveis (`PROJECT_ID`, credenciais locais geradas).

### Passo 3: Configurar o Vhost do Caddy
1. Criar o arquivo de rota em [`infraestrutura/proxy/sites/<projeto>.caddy`](file:///home/arcanus/Workspace/infraestrutura/proxy/sites/):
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
3. Validar a renderização com o Chrome DevTools MCP (`test-mcp-browser.py` ou ferramenta MCP `navigate_page` / `take_screenshot`).

---

## 6. Documentação de Apoio e Referências

* 📄 [Matriz Detalhada de Avaliação de Impacto](./references/impact-matrix.md)
* 📘 [Documentação Consolidada da Infraestrutura](file:///home/arcanus/Workspace/infraestrutura/docs/consolidated-infrastructure.md)
* 🏛️ [Constituição Operacional Agêntica (AGENTS.md)](file:///home/arcanus/Workspace/infraestrutura/AGENTS.md)
* 🌐 [Arquitetura de Redes, DNS e Proxy Reverso](file:///home/arcanus/Workspace/infraestrutura/docs/networking.md)
* 📏 [Convenções Gerais do Workspace](file:///home/arcanus/Workspace/infraestrutura/docs/conventions.md)
* 📦 [Guia de Uso e Extensão dos Templates](file:///home/arcanus/Workspace/infraestrutura/docs/templates-guide.md)
