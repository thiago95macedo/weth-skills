# AGENTS.md — Projeto `skills` (Catálogo Canônico Central WETH)

> Baseado no template padrão **WETH AI Engineering**. Este repositório/diretório mantém o catálogo canônico central de skills do ecossistema Google Gemini / Antigravity na plataforma WETH.

## 1. Visão Geral e Stack
- **Objetivo do projeto:** Manter a fonte única e oficial de skills WETH (`gemini/`), incluindo Core Skills (Tier 1), Agency Agents (Tier 2), Google Mantis (Tier 2) e documentação de governança e sincronização em `gemini/catalog/`.
- **Linguagem / Formato:** Documentação normativa em Markdown com YAML frontmatter, além de eventuais scripts auxiliares e metadados JSON/Python pertencentes às skills.
- **Comandos de validação:**
  - Descoberta de agentes: `agy --agent orchestrator -p "Reply only: OK" --output-format json`
  - Hooks WETH (quando aplicável): `python3 .agents/hooks/test_pre_tool_use.py -v`
  - Auditoria de divergência com projetos consumidores: `diff -ru <destino>/.agents/skills/<skill> /home/arcanus/Workspace/skills/gemini/<skill>`

## 2. Fronteiras e Restrições Críticas
- **Áreas protegidas (exigem aprovação humana explícita):**
  - Alterações destrutivas, remoção ou sobrescrita em massa das skills canônicas em `gemini/` ou do arquivo `planejamento-integracao-skills-web-design.md`.
  - Sincronização com repositórios consumidores (`clientes/hostweth/whmcs`, `mcp-server`, `clientes/weth/weth`, etc.) — deve seguir estritamente o fluxo manual via `diff -ru` definido em `gemini/catalog/synchronization-and-governance.md`.
  - Alterações em configurações globais do host (`~/.gemini/config/mcp_config.json` ou `/home/arcanus/Workspace/.agents/`).
- **Precedência dos 4 Gates:** Nenhuma skill do catálogo (Tier 0, Tier 1 ou Tier 2) sobrepõe os 4 Gates obrigatórios de aprovação humana (Arquitetura/Escopo, Segurança/Permissões, Dados/Integridade, Infraestrutura/Integração Externa).
- **Credenciais e dados sensíveis:** nunca ler, copiar ou expor `.env`, chaves ou segredos.

## 3. Equipe WETH AI Engineering neste Projeto
- Os perfis em `.agents/agents/` seguem o padrão WETH sob demanda:
  - Use `orchestrator` para triar e coordenar.
  - Tarefas simples não exigem acionar os 5 papéis; tarefas estruturais ou críticas devem passar por `architect`, `qa-security` e `reviewer`.
- **Coordenação de domínio:** `.agents/skills/weth-agent-coordination` aponta para a fonte canônica `gemini/weth-agent-coordination`.
- **Estado temporário e worktrees:** mantenha `.worktrees/`, `.agents/state/`, `progress.md` e `.superpowers/` no `.gitignore` do projeto; preserve entregáveis e documentação canônica.
