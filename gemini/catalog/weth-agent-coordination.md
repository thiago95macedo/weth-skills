# Catálogo de Skills Gemini — weth-agent-coordination

Documentação técnica da skill canônica de coordenação inteligente e seleção contextual de especialistas para o ecossistema Google Gemini / Antigravity no ambiente de desenvolvimento WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `weth-agent-coordination`
* **Nome de Exibição:** WETH Intelligent Agent & Skill Coordinator
* **Finalidade:**
  - Atuar como a camada central de inteligência e roteamento contextual do Gemini/Antigravity nos projetos WETH.
  - Interpretar as solicitações técnicas e funcionais do usuário, identificando o domínio principal, tecnologias, complexidade e riscos.
  - Selecionar e combinar dinamicamente os especialistas mais qualificados do catálogo integrado (tanto as skills canônicas WETH quanto os 283 agentes do Agency Agents).
  - Evitar acionamentos desnecessários ou reuniões artificiais de agentes, aplicando parcimônia e proporcionalidade ao escopo da demanda.
  - Resolver conflitos técnicos aplicando a hierarquia normativa inegociável WETH.
  - Consolidar as orientações multidisciplinares em uma entrega coesa, unificada e sem declarações enganosas sobre execuções paralelas inexistentes.

---

## 2. Repositório de Origem

* **Origem:** Desenvolvida nativamente pela equipe de engenharia e governança WETH para o ambiente local Ubuntu Dev.
* **Repositório Canônico:** `/home/arcanus/Workspace/skills/gemini/weth-agent-coordination/`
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
    description: "Coordena a seleção inteligente e contextual de especialistas, agentes e skills do catálogo WETH e Agency Agents. Use sempre que interpretar uma tarefa de desenvolvimento, engenharia de software, frontend, backend, infraestrutura, segurança, QA, produto ou estratégia, identificando os domínios necessários, combinando competências complementares, evitando acionamentos redundantes, resolvendo conflitos conforme a hierarquia WETH e consolidando a entrega de forma unificada e silenciosa."
    ---
    ```
  - Opera de forma **preferencialmente silenciosa**, eliminando a necessidade de o usuário digitar `/weth-agent-coordination` ou nomear agentes manualmente.

---

## 6. Estrutura de Arquivos

A skill reside canonicamente em `/home/arcanus/Workspace/skills/gemini/weth-agent-coordination/`:

```text
skills/gemini/weth-agent-coordination/
├── SKILL.md                           # Ponto de entrada com o fluxo de coordenação e regras
└── references/
    ├── conflict-resolution.md         # Escala formal de hierarquia normativa de 1 a 6
    ├── domain-mappings.md             # Matriz de roteamento técnico por domínio e stack
    └── roster-quickref.md             # Relação rápida dos 18 departamentos e seus especialistas
```

---

## 7. Dependências

* **Dependências Operacionais:** Zero dependências externas de binários.
* **Recursos do Ambiente:** O Antigravity consulta nativamente os arquivos Markdown e seus links relativos.

---

## 8. Como Baixar ou Reproduzir

Sendo uma skill nativa WETH, sua fonte canônica é mantida no repositório de skills do Workspace. Para recriar sua estrutura a partir de backup:

```bash
mkdir -p /home/arcanus/Workspace/skills/gemini/weth-agent-coordination/references
# Copiar SKILL.md e arquivos da pasta references/
```

---

## 9. Como Disponibilizar ao Antigravity

Disponibilizada através de link simbólico em `.agents/skills/`:

```bash
ln -s /home/arcanus/Workspace/skills/gemini/weth-agent-coordination /home/arcanus/Workspace/.agents/skills/weth-agent-coordination
```

---

## 10. Como Utilizar (Exemplos de Solicitações)

O usuário não precisa citar a skill; o Antigravity aplica as diretrizes de coordenação contextualmente:

### Exemplo 1: Demanda Multicamada (Dashboard Web)
> *"Precisamos construir a tela de listagem de faturas atrasadas no Dashboard Web, com gráficos de tendência e tabela paginada com ordenação."*
* **Ação do Coordenador:**
  - Domínio: Frontend Operacional / UI.
  - Especialista Principal: `agency-frontend-developer`.
  - Complementares: `impeccable` (Modo Operate), `agency-data-visualization-engineer`.
  - Skill Normativa: `frontend-ui-engineering`.
  - Entrega: Código do componente pronto, limpo e acessível, com visual contido e foco em dados.

### Exemplo 2: Correção de Segurança em API
> *"Investigue a vulnerabilidade de bypass de autorização relatada no endpoint de alteração de senha de clientes."*
* **Ação do Coordenador:**
  - Domínio: Segurança / Backend.
  - Especialista Principal: `security-audit` (Modo Guidance).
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
* **Soberania Inegociável:** Recomendações genéricas de agentes externos que violem o isolamento de portas (Zero Bind Público) ou criem arquivos fora de `/home/arcanus/Workspace/dados/` devem ser sumariamente descartadas.

---

## 13. Roteamento para WETH SGI Skills (`weth_sgi_skills/`)

Para projetos e addons WETH / SGI, o catálogo central mantém em `/home/arcanus/Workspace/skills/gemini/weth_sgi_skills/` um conjunto coeso de **5 skills** (instaladas em conjunto no projeto consumidor ou consultadas sob demanda, sem symlink global em `.agents/skills/`):

| Skill | Escopo / Quando Acionar |
| :--- | :--- |
| **`weth-git`** | Convenções Git WETH: formato de commit (`[TAG] scope: header`), corpo *why-first*, trailers, seleção de branch alvo e higiene de PR. |
| **`weth-guidelines`** | Regras de código para addons WETH fora de `static/` (estrutura de módulo, manifest, Python/ORM, fields, controllers, XML views/data, QWeb, ACLs/record rules, performance e testes). |
| **`weth-review`** | Revisão de código de addons (diffs, commits, PRs ou módulos), roteando cada arquivo alterado para `weth-guidelines`, `weth-web-guidelines` e `weth-security`. |
| **`weth-security`** | Auditoria de segurança de addons (`ir.access`, grupos, `sudo`, SQL/domain/eval/XSS injection, RPC público, CSRF/auth em controllers, acesso a arquivos, desserialização e timing attacks). |
| **`weth-web-guidelines`** | Regras de frontend web em `static/src/` e `static/tests/` de addons WETH (JavaScript, templates Owl e SCSS). |

* **Classificação e Precedência:** São **skills especializadas do projeto consumidor WETH SGI** (ativas como Tier 1 no contexto do projeto consumidor WETH SGI e catalogadas sob demanda/Tier 2 no catálogo global, sem symlink global em `.agents/skills/`). Operam subordinadas à governança do `weth_ai_engineering` (4 Gates) e ao `AGENTS.md` local do projeto, **sem criar uma nova camada de governança concorrente**.
* **Instalação Conjunta:** Conforme `weth_sgi_skills/README.md`, as 5 skills referenciam-se mutuamente e devem ser disponibilizadas juntas quando adotadas em um repositório.
* **Idioma:** Mensagens voltadas ao usuário, docstrings e comentários devem priorizar **Português Brasileiro (pt-BR)** mantendo contratos técnicos de API e ORM.
