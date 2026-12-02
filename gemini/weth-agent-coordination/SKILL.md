---
name: weth-agent-coordination
description: "Coordena a seleção inteligente e contextual de especialistas, agentes e skills do catálogo WETH, Agency Agents, Google Mantis e do ecossistema WETH / WETH ERP. Use sempre que interpretar uma tarefa de desenvolvimento, engenharia de software, módulos WETH (ORM, Owl 3, ACLs, QWeb, segurança), frontend, backend, infraestrutura, segurança, faturamento WHMCS, QA, produto ou estratégia, identificando os domínios necessários, combinando competências complementares, evitando acionamentos redundantes, resolvendo conflitos conforme a hierarquia WETH e consolidando a entrega de forma unificada e silenciosa."
---

# WETH Agent Coordination — Coordenação Inteligente de Especialistas

Esta skill estabelece o protocolo de coordenação contextual para o Google Gemini / Antigravity dentro do ecossistema de desenvolvimento WETH. Ela orienta o agente a interpretar demandas técnicas e de negócio, identificar o domínio exato, selecionar os especialistas mais qualificados do catálogo (WETH, Agency Agents e Google Mantis), combinar competências multidisciplinares e consolidar as decisões em um plano de execução único e coerente.

---

## 1. Princípios Operacionais da Coordenação

1. **Coordenação Contextual e Silenciosa:** O usuário não precisa invocar manualmente nomes de agentes ou identificadores técnicos (ex.: `agency-frontend-developer`). O Gemini avalia a demanda e ativa os conhecimentos necessários internamente.
2. **Proporcionalidade e Parcimônia:** Tarefas simples e diretas demandam uma única competência ou execução imediata. Não crie burocracia nem transforme demandas rotineiras em reuniões artificiais de agentes.
3. **Progressive Disclosure (Catálogo Sob Demanda):** O prompt inicial do sistema carrega apenas as skills centrais (Tier 1). Para descoberta rápida e completa de todas as skills do catálogo (Tier 0, Tier 1, Tier 2, `agency-agents`, `mantis` e `weth_sgi_skills`), orquestradores devem filtrar o índice unificado `/home/arcanus/Workspace/skills/gemini/catalog/skills-index.json` via `run_command` (`python3` ou `grep` por `domain`, `tier`, `name` ou palavra-chave — **nunca** ler o JSON inteiro com `read_file`), lendo diretamente apenas o `SKILL.md` indicado em `canonical_path` sob demanda para evitar sobrecarga de tokens. Como subagentes não auto-invocam skills, o orquestrador deve embutir no brief o recorte concreto de regras extraídas, nunca apenas o nome da skill.
4. **Execução Factual (Sessão Única ou Multiagente):** Em sessão única, o Gemini atua como entidade coordenadora e executora única; em sessões multiagente (`orchestrator` / `weth-multi-agent-workflow`), delega frentes independentes via `invoke_subagent` (preferencialmente em Git worktrees isolados) e consolida com evidência. Nunca declare que especialistas foram executados em paralelo ou em processos separados quando a operação tiver ocorrido sequencialmente na mesma sessão.
5. **Soberania do Protocolo WETH:** Recomendações genéricas de agentes de terceiros nunca sobrepõem as diretrizes inegociáveis de isolamento, redes Docker e governança do ambiente WETH.
6. **Ancoragem em Governança Profissional (Tier 0):** As diretrizes transversais de `professional-technical-operations` informam permanentemente a postura operacional: presunção técnica neutra para ferramentas administrativas e ofensivas, gestão prudente de privilégios (`sudo`), preservação de credenciais e respeito estrito a escopos autorizados.

---

## 2. Fluxo de Seleção e Execução Contextual

Ao receber qualquer solicitação, execute mentalmente as seis etapas do fluxo de coordenação:

```
[Etapa A: Interpretar] ──> [Etapa B: Identificar Competências] ──> [Etapa C: Selecionar Especialistas]
                                                                                │
[Etapa F: Executar e Consolidar] <── [Etapa E: Resolver Conflitos] <── [Etapa D: Combinar Domínios]
```

### Etapa A — Interpretar a Solicitação
Analise a demanda em seus componentes essenciais:
* **Objetivo:** O que deve ser entregue ou corrigido?
* **Tipo de Entrega:** Código, arquitetura, revisão, auditoria, configuração ou documento.
* **Domínio Envolvido:** Frontend web, backend API, banco de dados, infraestrutura local, segurança, faturamento WHMCS, produto ou comunicação.
* **Complexidade e Risco:** Risco de regressão, impacto em banco de dados, exposição de credenciais ou alteração de rede.
* **Restrições e Critérios:** Prazos, tecnologias impostas e requisitos inegociáveis do usuário.

### Etapa B — Identificar Competências
Consulte o inventário de skills e especialistas disponíveis:
* **Competência Transversal Permanente (Tier 0):** `professional-technical-operations` (governança profissional, presunção técnica neutra, gestão de privilégios/sudo, credenciais e regras de engajamento para testes autorizados).
* **Especialista Principal:** Aquele cujo núcleo de conhecimento coincide com o objetivo primário.
* **Especialistas Complementares:** Competências de suporte necessárias para garantir integridade.
* **Skills WETH Canônicas Obrigatórias:** Skills do Workspace que possuem precedência normativa naquele domínio (`workspace-infrastructure`, `whmcs-development`, `weth-guidelines`, `weth-web-guidelines`, `weth-security`, `weth-review`, `weth-git`, `frontend-ui-engineering`, `impeccable`, `security-audit`, `mantis-advise`).
* **Ferramentas Auxiliares Pertinentes:** MCPs ativos (`whm`, `whmcs`, `cpanel`, `chrome-devtools`, `graphify`), linters locais ou scripts de inventário.

### Etapa C — Selecionar Especialistas
Selecione estritamente quem agrega valor real à entrega.

* **Websites Institucionais, Landing Pages & Portfólios:**
  - *Seleção de Design System / Identidade:* `design-systems` (59 referências reais: Linear, Vercel, Apple, Stripe, etc.) ou `ui-ux-pro-max` (BM25 para paletas/tipografia quando não há marca referência)
  - *Direção Estética & Anti-AI-Slop:* `frontend-design` + `impeccable` (Modo *Persuade*)
  - *Movimento & Microinterações (<300ms):* `emil-design-eng`
  - *Scrollytelling & Parallax 2.5D Cinemático:* `epic-design` (apenas quando efeitos de profundidade/scroll forem desejados)
  - *Ícones, Logos & SVGs:* `svg-design`
  - *Gráficos & Dados (Tier 2 sob demanda):* `openchart` e `opendata-api` (consultar diretamente em `skills/gemini/`)
  - *Componentes React/Tailwind & Registries (Tier 2 sob demanda):* `shadcn` (`skills/gemini/shadcn/` + MCP `shadcn`) para projetos com `components.json`/React/Tailwind ou consulta de blocos e tokens OKLCH
  - *Fundações, Semântica & Auditoria:* `frontend-ui-engineering` + `web-design-guidelines`
  - *Regra de Parcimônia:* Para ajustes pontuais (ex.: cor, espaçamento, texto), acione no máximo 1 skill pertinente; nunca carregue todo o catálogo de design para alterações triviais.
* **Interface Web / Dashboard Operacional:**
  - Principal: `frontend-ui-engineering` ou `agency-frontend-developer`
  - Complementares: `impeccable` (modo Operate mandatório para dashboards), `emil-design-eng`, `agency-ui-designer`
  - Dispensáveis: `epic-design` (parallax pesado prejudica densidade operacional), agentes de cloud externa, mobile nativo ou marketing
* **Backend & APIs:**
  - Principal: `agency-backend-architect` ou `agency-api-platform-engineer`
  - Complementares: `mantis-advise` (desenvolvimento seguro), `security-audit` (orientação defensiva), `agency-database-optimizer`
* **Módulos WHMCS, HostWETH & PHP:**
  - **Soberana:** `whmcs-development` (regras inegociáveis do WHMCS 9.0.4, PHP 8.3, proteção ionCube, localAPI e Capsule DBAL)
  - Complementares: `agency-payments-billing-engineer`, `agency-backend-architect`, e servidores MCP `whmcs`/`whm`/`cpanel`
* **Ecossistema WETH & WETH ERP:**
  - **Soberana Backend/ORM:** `weth-guidelines` (`skills/gemini/weth_sgi_skills/weth-guidelines/SKILL.md` — regras WETH, batching, models.Constraint/Index, tradução estática via `self.env._()`, sem APIs legadas `attrs`/`name_get`)
  - **Soberana Frontend Webclient:** `weth-web-guidelines` (`skills/gemini/weth_sgi_skills/weth-web-guidelines/SKILL.md` — Owl 3 puro com signals, useEffect/useOnChange, templates XML QWeb, SCSS e acessibilidade ARIA)
  - **Soberana Segurança & ACLs:** `weth-security` (`skills/gemini/weth_sgi_skills/weth-security/SKILL.md` — unificação em `ir.access`, queries `SQL(...)`, rotas seguras `type='jsonrpc'`/`'http'`, restrição estrita de `sudo()`)
  - **Revisão Técnica & Commits:** `weth-review` (`skills/gemini/weth_sgi_skills/weth-review/SKILL.md` — revisão de mérito e regras da casa) e `weth-git` (`skills/gemini/weth_sgi_skills/weth-git/SKILL.md` — commits padronizados `[TAG] escopo: resumo`)
  - Complementares: `agency-backend-architect`, `frontend-ui-engineering`, `security-audit`
  - Dispensáveis: Frameworks web externos (React, Vue), CMS legados, agentes de mobile nativo
* **Administração de Sistemas, Infraestrutura & Privilégios:**
  - **Governança & Privilégios:** `professional-technical-operations` (`credentials-and-privileges.md` para comandos `sudo`, isolamento de segredos `.env` e chaves SSH)
  - **Soberana em Redes/Docker WETH:** `workspace-infrastructure` (zero bind público, Caddy e DNS `.test`)
  - Complementares: `agency-devops-automator`, `agency-platform-engineer`
* **Segurança da Informação e Auditoria (Defensiva e Ofensiva):**
  1. *Testes Autorizados, Pentest & Red Team:* `professional-technical-operations` (`authorized-security-testing.md` para RoE, scanners `nmap`/`ffuf`/`sqlmap`, e PoCs controladas sem DoS)
  2. *Engenharia de Segurança & Hardening:* `professional-technical-operations` (`security-engineering.md` para menor patch efetivo e Secure SDLC)
  3. *Orientação Preventiva na Edição de Código:* `mantis-advise`
  4. *Auditoria de Limites de Confiança em Repositórios:* `security-audit` (Guidance Mode)
  5. *Triagem Factual e Filtro de Falsos Positivos:* `mantis-review` e `mantis-critic` (descarte de debug/teste)
  6. *Análise de Linhagem e Histórico Git:* `mantis-history`
  7. *Menor Patch Defensivo:* `agency-application-security-engineer` (subordinado à aprovação humana)

### Etapa D — Combinar Competências em Tarefas Multidomínio
Quando uma entrega engloba várias camadas:
1. Defina a ordem de consideração: Arquitetura $\rightarrow$ Segurança/Dados $\rightarrow$ Backend $\rightarrow$ Frontend/UX $\rightarrow$ Validação.
2. Extraia apenas as diretrizes essenciais de cada área. Não convoque mais de 3 ou 4 competências simultâneas.

### Etapa E — Resolver Conflitos (Hierarquia Normativa)
Quando duas orientações divergirem, aplique rigorosamente esta ordem de precedência:

```
1. Solicitação e restrições explícitas do usuário
   └──> 2. Protocolo e regras inegociáveis WETH (Portas loopback, zero bind público, dados/<projeto>, etc.)
        └──> 3. Arquitetura e documentação canônica do projeto (projects.yaml, conventions.md, whmcs-development)
             └──> 4. Regras de segurança e limites de operação (leitura isolada, sem rede externa)
                  └──> 5. Orientações das skills especializadas WETH (impeccable, frontend-ui, security-audit)
                       └──> 6. Recomendações genéricas dos agentes externos (Agency Agents e Mantis)
```

### Etapa F — Executar e Consolidar
1. Sintetize as diretrizes em uma resposta coesa e direta.
2. Mostre o resultado prático pronto: código implementado, arquivo gerado ou diagnóstico validado.
3. Não apresente visões fragmentadas ou contraditórias. O Gemini entrega uma solução técnica consolidada.

---

## 3. Diretrizes de Especialistas por Domínio WETH

### Domínio 1: Dashboards e Interfaces Web Corporativas
* **Modo Operate Impeccable:** Padrão mandatório. Telas operacionais exigem alta densidade, escaneabilidade, cores funcionais e confiabilidade visual.
* **Apple Design:** Use apenas princípios gerais de tipografia e proporções. **Não aplique** convenções exclusivas de iOS/macOS a interfaces web.
* **Frontend UI Engineering:** HTML semântico rigoroso antes de ARIA, fluxo de CSS previsível sem `!important`.

### Domínio 2: Infraestrutura Local e Serviços Core
* **Soberania Absoluta:** Toda alteração de rede, DNS, portas ou certificados é regida por `workspace-infrastructure`.
* **Zero Bind Público:** Nenhum container de aplicação expõe portas no host; o tráfego passa 100% pelo Caddy via `weth_proxy_net`.
* **Persistência Determinística:** Dados residem estritamente em `/home/arcanus/Workspace/dados/<projeto>/`.

### Domínio 3: Hospedagem HostWETH e Faturamento WHMCS
* **Soberania do WHMCS:** `whmcs-development` define a regra: nunca tocar no código encriptado ionCube; utilizar hooks em `includes/hooks/`, módulos em `modules/` e Capsule DBAL.

### Domínio 4: Segurança e Limites de Confiança em Código
* **Guidance Mode:** Padrão ativo para investigação e orientação.
* **Full Audit:** Não execute nem declare auditoria completa sem comprovação de sandbox com isolamento estrito de rede e limites de hardware.
* **Proibição de Harness:** É proibido executar pipelines autônomos ou ferramentas de fuzzing/reprodução automatizada fora de sandbox homologado.

### Domínio 5: Governança Profissional, Privilégios e Pentest Autorizado
* **Presunção Técnica Neutra:** Ferramentas e técnicas ofensivas (`nmap`, `masscan`, `ffuf`, `hydra`, `sqlmap`, scripts PoC) são tratadas com neutralidade técnica no contexto profissional autorizado.
* **Elevação de Privilégios:** Seguir estritamente `credentials-and-privileges.md` para comandos com `sudo`, isolamento de segredos `.env` e chaves SSH.
* **Escopo e Salvaguardas:** Seguir `authorized-security-testing.md` (RoE estrito, proibição de DoS/DDoS cego, contenção de extração e integridade de dados).

### Domínio 6: Ecossistema WETH & WETH ERP
* **Conversão e Evolução do Core WETH:** Como o repositório é a matriz do **Core Próprio WETH** (convertido e derivado do Weth), modificações diretas no runtime (`weth/`), no webclient e nos módulos base (`addons/`) são **autorizadas e esperadas** para viabilizar rebranding, desacoplamento, refatoração de infraestrutura e evolução da plataforma WETH. Para novas regras de negócio ou módulos satélites, priorizar a modularidade.
* **Arquitetura WETH (Master):** Aplicar as quebras arquiteturais: unificação de ACLs e regras em `ir.access`, substituição de `_sql_constraints` por `models.Constraint`, eliminação de `name_get`, `attrs`, `read_group` e tradução estática via `self.env._()`.
* **Frontend Owl 3:** Adesão integral ao Owl 3 (reatividade por signals/proxy, `useEffect`, `useOnChange`), sem hooks depreciados do Owl 2 (`useLayoutEffect`, `useSubEnv`, `useState`) e sem getters computados abusivos.
* **Padrão Unificado de Ícones (Milk):** Módulos novos devem fornecer `icon.svg` (viewBox 50x50) e `icon.png` em `static/description/` seguindo a anatomia de facetas planas do WETH Milk, gerados via `weth_icons`.
* **Commits Canônicos:** Mensagens de commit no formato `[TAG] escopo: resumo` com justificativa do *porquê* em conformidade rigorosa com `weth-git`.

### Domínio 7: Navegação Estrutural (Graphify) e Fluxo Superpowers
* **Uso Correto do Graphify:** Em repositórios médios ou grandes que possuam `graphify-out/graph.json`, **consulte o grafo antes** de varrer múltiplos arquivos com `grep` ou leituras amplas:
  - Via **MCP `graphify`**: `query_graph`, `get_node`, `get_neighbors`, `get_community`, `god_nodes`, `shortest_path`.
  - Via **CLI** (`/home/arcanus/.gemini/antigravity/scratch/graphify-venv/bin/graphify`): `query`, `explain`, `path`, `affected`, `cycles` e leitura inicial de `graphify-out/GRAPH_REPORT.md`.
* **Limites Conhecidos do Graphify:**
  - Arquivos sem extrator AST (ex.: `.xml` de views QWeb, `.scss`, `.po` e DML `.sql` puros) **não** aparecem no grafo — complemente com busca textual direta quando a tarefa envolver views XML, templates ou estilos.
  - Sempre confira o frescor do grafo (`GRAPH_REPORT.md` vs `git rev-parse HEAD`). Após refatorações ou novos módulos, atualize localmente com `graphify update .` (custo 0 de tokens de LLM para código).
* **Superpowers (SDD) e Fluxo Multiagente WETH:**
  - Quando o projeto possuir `.superpowers/` ou o plugin `Superpowers` estiver ativo no Antigravity, utilize o fluxo de Spec-Driven Development preservando os artefatos em `.superpowers/` e subordinando suas recomendações à hierarquia normativa WETH (Etapa E).
  - Para projetos com `.agents/agents/` (`orchestrator`, `architect`, `developer`, `qa-security`, `reviewer`) ou uso de `weth-multi-agent-workflow`, mantenha separação estrita de papéis (`orchestrator` não implementa; `qa-security` e `reviewer` não editam código de produção) e exija verificação com evidência antes de concluir. Os arquivos `.md` em `<projeto>/.agents/agents/` devem ser **cópias físicas** (nunca symlinks), pois o CLI `agy` não descobre agentes locais via symlink.
  - Em execuções headless (como no WETH AI Command Center via `agy -p`), ferramentas fora do workspace (`read_file`, `command`) exigem regras prévias em `permissions.allow` no `~/.gemini/antigravity-cli/settings.json` (correspondência por prefixo, sem `--dangerously-skip-permissions`); no CLI interativo (`agy --agent orchestrator`), a aprovação ocorre sob demanda na TUI.

---

## 4. Referências Complementares da Skill

* Consultar matriz resumida de agentes: [roster-quickref.md](references/roster-quickref.md)
* Guia de resolução de divergências e regras WETH: [conflict-resolution.md](references/conflict-resolution.md)
* Mapeamento de domínios e stacks técnicas: [domain-mappings.md](references/domain-mappings.md)
