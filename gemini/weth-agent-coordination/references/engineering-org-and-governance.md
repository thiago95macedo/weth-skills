# Organograma de Engenharia, Fluxo Operacional e Governança Humana

Este documento define o modelo operacional real da coordenação de engenharia em `weth-agent-coordination`, refletindo **exclusivamente** os recursos existentes e verificáveis no ambiente. As quatro frentes abaixo representam **competências e responsabilidades**, não 12 agentes persistentes independentes.

---

## 1. Modelo em Três Níveis

```mermaid
flowchart TD
    D["Nível 1 — Demandante / Direção do Produto (Humano)\nOrigina demanda, define objetivos, prioridades\ne critérios de aceitação"]
    TL["Nível 2 — Tech Lead / Orquestração Técnica\nInterpreta, define arquitetura (delegada), planeja,\ndistribui, coordena, integra e corrige"]

    D -->|"Demanda e critérios"| TL

    subgraph N3["Nível 3 — Frentes Especializadas (sob demanda e por risco)"]
        ENG["Engenharia\nDBA · Backend · Frontend · Mobile"]
        QA["Qualidade\nQA · Performance"]
        SEC["Segurança\nAppSec · Code Review"]
        OPS["Operações\nDevOps · SRE · Technical Writer"]
    end

    TL --> ENG
    TL --> QA
    TL --> SEC
    TL --> OPS

    ENG --> VI
    QA --> VI
    SEC --> VI
    OPS --> VI

    VI["Validação Integrada\nTestes · Code Review · Segurança · Desempenho · Confiabilidade · Evidências"]
    G1{"Gate Humano 1\nAceitação do Produto\n(Demandante)"}
    G2{"Gate Humano 2\nAutorização de Produção\n(Demandante)"}
    PROD["Deploy / Liberação em Produção"]

    VI --> G1
    G1 -->|"Reprovado: retorna para correção"| TL
    G1 -->|"Aceito (não autoriza deploy)"| G2
    G2 -->|"Autorizado explicitamente"| PROD
```

### Nível 1 — Demandante / Direção do Produto (Humano — Thiago Macedo)
Autoridade exclusiva para:
- **Originar a demanda** e definir objetivos, prioridades e critérios de aceitação.
- Aprovar decisões arquiteturais relevantes e resolver conflitos fora da autonomia técnica delegada.
- Aprovar alterações de alto impacto ou irreversíveis e commits/pushes quando exigido pelo `AGENTS.md` local ou pelo escopo.
- **Gate Humano 1 — Aceitação do Produto:** avaliar o produto entregue e decidir se atende ao solicitado. Em caso de reprovação, a entrega retorna ao Tech Lead para correção e nova avaliação.
- **Gate Humano 2 — Autorização de Produção:** autorizar explicitamente deploys e liberações em produção.

> **Regras fundamentais:** **Conclusão técnica ≠ aceitação do produto ≠ autorização de produção.** A aprovação do produto não implica autorização automática de deploy. Nenhum agente, skill, automação ou orquestrador pode aprovar autonomamente a própria entrega ou autorizar sua liberação em produção.

### Nível 2 — Tech Lead / Orquestração Técnica
Responsabilidade do agente principal do Antigravity com `weth-agent-coordination`:
- Interpretar a demanda, escopo, riscos e dependências; consultar `AGENTS.md` local, estado mínimo de retomada e `graphify-out/` (quando existir).
- Definir a arquitetura **dentro da autonomia delegada**.
- Planejar, selecionar **somente** as competências necessárias (sem acionar especialistas automaticamente) e distribuir tarefas com contratos de API, interfaces e fronteiras de arquivos **antes** de execuções paralelas.
- Coordenar agentes e ferramentas, garantindo independência entre implementação e revisão nas faixas de risco aplicáveis.
- Integrar resultados, conduzir correções (inclusive após eventual reprovação na aceitação) e pré-verificar tecnicamente os critérios antes de apresentar a entrega com evidências reais e pendências para avaliação humana.
- **Limite explícito:** não substitui o demandante nas decisões finais e não pode aceitar o produto em seu nome.

---

## 2. Matriz Real de Responsabilidades (12 Funções)

Legenda de disponibilidade real:
- **[1] Disponível e funcional** — pronto para uso direto.
- **[2] Existente, em camada externa (plugin)** — disponível fora de `skills-index.json`, integrado via roteamento.
- **[3] Parcial** — coberto apenas em stacks específicas ou sem guia genérico dedicado.
- **[4] Inexistente** — oportunidade futura (não criar agente/skill fictício sem demanda real).
- **[5] Absorvida por outra função** — não justifica artefato dedicado neste momento.

| Frente | Função | Responsabilidade | Recursos Reais no Ambiente | Status | Lacuna / Oportunidade Futura |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Orquestração | **Tech Lead** | Coordenação, risco, contratos e consolidação | Agente principal + `weth-agent-coordination` + `superpowers` (`brainstorming`, `writing-plans`) + `graphify` | **[1]** | Evoluído com este documento (faixas de risco, contratos e Gate humano). |
| Engenharia | **DBA** | Modelagem, migrações, queries e índices | Conhecimentos parciais em `weth-security`, `whmcs-development` e `workspace-infrastructure` | **[3]** | Sem skill genérica de PostgreSQL/MariaDB em `skills-index.json` (oportunidade futura sob demanda). |
| Engenharia | **Backend** | APIs, serviços, regras de negócio e integrações | `weth-guidelines` (WETH ERP), `whmcs-development` (WHMCS), plugin `cloudflare` (Workers) | **[3]** | Sem skill genérica de Backend (PHP/Python/Node) após consolidação do catálogo. |
| Engenharia | **Frontend** | Interfaces web, UX, acessibilidade e design | `impeccable`, `design-systems`, `emil-design-eng`, `shadcn`, `svg-design`, `weth-web-guidelines`, `modern-web-guidance` | **[1]** | Cobertura sólida; manter seleção do modo adequado (*Operate* vs *Persuade*). |
| Engenharia | **Mobile** | Apps iOS / Android / cross-platform | Nenhum recurso operacional (`catalog/mobile-mcp.md` é apenas documentação de referência não instalada) | **[4]** | Avaliar somente se surgir projeto mobile real. |
| Qualidade | **QA** | Testes, regressões, critérios de aceitação e UI real | Plugin `superpowers` (`test-driven-development`, `systematic-debugging`, `verification-before-completion`) + subagente `browser` + MCP `chrome-devtools` (`a11y-debugging`, `cookie-debugging`) | **[2]** | Agora mapeado explicitamente na frente de Qualidade. |
| Qualidade | **Performance** | Web Vitals, memória e gargalos | Plugin `chrome-devtools-plugin` (`web-perf`, `debug-optimize-lcp`, `memory-leak-debugging`) + `cloudflare` (`workers-profiling`) | **[2]** | Sem guia dedicado de profiling de backend/SQL (oportunidade futura). |
| Segurança | **AppSec** | Vulnerabilidades, permissões, dados e hardening | `professional-technical-operations` (`tier-0`), `security-audit`, `mantis-*` (`mantis-advise` + 9 `tier-2b-mantis` + 9 `tier-2b-mantis-ref`), `weth-security` | **[1]** | Cobertura ampla (22/35 skills no índice); manter uso proporcional e em *Guidance Mode*. |
| Segurança | **Code Review** | Revisão independente de qualidade e risco | Plugin `superpowers` (`requesting-code-review`, `receiving-code-review`) + `weth-review` + `mantis-review` / `mantis-critic` + subagente `research` / `self` (*read-only*) | **[1]** | Aplicar independência real conforme faixa de risco (Seção 4). |
| Operações | **DevOps** | Infraestrutura, containers, DNS, proxy e deploy | `workspace-infrastructure` (Dokploy/Traefik/`*.dev`/`*.prod`/`*.infra`), plugin `cloudflare`, `gcloud`, MCPs `cpanel`, `whm`, `whmcs` | **[1]** | Sempre validar qual conta/escopo um MCP atende antes de executar ações externas. |
| Operações | **SRE** | Observabilidade, SLO/SLI, rollback e incidentes | Procedimentos pontuais em `workspace-infrastructure` e `cloudflare` (`workers-profiling`) | **[4]** | Sem runbook genérico de observabilidade/incidentes (oportunidade futura sob demanda). |
| Operações | **Technical Writer** | Documentação operacional, onboarding e handoff | `weth-project-onboarding`, `AGENTS.md` local, `mantis-report` (segurança) | **[5]** | Absorvido pelo Tech Lead + referências existentes; não exige skill dedicada agora. |

---

## 3. Fluxo Operacional de 13 Etapas (Proporcional ao Risco)

Nem toda tarefa percorre as 13 etapas com a mesma cerimônia. O Tech Lead escala o processo pela faixa de risco:

1. Demanda originada pelo **Demandante / Direção do Produto** (objetivos, prioridades e critérios de aceitação) e interpretada pelo Tech Lead.
2. Identificação do projeto (`PROJECT_ROOT` / `AGENTS.md`) e carregamento mínimo de contexto.
3. Análise de escopo, dependências e faixa de risco (**Baixo**, **Médio**, **Alto** ou **Crítico**).
4. Seleção apenas das competências e recursos necessários (Engenharia, Qualidade, Segurança, Operações).
5. Definição da arquitetura (dentro da autonomia delegada), plano e contratos (APIs, interfaces, schema, arquivos permitidos) antes de execução paralela.
6. Distribuição das atividades (execução direta ou subagentes reais quando justificado) e coordenação de agentes/ferramentas.
7. Execução especializada estritamente dentro do escopo autorizado.
8. **Validação integrada (testes e evidências):** lint, testes reais, desempenho, confiabilidade e UI/console quando aplicável.
9. **Validação integrada (revisão independente):** revisão de código e segurança conforme faixa de risco.
10. Integração de resultados e consolidação técnica pelo Tech Lead.
11. Apresentação da entrega para avaliação humana com evidências reais, skills utilizadas e limitações/pendências.
12. **Gate Humano 1 — Aceitação do Produto:** o demandante avalia se a entrega atende ao solicitado (commits conforme `AGENTS.md`). *Se reprovada, retorna ao Tech Lead (etapa 5/6) para correção e nova avaliação.*
13. **Gate Humano 2 — Autorização de Produção:** autorização explícita e independente do demandante para liberação em produção (a aceitação do produto não autoriza deploy automaticamente).

---

## 4. Faixas de Risco, Contratos e Revisão Independente

### Delegação real e não-delegação no runtime
- **Não delegar por padrão:** tarefas localizadas de **1–2 arquivos** ou ajustes diretos devem ser executados pelo agente principal (subagentes adicionam custo de inicialização e duplicação de contexto).
- **`research`** (somente leitura, sem rede): ideal para levantamento amplo sem poluir a janela principal ou revisão estática de diffs sem risco de mutação.
- **`self`** (contexto isolado, com mesmas ferramentas): usar para revisão independente de código **com instrução explícita de somente leitura** ou para subtarefas isoladas com contrato fechado.
- **`browser`**: validação visual/funcional real em UI via Chrome DevTools.
- **Nunca** simular reuniões de agentes nem declarar execução paralela inexistente.

### Matriz proporcional por faixa de risco

| Faixa de Risco | Exemplos | Coordenação & Contrato | Revisão Independente | Autorização Humana |
| :--- | :--- | :--- | :--- | :--- |
| **Baixo** | Texto, ajuste pontual de CSS, correção trivial de 1 arquivo | Execução direta pelo Tech Lead; sem subagentes | Dispensada; autoverificação objetiva (diff + check local) | Conforme política de commit do `AGENTS.md` |
| **Médio** | Nova feature interna, bug de lógica, ajuste de endpoint/template | Plano curto se multifase (`writing-plans`); testes reais | Recomendada via checklist `requesting-code-review` ou subagente `research` (*read-only*) após implementar | Aprovação para commit/push se exigida localmente |
| **Alto** | Autenticação/RBAC, LGPD, uploads, migração de schema, refatoração ampla | Contrato explícito (arquivos, API, critérios de aceite) antes de editar | **Obrigatória** após implementação: subagente *read-only* (`research` ou `self`) focado em Code Review + AppSec (`security-audit` / `mantis-review`) | Aprovação explícita antes de commit/push ou alteração irreversível |
| **Crítico** | Infra compartilhada, credenciais, ações destrutivas, **deploy/produção** | Contrato + plano de rollback + checagem de divergência dev vs prod | **Obrigatória** (Code Review + AppSec + QA real/smoke checks pré e pós-deploy) | **Obrigatória e exclusiva** da Direção Humana antes de executar |

### Contrato mínimo de delegação (obrigatório antes de subagentes ou execuções paralelas)
- **Objetivo e critério objetivo de pronto** (saída esperada em formato conciso).
- **Arquivos/diretórios permitidos** (e explicitamente proibidos).
- **Interfaces/contratos** (rotas, payloads, tipos, schema).
- **Restrições aplicáveis do `AGENTS.md` local** (resumidas em tópicos curtos, ex.: Git, LGPD, infra).
- **Evidência exigida ao concluir.**
- **Anti-duplicação de contexto (proibido):** **não** repassar `SKILL.md`, `AGENTS.md`, relatórios inteiros ou logs brutos no prompt do subagent; informe apenas caminhos exatos e o trecho/objetivo necessário para a tarefa.

---

## 5. Regras de Governança Obrigatórias

- **Separação de papéis e revisão:** quem desenvolve não deve ser o único responsável pela revisão em entregas de risco **Alto** ou **Crítico** (e deve buscar revisão leve em risco **Médio**).
- **Três estados distintos:** **conclusão técnica ≠ aceitação do produto ≠ autorização de produção**. A aprovação do produto não implica autorização automática de deploy.
- **Autoridade do demandante:** o Tech Lead não substitui o demandante nas decisões finais e **não pode aceitar o produto em seu nome**.
- **Sem autoaprovação:** nenhum agente pode aprovar autonomamente a própria entrega ou autorizar sua liberação em produção.
- **Ciclo de reprovação:** uma reprovação na aceitação retorna a entrega ao Tech Lead para correção, nova validação integrada e nova avaliação humana.
- **Escopo estrito:** não alterar arquivos fora do escopo autorizado nem desfazer alterações preexistentes do usuário.
- **Evidência real:** nenhum teste pode ser declarado aprovado sem execução real; nenhum resultado de ferramenta pode ser inventado.
- **Ações de UI:** build ou `HTTP 200` não bastam — verificar renderização, console e fluxos reais ou declarar explicitamente a pendência.
- **Proporcionalidade:** aplicar o rigor compatível com o risco; não criar burocracia para tarefas triviais.

---

## 6. Processo de Aprovação e Liberação em Produção

0. **Recuperação Obrigatória de Contexto Operacional:** Antes de perguntar ao demandante qual servidor, painel ou método de deploy utilizar, consulte `AGENTS.md`, a documentação operacional do projeto (`docs/workflows/deploy.md`, `docs/deploy.md`, `docs/runtime/`, `docs/database-workflow.md` ou equivalente) e o histórico recente (`git log`). Ausência de CI/CD não indica ausência de procedimento de deploy. Se houver divergência entre documentação, configuração e histórico, reporte-a explicitamente e peça confirmação **somente** do dado realmente desconhecido.
1. **Pré-checagem:** diff limpo/restrito ao escopo, sintaxe e validação integrada aprovadas (testes, revisão, segurança, desempenho, confiabilidade), patches de banco e comparação entre versão local e produção (nunca sobrescrever cegamente se houver divergência).
2. **Proposta ao demandante:** apresentar o que será publicado, evidências, impacto, risco, plano de rollback e eventuais pendências de verificação.
3. **Gate Humano 1 — Aceitação do Produto:** confirmar que a entrega atende aos critérios solicitados (*reprovação → retorna ao Tech Lead para correção e nova avaliação*).
4. **Gate Humano 2 — Autorização de Produção:** aguardar autorização explícita e independente do demandante para `commit`/`push` (quando exigido) e para o `deploy`. Aceitação do produto **não** autoriza publicação automaticamente.
5. **Execução controlada:** preservar `.env`, uploads/storage e dados persistentes; enviar em ordem segura.
6. **Pós-deploy (smoke checks):** validar rotas críticas, ausência de erros de runtime e integridade dos arquivos publicados; registrar limitações de verificação (ex.: telas autenticadas).

---

## 7. Registro de Lacunas e Oportunidades Futuras

Não criar agentes, skills ou plugins artificiais agora. Registrar apenas para reavaliar sob demanda real:
- **DBA genérico** (PostgreSQL/MariaDB: modelagem, migrações seguras e tuning de queries).
- **Backend genérico** (PHP/Python/Node fora de WETH ERP e WHMCS).
- **SRE / Observabilidade** (SLO/SLI, runbooks de incidentes, backup/restore e monitoramento).
- **Mobile** (avaliar somente ao iniciar projeto mobile nativo ou cross-platform).
- **MCPs duplicados/inativos em disco** (revisão futura de higiene da configuração fora deste escopo).

