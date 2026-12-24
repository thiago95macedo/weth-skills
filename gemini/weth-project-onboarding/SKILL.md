---
name: weth-project-onboarding
description: >-
  Orienta e executa o onboarding e a integração de projetos novos ou legados ao ambiente WETH.
  Use ao iniciar projeto novo, integrar projeto existente, preparar projeto legado, configurar governança WETH, verificar coordenação de agentes ou preparar projeto para desenvolvimento no ecossistema Antigravity.
---

# WETH Project Onboarding — Integração Adaptativa de Projetos

Protocolo em duas fases para integrar **projetos novos** ou **legados** mediante diagnóstico proporcional ao tipo de projeto e aprovação humana única.

---

## 1. Princípios e Escopo

1. **Governança Sem Invasão de Código:** Prepara descoberta, governança (`AGENTS.md`) e integrações pertinentes **sem** implementar regras de negócio nem refatorar código existente.
2. **Descoberta Dinâmica de Caminhos:** Resolva `<PROJECT_ROOT>`, `<CATALOG_ROOT>`, `<WORKSPACE_ROOT>` (opcional) e `<TOOL_BIN>` pelo protocolo de `weth-agent-coordination/references/path-resolution.md`. **Nunca** assuma caminhos fixos nem infira existência de Workspace compartilhado sem evidência física.
3. **Proporcionalidade (Sem Auditoria Obrigatória):** Descubra o que já existe, identifique lacunas reais e proponha somente ações pertinentes ao perfil do projeto. Projetos simples ou sem Git recebem onboarding enxuto.
4. **Aprovação Única e Execução Ponta a Ponta:** Nenhuma escrita ocorre antes da aprovação do Plano Mínimo (Fase 1). Uma aprovação autoriza integralmente a Fase 2 (setup, validações locais e relatório final), salvo os limites dos **4 Gates**.
5. **Precedência Normativa:** A hierarquia de 5 níveis e os **4 Gates** (Arquitetura/Escopo, Segurança/Permissões, Dados/Integridade, Infraestrutura/Integração Externa) sobrepõem-se a qualquer skill, incluindo `professional-technical-operations` (**Tier 0**, atuante no **Nível 2 — Governança Global**).
6. **Autonomia de Projetos:** Cada projeto mantém seu `AGENTS.md` autossuficiente e suas customizações preservadas (sem commits automáticos e sem dependência de outro projeto).

---

## 2. Classificação Prévia do Tipo de Projeto (Obrigatória)

Antes de recomendar qualquer procedimento, identifique o tipo real do projeto em `<PROJECT_ROOT>`:

* **Aplicação Web** (com container ou estática/SPA/SSR)
* **Serviço / API** (backend, worker, MCP server)
* **Biblioteca / Pacote** (SDK, módulo reutilizável)
* **Ferramenta CLI** (scripts, utilitários de linha de comando)
* **Projeto de Documentação / Catálogo** (docs, skills, specs)
* **Infraestrutura** (compose, proxy, scripts de provisionamento)
* **Outro tipo identificável** (ex.: mobile, dados/notebooks)

**Regra de isolamento:** Procedimentos de infraestrutura compartilhada (`workspace-infrastructure`: Docker, Caddy, `*.test`, `<WORKSPACE_ROOT>/dados/`) aplicam-se **exclusivamente** quando `<WORKSPACE_ROOT>/infraestrutura/` existir e o projeto for explicitamente vinculado a esse ambiente. Bibliotecas, CLIs, documentação e clones isolados **não** recebem requisitos de infraestrutura compartilhada.

---

## 3. Fluxos por Natureza do Projeto

### Fluxo A: Projeto Novo
1. **Identificar tipo, stack e estado de versionamento:** Mapear linguagem, tipo de entrega e se há repositório Git (se não houver Git, não exigir comandos Git; apenas sugerir inicialização se desejado).
2. **Estruturar `AGENTS.md` local:** Definir visão geral da stack, fronteiras críticas, **4 Gates** calibrados para o domínio e referência à coordenação via `weth-agent-coordination`.
3. **Descoberta de Skills (com Parcimônia):**
   - Skills globais já ativas (`weth-agent-coordination`, `professional-technical-operations`, `workspace-infrastructure`, `weth-project-onboarding`) não precisam ser duplicadas localmente, exceto via *vendoring* se o repositório for distribuído externamente.
   - Vincular em `.agents/skills/` apenas `weth-agent-coordination` (e no máximo 1 skill soberana de domínio se aplicável, ex.: `whmcs-development`). Demais skills (frontend, design, dados, `agency-agents`, `mantis`) permanecem em **Progressive Disclosure** via `<CATALOG_ROOT>/catalog/skills-index.json`.
4. **Documentação de Estado (Sem Duplicação):** Sugerir `docs/tasks.md` apenas se o projeto precisar de acompanhamento de marcos e não utilizar outro mecanismo (como `.superpowers/`).
5. **Infraestrutura (Condicional):** Somente se o projeto usar a infraestrutura compartilhada do Workspace, consultar `<CATALOG_ROOT>/workspace-infrastructure/SKILL.md` para rede, `*.test` e persistência.

### Fluxo B: Projeto Legado
1. **Ler regras existentes:** Inspecionar `AGENTS.md`, `docs/`, convenções locais e restrições de negócio (ex.: núcleo criptografado, temas isolados).
2. **Verificar descoberta e legado multiagente:** Checar `.agents/skills/` e verificar se há artefatos do orquestrador legado `weth_ai_engineering` seguindo [references/legacy-orchestrator-cleanup.md](references/legacy-orchestrator-cleanup.md).
3. **Preservar customizações:** Não substituir cópias físicas versionadas de skills por symlinks sem necessidade; comparar divergências compartilhadas com `diff -ru` conforme `<CATALOG_ROOT>/catalog/synchronization-and-governance.md`.
4. **Classificar intervenções:** Separar estritamente em Obrigatórias, Recomendadas e Desnecessárias.

---

## 4. Execução em Duas Fases

```
[FASE 1: Diagnóstico Passivo] ──> [UMA APROVAÇÃO HUMANA] ──> [FASE 2: Setup & Validação Integral]
```

### Fase 1 — Diagnóstico e Planejamento (Passiva)
1. Classificar o tipo de projeto (Seção 2) e resolver caminhos dinâmicos (`PROJECT_ROOT`, `CATALOG_ROOT`, `WORKSPACE_ROOT` se existente).
2. Inspecionar apenas os eixos pertinentes (stack, Git/sem Git, `AGENTS.md`, `.agents/`, necessidade real de infra/DB/Graphify/Superpowers).
3. Formular o Plano Mínimo seguindo [references/diagnosis-template.md](references/diagnosis-template.md) e **aguardar aprovação única**.

### Fase 2 — Execução Integral e Validação
1. Executar integralmente as ações aprovadas (criar/ajustar `AGENTS.md`, symlink/vendoring de coordenação, `.gitignore` se Git, limpeza de legado `weth_ai_engineering` se aprovada, setup local de Graphify se `TOOL_BIN` disponível e incluído no plano).
2. **Limites que continuam exigindo autorização específica:** alterações em produção, infraestrutura compartilhada fora do plano (`<WORKSPACE_ROOT>/infraestrutura/`), configurações globais do host (`~/.gemini/`), instalação de dependências não prevista no plano, refatoração/código de negócio e `git commit`/`push`.
3. Validar resultados (links íntegros em `.agents/skills/`, ausência de resíduos legados, `git status` se Git) e emitir relatório objetivo.

---

## 5. Diretrizes Condicionais (Banco de Dados, Graphify e Superpowers)

* **Banco de Dados (somente se o projeto usar DB/cache):** Mapear tecnologia/versão. Se operar na infraestrutura compartilhada, seguir `workspace-infrastructure` (rede privada `<projeto>_backend_net`, sem `host_bind` público). Nunca acessar produção ou extrair dumps sem autorização explícita; isolar segredos em `.env` (permissão `600`, fora do Git).
* **Graphify (opcional em projetos médios/grandes):** Se incluído no plano e `TOOL_BIN` `graphify` estiver disponível, executar `graphify update .`, configurar `.agents/rules/graphify.md` e proteger `graphify-out/` no `.gitignore`. Alterar `mcp_config.json` global exige autorização específica.
* **Superpowers:** Preservar integralmente `.superpowers/` existente em projetos legados.

---

## 6. Referências Sob Demanda

* Modelo de relatório da Fase 1: [references/diagnosis-template.md](references/diagnosis-template.md)
* Checklist de remoção do orquestrador legado: [references/legacy-orchestrator-cleanup.md](references/legacy-orchestrator-cleanup.md)
* Protocolo dinâmico de caminhos: `../weth-agent-coordination/references/path-resolution.md`
* Governança e sincronização do catálogo: `../catalog/synchronization-and-governance.md`
