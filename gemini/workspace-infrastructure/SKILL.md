---
name: workspace-infrastructure
description: >-
  Administra, inspeciona e valida a infraestrutura WETH no host Ubuntu: Dokploy v0.32+, Traefik v3.8+ HTTPS com CA local confiável, DNS local (*.infra, *.dev, *.prod via dnsmasq + weth0), bancos PostgreSQL compartilhados (dev-postgres e prod-postgres), organizações Dokploy (INFRA, WETH, Clientes) e política operacional atual DEV/PROD. Use sempre que verificar serviços core, auditar redes/portas, criar bancos para novos projetos, configurar rotas Traefik/DNS ou avaliar impactos antes de alterar a infraestrutura.
---

# WETH Workspace Infrastructure — Guia Operacional do Agente

Esta skill capacita o Antigravity a administrar a infraestrutura compartilhada WETH no host Ubuntu, respeitando sua arquitetura atual (**Dokploy + Traefik + PostgreSQL compartilhado por camada + política operacional atual DEV/PROD**) e preservando serviços críticos em produção (como `weth-stone-bridge`).

**Resolução de caminhos:** Resolva `<WORKSPACE_ROOT>` dinamicamente conforme `weth-agent-coordination/references/path-resolution.md`. A estrutura canônica de projetos e infraestrutura reside em `<WORKSPACE_ROOT>/projetos/`.

---

## 1. Princípios Inegociáveis de Arquitetura

1. **Orquestração & Proxy Principal — Dokploy + Traefik:**
   - **Dokploy (`v0.32.0`)** em modo Docker Swarm (`dokploy-network` overlay, *attachable*) e **Traefik (`v3.8.3`)** são o proxy reverso oficial nas portas `80/tcp`, `443/tcp` e `443/udp`.
   - O Caddy (`weth_proxy`) foi substituído pelo Traefik gerenciado pelo Dokploy (`dokploy-traefik`). Não existem containers, imagens ou volumes Docker `caddy`/`weth_proxy` no inventário atual. `dokploy-traefik` é o único responsável pelas portas `80/443`, em IPv4 e IPv6 — **não** reintroduza o Caddy nem inicie outro proxy concorrente nessas portas sem decisão arquitetural explícita.
2. **Organização Hierárquica no Dokploy (`Organization → Project → Environment → Service`):**
   - **`INFRA`:** serviços compartilhados com ciclo de vida próprio (ex.: projeto `database` com `dev` → `dev-postgres` e `production` → `prod-postgres`; projeto `rede` com `production` → `weth-dns`).
   - **`WETH`:** aplicações internas da WETH (ex.: projeto `weth-connect` com `dev` e `production`).
   - **`<Cliente>`:** uma Organization separada por cliente ou grupo para isolamento visual e de permissões.
   - **API Keys por Organização:** As chaves do Dokploy têm escopo por **Organização** (não por projeto). São mantidas em `<WORKSPACE_ROOT>/.secrets/dokploy.txt` (permissão `600`, nunca exibidas ou versionadas) no formato:
     ```env
     DOKPLOY_API_KEY_WETH=<chave>
     DOKPLOY_API_KEY_INFRA=<chave>
     ```
   - **Núcleo do Dokploy intocado:** `dokploy-postgres` e `dokploy-traefik` são gerenciados pelo próprio Dokploy; nunca os cadastre/reimplante como serviços comuns na UI nem insira linhas via SQL direto no `dokploy-postgres`.
3. **Dois Ambientes Ativos na Política Operacional Atual (`DEV` e `PROD`):**
   - Atualmente, **`HML` não faz parte do escopo padrão** dos projetos ativos — a homologação é realizada em **`DEV`**, reduzindo containers, RAM e complexidade operacional.
   - Para projetos novos, adote por padrão os ambientes **`dev`** e **`production`** (nome padrão imutável do Dokploy para PROD), salvo necessidade formal justificada de um ambiente intermediário.
4. **Diretriz Padrão de Bancos PostgreSQL Compartilhados (*Shared-DB First*):**
   - **Padrão obrigatório daqui para frente:** sempre que possível, **reutilize o gerenciador de banco de dados compartilhado da infraestrutura** (`dev-postgres` / `prod-postgres`) para economizar RAM, CPU, disco e manutenção. **NÃO** crie um container PostgreSQL dentro de cada projeto por padrão.
   - **Projetos de referência:** **`weth-connect`** (primeiro projeto a adotar a arquitetura) e **`weth-stone-bridge`** (em `prod-postgres` com database `weth_stone_bridge`).
   - **DEV compartilhado:** `dev-postgres` (`postgis/postgis:17-3.6-alpine`) em `<WORKSPACE_ROOT>/projetos/infraestrutura/postgres-dev/`, rede externa `dev_postgres_net`, volume `dev_postgres_data_pg17`.
   - **PROD compartilhado:** `prod-postgres` (`postgres:17-alpine@sha256:e5d2edd28b1f8d40a0a6c0c9cdc545b19b56a0d5d88f94bc11a97d970d4700d0`) em `<WORKSPACE_ROOT>/projetos/infraestrutura/postgres-prod/` (bind mount `data-pg17`), rede externa `prod_postgres_net` (atende `weth_connect` e `weth_stone_bridge`).
   - **Isolamento obrigatório:** Cada projeto/serviço recebe seu próprio **database + role (usuário)** com `REVOKE CONNECT FROM PUBLIC`. Nunca misture `DEV` com `PROD`, nem aplicativos com `dokploy-postgres`.
   - **Exceção única (container próprio no projeto):** permitido **apenas** quando for estritamente necessário que o banco faça parte do container/stack do projeto — por exemplo: exigência regulatória/conformidade/LGPD, versão incompatível de PostgreSQL ou outro SGBD não disponível na infra compartilhada, ou isolamento/alta carga comprovada. A exceção deve ser justificada e registrada no `AGENTS.md` local do projeto.
5. **Isolamento Total entre `DEV` e `PROD` (Clones Git Independentes):**
   - Cada projeto com `dev/` e `prod/` mantém **dois clones Git independentes** (`projetos/<org>/<projeto>/dev/` e `projetos/<org>/<projeto>/prod/`), com `.env`, `compose.yaml` e builds Docker totalmente separados.
   - Containers de `PROD` devem **sempre** ser construídos e executados a partir de `prod/` — **nunca** reaproveitar build context, `.env` ou arquivos de `dev/`.
   - Atualizações em produção ocorrem diretamente em `prod/` (`git pull && docker compose up -d --build`).
6. **DNS Local Reutilizável & HTTPS Confiável (Sem Let's Encrypt para TLDs internos):**
   - **`dnsmasq` (`weth_dns`) + `systemd-resolved` (`weth0`):** resolve automaticamente para `127.0.0.1` os escopos `~infra`, `~dev` e `~prod` (`weth-dns-route.service`). **Nunca** edite `/etc/hosts`.
   - **Padrão de domínios:**
     | Tipo | Padrão | Exemplo |
     | :--- | :--- | :--- |
     | Infraestrutura | `<servico>.infra` | `dokploy.infra` |
     | Desenvolvimento / Homologação | `<projeto>.dev` | `weth-connect.dev` |
     | Produção | `<projeto>.prod` | `weth-connect.prod` |
   - **Certificados locais confiáveis:** `.dev` exige HTTPS nos navegadores modernos e TLDs internos não emitem Let's Encrypt público. O Traefik serve certificado SAN assinado pela **`WETH Infra Local Root CA`** (`/etc/dokploy/traefik/dynamic/certificates/weth-ca/weth-infra-ca.crt`), instalada no trust store do SO (`/usr/local/share/ca-certificates/weth-infra-ca.crt`) e no NSS DB do Chrome/Chromium (`~/.pki/nssdb`).
7. **Segurança Operacional de Produção & Economia de Recursos:**
   - **Stone Bridge PROD** (`prod-weth-stone-bridge-*`) e **`prod-postgres`** não devem ser interrompidos ou alterados sem autorização explícita (Gate 4).
   - **Desligar `DEV` preservando dados:** use sempre `docker compose stop` / `start` (**nunca** `down -v`).

---

## 2. Mapa da Infraestrutura Atual

| Componente | Localização / Recurso | Detalhes |
| :--- | :--- | :--- |
| **Painel Dokploy** | `https://dokploy.infra` (`:3000`) | `dokploy` (`v0.32.0`), Swarm manager, `dokploy-postgres` isolado. |
| **Proxy & TLS** | `dokploy-traefik` (`traefik:v3.8.3`) | Portas `80/443`, dynamic dir `/etc/dokploy/traefik/dynamic/`. |
| **Config Traefik** | `/etc/dokploy/traefik/dynamic/` | `dokploy.yml`, `weth-tls.yml`, `middlewares.yml`, `traefik.yml`, `weth-*.yml`. |
| **CA Local Raiz** | `/etc/dokploy/traefik/dynamic/certificates/weth-ca/` | `weth-infra-ca.{crt,key}` + leaf `weth-local.{crt,key}` (SAN `*.infra`, `*.dev`, `*.prod`). |
| **DNS Local** | `projetos/infraestrutura/dns/` | `weth_dns` (`127.0.0.1:5300`), wildcards `.infra`, `.dev`, `.prod`; gerenciado pelo Dokploy (`INFRA → rede → production → weth-dns`). |
| **Rota DNS Host** | `/etc/systemd/system/weth-dns-route.service` | Interface `weth0` (`10.254.254.1/24`), escopos `~infra ~dev ~prod`; `ExecStartPre` aponta para `projetos/infraestrutura/dns/scripts/wait-dns.sh`. |
| **Postgres DEV** | `projetos/infraestrutura/postgres-dev/` | `dev-postgres` (`postgis/postgis:17-3.6-alpine`), rede `dev_postgres_net`, volume `dev_postgres_data_pg17`, script `scripts/create-project-db.sh`. |
| **Postgres PROD** | `projetos/infraestrutura/postgres-prod/` | `prod-postgres` (`postgres:17-alpine@sha256:e5d2edd28b1f8d40a0a6c0c9cdc545b19b56a0d5d88f94bc11a97d970d4700d0`), rede `prod_postgres_net`, bind mount `data-pg17`. |
| **WETH Connect** | `projetos/weth/apps/weth-connect/{dev,prod}/` | Clones Git independentes; `dev` em `dev-postgres` (`https://weth-connect.dev`); `prod` em `prod-postgres` (`https://weth-connect.prod`). |
| **WETH Stone Bridge** | `projetos/weth/apps/weth-stone-bridge/{dev,prod}/` | Clones Git independentes; `dev` em `dev-postgres`; `prod` em `prod-postgres` + `cloudflared`. |
| **Caddy Legado** | `weth_proxy` (substituído) | Substituído por `dokploy-traefik` (único nas portas `80/443` em IPv4/IPv6). Sem containers, imagens ou volumes `caddy`/`weth_proxy` no inventário atual; não reintroduzir sem decisão arquitetural explícita. |
| **Chaves Dokploy** | `.secrets/dokploy.txt` (`0600`) | `DOKPLOY_API_KEY_WETH`, `DOKPLOY_API_KEY_INFRA` (nunca exibir/logar). |

---

## 3. Procedimentos de Inspeção (Read-Only)

```bash
# Status de Dokploy, Traefik, bancos compartilhados e apps principais
docker ps --format 'table {{.Names}}\t{{.Status}}' | grep -E 'NAMES|dokploy|postgres|weth-connect|stone-bridge|weth_dns'

# Consumo real de RAM/CPU
docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.MemPerc}}'

# Resolução DNS local
for d in dokploy.infra weth-connect.dev weth-connect.prod; do resolvectl query "$d"; done

# Validação HTTPS estrita (sem -k)
for u in https://dokploy.infra/ https://weth-connect.dev/readyz https://weth-connect.prod/readyz; do
  curl -sS -o /dev/null -w "$u -> HTTP %{http_code}\n" "$u"
done
```

---

## 4. Receita Padrão para Novos Projetos (Sem Postgres Próprio)

### Passo 1: Criar database e usuário isolados no `dev-postgres`
```bash
<WORKSPACE_ROOT>/projetos/infraestrutura/postgres-dev/scripts/create-project-db.sh <nome_projeto>
```
*(Para PROD, criar database + role com acesso restrito no `prod-postgres` via Gate 4.)*

### Passo 2: Configurar `compose.yaml` do projeto
- Conectar a API/app às redes externas **`dev_postgres_net`** (DEV) ou **`prod_postgres_net`** (PROD) e **`dokploy-network`** com **alias único** (ex.: `<projeto>-dev-api`).
- Apontar `DATABASE_URL` para `@dev-postgres:5432/<nome_projeto>` (DEV) ou `@prod-postgres:5432/<nome_projeto>` (PROD).
- Não incluir serviço `postgres` no compose do projeto.

### Passo 3: Rotear no Traefik (`https://<projeto>.dev` / `.prod`)
- Adicionar arquivo em `/etc/dokploy/traefik/dynamic/<projeto>.yml` (com `redirect-to-https` no entrypoint `web` e `tls: {}` no `websecure`), apontando para `http://<alias>:<porta>`.
- **Importante (OpenSSL 3 / RFC 6125):** wildcards de TLD único (`*.dev`, `*.prod`) são rejeitados pelo `curl`/OpenSSL; ao adicionar um novo projeto, inclua o hostname explícito (`DNS:<projeto>.dev,DNS:<projeto>.prod`) em `weth-local.ext` e re-assine `weth-local.crt` com a `WETH Infra Local Root CA` (mantendo a mesma chave e a mesma CA).

### Passo 4: Cadastrar no Dokploy
- Usar a organização correspondente (`WETH`, `INFRA` ou `<Cliente>`), ambientes `dev` e `production`.
- **Atenção:** Não clicar em **Deploy** sobre serviços já rodando externamente antes de migrar suas variáveis `.env`, redes e volumes para o serviço do Dokploy.

### Passo 5: Desligar / Religar `DEV` (Economia de Recursos)
```bash
docker compose -f <projeto>/dev/compose.yaml stop   # preserva dados e volumes
docker compose -f <projeto>/dev/compose.yaml start  # religa em segundos
```

---

## 5. Avaliação de Impacto e Regras de Autorização

Consulte o checklist completo em [references/impact-matrix.md](references/impact-matrix.md) antes de propor ou executar alterações de infraestrutura:

- **Autônomo:** leituras, diagnósticos, `docker ps/stats/logs`, `resolvectl`, `curl` de validação.
- **Exige aprovação prévia (Gate 4):** alterações em `PROD`, `prod-postgres`, `weth-stone-bridge`, rotas Traefik/DNS, redes Docker globais ou configurações globais do host (`~/.gemini/config/`).
- **Veto inegociável:** `docker system prune -a`, `docker volume prune`, `docker compose down -v` em bancos com dados, manipular `dokploy-postgres` via SQL direto, expor segredos de `.env` ou `.secrets/`.

---

## 6. Documentação de Apoio

- 📄 [Matriz Detalhada de Avaliação de Impacto](references/impact-matrix.md)
- 🧭 [Protocolo Dinâmico de Resolução de Caminhos](../weth-agent-coordination/references/path-resolution.md)
- 🗄️ `<WORKSPACE_ROOT>/projetos/infraestrutura/postgres-dev/README.md` e `postgres-prod/README.md`
