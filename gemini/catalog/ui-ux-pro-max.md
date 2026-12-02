# Catálogo de Skills Gemini — ui-ux-pro-max

Documentação técnica da skill de inteligência de design, busca de paletas, tipografia e frameworks para o ecossistema Google Gemini / Antigravity no ambiente de desenvolvimento WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `ui-ux-pro-max`
* **Nome de Exibição:** UI/UX Pro Max - Design Intelligence Engine
* **Finalidade:**
  - Consulta local de alta performance baseada em BM25 para decisões visuais, paletas e estilos.
  - Catálogo estruturado com 79 estilos de design, 192 perfis e paletas de produtos, 74 pares de fontes e 119 diretrizes de UX.
  - Geração paramétrica de sistemas de design completos (`--design-system`) com controle de variância, movimento e densidade.
  - Recomendações stack-specific para 22 tecnologias (Tailwind, React, Next.js, Vue, Astro, Svelte, Laravel, etc.).
  - Motor em Python 3 puro utilizando exclusivamente a biblioteca padrão, com zero dependências externas via pip.

---

## 2. Repositório de Origem e Proveniência

* **Origem Canônica:** Adaptação da especificação de inteligência de design UI Pro Max para Antigravity.
* **Componentes de Dados:**
  - Catálogo de fontes: Google Fonts (`METADATA.pb`), licenças OFL e Apache 2.0.
  - Catálogo de ícones: Phosphor Icons Upstream, licença MIT.
  - Regras e heurísticas de UX: Curadoria técnica WETH para conformidade WCAG 2.2 AA.

---

## 3. Licença

* **Situação da Licença:** Aberta / Permissiva (MIT e OFL para dados de terceiros; scripts em Python sob licença permissiva corporativa WETH).
* **Política de Governança WETH:** Adequada para utilização irrestrita nos ambientes corporativos internos e múltiplos projetos gerenciados.

---

## 4. Estrutura de Arquivos e Execução Independente

```text
/home/arcanus/Workspace/skills/gemini/ui-ux-pro-max/
├── SKILL.md                       # Diretrizes, contrato de consultas e exemplos de CLI
├── data/                          # 13 arquivos CSV e 22 stacks em data/stacks/
├── references/                    # pro-rules.md e quick-reference.md
└── scripts/                       # search.py, core.py, design_system.py, validate_data.py
```

### Invocação Canônica:
```bash
python3 /home/arcanus/Workspace/skills/gemini/ui-ux-pro-max/scripts/search.py "<query>" --domain <domain>
```

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível e Homologado (Nativo)**
* **Mecanismo de Ativação:** Reconhecimento automático via YAML frontmatter padronizado em `SKILL.md`.
* **Runtime:** Python 3.8+ nativo do Linux.
