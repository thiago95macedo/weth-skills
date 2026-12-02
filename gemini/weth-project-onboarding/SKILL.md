---
name: weth-project-onboarding
description: >-
  Orienta e executa o onboarding e a integração de projetos novos ou legados ao ambiente WETH.
  Use ao iniciar projeto novo, integrar projeto existente, preparar projeto legado, configurar governança WETH, verificar coordenação de agentes ou preparar projeto para desenvolvimento no ecossistema Antigravity.
---

# WETH Project Onboarding — Integração e Governança de Projetos

Esta skill estabelece o protocolo oficial para orientar e executar, mediante diagnóstico prévio e aprovação humana explícita, a integração de **projetos novos** ou **projetos legados** ao ecossistema de desenvolvimento WETH no Google Gemini / Antigravity.

---

## 1. Princípios e Escopo de Atuação

1. **Governança Sem Invasão de Código:** O objetivo do onboarding é preparar a infraestrutura local, documentação normativa e descoberta de agentes de IA para o projeto. Ele **não implementa regras de negócio**, não refatora código de aplicação e não altera o comportamento de produção.
2. **Aprovação Única e Autonomia Integral na Fase 2:** Nenhuma modificação é executada antes da apresentação do diagnóstico e da aprovação humana do Plano Mínimo de Integração. Uma vez aprovado, **essa única aprovação autoriza a execução integral de todas as ações descritas no plano** (obrigatórias e recomendadas incluídas), incluindo adaptações técnicas locais necessárias, testes, validações e correções dentro do escopo aprovado.
3. **Responsabilidade Ponta a Ponta:** Durante o onboarding, **a própria skill conduz e executa integralmente a integração até sua conclusão** (setup, testes, validações e relatório final), sem solicitar novas aprovações intermediárias para ações já autorizadas e sem devolver etapas de integração ao usuário ou ao `orchestrator`. Na operação contínua pós-onboarding, quem coordena o desenvolvimento e aciona `weth-agent-coordination` sob demanda é o **`orchestrator`**, mantendo os **4 Gates** soberanos.
4. **Isolamento de Repositórios Git:** Cada projeto possui seu próprio ciclo de versionamento. O onboarding respeita as fronteiras Git locais e jamais realiza commits automatizados.
5. **Preservação de Customizações:** O catálogo central não sobrescreve configurações e decisões particulares pré-existentes de um projeto legado.

---

## 2. Fontes de Governança Mandatórias

Durante todas as etapas de inspeção e planejamento, a skill consulta e aplica:

* **Ponto de Entrada Normativo do Workspace:** `/home/arcanus/Workspace/AGENTS.md`
* **Coordenação Inteligente Central:** `/home/arcanus/Workspace/skills/gemini/weth-agent-coordination/SKILL.md`
* **Catálogo Central de Skills:** `/home/arcanus/Workspace/skills/gemini/`
* **Arquitetura e Governança Multiagente WETH:** `/home/arcanus/Workspace/clientes/weth/weth_ai_engineering/` — especialmente `docs/GOVERNANCE.md` (precedência absoluta dos **4 Gates** sobre qualquer skill, incluindo `professional-technical-operations` Nível 3), `docs/ADOPTION_GUIDE.md`, `templates/AGENTS.project.md`, perfis `.agents/agents/*.md` e skill `.agents/skills/weth-multi-agent-workflow/`
* **Política de Sincronização e Governança:** `/home/arcanus/Workspace/skills/gemini/catalog/synchronization-and-governance.md`
* **Skills Especializadas Pertinentes:** Consulta sob demanda (`frontend-ui-engineering`, `whmcs-development`, `workspace-infrastructure`, etc.), evitando carregar o catálogo completo indiscriminadamente.

> [!IMPORTANT]
> **Aviso de Descoberta em Repositórios Isolados:**
> O Antigravity IDE **não herda instruções da raiz do Workspace** quando um projeto filho (com `.git` próprio) é aberto diretamente. O onboarding deve sempre assegurar a criação ou ajuste de um `AGENTS.md` local no subprojeto e o link de descoberta para a coordenação.

---

## 3. Fluxos de Onboarding

### Fluxo A: Projeto Novo (Iniciação e Setup)
Utilize quando o usuário solicitar o início ou estruturação de um novo projeto no Workspace:

1. **Levantamento de Arquitetura e Stack:**
   - Identificar a tecnologia principal (PHP, Python, Node/TypeScript, Go, etc.), frameworks e tipo de aplicação (API, CLI, MCP Server, Web Dashboard).
   - Verificar se o repositório Git local foi inicializado e se possui `.gitignore` adequado às convenções WETH (sem credenciais, sem logs, sem artefatos temporários).
2. **Identificação da Documentação Necessária:**
   - Mapear a necessidade de `README.md`, `docs/architecture.md`, `docs/rules.md` e `docs/tasks.md`.
   - Estruturar o ponto de entrada normativo local: `AGENTS.md`, utilizando `weth_ai_engineering/templates/AGENTS.project.md` como base.
3. **Consulta à Coordenação WETH:**
   - No onboarding, preparar a estrutura de descoberta; na operação contínua, o **`orchestrator`** coordena a execução e aciona `weth-agent-coordination` sob demanda conforme a stack (ex.: websites, apps React/Tailwind, dashboards, backend, banco de dados), mantendo os **4 Gates** soberanos.
4. **Disponibilização de Skills Pertinentes (com Disciplina de Context Budget):**
   - Disponibilizar `.agents/skills/weth-agent-coordination` seguindo `docs/ADOPTION_GUIDE.md` (§4) quanto a **symlink local** vs. **vendoring** (portabilidade e fallback caso o catálogo central `/home/arcanus/Workspace/skills/gemini/` esteja ausente).
   - **Projetos Website / Frontend (HTML/CSS/JS/PHP):** Disponibilizar via symlink apenas as skills Tier 1 pertinentes ao escopo (`frontend-ui-engineering`, `frontend-design`, `design-systems`, `emil-design-eng`, `svg-design`, `impeccable`, `web-design-guidelines`, e `epic-design` apenas se houver demanda de scrollytelling 2.5D). Manter `openchart` e `opendata-api` em **Tier 2 (sob demanda)**.
   - **Projetos React / Next.js / Vite / Astro / Tailwind (`components.json`):** Incluir symlink para `shadcn` (integrado ao servidor MCP global `shadcn`). Nunca vincular `shadcn` em projetos HTML/PHP vanilla sem React/Tailwind.
5. **Definição de Infraestrutura Local:**
   - Validar requisitos de contêineres Docker (rede `weth_proxy_net`, sem publicação em `0.0.0.0`, `host_bind: none`).
   - Definir domínio local de desenvolvimento (`<projeto>.test`) roteado via Caddy HTTPS.
   - Definir diretório de persistência determinística: `/home/arcanus/Workspace/dados/<projeto>/`.
6. **Formulação do Plano Mínimo:**
   - Apresentar o plano de setup inicial para validação do usuário antes de criar arquivos.

---

### Fluxo B: Projeto Legado (Integração e Adequação)
Utilize quando o usuário trouxer um projeto existente para o Workspace ou solicitar a adequação de um repositório já em andamento:

1. **Auditoria de Decisões e Regras Existentes:**
   - Ler integralmente arquivos de regras pré-existentes (`AGENTS.md`, `docs/rules.md`, `conventions.md`, etc.).
   - Mapear restrições inegociáveis de negócio (ex.: arquivos criptografados, temas isolados, credenciais fora do docroot).
2. **Verificação da Integração de Agentes:**
   - Verificar se existe `AGENTS.md` na raiz do repositório legado e se ele referencia a coordenação WETH.
   - Inspecionar a pasta `.agents/skills/`: verificar se há cópias físicas versionadas, links simbólicos quebrados ou ausência de ponto de entrada.
3. **Preservação de Customizações Locais:**
   - Não substituir pastas físicas versionadas de skills por links que sujem o Git com exclusões (`git status`).
   - Preservar particularidades do repositório contra imposições genéricas do catálogo central.
4. **Detecção de Conflitos e Lacunas:**
   - Comparar eventuais skills compartilhadas locais com a fonte canônica utilizando `diff -ru`.
   - Identificar portas em conflito, ausência de `.gitignore` para segredos ou falta de suporte HTTPS local `*.test`.
5. **Classificação e Proposta Mínima:**
   - Categorizar estritamente os ajustes em Obrigatórios, Recomendados e Desnecessários.
   - Propor somente a menor intervenção necessária para integrar o legado sem risco de quebra.

---

## 4. Fluxo Definitivo e As Duas Fases de Execução

### Fluxo Definitivo
1. **`orchestrator` identifica a necessidade** de onboarding ou adequação do projeto.
2. **`weth-project-onboarding` executa o diagnóstico (Fase 1)** e formula o Plano Mínimo de Integração.
3. **Uma aprovação humana do plano** autoriza o pacote completo de integração.
4. **Onboarding executa, testa e valida integralmente (Fase 2)** todas as ações previstas no plano, incluindo adaptações técnicas locais necessárias e correções dentro do escopo aprovado.
5. **Relatório final ao `orchestrator`** com evidências objetivas das ações executadas e validações concluídas.

```
┌────────────────────────────────────────────────────────┐
│        FASE 1: Diagnóstico e Planejamento              │
│  - Inspeção passiva e mapeamento de dependências       │
│  - Classificação (Obrigatório / Recomendado / Inútil)  │
│  - Apresentação do Plano Mínimo de Integração          │
└───────────────────────────┬────────────────────────────┘
                            │
           [UMA APROVAÇÃO HUMANA DO PLANO]
                            │
                            ▼
┌────────────────────────────────────────────────────────┐
│        FASE 2: Execução Integral e Validação           │
│  - Execução completa de tudo o que consta no plano     │
│  - Adaptações técnicas locais, testes e correções      │
│  - Sem micro-aprovações e sem devolver etapas          │
│  - Relatório final ao Orchestrator                     │
└────────────────────────────────────────────────────────┘
```

### Fase 1 — Diagnóstico e Planejamento (Sempre Passiva)
1. Inspecionar o diretório do projeto, arquivos de documentação, configuração e estado do Git.
2. Elaborar relatório de diagnóstico estruturado:
   - **Contexto e Stack:** Descrição concisa da tecnologia e arquitetura.
   - **Ajustes Obrigatórios:** Itens vitais para descoberta e conformidade de segurança (ex.: criação de `AGENTS.md` local, link simbólico de coordenação, `.gitignore` de credenciais).
   - **Ajustes Recomendados:** Melhorias dimensionadas de documentação interna, equipe multiagente, Graphify local, links de skills pertinentes ou scripts de validação. Tudo o que for incluído no Plano Mínimo de Integração será executado integralmente após a aprovação única.
   - **Ajustes Desnecessários / Desaconselhados:** Ações que devem ser evitadas explicitamente (ex.: sobrescrever skills locais, alterar código-fonte funcional, instalar bibliotecas globais, duplicar o catálogo central).
3. **Apresentar o Plano Mínimo de Integração** descrevendo e dimensionando claramente todas as ações (Obrigatórias e Recomendadas selecionadas), critérios de validação e eventuais exclusões.
4. **PARAR e aguardar uma única aprovação humana explícita do plano.**

### Fase 2 — Execução Integral e Validação (Autonomia Ponta a Ponta)

> [!IMPORTANT]
> **Regra Central de Autonomia:**
> A aprovação humana do Plano Mínimo de Integração autoriza a execução integral de **todas as ações nele descritas** (Obrigatórias e Recomendadas incluídas no plano), incluindo adaptações técnicas locais necessárias, testes, validações e correções dentro do escopo aprovado. A skill deve conduzir o processo até sua conclusão, **sem solicitar novas aprovações intermediárias para ações já autorizadas** e **sem devolver tarefas de integração ao usuário ou ao `orchestrator`**.

Uma vez aprovado o plano:
1. **Executar integralmente todas as etapas previstas no plano aprovado** (criação/ajuste de `AGENTS.md`, links simbólicos/vendoring de skills, `.gitignore`, equipe multiagente, setup local de Graphify quando incluído, documentação inicial e scripts de validação).
2. **Realizar adaptações técnicas locais, testes, validações e correções** necessárias para que a integração funcione de ponta a ponta dentro do escopo aprovado (ex.: ajuste de paths de symlink, exclusões no `.gitignore`, validação com `agy --agent orchestrator -p "Reply only: OK" --output-format json`, checagem de integridade de links e `git status`).
3. **O que continua exigindo autorização humana específica (Limites Inegociáveis):**
   - **Alterações em produção** (acesso, alteração ou extração de dados/ambientes produtivos).
   - **Infraestrutura compartilhada** (Caddy central, Docker daemon, DNS host, portas ou redes compartilhadas fora do escopo local aprovado).
   - **Configurações globais do host e MCPs** (ex.: `~/.gemini/config/mcp_config.json`, configurações globais do Antigravity ou do sistema operacional).
   - **Instalação de dependências não contemplada no plano** (pacotes `npm`, `pip`, `composer` ou pacotes de sistema não previstos explicitamente no plano aprovado).
   - **Ações que ultrapassem o escopo aprovado** (implementar regras de negócio/funcionalidades, refatorar código existente ou realizar commits automatizados no Git).
   - **Operações que acionem algum dos quatro Gates** (Arquitetura/Escopo, Segurança/Permissões, Dados/Integridade, Infraestrutura/Integração Externa) sem autorização aplicável no plano.
4. **Emitir Relatório Final ao `orchestrator`** contendo o resumo objetivo das ações executadas, adaptações locais realizadas, comandos e resultados literais dos testes/validações e eventuais pendências que exijam autorização específica.

> [!WARNING]
> **Princípio de Separação de Fases:**
> A aprovação do Plano Mínimo de Integração autoriza **integralmente o onboarding até sua conclusão e validação**, mas **NUNCA** representa autorização para iniciar o desenvolvimento de funcionalidades da aplicação ou refatoração de código de negócio. A etapa de desenvolvimento deve ser conduzida pelo `orchestrator` em fluxo próprio.

---

## 5. Diretrizes para Banco de Dados e Ambiente

Quando o projeto envolver banco de dados relacional, NoSQL ou cache:

1. **Identificação Tecnológica:**
   - Mapear a tecnologia (MySQL/MariaDB, PostgreSQL, Redis, SQLite) e versão alvo.
2. **Verificação de Ambiente Local:**
   - Verificar se já existe contêiner local provisionado na rede privada `<projeto>_backend_net` com persistência em `/home/arcanus/Workspace/dados/<projeto>/`.
   - Garantir que as portas do banco **não estejam expostas publicamente** (`host_bind: none` ou binds restritos em loopback quando imprescindível).
3. **Cópia / Réplica da Base de Produção (Quando Aplicável):**
   - Para projetos legados onde a reprodução do comportamento real exige dados reais:
     - Avaliar a obtenção de dump via conectores ou MCPs autorizados (`cpanel`, `cpanel_ssh`, etc.).
     - **Autorização Prévia e Estrita:** NUNCA acessar servidores de produção ou extrair bases de dados sem necessidade comprovada e autorização explícita do operador.
     - Preservar integridade de schemas e dados de teste.
     - Isolar credenciais sensíveis no arquivo `.env` local (permissão `600`, incluído no `.gitignore`), nunca exibindo senhas em tela ou versionando segredos.

---

## 6. Integração de Graphify e Superpowers

1. **Graphify (Recomendado para Projetos Médios/Grandes):**
   - Na **Fase 1 (Diagnóstico)**, avaliar se o volume de arquivos ou módulos justifica indexação estrutural (ex.: monorepos, ERP WETH/Odoo, múltiplos serviços).
   - Na **Fase 2 (quando incluído no plano aprovado)**:
     - **(i) Setup local do projeto:** Executar integralmente o setup local — gerar o grafo inicial sem custo de LLM com `/home/arcanus/.gemini/antigravity/scratch/graphify-venv/bin/graphify update .`, instalar regras/workflows locais (`.agents/rules/graphify.md` e `.agents/workflows/graphify.md` via `graphify antigravity install`), garantir `graphify-out/` no `.gitignore` (ou `.git/info/exclude`), instalar hooks Git se previsto no plano e validar a geração do grafo.
     - **(ii) Configuração global do host (autorização específica):** Apontar o servidor MCP `graphify` em `~/.gemini/config/mcp_config.json` para o `graphify-out/graph.json` do projeto ativo **exige autorização humana específica** antes de modificar qualquer configuração global.
2. **Superpowers (Spec-Driven Development):**
   - Na **Fase 1**, verificar se o projeto já possui `.superpowers/` (como em projetos com histórico SDD) e se o plugin `Superpowers` está instalado/habilitado no Antigravity IDE.
   - Em projetos legados, **preservar integralmente** a pasta `.superpowers/` existente e respeitar sua política local de versionamento (não remover nem sobrescrever).
3. **Equipe Multiagente WETH (`orchestrator` + Especialistas):**
   - Na **Fase 1 (Diagnóstico)**, verificar conforme `docs/ADOPTION_GUIDE.md` (§2 e §5) se `<projeto>/.agents/` possui os 5 perfis canônicos (`orchestrator`, `architect`, `developer`, `qa-security`, `reviewer`), `.agents/hooks.json` / `.agents/hooks/`, `.agents/skills/weth-multi-agent-workflow`, e se o `.gitignore` cobre os artefatos de execução paralela (`.worktrees/`, `.agents/state/`, `progress.md` e `.superpowers/`).
   - Na **Fase 2 (quando incluído no plano aprovado)**:
     - Seguir `docs/ADOPTION_GUIDE.md` (§2, §4 e §5) para disponibilizar os 5 perfis em `<projeto>/.agents/agents/*.md`, `.agents/hooks.json` / `.agents/hooks/` e a skill `weth-multi-agent-workflow` em `<projeto>/.agents/skills/`. **Importante:** os 5 perfis `.agents/agents/*.md` e os hooks devem ser **cópias físicas** (nunca symlinks, pois o CLI `agy` não descobre agentes locais via symlink e worktrees exigem portabilidade).
     - Em projetos já integrados ou legados, realizar sincronização segura via `diff -u` / `diff -ru` sem sobrescrever customizações locais não previstas no plano.
     - Adicionar `.worktrees/`, `.agents/state/`, `progress.md` e `.superpowers/` ao `.gitignore` padrão (preservando projetos legados que versionam `.superpowers/`).
     - Validar integralmente a descoberta executando `agy --agent orchestrator -p "Reply only: OK" --output-format json` na raiz do projeto e, quando hooks WETH estiverem presentes, `python3 .agents/hooks/test_pre_tool_use.py -v`.

---

## 7. Formato do Diagnóstico de Onboarding (Fase 1)

Ao concluir a inspeção, apresente o diagnóstico seguindo este modelo:

````markdown
# Diagnóstico de Onboarding WETH: <Nome do Projeto>

### 1. Perfil do Projeto
- **Tipo:** [Novo / Legado]
- **Stack / Linguagem:** <Linguagem e Frameworks>
- **Repositório Git:** [Independente / Monorepo / Sem Git] (Status: clean/dirty)
- **Descoberta Atual de Agentes:** [Ausente / Parcial / Conforme]

### 2. Classificação das Ações de Integração

#### A. Ações Obrigatórias
- [ ] Criação/Ajuste de `<projeto>/AGENTS.md` com protocolo WETH e autonomia documentada.
- [ ] Criação do link simbólico `.agents/skills/weth-agent-coordination`.
- [ ] Confinamento de segredos em `.env` e cobertura em `.gitignore`.

#### B. Ações Recomendadas
- [ ] Criação de `docs/tasks.md` para acompanhamento de fases.
- [ ] Integração da equipe multiagente WETH (cópias físicas de `.agents/agents/{orchestrator,architect,developer,qa-security,reviewer}.md`, `.agents/hooks.json` + `.agents/hooks/`, `.agents/skills/weth-multi-agent-workflow` e `.gitignore` para `.worktrees/`, `.agents/state/`, `progress.md`).
- [ ] Link local para skills especializadas pertinentes à stack (ex.: `design-systems`, `frontend-design`, `emil-design-eng`, `svg-design`, `web-design-guidelines`; `epic-design` se 2.5D; `shadcn` se React/Tailwind), preservando skills de nicho (`openchart`, `opendata-api`) em Tier 2 sob demanda.

#### C. Ações Desnecessárias / Veto Explícito
- [x] NÃO refatorar código legado em `<pasta/arquivo>`.
- [x] NÃO sobrescrever skills locais existentes em `.agents/skills/<skill>`.
- [x] NÃO alterar contêineres centrais ou portas de rede compartilhadas.

### 3. Plano Mínimo de Integração Proposto
<Descrição objetiva e dimensionada de todas as ações — Obrigatórias e Recomendadas incluídas neste plano — que serão executadas, testadas e validadas integralmente na Fase 2 após aprovação única>

---
**Aguardando autorização:** Deseja aprovar este Plano Mínimo de Integração para execução integral, testes e validação da Fase 2 até a conclusão?
````
