---
name: weth-agent-coordination
description: "Coordenação global de engenharia para o agente principal em sessão única. Interpreta demandas técnicas, lê a identidade local do projeto (AGENTS.md), descobre e consulta skills especializadas sob demanda via skills-index.json (Progressive Disclosure), combina domínios com parcimônia e resolve conflitos pela hierarquia normativa de cinco níveis, mantendo a autonomia de cada repositório."
---

# WETH Agent Coordination — Coordenação Global de Engenharia

Esta skill orienta o agente principal (Google Gemini / Antigravity, em sessão única) a coordenar tarefas de engenharia em um ambiente único com projetos autônomos. Ela estrutura a leitura do contexto local do projeto, a descoberta sob demanda de skills especializadas, a continuidade operacional entre conversas e a resolução de conflitos por escopo.

**Princípio central:** *Skills são fontes de conhecimento especializado, não agentes concorrentes.*

---

## 1. Princípios Operacionais

1. **Coordenação Contextual e Silenciosa:** O usuário não precisa invocar nomes de skills manualmente. O agente principal avalia a demanda, consulta o conhecimento pertinente e entrega a solução consolidada.
2. **Proporcionalidade e Parcimônia:** Tarefas simples demandam execução imediata ou no máximo 1 skill pertinente. Evite carregamento desnecessário de contexto e fluxos burocráticos em demandas rotineiras.
3. **Três Níveis de Conhecimento:**
   - **Global:** ferramentas, MCPs e governança transversal (`~/.gemini/` ou equivalente do runtime).
   - **Compartilhado:** catálogo central (`<CATALOG_ROOT>`, descoberto dinamicamente).
   - **Local:** identidade, `AGENTS.md`, documentação, **4 Gates** calibrados e testes do repositório ativo (`<PROJECT_ROOT>`).
4. **Progressive Disclosure (Índice Único + 3 Camadas):** Para descobrir skills do catálogo compartilhado (`tier-0`, `tier-1`, `tier-2`, `tier-2b-mantis`, `weth-sgi`), resolva `<CATALOG_ROOT>` conforme [path-resolution.md](references/path-resolution.md) e filtre `<CATALOG_ROOT>/catalog/skills-index.json` via `run_command` (`python3` ou `grep` por `domain`, `tier`, `name` ou palavra-chave — **nunca** leia o JSON inteiro com `read_file`), lendo apenas o `SKILL.md` indicado em `canonical_path`. Considere também as outras duas camadas registradas em `<CATALOG_ROOT>/catalog/sources.json`: **plugins do Marketplace** (`~/.gemini/config/plugins/`) e **skills globais independentes** (`~/.gemini/config/skills/`).
5. **Agente Principal Único & Quatro Gates:** O agente analisa, decide e executa na mesma sessão, respeitando os **4 Gates** calibrados pelo projeto (Arquitetura/Escopo, Segurança/Permissões, Dados/Integridade, Infraestrutura/Integração Externa). Nunca declare execuções paralelas inexistentes.
6. **Autonomia de Projetos:** Regras específicas de um ecossistema (ex.: WHMCS, WETH ERP, infraestrutura compartilhada) **não** são impostas a outros repositórios; o `AGENTS.md` local é autossuficiente.

---

## 2. Fluxo de Coordenação (Seis Etapas)

```
[A: Interpretar] ──> [B: Mapear Contexto] ──> [C: Consultar Sob Demanda]
                                                        │
[F: Executar e Consolidar] <── [E: Resolver Conflitos] <── [D: Combinar Domínios]
```

* **A — Interpretar:** Identifique objetivo, tipo de entrega, domínio, risco e restrições do usuário.
* **B — Mapear Contexto:** Leia o `AGENTS.md` local do projeto ativo (e estado mínimo de retomada, se aplicável). **Descobrir contexto não significa auditar o projeto inteiro:** inspecione somente o necessário para decidir e executar a tarefa. Considere `professional-technical-operations` (Tier 0) para privilégios/`sudo` e segurança, e ative skills condicionais (`workspace-infrastructure`, `whmcs-development`, `weth-guidelines`, etc.) **somente** quando o escopo justificar.
* **C — Consultar Sob Demanda:** Selecione apenas as competências realmente necessárias (em geral 1 skill principal; em tarefas multidomínio, no máximo 2 complementares) via `skills-index.json`, `sources.json` ou [domain-mappings.md](references/domain-mappings.md). Detalhes de stacks específicas residem sob demanda em [domain-mappings.md](references/domain-mappings.md) e nos respectivos `SKILL.md`.
* **D — Combinar Domínios:** Em entregas multidomínio, siga a ordem `Arquitetura → Segurança/Dados → Backend → Frontend/UX → Validação`, extraindo apenas o essencial. O teto de 3–4 competências é limite máximo, nunca meta.
* **E — Resolver Conflitos (Hierarquia de Cinco Níveis):**
  1. Instruções explícitas do usuário
  2. Governança global do ambiente (`professional-technical-operations`, `workspace-infrastructure` quando aplicável)
  3. Identidade e governança do projeto (`AGENTS.md` local, arquitetura, regras e 4 Gates)
  4. Skills especializadas selecionadas sob demanda
  5. Recomendações externas (documentação, `agency-agents`, `mantis` e terceiros)
* **F — Executar e Consolidar:** Entregue o resultado prático consolidado, sem expor visões fragmentadas ou reuniões artificiais de agentes.

### Gate de Disciplina Proporcional (Antes e Depois da Execução)

Aplique de forma proporcional à natureza, ao risco e à complexidade da tarefa:

1. **Superpowers (Processo sob medida):** Acione somente quando a tarefa realmente se beneficiar de metodologia formal (não como ritual automático):
   - Concepção / redesign aberto → `brainstorming` antes de propor.
   - Implementação multifase ou de alto risco → `writing-plans` antes de editar código.
   - Bug / falha inesperada → `systematic-debugging` antes de propor patch.
   - Mudanças amplas → `requesting-code-review`.
   - Antes de declarar "concluído" → `verification-before-completion` com evidência real.
2. **Domínio (`domain-mappings.md`):** Confirmar a skill principal do domínio (ex.: `impeccable` Modo *Operate* em dashboards operacionais) em vez de depender só de referências visuais genéricas.
3. **Graphify:** Se o repositório tiver `graphify-out/`, consultar o grafo antes de varrer muitos arquivos manualmente.
4. **Verificação de UI Real:** Para alterações de interface, build/`HTTP 200` não bastam — executar inspeção visual/console real (ex.: `browser`/Chrome DevTools MCP) ou registrar explicitamente a pendência.
5. **Transparência:** Na entrega final, citar de forma concisa quais skills e verificações foram efetivamente executadas.

---

## 3. Continuidade Operacional entre Conversas

A continuidade preserva contexto entre sessões sem criar burocracia por comando nem impor um formato único aos repositórios:

1. **Retomada com Contexto Mínimo:** Ao retomar trabalho em um repositório existente, leia apenas:
   - `<projeto>/AGENTS.md` (identidade, regras e 4 Gates);
   - o mecanismo documental de estado já adotado pelo projeto (ex.: `.superpowers/`, `docs/tasks.md` ou equivalente local), quando existir;
   - `git status --short` (e últimos commits apenas se necessário para situar alterações pendentes).
2. **Registro Incremental e Checkpoints por Marcos:**
   - Registre decisões arquiteturais relevantes, restrições descobertas e progresso **apenas em marcos significativos** (conclusão de etapa, mudança de direção ou antes de pausa) — nunca a cada comando trivial.
   - Utilize o mecanismo já existente no repositório (`.superpowers/`, `docs/tasks.md`, etc.). **Não** crie nem imponha `docs/tasks.md` quando o projeto já possuir outro controle de estado ou em tarefas pontuais de sessão única.
3. **Handoff Conciso para Nova Conversa:** Ao encerrar uma etapa incompleta ou preparar continuação em nova sessão, sintetize (na resposta ou no registro ativo do projeto) um bloco curto de 4 pontos:
   - **Marco atual / Objetivo:** o que foi concluído e o que falta.
   - **Decisões e restrições ativas:** escolhas técnicas e Gates aplicáveis.
   - **Arquivos e validações:** paths alterados e último estado de testes/checks.
   - **Próximo passo imediato:** ação exata para retomar sem reexploração ampla.

---

## 4. Referências Sob Demanda

* Resolução dinâmica de caminhos (`SKILL_ROOT`, `CATALOG_ROOT`, `WORKSPACE_ROOT`, `PROJECT_ROOT`, `TOOL_BIN`): [path-resolution.md](references/path-resolution.md)
* Departamentos e descoberta de `agency-agents`: [roster-quickref.md](references/roster-quickref.md)
* Mapeamento de domínios, stacks (Web, WHMCS, WETH ERP, Segurança, Graphify, Superpowers): [domain-mappings.md](references/domain-mappings.md)
* Casos práticos de resolução de conflitos: [conflict-resolution.md](references/conflict-resolution.md)
