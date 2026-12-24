# Limpeza do Orquestrador Multiagente Legado (`weth_ai_engineering`)

O padrão legado `weth_ai_engineering` (`agy --agent orchestrator`, 5 perfis em `.agents/agents/` e hooks de autonomia) foi substituído pela coordenação em sessão única via `weth-agent-coordination`.

## 1. Detecção (Fase 1)

Verifique em `<PROJECT_ROOT>` apenas se houver indícios de uso legado:
* `<PROJECT_ROOT>/.agents/agents/` (`orchestrator.md`, `architect.md`, `developer.md`, `qa-security.md`, `reviewer.md`)
* `<PROJECT_ROOT>/.agents/hooks.json` e `<PROJECT_ROOT>/.agents/hooks/` (`pre_tool_use.py`, `test_pre_tool_use.py`)
* `<PROJECT_ROOT>/.agents/skills/weth-multi-agent-workflow`
* Referências em `<PROJECT_ROOT>/AGENTS.md` a `weth_ai_engineering`, `agy --agent orchestrator` ou `weth-multi-agent-workflow`
* Entradas exclusivas no `.gitignore`: `.worktrees/`, `.agents/state/`, `progress.md`

## 2. Remoção Controlada (Fase 2 — se incluída no plano aprovado)

1. Remover os 5 perfis legados em `.agents/agents/` (e o diretório se ficar vazio).
2. Remover `pre_tool_use.py`, `test_pre_tool_use.py` e `__pycache__/` em `.agents/hooks/`, preservando eventuais hooks customizados; remover ou editar seletivamente `.agents/hooks.json`.
3. Remover `.agents/skills/weth-multi-agent-workflow` (symlink ou pasta).
4. Limpar seções e comandos do orquestrador em `AGENTS.md`, mantendo regras locais, **4 Gates** e referência à coordenação.
5. Remover `.worktrees/`, `.agents/state/` e `progress.md` do `.gitignore` (preservando `.superpowers/` e `graphify-out/`). Se `.agents/state/` ou `progress.md` existirem em disco, explicitar no plano da Fase 1 se serão removidos ou preservados como histórico.
6. Validar que nenhum symlink quebrado restou em `.agents/skills/`.

