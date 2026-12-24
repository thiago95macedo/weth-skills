# Catálogo de Skills Gemini — weth-agent-coordination

Documentação técnica da skill canônica de **coordenação global de engenharia** para o agente principal (Google Gemini / Antigravity, em sessão única), operando em um ambiente único com projetos autônomos.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `weth-agent-coordination`
* **Nome de Exibição:** WETH Global Engineering Coordinator
* **Finalidade:**
  - Orientar o agente principal (sessão única) a interpretar demandas técnicas, ler a identidade local do projeto (`AGENTS.md`) e consultar skills especializadas sob demanda.
  - Estruturar o conhecimento em três níveis (**Global**, **Compartilhado** e **Local**), evitando carregamento desnecessário de contexto (*Progressive Disclosure* via `skills-index.json`).
  - Selecionar e combinar competências pertinentes com parcimônia, tratando Agency Agents e Google Mantis como fontes opcionais de conhecimento.
  - Aplicar regras de domínio específico (WHMCS, WETH/SGI, infraestrutura compartilhada) **somente quando o contexto do projeto justificar**.
  - Resolver conflitos aplicando a hierarquia normativa de cinco níveis por escopo (Usuário → Governança Global → Projeto → Skills → Externas).
  - Consolidar as orientações em uma entrega técnica única, sem pressupostos de orquestração multiagente ou declarações enganosas sobre execuções paralelas inexistentes.

---

## 2. Repositório de Origem

* **Origem:** Desenvolvida nativamente pela equipe de engenharia e governança WETH para o ambiente local Ubuntu Dev.
* **Repositório Canônico:** `<CATALOG_ROOT>/weth-agent-coordination/`
* **Padrão de Roteamento:** Inspirado nos princípios de coordenação contextual e desacoplamento do Antigravity 2.0 e nos playbooks de operação do Agency Agents.

---

## 3. Licença

* **Licença:** **Proprietária WETH (Uso Interno)**
* **Condições:** Desenvolvida especificamente para a infraestrutura, governança e catálogo de projetos da WETH. Vedada a publicação ou redistribuição externa.

---

## 4. Versão ou Commit Utilizado

* **Versão:** `1.0.0`
* **Data de Implantação:** `Novembro de 2026`
* **Estado:** Produção ativa no Workspace WETH.

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível (Nativa)**
* **Mecanismo de Ativação:**
  - Ativada automaticamente sob demanda (*progressive disclosure*) quando o Antigravity interpreta solicitações de engenharia, arquitetura, frontend, backend, segurança, faturamento ou governança:
    ```yaml
    ---
    name: weth-agent-coordination
    description: "Coordenação global de engenharia para o agente principal em sessão única. Interpreta demandas técnicas, lê a identidade local do projeto (AGENTS.md), descobre e consulta skills especializadas sob demanda via skills-index.json (Progressive Disclosure), combina domínios com parcimônia e resolve conflitos pela hierarquia normativa de cinco níveis, mantendo a autonomia de cada repositório."
    ---
    ```
  - Opera de forma **preferencialmente silenciosa**, eliminando a necessidade de o usuário digitar `/weth-agent-coordination` ou nomear agentes manualmente.

---

## 6. Estrutura de Arquivos

A skill reside canonicamente em `<CATALOG_ROOT>/weth-agent-coordination/`:

```text
skills/gemini/weth-agent-coordination/
├── SKILL.md                           # Ponto de entrada com o fluxo de coordenação e regras
└── references/
    ├── conflict-resolution.md         # Escala normativa de cinco níveis por escopo
    ├── domain-mappings.md             # Matriz de roteamento técnico por domínio e stack
    └── roster-quickref.md             # Relação rápida dos departamentos e descoberta via skills-index.json
```

---

## 7. Dependências

* **Dependências Operacionais:** Zero dependências externas de binários.
* **Recursos do Ambiente:** O Antigravity consulta nativamente os arquivos Markdown e seus links relativos.

---

## 8. Como Baixar ou Reproduzir

Sendo uma skill nativa WETH, sua fonte canônica é mantida no repositório de skills do Workspace. Para recriar sua estrutura a partir de backup:

```bash
mkdir -p <CATALOG_ROOT>/weth-agent-coordination/references
# Copiar SKILL.md e arquivos da pasta references/
```

---

## 9. Como Disponibilizar ao Antigravity

Disponibilizada através de link simbólico em `.agents/skills/`:

```bash
ln -s <CATALOG_ROOT>/weth-agent-coordination <WORKSPACE_ROOT>/.agents/skills/weth-agent-coordination
```

---

## 10. Como Utilizar (Exemplos de Solicitações)

O usuário não precisa citar a skill; o Antigravity aplica as diretrizes de coordenação contextualmente:

### Exemplo 1: Demanda Multicamada (Dashboard Web)
> *"Precisamos construir a tela de listagem de faturas atrasadas no Dashboard Web, com gráficos de tendência e tabela paginada com ordenação."*
* **Ação do Agente Principal:**
  - Domínio: Frontend Operacional / UI (respeitando a stack definida no `AGENTS.md` do projeto).
  - Conhecimento Principal: `frontend-ui-engineering` / `agency-frontend-developer` (consultado sob demanda).
  - Complementares: `impeccable` (Modo Operate), `agency-data-visualization-engineer`.
  - Entrega: Código do componente pronto, limpo e acessível, com visual contido e foco em dados.

### Exemplo 2: Correção de Segurança em API
> *"Investigue a vulnerabilidade de bypass de autorização relatada no endpoint de alteração de senha de clientes."*
* **Ação do Agente Principal:**
  - Domínio: Segurança / Backend.
  - Conhecimento Principal: `security-audit` (Modo Guidance).
  - Complementares: `agency-application-security-engineer`, `agency-backend-architect`.
  - Entrega: Diagnóstico com evidência baseada no código e proposta do menor patch efetivo para correção do trust boundary.

---

## 11. Como Atualizar

1. Novas regras de governança de infraestrutura WETH devem ser adicionadas a `references/conflict-resolution.md`.
2. Novos mapeamentos de domínios ou integrações de terceiros devem ser atualizados em `references/domain-mappings.md`.
3. Caso novos departamentos sejam criados no Agency Agents, atualizar `references/roster-quickref.md`.

---

## 12. Limitações e Cuidados de Segurança

* **Inexistência de Paralelismo Mágico:** A coordenação opera dentro do fluxo sequencial de raciocínio do modelo Gemini. Nunca afirme ao usuário que múltiplos agentes rodaram concorrentemente em máquinas separadas.
* **Soberania Inegociável:** Recomendações genéricas de agentes externos que violem o isolamento de portas (Zero Bind Público) ou criem arquivos fora de `<WORKSPACE_ROOT>/dados/` devem ser sumariamente descartadas.

---

## 13. Roteamento para WETH SGI Skills (`weth_sgi_skills/`)

Para projetos e addons WETH / SGI, o catálogo central mantém em `<CATALOG_ROOT>/weth_sgi_skills/` um conjunto coeso de **5 skills** (instaladas em conjunto no projeto consumidor ou consultadas sob demanda, sem symlink global em `.agents/skills/`):

| Skill | Escopo / Quando Acionar |
| :--- | :--- |
| **`weth-git`** | Convenções Git WETH: formato de commit (`[TAG] scope: header`), corpo *why-first*, trailers, seleção de branch alvo e higiene de PR. |
| **`weth-guidelines`** | Regras de código para addons WETH fora de `static/` (estrutura de módulo, manifest, Python/ORM, fields, controllers, XML views/data, QWeb, ACLs/record rules, performance e testes). |
| **`weth-review`** | Revisão de código de addons (diffs, commits, PRs ou módulos), roteando cada arquivo alterado para `weth-guidelines`, `weth-web-guidelines` e `weth-security`. |
| **`weth-security`** | Auditoria de segurança de addons (`ir.access`, grupos, `sudo`, SQL/domain/eval/XSS injection, RPC público, CSRF/auth em controllers, acesso a arquivos, desserialização e timing attacks). |
| **`weth-web-guidelines`** | Regras de frontend web em `static/src/` e `static/tests/` de addons WETH (JavaScript, templates Owl e SCSS). |

* **Classificação e Precedência (Condicional ao Projeto):** São **skills especializadas do projeto consumidor WETH SGI** (ativas no contexto de projetos WETH/SGI e catalogadas sob demanda no catálogo compartilhado, sem symlink global). Operam subordinadas à identidade e aos **4 Gates** definidos no `AGENTS.md` local do projeto, **sem criar uma nova camada de governança concorrente** e sem se aplicar a projetos não-WETH.
* **Instalação Conjunta:** Conforme `weth_sgi_skills/README.md`, as 5 skills referenciam-se mutuamente e devem ser disponibilizadas juntas quando adotadas em um repositório.
* **Idioma:** Mensagens voltadas ao usuário, docstrings e comentários devem priorizar **Português Brasileiro (pt-BR)** mantendo contratos técnicos de API e ORM.
