# Catálogo de Skills Gemini — epic-design

Documentação técnica da skill `epic-design` (Tier 1) para experiências web 2.5D orientadas a scroll e scrollytelling no ecossistema WETH.

## 1. Nome e Finalidade
* **Identificador:** `epic-design`
* **Classificação:** Tier 1 (`domain: design`)
* **Fonte Canônica:** `/home/arcanus/Workspace/skills/gemini/epic-design/SKILL.md`
* **Finalidade:**
  - Construção de landing pages e showcases imersivos com parallax em 6 níveis de profundidade, pinned sections, stacking cards, timelines vinculadas ao scroll e clip-path reveals sem WebGL.

## 2. Origem e Licença
* **Origem Upstream:** `Cozythecoder/frontend-design-md`
* **Licença:** MIT

## 3. Restrições WETH
* **Dispensável/Evitar em Dashboards Operacionais:** Não utilizar parallax pesado em telas operacionais densas; respeitar sempre `@media (prefers-reduced-motion: reduce)` conforme `frontend-ui-engineering`.
