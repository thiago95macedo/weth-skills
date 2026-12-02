# Catálogo de Skills Gemini — emil-design-eng

Documentação técnica da skill de engenharia de movimento, física de transições e microinterações web para o ecossistema Google Gemini / Antigravity no ambiente de desenvolvimento WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `emil-design-eng`
* **Nome de Exibição:** Emil Design Engineering - Fluid Motion & Micro-Interactions
* **Finalidade:**
  - Engenharia de microinterações e transições fluidas para web interfaces.
  - Dinâmica cinemática: limites de duração (<300ms), veto a `ease-in` em entradas, escala contida (`scale(0.96)` a `1.0`).
  - Execução restrita à GPU (composite-only): proíbe animação de propriedades que forçam layout reflow (`width`, `height`, `top`, `left`).
  - Feedback tátil em botões e estados interativos (`:active:scale-95`).
  - Respeito mandatório à acessibilidade via `@media (prefers-reduced-motion: reduce)`.
  - Desacoplada de frameworks proprietários mobile (foco em Web Standards, CSS transitions, Tailwind e Web APIs).

---

## 2. Repositório de Origem e Proveniência

* **Origem Canônica:** `https://github.com/emilkowalski/skills`
* **Autor / Organização:** Emil Kowalski (ex-Vercel, Linear, criador de bibliotecas como Sonner e Vaul).

---

## 3. Licença

* **Situação da Licença:** Licença MIT explícita.
* **Uso:** Totalmente permissiva para uso comercial, adaptação e redistribuição interna mantendo os créditos originais.

---

## 4. Estrutura de Arquivos

```text
/home/arcanus/Workspace/skills/gemini/emil-design-eng/
├── SKILL.md                                        # Princípios de cinemática, regras de GPU e checklist
└── references/
    └── motion-cheatsheet.md                        # Curvas bézier, tokens de duração e padrões de código
```

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível (Nativo)**
* **Mecanismo de Ativação:** Reconhecimento automático via YAML frontmatter padronizado em `SKILL.md`.
* **Zero Dependências:** Puramente normativa com padrões de CSS e Vanilla JS.
