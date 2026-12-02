# Catálogo Central de Skills, Governança e Especialistas Gemini — WETH Dev Environment

Este repositório centraliza, organiza e padroniza as habilidades (*skills*), guias operacionais, especialistas multidisciplinares e integrações de ferramentas adotadas no ecossistema **Google Gemini / Antigravity** para os projetos de desenvolvimento da WETH.

A fonte canônica de todas as skills é o diretório:

```text
/home/arcanus/Workspace/skills/gemini/
```

---

## 1. Arquitetura de Descoberta em Dois Níveis (Resolução do Context Budget)

Para eliminar o corte de orçamento de contexto no prompt de sistema (`Context Budget Limits`), o ecossistema WETH adota uma arquitetura em dois níveis:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                      Ponto de Entrada Normativo: AGENTS.md                             │
│       Instrui o Gemini a consultar weth-agent-coordination em todas as sessões         │
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │
                                            ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        Tier 1: Núcleo Ativo no Antigravity                             │
│                  Disponibilizadas via symlinks em .agents/skills/                      │
│                                                                                        │
│  0. professional-technical-operations (Governança Transversal: Privilégios & Pentest)  │
│  1. weth-agent-coordination (Camada Central de Roteamento Contextual)                  │
│  2. workspace-infrastructure (Governança Docker, DNS *.test, Caddy HTTPS)              │
│  3. whmcs-development (Regras inegociáveis do WHMCS 9.0.4, ionCube, Capsule DBAL)      │
│  4. frontend-ui-engineering (HTML semântico, acessibilidade, CSS modular)              │
│  5. impeccable (Direção de arte, refinamento e Modo Operate para dashboards)           │
│  6. security-audit (Auditoria defensiva Cloudflare, limites de confiança)              │
│  7. mantis-advise (Consultor proativo de segurança e desenvolvimento seguro Google)    │
│  8. apple-design (Princípios de tipografia, proporção e hierarquia visual)             │
│  9. weth-project-onboarding (Onboarding de Projetos Novos e Legados em 2 Fases)        │
│ 10. ui-ux-pro-max (Inteligência de Design local BM25, 192 paletas, 22 stacks)          │
│ 11. frontend-design (Direção estética intencional, anti-slop e contrato de tokens)    │
│ 12. emil-design-eng (Engenharia de movimento, cinemática web e GPU 60fps)              │
│ 13. design-systems (59 DESIGN.md reais, auto-detecção e quality gates)                 │
│ 14. epic-design (Scrollytelling 2.5D, parallax em 6 níveis e timelines de scroll)      │
│ 15. svg-design (Criação manual e otimização de ícones e logos SVG)                     │
│ 16. web-design-guidelines (Auditoria de conformidade de interface web)                 │
│ 17. weth-multi-agent-workflow (Fluxo padrão WETH × Superpowers e worktrees isolados)   │
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │
                     ┌──────────────────────┴──────────────────────┐
                     ▼                                             ▼
┌─────────────────────────────────────────┐   ┌─────────────────────────────────────────┐
│ Tier 2A: Agency Agents (283)            │   │ Tier 2B: Google Mantis Cognitivo (19)   │
│ Consulta sob demanda via coordenação:   │   │ Consulta sob demanda para segurança:    │
│ - Engineering (66)  - Specialized (59)  │   │ - 19 diretórios mantis-* no disco       │
│ - Marketing (37)    - Game Dev (21)     │   │ - mantis-advise (Tier 1) + 18 Tier 2    │
│ - GIS (13)          - Security (12)     │   │ - mantis-review, critic, history, arch  │
│ - Design (10)       - Testing (9)       │   │ - mantis-researcher, chain, calibrate   │
│ - Sales (9)         - Outros 9 deptos.  │   │ (Harness Python removido)               │
└─────────────────────────────────────────┘   └─────────────────────────────────────────┘
```

---

## 2. Matriz Consolidada de Skills Canônicas (Tier 1)

| Identificador da Skill | Natureza / Domínio | Finalidade Principal | Situação de Instalação | Licença | Origem Upstream |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[`professional-technical-operations`](./catalog/professional-technical-operations.md)** | Governança Transversal (Tier 0) | Identidade profissional, presunção técnica neutra, privilégios `sudo`, RoE de pentest e engenharia de segurança. | **Pronta e Ativa (Tier 0)** | Proprietária WETH | Nativa WETH |
| **[`weth-agent-coordination`](./catalog/weth-agent-coordination.md)** | Coordenação Inteligente | Interpretação de tarefas, seleção de especialistas e resolução de conflitos. | **Pronta e Ativa (Tier 1)** | Proprietária WETH | Nativa WETH |
| **[`workspace-infrastructure`](./workspace-infrastructure/SKILL.md)** | Infraestrutura e Redes | Governança de Docker, Caddy HTTPS, DNS `.test` e inventário de projetos. | **Pronta e Ativa (Tier 1)** | Proprietária WETH | Interna WETH |
| **[`whmcs-development`](./catalog/whmcs-development.md)** | Hospedagem & Faturamento | Módulos, hooks, APIs e DBAL Capsule para WHMCS 9.0.4 / PHP 8.3 (ionCube). | **Pronta e Ativa (Tier 1)** | Proprietária WETH | Promovida do HostWETH |
| **[`frontend-ui-engineering`](./catalog/frontend-ui-engineering.md)** | Engenharia de Frontend | Componentes semânticos, a11y, layout responsivo e revisão técnica de UI. | **Pronta e Ativa (Tier 1)** | Sem licença explícita | [lumpinif](https://github.com/lumpinif/frontend-ui-engineering) |
| **[`impeccable`](./catalog/impeccable.md)** | Design e Craft de UI/UX | Direção de arte, refinamento fino e **Modo Operate** (dashboards). | **Pronta e Ativa (Tier 1)** | Apache 2.0 | [pbakaus](https://github.com/pbakaus/impeccable) |
| **[`security-audit`](./catalog/security-audit.md)** | Auditoria Defensiva | Limites de confiança (*trust boundaries*), protocolos web e APIs (Guidance Mode). | **Pronta e Ativa (Tier 1)** | BSD 3-Clause | [cloudflare](https://github.com/cloudflare/security-audit-skill) |
| **[`mantis-advise`](./catalog/google-mantis.md)** | Segurança Proativa | Consultoria preventiva e arquitetura segura para código em edição. | **Pronta e Ativa (Tier 1)** | Apache 2.0 | [google/mantis](https://github.com/google/mantis) |
| **[`apple-design`](./catalog/apple-design.md)** | Princípios de Design HIG | Hierarquia, contraste e tipografia (sem convenções proprietárias mobile em web). | **Pronta e Ativa (Tier 1)** | Sem licença explícita | [dickwu](https://github.com/dickwu/apple-design-skill) |
| **[`weth-project-onboarding`](./catalog/weth-project-onboarding.md)** | Integração & Governança | Onboarding de projetos novos e legados, diagnóstico em 2 fases e setup WETH. | **Pronta e Ativa (Tier 1)** | Proprietária WETH | Nativa WETH |
| **[`ui-ux-pro-max`](./catalog/ui-ux-pro-max.md)** | Inteligência de Design BM25 | 79 estilos, 192 paletas, 22 stacks e gerador paramétrico de design system em Python 3 stdlib. | **Pronta e Ativa (Tier 1)** | Permissiva / MIT / OFL | Promovida e Desacoplada |
| **[`frontend-design`](./catalog/frontend-design.md)** | Direção Visual & Anti-Slop | Contrato de tokens semânticos, hierarquia tipográfica e eliminação de clichês visuais de IA. | **Pronta e Ativa (Tier 1)** | Aberta / Permissiva | Anthropic (`claude-code`) |
| **[`emil-design-eng`](./catalog/emil-design-eng.md)** | Engenharia de Movimento Web | Cinemática de microinterações, curvas bézier, GPU composite-only e acessibilidade motion. | **Pronta e Ativa (Tier 1)** | MIT | [emilkowalski](https://github.com/emilkowalski/skills) |
| **[`design-systems`](./design-systems/SKILL.md)** | Sistemas de Design (59 Marcas) | Biblioteca de 59 `DESIGN.md` reais (Linear, Vercel, Apple, etc.), auto-detecção e validação. | **Pronta e Ativa (Tier 1)** | MIT | [Cozythecoder/frontend-design-md](https://github.com/Cozythecoder/frontend-design-md) |
| **[`epic-design`](./epic-design/SKILL.md)** | Scrollytelling & Parallax 2.5D | Profundidade em 6 níveis, pinned sections, stacking cards e reveals por scroll sem WebGL. | **Pronta e Ativa (Tier 1)** | MIT | [Cozythecoder/frontend-design-md](https://github.com/Cozythecoder/frontend-design-md) |
| **[`svg-design`](./svg-design/SKILL.md)** | Gráficos Vetoriais & Logos SVG | Código SVG manual (`viewBox`, `currentColor`, paths otimizados e aceleração GPU). | **Pronta e Ativa (Tier 1)** | MIT | [tryopendata/skills](https://github.com/tryopendata/skills) |
| **[`web-design-guidelines`](./catalog/web-design-guidelines.md)** | Auditoria de Interface Web | Revisão objetiva de UI, acessibilidade e boas práticas em formato `arquivo:linha`. | **Pronta e Ativa (Tier 1)** | MIT | [vercel-labs](https://github.com/vercel-labs/web-interface-guidelines) |
| **[`weth-multi-agent-workflow`](./catalog/weth-multi-agent-workflow.md)** | Orquestração Multiagente | Fluxo padrão WETH × Superpowers, triagem sob demanda, worktrees e revisão em 2 estágios. | **Pronta e Ativa (Tier 1)** | Proprietária WETH | Nativa WETH |

### Skills Especializadas de Dados, Gráficos & Componentes (Tier 2 — Sob Demanda)
Mantidas no catálogo central sem symlink global para preservar o *Context Budget* do prompt:
- [`shadcn`](./shadcn/SKILL.md): Skill oficial `shadcn/ui` (CLI, registries, presets, regras de composição/styling/forms/a11y) integrada ao servidor MCP `shadcn`.
- [`openchart`](./openchart/SKILL.md): Geração de especificações `VizSpec` para gráficos, tabelas, grafos e diagramas Sankey.
- [`opendata-api`](./opendata-api/SKILL.md): Consulta REST/SQL a datasets públicos (FRED, OWID, etc.).

---

## 3. Catálogo Extendido Sob Demanda (Tier 2)

### A. Agency Agents (283 Especialistas Oficiais)
Organizados canonicamente em `/home/arcanus/Workspace/skills/gemini/agency-agents/<departamento>/agency-<slug>/`:
* **18 Departamentos:** Engineering (66), Specialized (59), Marketing (37), Game Development (21), GIS (13), Security (12), Design (10), Testing (9), Sales (9), Paid Media (7), Project Management (7), Academic (6), Product (6), Spatial Computing (6), Support (6), Finance (5), Healthcare (3), Research (1).
* **Navegação Detalhada:** Consulte [`catalog/departments.md`](./catalog/departments.md).

### B. Google Mantis — Segurança Cognitiva Avançada
Organizado canonicamente em `/home/arcanus/Workspace/skills/gemini/mantis/` (**19 diretórios `mantis-*` no disco**: `mantis-advise` no Tier 1 + 18 skills de Tier 2 / referência metodológica):
* **Habilidades Cognitivas Principais / Ativas:** `mantis-advise` (Tier 1), `mantis-review`, `mantis-critic`, `mantis-history`, `mantis-architecture`, `mantis-researcher`, `mantis-dedupe`, `mantis-calibrate`, `mantis-chain`, `mantis-report`.
* **Demais Diretórios no Disco (Suporte e Referência Metodológica):** `mantis-reproduce`, `mantis-patch`, `mantis-plan`, `mantis-threat-model`, `mantis-summarize`, `mantis-structural-index`, `mantis-reflect`, `mantis-meta-agent`, `mantis-pipeline-adapter`.
* **Proibição Expressa do Harness:** O orquestrador autônomo Python (`reference/`) **foi removido / não foi integrado**, garantindo zero risco de execução não autorizada de código.
* **Documentação Detalhada:** Consulte [`catalog/google-mantis.md`](./catalog/google-mantis.md).

### C. WETH SGI Skills — Desenvolvimento de Addons WETH (`weth_sgi_skills/`)
Organizado canonicamente em `/home/arcanus/Workspace/skills/gemini/weth_sgi_skills/` (**5 skills** instaladas em conjunto para desenvolvimento de addons WETH/SGI):
* **Classificação e Precedência:** São **skills especializadas do projeto consumidor WETH SGI** (ativas como Tier 1 no contexto do projeto consumidor WETH SGI e catalogadas sob demanda/Tier 2 no catálogo global, sem symlink global em `.agents/skills/`). Operam subordinadas à governança do `weth_ai_engineering` (4 Gates) e ao `AGENTS.md` local do projeto, **sem criar uma nova camada de governança concorrente**.
* **`weth-git`:** Convenções Git WETH (formato `[TAG] scope: header`, corpo *why-first*, trailers, seleção de branch alvo e higiene de PR).
* **`weth-guidelines`:** Regras de código para addons WETH fora de `static/` (estrutura de módulo, manifest, Python/ORM, fields, controllers, XML views/data, QWeb, ACLs/record rules, performance e testes).
* **`weth-review`:** Revisão de código de addons (diffs, commits, PRs ou módulos), roteando cada arquivo alterado para `weth-guidelines`, `weth-web-guidelines` e `weth-security`.
* **`weth-security`:** Auditoria de segurança de addons WETH (`ir.access`, grupos, `sudo`, SQL/domain/eval/XSS injection, RPC público, CSRF/auth em controllers, acesso a arquivos, desserialização e timing attacks).
* **`weth-web-guidelines`:** Regras de frontend web em `static/src/` e `static/tests/` (JavaScript, templates Owl e SCSS).
* **Documentação Detalhada:** Consulte [`weth_sgi_skills/README.md`](./weth_sgi_skills/README.md) e [`catalog/weth-agent-coordination.md`](./catalog/weth-agent-coordination.md).

---

## 4. Governança, Fonte Canônica e Projetos Consumidores

Para garantir a autonomia dos subprojetos com repositórios Git independentes (`clientes/hostweth/whmcs` e `mcp-server`), a relação entre a fonte canônica e as cópias locais segue regras explícitas documentadas em [`catalog/synchronization-and-governance.md`](./catalog/synchronization-and-governance.md):

* **Autoridade Compartilhada vs. Customizações Locais:** O catálogo central é a autoridade técnica para diretrizes compartilhadas (como `whmcs-development`), mas **não substitui e não tem autoridade sobre as skills e customizações locais de cada repositório** (ex.: skills `weth-*` do MCP Server e temas do WHMCS).
* **Descoberta Nativa nos Subprojetos:**
  - `clientes/hostweth/whmcs/.agents/skills/weth-agent-coordination` $\rightarrow$ `/home/arcanus/Workspace/skills/gemini/weth-agent-coordination`
  - `mcp-server/.agents/skills/weth-agent-coordination` $\rightarrow$ `/home/arcanus/Workspace/skills/gemini/weth-agent-coordination`
* **Autonomia e Portabilidade:** Os links simbólicos dependem do ambiente local desta estação de trabalho. Se um subprojeto for distribuído ou clonado fora do monorepo, a coordenação deve ser empacotada localmente (*vendoring*).
* **Sincronização Manual com Diff:** Procedimento manual de auditoria com `diff -ru` antes de mesclar alterações, prevenindo sobrescritas acidentais de regras locais.
* **Índice Unificado & Validação Determinística:** Todas as 327 skills do catálogo são indexadas em [`catalog/skills-index.json`](./catalog/skills-index.json) pelo gerador [`catalog/build_skills_index.py`](./catalog/build_skills_index.py). Valide consistência de frontmatter e cobertura executando:
  ```bash
  python3 /home/arcanus/Workspace/skills/gemini/catalog/build_skills_index.py --check
  ```

---

## 5. Hierarquia Normativa de Resolução de Conflitos

1. **Solicitação e restrições explícitas do usuário.**
2. **Protocolo e regras inegociáveis WETH:**
   - **Zero Bind Público (`0.0.0.0`):** Containers de aplicações operam com `host_bind: none`.
   - **Portas Compartilhadas em Loopback:** Caddy em `127.0.0.1:80/443` e DNS em `127.0.0.1:5300`.
   - **Roteamento HTTPS via Caddy:** Toda rota web atende em `*.test` na rede `weth_proxy_net`.
   - **Persistência Determinística:** Dados residem exclusivamente em `/home/arcanus/Workspace/dados/<projeto>/`.
   - **Isolamento de Redes:** Bancos de dados relacionais e caches residem na rede privada `<projeto>_backend_net`.
3. **Arquitetura e documentação canônica do projeto:** `projects.yaml`, `conventions.md` e `whmcs-development` (proibição de tocar no núcleo ionCube).
4. **Regras de segurança e limites operacionais:** isolamento de sandbox e proibição de harnesses autônomos.
5. **Orientações das skills especializadas WETH:** `impeccable` (Modo Operate), `frontend-ui-engineering`, `security-audit`, `mantis-advise`.
6. **Recomendações gerais de especialistas externos:** sugestões upstream divergentes são automaticamente descartadas.
