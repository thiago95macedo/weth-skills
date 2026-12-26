# AGENTS.md — `weth-skills` (Catálogo Canônico Central WETH)

Este arquivo define as diretrizes normativas locais do repositório `weth-skills` (`/home/arcanus/Workspace/projetos/weth/tools/weth-skills/`), fonte oficial e canônica de skills, especialistas e governança do ecossistema Google Gemini / Antigravity na plataforma WETH.

*(Nota: a estrutura anterior em `/home/arcanus/Workspace/Desenvolvimento/skills/` é considerada legada; não propagar alterações para ela sem solicitação expressa.)*

---

## 1. Visão Geral e Stack

- **Propósito:** Manter a fonte única de verdade do catálogo de skills WETH em `gemini/`:
  - **Tier 1 (Core Skills):** Infraestrutura Dokploy/Traefik/Postgres compartilhado (`workspace-infrastructure`), coordenação (`weth-agent-coordination`), onboarding (`weth-project-onboarding`), operações técnicas (`professional-technical-operations`), engenharia frontend, design e desenvolvimento WHMCS.
  - **Tier 2 (Sob Demanda):** Especialistas `agency-agents/` e suíte cognitiva de segurança `mantis/`.
  - **Catálogo e Metadados:** Índice e scripts de validação em `gemini/catalog/` (`skills-index.json`, `build_skills_index.py`, `test_skills_index.py`, `synchronization-and-governance.md`).
- **Stack / Formato:** Documentação normativa em Markdown com YAML frontmatter (`SKILL.md`), metadados JSON e utilitários/testes em Python 3.
- **Comandos de Validação:**
  - Verificar integridade do índice de skills: `python3 gemini/catalog/build_skills_index.py --check`
  - Executar suíte de testes do catálogo: `python3 -m unittest gemini/catalog/test_skills_index.py -v`
  - Auditar divergência com repositórios consumidores: `diff -ru <destino>/.agents/skills/<skill> /home/arcanus/Workspace/projetos/weth/tools/weth-skills/gemini/<skill>`

---

## 2. Coordenação Inteligente e Descoberta

- **Sessão Única e Progressive Disclosure:** A coordenação técnica deste repositório é conduzida diretamente pelo agente principal via `.agents/skills/weth-agent-coordination` (link para `gemini/weth-agent-coordination`), consultando `gemini/catalog/skills-index.json` e lendo `SKILL.md` específicos apenas sob demanda.
- **Graphify Local:** Quando `graphify-out/` estiver presente e atualizado, utilize as regras locais em `.agents/rules/graphify.md` para consultas estruturais do repositório.
- **Sem Orquestrador Multiagente Legado:** Este repositório não utiliza `weth_ai_engineering`, perfis em `.agents/agents/` nem hooks em `.agents/hooks/`.

---

## 3. Fronteiras, Restrições Críticas e Precedência dos 4 Gates

Nenhuma skill do catálogo (Tier 0, Tier 1 ou Tier 2) sobrepõe a hierarquia normativa WETH nem os **4 Gates obrigatórios de aprovação humana prévia**:

1. **Gate 1 — Arquitetura e Escopo:** Alterações estruturais na organização de `gemini/`, taxonomia de Tiers, ou contratos de `gemini/catalog/skills-index.json` e `build_skills_index.py`.
2. **Gate 2 — Segurança e Permissões:** Modificações em skills de segurança (`professional-technical-operations`, `mantis/`, `security-audit`), permissões ou qualquer exposição/manipulação de segredos (`.env`, `.key`, `.pem` devem permanecer estritamente fora do versionamento via `.gitignore`).
3. **Gate 3 — Dados e Integridade:** Remoção ou sobrescrita em massa de skills canônicas em `gemini/`, operações Git destrutivas (`reset --hard`, `rm -rf`), ou sincronização com repositórios consumidores (`clientes/hostweth/whmcs`, `mcp-server`, etc.) sem auditoria manual prévia via `diff -ru` conforme `gemini/catalog/synchronization-and-governance.md`.
4. **Gate 4 — Infraestrutura e Integração Externa:** Alterações em configurações globais do host (`~/.gemini/config/mcp_config.json`, `~/.gemini/config/skills/`), instalação de dependências externas ou `git push` para repositórios remotos.

---

## 4. Política de Versionamento Local

- **`.gitignore`:** Mantém excluídos `.env`, `.env.*`, `*.key`, `*.pem`, `.superpowers/`, `graphify-out/`, `__pycache__/` e `*.py[cod]`.
- **Preservação de Customizações em Consumidores:** Atualizações centrais em `gemini/` nunca devem ser propagadas por sobrescrita automática sobre cópias locais de outros projetos.

