# Catálogo de Skills Gemini — weth-multi-agent-workflow

Documentação técnica da skill `weth-multi-agent-workflow` (Tier 1) para orquestração multiagente alinhada ao método Superpowers.

## 1. Nome e Finalidade
* **Identificador:** `weth-multi-agent-workflow`
* **Classificação:** Tier 1 (`domain: orchestration`)
* **Fonte Canônica:** `/home/arcanus/Workspace/skills/gemini/weth-multi-agent-workflow/SKILL.md`
* **Symlink Local:** `/home/arcanus/Workspace/skills/.agents/skills/weth-multi-agent-workflow`
* **Finalidade:**
  - Integrar os 5 perfis de agentes WETH (`orchestrator`, `architect`, `developer`, `qa-security`, `reviewer`) às disciplinas Superpowers: triagem sob demanda, ledger persistente, paralelismo seguro em Git worktrees, revisão em dois estágios (Spec Compliance + Code Quality) e verificação com evidência literal antes de concluir.

## 2. Governança e Descoberta
* Utiliza `weth-agent-coordination` e `/home/arcanus/Workspace/skills/gemini/catalog/skills-index.json` para descoberta progressiva de skills sem sobrecarregar o contexto.
* Sujeita integralmente aos **4 Gates** obrigatórios de aprovação humana e às regras do `.agents/hooks.json`.
