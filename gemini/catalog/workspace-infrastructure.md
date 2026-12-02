# Catálogo de Skills Gemini — workspace-infrastructure

Documentação técnica da skill soberana `workspace-infrastructure` (Tier 1) para governança da infraestrutura local de desenvolvimento WETH.

## 1. Nome e Finalidade
* **Identificador:** `workspace-infrastructure`
* **Classificação:** Tier 1 (`domain: infrastructure`)
* **Fonte Canônica:** `/home/arcanus/Workspace/skills/gemini/workspace-infrastructure/SKILL.md`
* **Finalidade:**
  - Administração, inspeção e validação da infraestrutura local WETH no host Ubuntu: Docker Engine, Caddy HTTPS (`127.0.0.1:80/443`), DNS local `*.test` (`127.0.0.1:5300`), inventário de projetos e templates oficiais.

## 2. Regras Inegociáveis
* **Zero Bind Público (`0.0.0.0`):** Containers de aplicação usam `host_bind: none` e trafegam exclusivamente pela rede `weth_proxy_net`.
* **Persistência Determinística:** Dados residem em `/home/arcanus/Workspace/dados/<projeto>/`.
* **Isolamento de Redes:** Bancos e caches residem em `<projeto>_backend_net`.
