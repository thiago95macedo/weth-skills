# Relação Rápida de Departamentos — Agency Agents

Resumo estruturado dos departamentos do catálogo `agency-agents` integrados ao catálogo compartilhado como **fontes opcionais de conhecimento especializado** (`tier: "tier-2a-agency"`, consultadas sob demanda via `SKILL.md` pelo agente principal, sem necessidade de acionar subagentes).

---

## Sumário de Departamentos

| Departamento | Domínio (`skills-index.json`) | Ícone / Tema | Exemplo de Especialistas Notáveis |
| :--- | :--- | :--- | :--- |
| **Engineering** | `engineering` | Code | `agency-frontend-developer`, `agency-backend-architect`, `agency-api-platform-engineer`, `agency-database-optimizer`, `agency-devops-automator` |
| **Specialized** | `specialized` | Sparkles | `agency-business-strategist`, `agency-mcp-builder`, `agency-workflow-architect`, `agency-codebase-archaeologist`, `agency-strategy-duel-agent` |
| **Marketing** | `marketing` | Megaphone | `agency-growth-hacker`, `agency-seo-specialist`, `agency-content-creator`, `agency-email-strategist` |
| **Game Development** | `game-development` | Gamepad2 | `agency-game-designer`, `agency-technical-artist`, sub-especialistas Unreal, Unity, Godot e Roblox |
| **GIS** | `gis` | Map | `agency-spatial-data-engineer`, `agency-web-gis-developer`, `agency-cartography-designer` |
| **Security** | `security` | ShieldCheck | `agency-application-security-engineer`, `agency-ai-generated-code-security-auditor`, `agency-cloud-security-architect`, `agency-penetration-tester` |
| **Design** | `design` | PenTool | `agency-ui-designer`, `agency-ux-architect`, `agency-brand-guardian`, `agency-ui-finish-gate-reviewer` |
| **Sales** | `sales` | TrendingUp | `agency-sales-engineer`, `agency-deal-strategist`, `agency-pipeline-analyst` |
| **Testing** | `testing` | FlaskConical | `agency-test-automation-engineer`, `agency-api-tester`, `agency-reality-checker`, `agency-accessibility-auditor` |
| **Paid Media** | `paid-media` | Target | `agency-paid-media-auditor`, `agency-ppc-strategist`, `agency-tracking-specialist` |
| **Project Management** | `project-management` | ClipboardList | `agency-senior-project-manager`, `agency-project-shepherd`, `agency-jira-workflow-steward` |
| **Academic** | `academic` | GraduationCap | `agency-statistician`, `agency-psychologist`, `agency-anthropologist` |
| **Product** | `product` | Box | `agency-product-manager`, `agency-feedback-synthesizer`, `agency-sprint-prioritizer` |
| **Spatial Computing** | `spatial-computing` | Boxes | `agency-xr-interface-architect`, `agency-xr-immersive-developer`, `agency-macos-spatial-metal-engineer` |
| **Support** | `support` | LifeBuoy | `agency-support-responder`, `agency-infrastructure-maintainer`, `agency-analytics-reporter` |
| **Finance** | `finance` | DollarSign | `agency-financial-analyst`, `agency-fpa-analyst`, `agency-tax-strategist` |
| **Healthcare** | `healthcare` | Stethoscope | `agency-clinical-evidence-agent`, `agency-sovereign-health-systems-agent` |
| **Research** | `research` | Search | `agency-research-synthesist` |

---

## Descoberta Operacional (Índice Único)

* **Índice operacional único:** `<CATALOG_ROOT>/catalog/skills-index.json` (resolvido via [path-resolution.md](path-resolution.md); cobre todos os tiers: `tier-0`, `tier-1`, `tier-2`, `tier-2a-agency`, `tier-2b-mantis`, `tier-2b-mantis-ref` e `weth-sgi`).
* **Como consultar:** Filtre via `run_command` (`python3` ou `grep` por `domain`, `tier`, `name` ou palavra-chave) e leia diretamente apenas o `SKILL.md` apontado em `canonical_path` (relativo a `<CATALOG_ROOT>/`). Nunca carregue o JSON inteiro com `read_file`.
* **Metadados upstream preservados:** `agency-agents/roster.json`, `agency-agents/divisions.json` e `agency-agents/README.upstream.md` são mantidos apenas como referência upstream e não devem ser usados para descoberta operacional.
