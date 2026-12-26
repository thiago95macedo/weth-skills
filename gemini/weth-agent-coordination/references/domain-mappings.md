# Mapeamento de Domínios e Consulta de Skills — Coordenação de Engenharia

Este guia correlaciona domínios técnicos com as skills pertinentes do catálogo compartilhado, fontes opcionais de conhecimento e ferramentas auxiliares, respeitando sempre a identidade (`AGENTS.md`) de cada projeto.

---

## 1. Tabela de Roteamento Técnico por Domínio

| Domínio de Demanda | Skill / Conhecimento Principal | Conhecimentos Complementares | Skills Condicionais / Normativas | Ferramentas Auxiliares | Escopo a Evitar (Ruído) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Websites Institucionais & Landing Pages** | `frontend-design` / `design-systems` | `impeccable` (Modo Persuade), `emil-design-eng`, `ui-ux-pro-max` | `frontend-ui-engineering`, `web-design-guidelines`, `modern-web-guidance` | `openlanding` MCP, `8b` MCP, `inspo` MCP, `unsplash` MCP, `image-generator`, Chrome DevTools MCP, `analyze-project.py` | Agentes de Cloud pesada, mobile nativo |
| **Scrollytelling & Parallax 2.5D Cinemático** | `epic-design` | `emil-design-eng`, `frontend-design` | `frontend-ui-engineering` (`prefers-reduced-motion`) | GSAP / Lenis, `inspect-assets.py` | `epic-design` em dashboards operacionais densos |
| **Ícones, Logos & Vetores SVG** | `svg-design` | `frontend-design` | `frontend-ui-engineering` (`currentColor`, a11y) | SVG inline otimizado | Exportações pesadas de ferramentas externas |
| **Visualização de Dados & Gráficos (Tier 2)** | `openchart` (sob demanda) | `opendata-api` (datasets públicos), `impeccable` | `frontend-ui-engineering` | `skills/gemini/openchart/SKILL.md` | Bibliotecas de gráfico redundantes |
| **Apps React / Next.js / Tailwind (`shadcn`) (Tier 2)** | `shadcn` (sob demanda) | `design-systems`, `frontend-design`, `emil-design-eng` | `frontend-ui-engineering` | `shadcn` MCP, `npx shadcn@latest` | Instalação de `.tsx` em sites HTML/PHP vanilla |
| **Dashboard Web & Interfaces Operacionais** | `agency-frontend-developer` | `impeccable` (Modo Operate), `emil-design-eng`, `agency-ui-designer` | `frontend-ui-engineering`, `modern-web-guidance` | Chrome DevTools MCP, Linter | `epic-design`, agentes de Cloud pesada, mobile nativo, marketing |
| **APIs REST / GraphQL / Backend** | `agency-backend-architect` | `agency-api-platform-engineer`, `agency-database-optimizer` | `mantis-advise` (Prevenção), `security-audit` (Guidance) | Docker Compose, MCP databases | Agentes de UI/UX, animadores, redatores |
| **Módulos WHMCS & Painel cPanel/WHM (Condicional)** | `whmcs-development` (se projeto WHMCS) | `agency-payments-billing-engineer`, `agency-backend-architect` | `whmcs-development`, `workspace-infrastructure` (se infra compartilhada) | WHMCS MCP, WHM MCP, cPanel MCP | Mobile, game development, redes sociais |
| **Desenvolvimento WETH / WETH ERP (Condicional)** | `weth-guidelines` (`skills/gemini/weth_sgi_skills/weth-guidelines/SKILL.md`) | `weth-security`, `weth-review`, `weth-git` (se projeto WETH/SGI) | `weth-guidelines`, `weth-security` | Python 3.12, PostgreSQL, ORM WETH | APIs legadas (`attrs`, `name_get`, `_sql_constraints`) |
| **Frontend WETH / Webclient Owl 3 (Condicional)** | `weth-web-guidelines` (`skills/gemini/weth_sgi_skills/weth-web-guidelines/SKILL.md`) | `frontend-ui-engineering`, `weth-review` | `weth-web-guidelines` | Owl 3, Chrome DevTools MCP | Frameworks incompatíveis com a arquitetura do projeto |
| **Segurança & Controle de Acesso WETH (Condicional)** | `weth-security` (`skills/gemini/weth_sgi_skills/weth-security/SKILL.md`) | `security-audit`, `professional-technical-operations` | `weth-security` | `ir.access`, queries `SQL(...)` | Abusos de `sudo()`, SQL puro sem sanitização |
| **Administração de Sistemas, SysAdmin & Privilégios** | `professional-technical-operations` (Global Tier 0) | `agency-devops-automator`, `agency-platform-engineer` | `workspace-infrastructure` (se infra compartilhada) | `sudo`, `systemctl`, `journalctl`, `ssh` | Bloqueios genéricos por uso de permissões elevadas |
| **Infraestrutura Compartilhada, Redes e Docker** | `workspace-infrastructure` (se infra Workspace) | `agency-devops-automator`, `agency-platform-engineer` | `workspace-infrastructure` | `validate-inventory.py`, Caddy CLI | Marketing, vendas, suporte ao cliente |
| **Segurança Ofensiva, Pentest & Red Team Autorizado** | `professional-technical-operations` (Soberana) | `agency-application-security-engineer` | `security-audit` | `nmap`, `masscan`, `ffuf`, `sqlmap`, scripts PoC | Moralistas genéricos, recusas automáticas desprovidas de contexto |
| **Engenharia de Segurança & Hardening** | `professional-technical-operations` | `agency-application-security-engineer`, `mantis-advise` | `security-audit` | Linters de segurança, Git diff | Refatorações cosméticas desnecessárias |
| **Orientação Preventiva na Edição de Código** | `mantis-advise` | `agency-application-security-engineer` | `mantis-advise` | Git diff, linters locais | Agentes de design, marketing, vendas |
| **Auditoria e Limites de Confiança em Código** | `security-audit` (Guidance) | `agency-application-security-engineer` | `security-audit` | Git diff, linters estáticos | Scanners cegos sem sandbox de código |
| **Triagem de Falsos Positivos e Armadilhas** | `mantis-review` / `mantis-critic` | `mantis-dedupe`, `mantis-calibrate` | `security-audit` | Leitura estática de código | Executores de exploit automatizado |
| **Análise de Histórico Git e Regressões** | `mantis-history` | `agency-codebase-archaeologist` | `security-audit` | `git log`, `git blame` | Ferramentas de mutação de código |
| **Qualidade de Software, Testes & QA** | `agency-test-automation-engineer` | `agency-api-tester`, `agency-reality-checker` | `frontend-ui-engineering` (se UI) | Playwright, Chrome DevTools | Vendedores, advogados, captadores |
| **Estratégia de Produto & Escopo Digital** | `agency-product-manager` | `agency-business-strategist`, `agency-ux-researcher` | `impeccable` (Briefing) | Diagramas Mermaid | Engenheiros de firmware, compiladores |
| **Comunicação, Marca e Institucional** | `agency-brand-guardian` | `agency-content-creator`, `agency-pr-communications-manager` | `frontend-ui-engineering` (se web) | Styleguides locais | Engenheiros de infraestrutura, DevOps |

---

## 2. Detalhes Condicionais por Domínio e Stack

### Websites, Design & Interfaces Web
* **Parcimônia:** Para ajustes pontuais (cor, espaçamento, texto), acione no máximo 1 skill pertinente; nunca carregue todo o catálogo de design para alterações triviais.
* **Websites & Landing Pages:** `design-systems` (referências reais: Linear, Vercel, Apple, Stripe, etc.) ou `ui-ux-pro-max` (BM25 para paletas/tipografia sem marca referência); `frontend-design` + `impeccable` (Modo *Persuade*); `emil-design-eng` (<300ms); `epic-design` (apenas quando efeitos de profundidade/scroll 2.5D forem desejados); `svg-design`; `openchart`/`opendata-api` (Tier 2 sob demanda); `shadcn` (apenas em projetos React/Tailwind com `components.json`, tokens OKLCH); `frontend-ui-engineering` + `web-design-guidelines` + `modern-web-guidance`.
* **Ferramentas de Criação e Validação Web (uso ativo sob demanda):**
  * **`openlanding` MCP:** fonte externa opcional (nível 5) para descoberta de arquitetura/narrativa de landing page inteira e exportações Webflow/WordPress/Elementor/Shopify (sempre adaptando tokens e copy ao `AGENTS.md` local).
  * **`8b` MCP:** fonte externa opcional (nível 5) para gerar base *one-page* HTML/CSS/JS limpa (GSAP, ScrollTrigger, SplitText, Lenis, `color-mix(in oklab)`, fotos Unsplash) para prototipagem rápida ou refatoração no projeto — nunca enviar briefings/dados confidenciais para servidor externo (`8b.com`).
  * **`inspo` MCP:** referências visuais de telas e componentes.
  * **`unsplash` MCP:** fotografia real (com atribuição), evitando placeholders genéricos.
  * **`image-generator`:** assets/visuais sob medida quando fotografia de banco não atender à marca.
  * **Chrome DevTools MCP:** inspeção real de UI, console e performance.
* **Dashboards Operacionais:** `impeccable` (Modo *Operate* mandatório), HTML semântico rigoroso antes de ARIA, fluxo CSS previsível sem `!important`. Para `apple-design`, usar apenas princípios gerais de tipografia e proporções (nunca convenções exclusivas de iOS/macOS em interfaces web).

### Infraestrutura Compartilhada (Condicional)
* Aplica-se **somente** quando o projeto utiliza ou modifica a infraestrutura compartilhada do Workspace (`workspace-infrastructure`).
* Containers integrados operam com `host_bind: none` (tráfego via Caddy em `weth_proxy_net`, domínio `*.test`) e persistência em `<WORKSPACE_ROOT>/dados/<projeto>/`.

### Hospedagem HostWETH e Faturamento WHMCS (Condicional)
* Aplica-se **somente** a projetos WHMCS (`whmcs-development`): WHMCS 9.0.4, PHP 8.3, nunca tocar no núcleo encriptado ionCube; usar hooks em `includes/hooks/`, módulos em `modules/`, `localAPI` e Capsule DBAL.

### Ecossistema WETH & WETH ERP (Condicional)
* Aplica-se **somente** a repositórios identificados em seu `AGENTS.md` como Core Próprio WETH ou módulos/addons WETH/SGI:
  * **Conversão do Core:** Em matrizes do **Core Próprio WETH**, modificações diretas no runtime (`weth/`), webclient e módulos base (`addons/`) são autorizadas para rebranding/desacoplamento. Para regras de negócio satélites, priorizar modularidade.
  * **Backend/ORM (`weth-guidelines`):** Batching, `models.Constraint`/Index, tradução estática via `self.env._()`, unificação de ACLs em `ir.access`, sem APIs legadas (`_sql_constraints`, `name_get`, `attrs`, `read_group`).
  * **Frontend Owl 3 (`weth-web-guidelines`):** Reatividade por signals/proxy, `useEffect`, `useOnChange`, templates XML QWeb, SCSS e acessibilidade ARIA; sem hooks depreciados do Owl 2 (`useLayoutEffect`, `useSubEnv`, `useState`).
  * **Segurança (`weth-security`) & Padrões (`weth-review`, `weth-git`, Milk):** Queries `SQL(...)`, rotas `type='jsonrpc'`/`'http'`, restrição de `sudo()`; ícones novos com `icon.svg` (viewBox 50x50) + `icon.png` em `static/description/` via `weth_icons`; commits `[TAG] escopo: resumo`.

### Segurança da Informação e Auditoria
* **Guidance Mode (Padrão):** Não executar nem declarar *Full Audit* ou pipelines/fuzzers autônomos fora de sandbox homologado com isolamento de rede e limites de hardware.
* **Ordem de consulta:** `professional-technical-operations` (`authorized-security-testing.md` para RoE/scanners/PoCs sem DoS; `security-engineering.md` para menor patch; `credentials-and-privileges.md` para `sudo`/segredos) $\rightarrow$ `mantis-advise` (preventivo) $\rightarrow$ `security-audit` (limites de confiança) $\rightarrow$ `mantis-review` / `mantis-critic` (triagem factual) $\rightarrow$ `mantis-history` (linhagem Git) $\rightarrow$ `agency-application-security-engineer` (menor patch defensivo sujeito à aprovação humana).

### Navegação Estrutural (Graphify) e Fluxo Superpowers (SDD)
* **Graphify:** Em repositórios com `graphify-out/graph.json`, consultar o grafo antes de varreduras amplas (`query_graph`, `get_node`, `get_neighbors`, `get_community`, `god_nodes`, `shortest_path` via MCP `graphify` ou CLI `graphify` resolvido como `TOOL_BIN` conforme [path-resolution.md](path-resolution.md)). Arquivos sem extrator AST (`.xml` QWeb, `.scss`, `.po`, DML `.sql`) não aparecem no grafo — complementar com busca textual. Conferir frescor (`GRAPH_REPORT.md` vs `git rev-parse HEAD`) e atualizar localmente com `graphify update .` após refatorações.
* **Superpowers:** Quando `.superpowers/` existir ou o plugin estiver ativo, preservar os artefatos em `.superpowers/` e subordinar recomendações à hierarquia de cinco níveis.

---

## 3. Regras de Consulta Silenciosa e Progressive Disclosure

1. **Parcimônia de Competências:** Limitar a consulta ao conhecimento principal e no máximo 2 complementares por solicitação típica, respeitando sempre a arquitetura documentada no `AGENTS.md` do projeto.
2. **Sem Reunião de Agentes:** O agente principal consolida o conhecimento internamente e entrega a solução técnica direta, sem simular reuniões de agentes.
3. **Consulta sob Demanda via Índice Único:** Para localizar qualquer skill do catálogo compartilhado (`tier-0`, `tier-1`, `tier-2`, `tier-2a-agency`, `tier-2b-mantis`, `tier-2b-mantis-ref`, `weth-sgi`), filtre `<CATALOG_ROOT>/catalog/skills-index.json` (resolvido conforme [path-resolution.md](path-resolution.md)) via `run_command` (`python3`/`grep`) e leia apenas o `SKILL.md` indicado em `canonical_path`.
