# Mapeamento de Domínios e Seleção de Especialistas — WETH (Atualizado)

Este guia correlaciona os domínios técnicos mais comuns nos projetos WETH com os especialistas recomendados, competências complementares e ferramentas auxiliares.

---

## 1. Tabela de Roteamento Técnico por Domínio

| Domínio de Demanda | Especialista Principal | Especialistas Complementares | Skills WETH Obrigatórias | Ferramentas Auxiliares | Agentes a Evitar (Ruído) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Websites Institucionais & Landing Pages** | `frontend-design` / `design-systems` | `impeccable` (Modo Persuade), `emil-design-eng`, `ui-ux-pro-max` | `frontend-ui-engineering`, `web-design-guidelines` | Chrome DevTools MCP, `analyze-project.py` | Agentes de Cloud pesada, mobile nativo |
| **Scrollytelling & Parallax 2.5D Cinemático** | `epic-design` | `emil-design-eng`, `frontend-design` | `frontend-ui-engineering` (`prefers-reduced-motion`) | GSAP / Lenis, `inspect-assets.py` | `epic-design` em dashboards operacionais densos |
| **Ícones, Logos & Vetores SVG** | `svg-design` | `frontend-design` | `frontend-ui-engineering` (`currentColor`, a11y) | SVG inline otimizado | Exportações pesadas de ferramentas externas |
| **Visualização de Dados & Gráficos (Tier 2)** | `openchart` (sob demanda) | `opendata-api` (datasets públicos), `impeccable` | `frontend-ui-engineering` | `skills/gemini/openchart/SKILL.md` | Bibliotecas de gráfico redundantes |
| **Apps React / Next.js / Tailwind (`shadcn`) (Tier 2)** | `shadcn` (sob demanda) | `design-systems`, `frontend-design`, `emil-design-eng` | `frontend-ui-engineering` | `shadcn` MCP, `npx shadcn@latest` | Instalação de `.tsx` em sites HTML/PHP vanilla |
| **Dashboard Web & Interfaces Operacionais** | `agency-frontend-developer` | `impeccable` (Modo Operate), `emil-design-eng`, `agency-ui-designer` | `frontend-ui-engineering` | Chrome DevTools MCP, Linter | `epic-design`, agentes de Cloud pesada, mobile nativo, marketing |
| **APIs REST / GraphQL / Backend** | `agency-backend-architect` | `agency-api-platform-engineer`, `agency-database-optimizer` | `mantis-advise` (Prevenção), `security-audit` (Guidance) | Docker Compose, MCP databases | Agentes de UI/UX, animadores, redatores |
| **Módulos WHMCS & Painel cPanel/WHM** | `whmcs-development` (Soberana) | `agency-payments-billing-engineer`, `agency-backend-architect` | `whmcs-development`, `workspace-infrastructure` | WHMCS MCP, WHM MCP, cPanel MCP | Agentes de mobile, game development, redes sociais |
| **Orquestração Multiagente & Fluxo Superpowers** | `weth-multi-agent-workflow` | `weth-agent-coordination`, `mantis-architecture`, `mantis-review` | `weth-multi-agent-workflow`, `professional-technical-operations` | `/home/arcanus/Workspace/skills/gemini/catalog/skills-index.json`, Git worktrees | Subagentes redundantes para tarefas simples de 1 arquivo |
| **Desenvolvimento WETH / WETH ERP (Backend & ORM)** | `weth-guidelines` (`skills/gemini/weth_sgi_skills/weth-guidelines/SKILL.md`) | `weth-security` (`skills/gemini/weth_sgi_skills/weth-security/SKILL.md`), `weth-review` (`skills/gemini/weth_sgi_skills/weth-review/SKILL.md`), `weth-git` (`skills/gemini/weth_sgi_skills/weth-git/SKILL.md`) | `weth-guidelines`, `weth-security` | Python 3.12, PostgreSQL, ORM WETH | APIs legadas (`attrs`, `name_get`, `_sql_constraints`), dependências fora de requirements.txt |
| **Frontend WETH / WETH Webclient (Owl 3 & QWeb)** | `weth-web-guidelines` (`skills/gemini/weth_sgi_skills/weth-web-guidelines/SKILL.md`) | `frontend-ui-engineering`, `weth-review` (`skills/gemini/weth_sgi_skills/weth-review/SKILL.md`) | `weth-web-guidelines` | Owl 3, Chrome DevTools MCP | Frameworks incompatíveis (React, Vue, jQuery) |
| **Segurança & Controle de Acesso WETH** | `weth-security` (`skills/gemini/weth_sgi_skills/weth-security/SKILL.md`) | `security-audit`, `professional-technical-operations` | `weth-security` | `ir.access`, queries `SQL(...)` | Abusos de `sudo()`, SQL puro sem sanitização |
| **Administração de Sistemas, SysAdmin & Privilégios** | `professional-technical-operations` (Soberana) | `agency-devops-automator`, `agency-platform-engineer` | `workspace-infrastructure` (Rede WETH) | `sudo`, `systemctl`, `journalctl`, `ssh` | Bloqueios genéricos por uso de permissões elevadas |
| **Infraestrutura Local, Redes e Docker** | `workspace-infrastructure` | `agency-devops-automator`, `agency-platform-engineer` | `workspace-infrastructure` (Soberana) | `validate-inventory.py`, Caddy CLI | Agentes de marketing, vendas, suporte ao cliente |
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

## 2. Regras de Ativação Silenciosa e Progressive Disclosure

1. **Parcimônia de Especialistas:** Limitar a seleção ao especialista principal e no máximo 2 complementares por solicitação típica.
2. **Sem Reunião de Agentes:** Não introduza a resposta dizendo *"O especialista X e o especialista Y se reuniram..."*. Apresente diretamente a solução técnica consolidada.
3. **Consulta sob Demanda:** Se o coordenador selecionar um especialista do Tier 2 (Agency Agents ou Mantis), o Gemini lê o respectivo `SKILL.md` diretamente via tool de leitura de arquivo, aplicando seus conhecimentos de forma transparente ao usuário.
