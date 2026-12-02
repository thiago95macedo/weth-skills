# Catálogo de Skills Gemini — opendata-api

Documentação técnica da skill `opendata-api` (Tier 2 — Sob Demanda) para consulta de datasets públicos via API REST/SQL.

## 1. Nome e Finalidade
* **Identificador:** `opendata-api`
* **Classificação:** Tier 2 (`domain: data`, sem symlink global em `.agents/skills/`)
* **Fonte Canônica:** `/home/arcanus/Workspace/skills/gemini/opendata-api/SKILL.md`
* **Finalidade:**
  - Consulta de datasets em Parquet via API REST com suporte a DuckDB (filtros, ordenação, agregação, inspeção de colunas e exportação JSON/CSV/TSV/XLSX).

## 2. Ativação
* Consultada sob demanda via `skills-index.json` em tarefas de pesquisa, ingestão ou análise com datasets públicos (FRED, OWID, etc.).
