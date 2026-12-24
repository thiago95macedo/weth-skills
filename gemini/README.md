# Catálogo Central de Skills, Governança e Especialistas Gemini — WETH Dev Environment

Este repositório centraliza, organiza e padroniza as habilidades (*skills*), guias operacionais, especialistas multidisciplinares e integrações de ferramentas adotadas no ecossistema **Google Gemini / Antigravity** para os projetos de desenvolvimento da WETH.

A fonte canônica de todas as skills é `<CATALOG_ROOT>` (resolvido dinamicamente conforme [`weth-agent-coordination/references/path-resolution.md`](./weth-agent-coordination/references/path-resolution.md)):

```text
<CATALOG_ROOT>/   (neste repositório: ./gemini/)
```

---

## 1. Arquitetura de Descoberta (Progressive Disclosure)

Para preservar o orçamento de contexto (`Context Budget`), o ecossistema WETH carrega globalmente apenas as skills transversais essenciais e descobre as demais **sob demanda** via [`catalog/skills-index.json`](./catalog/skills-index.json):

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│              Ponto de Entrada: <PROJECT_ROOT>/AGENTS.md + Skills Globais               │
│   4 skills transversais globais (~/.gemini/config/skills/):                            │
│   • professional-technical-operations (Tier 0)  • weth-agent-coordination (Tier 1)     │
│   • weth-project-onboarding (Tier 1)            • workspace-infrastructure (Tier 1)    │
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │ (descoberta sob demanda via skills-index.json)
                                            ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│              Tier 1 & Tier 2 Sob Demanda (Catálogo Compartilhado)                      │
│  • Design / UI / Frontend: frontend-ui-engineering, impeccable, frontend-design,       │
│    design-systems, ui-ux-pro-max, emil-design-eng, epic-design, svg-design,            │
│    web-design-guidelines, apple-design, shadcn, openchart, opendata-api                │
│  • Segurança: security-audit, mantis-advise                                            │
│  • Condicionais de Projeto: whmcs-development, weth_sgi_skills                         │
└───────────────────────────────────────────┬────────────────────────────────────────────┘
                                            │
                     ┌──────────────────────┴──────────────────────┐
                     ▼                                             ▼
┌─────────────────────────────────────────┐   ┌─────────────────────────────────────────┐
│ Tier 2A: Agency Agents                  │   │ Tier 2B: Google Mantis Cognitivo        │
│ Consulta sob demanda via                │   │ Consulta sob demanda para segurança:    │
│ catalog/skills-index.json:              │   │ - tier-2b-mantis (acionáveis)           │
│ - Departamentos em agency-agents/       │   │ - tier-2b-mantis-ref (referência        │
│   (Engineering, Security, Design, etc.) │   │   metodológica; harness Python removido)│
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
| **[`design-systems`](./design-systems/SKILL.md)** | Sistemas de Design | Biblioteca de `DESIGN.md` reais (Linear, Vercel, Apple, etc.), auto-detecção e validação. | **Pronta (Sob Demanda)** | MIT | [Cozythecoder/frontend-design-md](https://github.com/Cozythecoder/frontend-design-md) |
| **[`epic-design`](./epic-design/SKILL.md)** | Scrollytelling & Parallax 2.5D | Profundidade em 6 níveis, pinned sections, stacking cards e reveals por scroll sem WebGL. | **Pronta e Ativa (Tier 1)** | MIT | [Cozythecoder/frontend-design-md](https://github.com/Cozythecoder/frontend-design-md) |
| **[`svg-design`](./svg-design/SKILL.md)** | Gráficos Vetoriais & Logos SVG | Código SVG manual (`viewBox`, `currentColor`, paths otimizados e aceleração GPU). | **Pronta e Ativa (Tier 1)** | MIT | [tryopendata/skills](https://github.com/tryopendata/skills) |
| **[`web-design-guidelines`](./catalog/web-design-guidelines.md)** | Auditoria de Interface Web | Revisão objetiva de UI, acessibilidade e boas práticas em formato `arquivo:linha`. | **Pronta e Ativa (Tier 1)** | MIT | [vercel-labs](https://github.com/vercel-labs/web-interface-guidelines) |

### Skills Especializadas de Dados, Gráficos & Componentes (Tier 2 — Sob Demanda)
Mantidas no catálogo central sem symlink global para preservar o *Context Budget* do prompt:
- [`shadcn`](./shadcn/SKILL.md): Skill oficial `shadcn/ui` (CLI, registries, presets, regras de composição/styling/forms/a11y) integrada ao servidor MCP `shadcn`.
- [`openchart`](./openchart/SKILL.md): Geração de especificações `VizSpec` para gráficos, tabelas, grafos e diagramas Sankey.
- [`opendata-api`](./opendata-api/SKILL.md): Consulta REST/SQL a datasets públicos (FRED, OWID, etc.).

---

## 3. Catálogo Extendido Sob Demanda (Tier 2)

### A. Agency Agents (`tier-2a-agency`)
Organizados canonicamente em `<CATALOG_ROOT>/agency-agents/<departamento>/agency-<slug>/` e descobertos via [`catalog/skills-index.json`](./catalog/skills-index.json).
* **Navegação Detalhada:** Consulte [`catalog/departments.md`](./catalog/departments.md).

### B. Google Mantis — Segurança Cognitiva Avançada
Organizado canonicamente em `<CATALOG_ROOT>/mantis/`:
* **Acionáveis:** `mantis-advise` (`tier-1`) e `mantis-review`, `mantis-critic`, `mantis-history`, `mantis-architecture`, `mantis-researcher`, `mantis-dedupe`, `mantis-calibrate`, `mantis-chain`, `mantis-report` (`tier-2b-mantis`).
* **Referência Metodológica (`tier-2b-mantis-ref`):** `mantis-reproduce`, `mantis-patch`, `mantis-plan`, `mantis-threat-model`, `mantis-summarize`, `mantis-structural-index`, `mantis-reflect`, `mantis-meta-agent`, `mantis-pipeline-adapter` (documentação metodológica apenas; não acionar como harness).
* **Proibição Expressa do Harness:** O orquestrador autônomo Python (`reference/`) **foi removido / não foi integrado**, garantindo zero risco de execução não autorizada de código.
* **Documentação Detalhada:** Consulte [`catalog/google-mantis.md`](./catalog/google-mantis.md).

### C. WETH SGI Skills — Desenvolvimento de Addons WETH (`weth_sgi_skills/`)
Organizado canonicamente em `<CATALOG_ROOT>/weth_sgi_skills/` (5 skills para desenvolvimento de addons WETH/SGI):
* **Classificação e Precedência:** São **skills especializadas do projeto consumidor WETH SGI** (ativas como Tier 1 no contexto do projeto consumidor WETH SGI e catalogadas sob demanda/Tier 2 no catálogo global, sem symlink global em `.agents/skills/`). Operam subordinadas à governança WETH (4 Gates) e ao `AGENTS.md` local do projeto, **sem criar uma nova camada de governança concorrente**.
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
* **Descoberta Nativa nos Subprojetos:** Subprojetos no Workspace vinculam `.agents/skills/weth-agent-coordination` ao diretório `<CATALOG_ROOT>/weth-agent-coordination` (ou via *vendoring* se distribuídos externamente).
* **Autonomia e Portabilidade:** Os links simbólicos dependem do ambiente local desta estação de trabalho. Se um subprojeto for distribuído ou clonado fora do monorepo, a coordenação deve ser empacotada localmente (*vendoring*).
* **Sincronização Manual com Diff:** Procedimento manual de auditoria com `diff -ru` antes de mesclar alterações, prevenindo sobrescritas acidentais de regras locais.
* **Índice Unificado & Validação Determinística:** Todas as skills do catálogo são indexadas em [`catalog/skills-index.json`](./catalog/skills-index.json) pelo gerador [`catalog/build_skills_index.py`](./catalog/build_skills_index.py). Valide consistência de frontmatter e cobertura executando:
  ```bash
  python3 "<CATALOG_ROOT>/catalog/build_skills_index.py" --check
  ```

---

## 5. Hierarquia Normativa de Resolução de Conflitos

1. **Solicitação e restrições explícitas do usuário.**
2. **Protocolo e regras inegociáveis WETH:**
   - **Zero Bind Público (`0.0.0.0`):** Containers de aplicações operam com `host_bind: none`.
   - **Portas Compartilhadas em Loopback:** Caddy em `127.0.0.1:80/443` e DNS em `127.0.0.1:5300`.
   - **Roteamento HTTPS via Caddy:** Toda rota web atende em `*.test` na rede `weth_proxy_net`.
   - **Persistência Determinística:** Dados residem exclusivamente em `<WORKSPACE_ROOT>/dados/<projeto>/`.
   - **Isolamento de Redes:** Bancos de dados relacionais e caches residem na rede privada `<projeto>_backend_net`.
3. **Arquitetura e documentação canônica do projeto:** `projects.yaml`, `conventions.md` e `whmcs-development` (proibição de tocar no núcleo ionCube).
4. **Regras de segurança e limites operacionais:** isolamento de sandbox e proibição de harnesses autônomos.
5. **Orientações das skills especializadas WETH:** `impeccable` (Modo Operate), `frontend-ui-engineering`, `security-audit`, `mantis-advise`.
6. **Recomendações gerais de especialistas externos:** sugestões upstream divergentes são automaticamente descartadas.
