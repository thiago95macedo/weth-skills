# Modelo de Diagnóstico de Onboarding (Fase 1)

Use este modelo enxuto na Fase 1, adaptando os itens estritamente ao **tipo de projeto** identificado (omitindo seções não aplicáveis, como infraestrutura compartilhada em projetos independentes ou `.gitignore` em projetos sem Git):

```markdown
# Diagnóstico de Onboarding WETH: <Nome do Projeto>

### 1. Perfil do Projeto
- **Tipo de Projeto:** [Aplicação Web / Serviço-API / Biblioteca-Pacote / CLI / Documentação / Infraestrutura / Outro]
- **Natureza:** [Novo / Legado] · **Git:** [Independente / Monorepo / Sem Git] (Status se Git)
- **Caminhos Resolvidos:** `PROJECT_ROOT` = `<path>` · `CATALOG_ROOT` = `<path>` · `WORKSPACE_ROOT` = `<path ou ausente>`
- **Infraestrutura Compartilhada:** [Não aplicável / Aplicável (Docker/Caddy/`*.test`)]
- **Autonomia & Descoberta Atual:** [Autossuficiente / Sem AGENTS.md / Parcial / Legado multiagente]

### 2. Classificação das Ações
#### A. Ações Obrigatórias
- [ ] Criação/Ajuste de `<PROJECT_ROOT>/AGENTS.md` autossuficiente (stack, fronteiras e 4 Gates calibrados).
- [ ] Descoberta da coordenação (`.agents/skills/weth-agent-coordination` via symlink local ou vendoring se distribuído externamente).
- [ ] *(Se aplicável)* Proteção de segredos em `.env` / `.gitignore` ou remoção de legado `weth_ai_engineering`.

#### B. Ações Recomendadas (Apenas Pertinentes ao Tipo)
- [ ] *(Opcional, se não houver `.superpowers/` ou controle equivalente)* Mecanismo leve de estado (ex.: `docs/tasks.md`).
- [ ] *(Se projeto médio/grande e `TOOL_BIN` `graphify` disponível)* Setup local de Graphify.
- [ ] *(Se serviço web na infra compartilhada)* Alinhamento a `workspace-infrastructure`.

#### C. Fora de Escopo / Veto Explícito
- [x] NÃO refatorar código de negócio existente.
- [x] NÃO impor Docker/Caddy/`*.test` ou skills de frontend a projetos que não os utilizam.
- [x] NÃO sobrescrever customizações ou skills locais existentes.

### 3. Plano Mínimo de Integração Proposto
<Resumo objetivo das ações selecionadas para execução integral na Fase 2 após aprovação única>

---
**Aguardando autorização:** Deseja aprovar este Plano Mínimo de Integração para execução e validação da Fase 2?
```

