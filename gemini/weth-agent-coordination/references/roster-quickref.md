# Guia Rápido de Roteamento — Frentes e Recursos Reais

Este arquivo aponta exclusivamente para as **frentes reais**, **camadas ativas** e **índices canônicos** do ambiente.

---

## 1. Atalho por Frente Especializada

Para atribuições completas, matriz de 12 funções, faixas de risco e regras de revisão independente, consulte [engineering-org-and-governance.md](engineering-org-and-governance.md).

| Frente | Competências | Onde Consultar Primeiro |
| :--- | :--- | :--- |
| **Orquestração** | Tech Lead | `weth-agent-coordination/SKILL.md`, `superpowers` (`brainstorming`, `writing-plans`), `graphify` |
| **Engenharia** | DBA · Backend · Frontend · Mobile | `skills-index.json` (`weth-sgi`, `whmcs`, `design`, `frontend`) + `modern-web-guidance` + `cloudflare` *(DBA genérico/Backend genérico = parciais; Mobile = inexistente)* |
| **Qualidade** | QA · Performance | Plugins `superpowers` (`test-driven-development`, `systematic-debugging`, `verification-before-completion`), `chrome-devtools-plugin` (`a11y-debugging`, `cookie-debugging`, `web-perf`, `debug-optimize-lcp`, `memory-leak-debugging`), subagente `browser` |
| **Segurança** | AppSec · Code Review | `skills-index.json` (`tier-0`, `security`: `professional-technical-operations`, `security-audit`, `mantis-*`, `weth-security`, `weth-review`) + `superpowers` (`requesting-code-review`) + subagentes `research`/`self` (*read-only*) |
| **Operações** | DevOps · SRE · Technical Writer | `workspace-infrastructure`, plugin `cloudflare`, `gcloud`, `weth-project-onboarding`, MCPs `cpanel`/`whm`/`whmcs` *(SRE = lacuna futura)* |

---

## 2. Descoberta Canônica (3 Camadas)

1. **Catálogo compartilhado WETH (`skills-index.json`):** 35 skills (`tier-0`, `tier-1`, `tier-2`, `tier-2b-mantis`, `tier-2b-mantis-ref`, `weth-sgi`). Resolva `<CATALOG_ROOT>` via [path-resolution.md](path-resolution.md), filtre via `run_command` (`python3`/`grep`) e leia apenas o `SKILL.md` indicado em `canonical_path`.
2. **Plugins do Marketplace e skills globais (`sources.json`):** 13 plugins registrados (`12` habilitados, `n8n-skills` desabilitado) e skill global `graphify`.
3. **Ferramentas e MCPs:** ver `<CATALOG_ROOT>/catalog/tools-and-integrations.md` (distingue recursos ativos na sessão vs. presentes apenas em disco).
