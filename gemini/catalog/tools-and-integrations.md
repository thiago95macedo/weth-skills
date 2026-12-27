# Catálogo de Ferramentas e Integrações Auxiliares — WETH Dev Environment

Este documento cataloga as ferramentas técnicas, servidores MCP (Model Context Protocol), utilitários e subsistemas do ambiente WETH. Ele diferencia **recursos ativos na sessão** de **entradas presentes em disco** e **documentos de referência não instalados**.

---

## 1. Servidores MCP Ativos na Sessão

Os servidores abaixo expõem ferramentas acionáveis diretamente ao Antigravity:

### A. Engenharia Web, Inspeção e UI
* **`chrome-devtools`:** automação de navegador e inspeção real (`navigate_page`, `click`, `take_screenshot`, `evaluate_script`, `list_network_requests`, `get_console_message`, `lighthouse_audit`, `performance_*`). Usado por **Qualidade** (`QA`, `Performance`) e **Frontend** (`impeccable`).
* **`shadcn`:** consulta de registries, componentes e comandos de instalação para projetos React/Tailwind com `components.json`.
* **`openlanding`**, **`8b`**, **`inspo`**, **`unsplash`:** fontes externas opcionais (Nível 5) para referências visuais, prototipagem *one-page* (sem enviar dados confidenciais) e fotografia real com atribuição.

### B. Navegação Estrutural de Código
* **`graphify`:** consultas ao grafo persistente `graphify-out/` (`query_graph`, `get_node`, `get_neighbors`, `get_community`, `god_nodes`, `shortest_path`, `affected`, `triage_prs`).

### C. Infraestrutura de Hospedagem e Edge
* **`cloudflare`:** DNS, Workers, Pages, D1, KV, R2, Tunnels e Turnstile.
* **`whm`, `whmcs` e `cpanel`:** gestão de contas, planos, DNS, faturamento, tickets e arquivos de hospedagem. **Atenção ao escopo:** o MCP `cpanel` opera sobre a conta configurada no servidor MCP; contas de clientes isoladas podem exigir API/token dedicado fora do MCP padrão.

### D. Outros MCPs Ativos
* **`codemode`:** execução/descoberta programática de ferramentas.
* **`gupy-candidates`:** consultas de vagas e empresas (domínio específico).

---

## 2. Entradas MCP em Disco (Não Carregadas por Padrão na Sessão)

Diretórios existentes em `~/.gemini/antigravity/mcp/` que **não** devem ser assumidos como ativos sem confirmação na sessão atual:
* `data-agent-kit-plugin_*` (12 servidores de dados GCP).
* `gemini-api_gemini-api-docs`, `google-health-developer_HealthDevelopers`, `google-home-developer_HomeDevelopers`.
* `n8n` (plugin `n8n-skills` desabilitado em `sources.json`), `thunderbird`, `weth`.
* Duplicatas de diretório em disco: `chrome_devtools`, `cloudflare_cloudflare`.

---

## 3. Subagentes Embutidos do Runtime

Não há agentes persistentes customizados em `~/.gemini/config/agents/`. A delegação real usa apenas os recursos embutidos da sessão:
* **`research`:** *read-only*, sem rede — indicado para levantamentos amplos e revisão independente estática.
* **`self`:** contexto isolado com as mesmas ferramentas — indicado para revisão independente (*read-only* por instrução explícita) ou subtarefas com contrato fechado.
* **`browser`:** automação visual/interativa via Chrome DevTools para validação real de UI.
* **`image-generator`:** geração/edição de assets visuais.

---

## 4. Diagramação e Ferramentas de Validação

* **Mermaid Diagrams (Nativo Antigravity):** `flowchart`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`, `classDiagram` para topologias (Dokploy/Traefik), fluxos e schemas.
* **Playwright / linters / suites locais:** executados via terminal dentro dos projetos ou containers correspondentes quando presentes.

---

## 5. Registro de Ferramentas Opcionais / Não Instaladas

* **`archify`** ([`catalog/archify.md`](./archify.md)): incompatível com Gemini/Antigravity no upstream; alternativa oficial é Mermaid nativo.
* **`mobile-mcp`** ([`catalog/mobile-mcp.md`](./mobile-mcp.md)): não instalado; avaliar apenas se houver demanda real de projeto mobile.
