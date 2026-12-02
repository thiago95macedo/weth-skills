# Catálogo de Skills Gemini — WETH SGI Skills (`weth_sgi_skills/`)

Documentação técnica do conjunto de 5 skills especializadas para desenvolvimento, revisão e segurança de addons WETH / WETH ERP.

## 1. Skills Incluídas e Caminhos Canônicos
* **Classificação:** `weth-sgi` (`domain: weth-erp`) — ativas como Tier 1 no projeto consumidor WETH SGI e sob demanda no catálogo global (sem symlink global em `.agents/skills/`).
* **`weth-guidelines`:** `skills/gemini/weth_sgi_skills/weth-guidelines/SKILL.md` — regras de backend/ORM, `models.Constraint`, batching, controllers, XML views, QWeb e `self.env._()`.
* **`weth-web-guidelines`:** `skills/gemini/weth_sgi_skills/weth-web-guidelines/SKILL.md` — frontend Owl 3 puro (signals, `useEffect`, `useOnChange`), QWeb e SCSS em `static/src/` e `static/tests/`.
* **`weth-security`:** `skills/gemini/weth_sgi_skills/weth-security/SKILL.md` — auditoria de ACLs `ir.access`, `sudo()`, queries `SQL(...)`, rotas RPC/HTTP, CSRF e XSS.
* **`weth-review`:** `skills/gemini/weth_sgi_skills/weth-review/SKILL.md` — protocolo de revisão técnica de diffs, commits e PRs de addons WETH.
* **`weth-git`:** `skills/gemini/weth_sgi_skills/weth-git/SKILL.md` — convenções Git (`[TAG] escopo: resumo`), corpo *why-first* e higiene de PR.

## 2. Precedência
* Subordinadas aos **4 Gates** de aprovação humana e ao `AGENTS.md` local do projeto consumidor, sem criar camada de governança concorrente.
