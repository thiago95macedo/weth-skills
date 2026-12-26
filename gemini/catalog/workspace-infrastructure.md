# Catálogo de Skills Gemini — workspace-infrastructure

Documentação técnica da skill soberana `workspace-infrastructure` (Tier 1) para governança da infraestrutura WETH no host Ubuntu.

## 1. Nome e Finalidade
* **Identificador:** `workspace-infrastructure`
* **Classificação:** Tier 1 (`domain: infrastructure`)
* **Fonte Canônica:** `<CATALOG_ROOT>/workspace-infrastructure/SKILL.md`
* **Finalidade:**
  - Administração, inspeção e validação da infraestrutura WETH: **Dokploy v0.32+**, **Traefik v3.8+ HTTPS** (com CA local confiável para `*.infra`, `*.dev`, `*.prod`), **DNS local** (`dnsmasq` + `weth0`), **PostgreSQL compartilhado** (`dev-postgres` e `prod-postgres`) e organização hierárquica (`INFRA`, `WETH`, `<Cliente>`).

## 2. Regras Inegociáveis
* **Ambientes:** Apenas **`DEV` e `PROD`** (`HML` removido do escopo).
* **Bancos Compartilhados:** Novos projetos reutilizam `dev-postgres` (`dev_postgres_net`) e `prod-postgres` (`prod_postgres_net`) com database + role isolados; nunca misturar com `dokploy-postgres`.
* **Caddy Legado:** `weth_proxy` permanece parado enquanto o Traefik ocupar `80/443`.
* **Segurança de Produção:** Nunca interromper `prod-postgres` ou `weth-stone-bridge` nem exibir segredos de `.env`/`.secrets/dokploy.txt`.
