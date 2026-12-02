---
name: weth-multi-agent-workflow
description: Fluxo operacional padrão WETH × Superpowers para triagem sob demanda, ledger persistente, paralelismo seguro em Git worktrees, revisão em dois estágios e verificação com evidência.
---

# WETH Multi-Agent Workflow (Superpowers-Aligned)

Esta skill integra o método **Superpowers** (já instalado como plugin de processos e diretrizes) com os **5 perfis de agentes da WETH** (`.agents/agents/`).

## 1. Mapeamento Superpowers → Equipe WETH

| Fase / Disciplina Superpowers | Agente WETH | Skill Superpowers de Referência |
| :--- | :--- | :--- |
| Ideação & Arquitetura | `architect` | `superpowers:brainstorming`, `superpowers:writing-plans` |
| Orquestração, Ledger & Pedido de Revisão | `orchestrator` | `superpowers:subagent-driven-development`, `superpowers:dispatching-parallel-agents`, `superpowers:requesting-code-review` |
| Isolamento de Branches | `orchestrator` + `developer` | `superpowers:using-git-worktrees`, `superpowers:finishing-a-development-branch` |
| Implementação & Correção | `developer` | `superpowers:test-driven-development`, `superpowers:systematic-debugging`, `superpowers:receiving-code-review` |
| Auditoria & Evidência | `qa-security` | `superpowers:verification-before-completion`, `superpowers:systematic-debugging` |
| Revisão Independente (2 estágios) | `reviewer` | Protocolo em 2 estágios (Spec Compliance + Code Quality, somente leitura) |

## 2. Descoberta Progressiva do Catálogo Canônico (`/home/arcanus/Workspace/skills/gemini/`)
O `orchestrator` utiliza `weth-agent-coordination` como guia de roteamento de domínio (sem criar um segundo orquestrador) para descobrir competências sob demanda em camadas:
- **Tier 0 — Governança Transversal:** `professional-technical-operations` (postura técnica neutra, privilégios, credenciais e RoE). **Regra:** seu Nível 3 (`sudo -S`, `apt`/`dnf`, `chmod`/`chown`) fica estritamente subordinado aos **4 Gates** e ao hook `.agents/hooks.json`.
- **Tier 1 — Transversais do Catálogo:** `apple-design`, `design-systems`, `emil-design-eng`, `epic-design`, `frontend-design`, `frontend-ui-engineering`, `impeccable`, `mantis-advise`, `security-audit`, `svg-design`, `ui-ux-pro-max`, `web-design-guidelines`, `weth-agent-coordination`, `weth-multi-agent-workflow`, `weth-project-onboarding`, `whmcs-development`, `workspace-infrastructure`.
- **Tier 2 — Dados & UI (Sob Demanda):** `openchart`, `opendata-api`, `shadcn` (sem symlink global em `.agents/skills/`).
- **Skills Especializadas do Projeto Consumidor WETH SGI (`weth_sgi_skills/`):** `weth-guidelines`, `weth-web-guidelines`, `weth-security`, `weth-review`, `weth-git` — ativas como Tier 1 dentro do projeto consumidor WETH SGI e sob demanda (Tier 2) no catálogo global (sem symlink global), subordinadas aos **4 Gates** e ao `AGENTS.md` local, sem criar camada de governança concorrente.
- **Tier 2A — Especialistas `agency-agents`:** consultados sob demanda em `/home/arcanus/Workspace/skills/gemini/agency-agents/` (ex.: `engineering/`, `design/`, `security/`, `testing/`, `finance/`, `specialized/`) apenas quando agregarem valor real.
- **Tier 2B — Módulos `mantis` (Modo Defensivo / Sem Harness Python):** consultados em `/home/arcanus/Workspace/skills/gemini/mantis/` exclusivamente para raciocínio estruturado, análise e revisão. É **proibido** executar o harness Python ou pipelines autônomos do Mantis fora de sandbox homologado.

### Aplicabilidade do Superpowers por Tipo de Tarefa
| Skill Superpowers | Obrigatório | Condicional | Dispensável |
| :--- | :--- | :--- | :--- |
| `brainstorming` | Demandas novas/ambíguas ou arquitetura aberta | Mudanças médias com múltiplas opções | Correções pontuais e triviais com spec fechada |
| `writing-plans` | Tarefas multi-etapas, paralelas ou críticas | Tarefas médias com 2+ arquivos | Hotfix ou ajuste unitário de 1 arquivo |
| `subagent-driven-development` | Execuções com 1+ subagentes sob `orchestrator` | Sessões curtas de investigação | Respostas consultivas em sessão única |
| `test-driven-development` | Novas funcionalidades e correções de bug em código | Refatorações com cobertura prévia | Documentação pura (`.md`) ou inventário |
| `verification-before-completion` | **Sempre** antes de declarar conclusão | — | Nunca dispensável quando há entrega técnica |
| `requesting-code-review` | Tarefas estruturais, críticas ou multi-worktree | Tarefas médias com impacto moderado | Ajustes triviais de documentação/texto |
| `using-git-worktrees` | Execução paralela de 2+ `developer`s ou risco de conflito | Isolamento de experimento/piloto | Tarefa simples sequencial em branch dedicada |

### Uso Contextual do Mantis (Sem Harness Python)
| Módulo Mantis | Quando acionar | Agente típico |
| :--- | :--- | :--- |
| `mantis-architecture` | Mapeamento de limites de confiança, módulos e acoplamento antes da spec | `architect` |
| `mantis-researcher` | Investigação profunda de causa raiz ou comportamento em base extensa | `architect` / `developer` |
| `mantis-review` | Triagem factual de achados e revisão técnica orientada a evidências | `reviewer` / `qa-security` |
| `mantis-critic` | Filtro de falsos positivos (descarte de código de debug/teste) | `qa-security` / `reviewer` |
| `mantis-history` | Análise de linhagem, regressões e histórico Git (`git log`/`blame`) | `developer` / `qa-security` |
| `mantis-dedupe` | Consolidação de achados repetidos entre múltiplas passadas | `orchestrator` / `reviewer` |
| `mantis-calibrate` | Calibração de severidade (Crítico/Alto/Médio/Baixo) com base em impacto real | `qa-security` / `reviewer` |
| `mantis-chain` | Verificação de cadeias de ataque ou propagação entre camadas | `qa-security` |
| `mantis-report` | Estruturação final de relatório técnico de auditoria/revisão | `qa-security` / `orchestrator` |

## 3. Matriz de Roteamento Contextual
| Tipo de tarefa | Agente responsável | Skills necessárias | Especialistas opcionais | Critérios de ativação | Restrições / Gates |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Odoo / WETH ERP** | `architect` (se estrutural), `developer`, `qa-security`, `reviewer` | `weth-guidelines`, `weth-web-guidelines`, `weth-security`, `weth-review`, `weth-git` | `agency-backend-architect`, `mantis-architecture` | Modelos ORM, views QWeb, Owl 3, ACLs `ir.access`, módulos `addons/` | Gate 1 (contratos/regras), Gate 2 (ACLs/`sudo()`), Gate 3 (migrações/dados) |
| **Localização fiscal BR** | `architect`, `developer`, `qa-security`, `reviewer` | `weth-guidelines`, `weth-security`, `weth-review` | `agency-finance-*`, `mantis-critic` | NF-e, SPED, impostos, CFOP/CST, regras contábeis/fiscais | Gate 1 e Gate 3 obrigatórios; zero alteração fiscal sem aprovação explícita |
| **Automação n8n** | `developer`, `qa-security` | `weth-agent-coordination`, `security-audit` | `agency-api-platform-engineer`, `agency-devops-automator` | Workflows n8n, webhooks, integrações e credenciais | Gate 2 (credenciais), Gate 3 (workflows ativos), Gate 4 (integração externa) |
| **Backend** | `architect` (se API/contrato), `developer`, `qa-security`, `reviewer` | `mantis-advise`, `security-audit` | `agency-backend-architect`, `agency-database-optimizer` | Serviços, APIs REST/RPC, filas, queries e persistência | Gate 1 (contrato público), Gate 3 (schema/dados), Gate 4 (serviços externos) |
| **Frontend / UX** | `developer`, `reviewer` | `frontend-ui-engineering`, `impeccable`, `weth-web-guidelines` (se Owl 3) | `agency-frontend-developer`, `agency-ui-designer`, `emil-design-eng`, `shadcn` | Dashboards, interfaces web, acessibilidade ARIA, design tokens | Gate 1 se alterar fluxo/contrato de UX aprovado; parcimônia em ajustes pontuais |
| **Auditoria de segurança** | `qa-security`, `reviewer` (leitura) | `professional-technical-operations`, `security-audit`, `mantis-review`, `mantis-critic` | `mantis-chain`, `mantis-history`, `mantis-calibrate`, `mantis-report`, `agency-application-security-engineer` | Revisão de vulnerabilidades, ACLs, limites de confiança, RoE | Gate 2 obrigatório; proibido harness Python ou teste invasivo sem RoE |
| **Infra / Docker** | `architect` (plano), `developer` / `orchestrator` | `workspace-infrastructure`, `professional-technical-operations` | `agency-devops-automator`, `agency-platform-engineer` | Containers, Caddy, redes locais, DNS `.test`, volumes | Gate 2 (`sudo`), Gate 3 (`rm -rf`/volumes), Gate 4 (serviços/rede/deploy) |
| **Algoritmos probabilísticos / SigmaTrader** | `architect`, `developer`, `qa-security`, `reviewer` | `weth-agent-coordination`, `mantis-researcher` | `agency-backend-architect`, `agency-finance-*`, `mantis-calibrate` | Modelos estocásticos, backtesting, sinais, risco e simulação | Gate 1 (premissas/parâmetros), Gate 3 (dados históricos), validação estatística |

## 4. Triagem sob demanda
- **Tarefa simples / pontual:** `orchestrator` delega apenas ao `developer` + verificação com evidência (`verification-before-completion`).
- **Tarefa estrutural / paralela / crítica:** ciclo completo `architect` → `developer` (worktrees isolados) → `qa-security` + `reviewer` (Estágio 1 Spec + Estágio 2 Qualidade) → consolidação.

## 5. Delegação Operacional Efetiva (Briefs para Subagentes)
Como subagentes **não auto-invocam skills** nem carregam `weth-agent-coordination` automaticamente, o `orchestrator` **deve extrair e repassar explicitamente no brief** de cada subagente as diretrizes concretas de domínio descobertas (ex.: regras `weth-guidelines`, limites `weth-security`, restrições de `workspace-infrastructure`, critérios Mantis aplicáveis), além dos procedimentos operacionais:
- **`architect`:** análise antes da implementação, contratos explícitos, decomposição sem sobreposição de arquivos e limites de decisão permitidos.
- **`developer`:** TDD (Red-Green-Refactor quando aplicável), reprodução do problema antes da correção, evidências de testes após a última alteração e tratamento de feedback de revisão.
- **`qa-security`:** execução independente dos testes, comandos literais utilizados, resultados verificáveis e proibição de alterar código em revisão.
- **`reviewer`:** acesso à spec original e `BASE_SHA..HEAD_SHA`, verificação em 2 estágios (conformidade + qualidade), achados por severidade e evidências precisas.

## 6. Regras Operacionais Inegociáveis
1. **Contexto limpo:** passe ao subagente apenas o recorte necessário (nunca o histórico completo da sessão).
2. **Autonomia pós-plano & 4 Gates Obrigatórios:** aprovado o plano (Gate 1), o `orchestrator` conduz todo o ciclo local (`developer` → `qa-security` → `reviewer` → correções → `git merge --no-ff` local → testes → limpeza segura de worktree) sem pausas desnecessárias, protegido pelo hook `.agents/hooks.json`. Aprovação humana prévia permanece obrigatória para mudanças de Arquitetura/Escopo não aprovadas, Segurança/Permissões, Dados/Integridade e Infraestrutura/`git push` remoto (Gates 1–4). Nunca converter um Gate em `Ruling` unilateral.
3. **Evidence before claims:** nunca declare sucesso sem executar o comando de verificação após a última edição.
4. **Reativação `idle`:** use `send_message` para corrigir apontamentos preservando contexto.
5. **Worktrees e estado temporário:** só remova worktrees após merge integrado e testes passando na branch base; mantenha `.worktrees/`, `.agents/state/`, `progress.md` e `.superpowers/` no `.gitignore`.
