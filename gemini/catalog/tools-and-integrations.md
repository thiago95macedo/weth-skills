# Catálogo de Ferramentas e Integrações Auxiliares — WETH Dev Environment

Este documento cataloga as ferramentas técnicas, servidores MCP (Model Context Protocol), utilitários de linha de comando e subsistemas do ambiente WETH que atuam em conjunto com as skills e especialistas do Gemini/Antigravity.

---

## 1. Servidores MCP Ativos e Disponíveis

Os servidores MCP fornecem ferramentas acionáveis (*tool calling*) diretamente ao Antigravity. Os seguintes servidores estão homologados e operacionais no host:

### A. `chrome-devtools` (Google Chrome DevTools MCP)
* **Natureza:** Servidor MCP oficial de automação de navegador e inspeção web.
* **Ferramentas Exportadas:** `navigate_page`, `click`, `type_text`, `take_screenshot`, `evaluate_script`, `list_network_requests`, `get_console_message`, `lighthouse_audit`.
* **Uso pelos Especialistas:**
  - `agency-frontend-developer` e `frontend-ui-engineering`: Auditoria de renderização, contraste visual e validação de acessibilidade.
  - `agency-test-automation-engineer`: Execução de fluxos visuais e captura de telas de validação.
  - `agency-performance-benchmarker`: Análise de Core Web Vitals e Largest Contentful Paint (LCP).

### B. `whm`, `whmcs` e `cpanel` (Infraestrutura de Hospedagem WETH)
* **Natureza:** Servidores MCP locais em `/home/arcanus/Workspace/mcp-server/` dedicados à gestão da plataforma HostWETH.
* **Ferramentas Exportadas:**
  - `whm_*`: Listagem e modificação de contas, pacotes, status de serviços, zonas DNS e recursos de servidor.
  - `whmcs_*`: Gestão e consulta de clientes, faturas, produtos, serviços, transações e tickets.
  - `cpanel_*`: Operações de arquivos, UAPI e automações de hospedagem de clientes.
* **Uso pelos Especialistas:**
  - `agency-backend-architect` e `agency-payments-billing-engineer`: Diagnóstico e automação de fluxos de faturamento HostWETH.
  - `workspace-infrastructure`: Auditoria e correlação de contas e serviços de infraestrutura.

---

## 2. Ferramental de Testes e Automação

### A. Playwright (Validação Automatizada de Navegador)
* **Situação Atual:** Utilitário e biblioteca de automação para testes E2E e headless browsers.
* **Diferenciação:** Não se trata de uma skill autônoma de Markdown, mas de uma ferramenta de execução técnica utilizada pelos agentes do departamento de **Testing** (`agency-test-automation-engineer` e `agency-api-tester`).
* **Modo de Operação:** Utilizado via scripts de teste em Node.js dentro dos containers ou comandos de terminal em tarefas pontuais de validação.

---

## 3. Ferramentas de Diagramação e Modelagem

### A. Mermaid Diagrams (Nativo Antigravity)
* **Natureza:** Motor nativo de renderização de diagramas Markdown suportado pelo Antigravity e IDE.
* **Tipos de Diagramas Suportados:**
  - `flowchart TD` / `flowchart LR` (Topologias de rede Docker, roteamento Caddy);
  - `sequenceDiagram` (Fluxos de autenticação, transações WHMCS e chamadas de API);
  - `erDiagram` (Esquemas de bancos de dados relacionais MariaDB/PostgreSQL);
  - `stateDiagram-v2` (Ciclos de vida de faturas, contas e estados de containers).
* **Uso pelos Especialistas:** `agency-software-architect`, `agency-database-optimizer`, `weth-agent-coordination`.

---

## 4. Registro de Ferramentas Opcionais / Arquivadas

### A. `archify` (Incompatível / Não Integrada)
* **Documentação Detalhada:** [`catalog/archify.md`](./archify.md)
* **Situação:** Incompatível no momento com Google Gemini / Antigravity (suporte exclusivo a DeepSeek e Hermes no upstream). Não instalada para evitar poluição com pacotes binários. Alternativa oficial: diagramas Mermaid nativos.

### B. `mobile-mcp` (Servidor MCP Opcional)
* **Documentação Detalhada:** [`catalog/mobile-mcp.md`](./mobile-mcp.md)
* **Situação:** Não instalado nesta etapa. Projetado para automação em dispositivos e emuladores físicos Android/iOS, escopo desnecessário para o Dashboard Web desktop.
