# Governança de Skills, Fonte Canônica e Sincronização — WETH

Este documento estabelece a política operacional de governança, autoridade canônica, detecção de divergências e fluxo de atualização para o catálogo de skills do ecossistema Google Gemini / Antigravity na plataforma WETH.

---

## 1. Fonte Canônica Central

O diretório central abaixo é a **única fonte oficial e de verdade** para o catálogo compartilhado de skills WETH:

```text
<CATALOG_ROOT>/   (resolvido dinamicamente via path-resolution.md)
```

### O catálogo central é responsável por manter:
1. **Tier 1 (Core Skills):** Diretrizes de infraestrutura, coordenação inteligente, engenharia frontend, design, auditoria de segurança e desenvolvimento WHMCS.
2. **Tier 2 (Agency Agents):** O catálogo de especialistas sob demanda (`<CATALOG_ROOT>/agency-agents/`).
3. **Tier 2 (Google Mantis Cognitivo):** A suíte de raciocínio de segurança proativa e defensiva sob demanda (`<CATALOG_ROOT>/mantis/`, distinguindo acionáveis de `tier-2b-mantis-ref`).
4. **Metadados e Catálogos:** Documentações formais de cada especialidade em `<CATALOG_ROOT>/catalog/`.

---

## 2. Mapa de Projetos Consumidores e Cópias Locais

Diferentes repositórios do Workspace consomem skills de acordo com suas responsabilidades e necessidades de autonomia operacional:

| Repositório Consumidor | Ponto de Descoberta | Skills Locais Mantidas | Relação com a Fonte Canônica |
| :--- | :--- | :--- | :--- |
| **Workspace Raiz** | `~/.gemini/config/skills/` (globais) e `skills-index.json` (sob demanda) | 4 skills transversais globais em `~/.gemini/config/skills/` (`weth-agent-coordination`, `weth-project-onboarding`, `workspace-infrastructure`, `professional-technical-operations`); `<WORKSPACE_ROOT>/.agents/skills/` mantido limpo sem symlinks redundantes | Descoberta sob demanda diretamente na fonte canônica central (`<CATALOG_ROOT>`). |
| **HostWETH / WHMCS** (`clientes/hostweth/whmcs`) | `.agents/skills/` | `whmcs-development`, `frontend-ui-engineering`, `gsap-*`, `ui-ux-pro-max`, `weth-agent-coordination` (link) | Mantém cópia física versionada de `whmcs-development`. O link simbólico para `weth-agent-coordination` acessa a coordenação central. |
| **WETH MCP Server** (`mcp-server`) | `.agents/skills/` | `weth-mcp-architecture`, `weth-cpanel-whm`, `weth-infrastructure-operations`, `weth-security-governance`, `weth-testing-quality`, `weth-documentation`, `whmcs-development`, `weth-agent-coordination` (link) | Mantém 6 skills especializadas exclusivas do domínio MCP e cópia física versionada de `whmcs-development`. Link para coordenação central. |

---

## 3. Autonomia dos Repositórios e Portabilidade

> [!IMPORTANT]
> **Dependência Local dos Links Simbólicos:**
> Os links simbólicos `.agents/skills/weth-agent-coordination` apontam para caminhos locais do host (`<CATALOG_ROOT>/...`).
> - **No ambiente local atual:** Funcionam perfeitamente para descoberta nativa em sessões iniciadas diretamente nos subprojetos.
> - **Em outras máquinas ou clones externos:** Links simbólicos que referenciam o Workspace local quebram caso o projeto seja clonado isoladamente fora desta estação de trabalho.
> - **Estratégia para Distribuição Externa:** Caso qualquer subprojeto venha a ser distribuído de forma autônoma fora deste Workspace, a coordenação deve ser empacotada localmente (*vendoring* dos arquivos físicos) ou gerenciada via submódulo/plugin.

---

## 4. Autoridade Canônica vs. Customizações Locais

1. **Skills Compartilhadas (ex.: `whmcs-development`):**
   - A fonte central `<CATALOG_ROOT>/whmcs-development/` é a referência oficial para padrões de arquitetura, Capsule DBAL, ciclo de hooks e segurança.
   - Atualizações centrais de diretrizes compartilhadas devem ser propagadas periodicamente para as cópias locais.
2. **Skills Especializadas Locais (ex.: `mcp-server/.agents/skills/weth-*` e temas WHMCS):**
   - As skills especializadas locais pertencem ao ciclo de vida e às responsabilidades técnicas exclusivas de seus respectivos subprojetos.
   - **O catálogo central NÃO é autoridade sobre customizações locais:** Ele não substitui, não apaga e não impõe configurações genéricas sobre skills que tratam de peculiaridades de implementação local.
   - Não devem ser sobrescritas automaticamente pelo catálogo central.

---

## 5. Como Identificar Divergências

Para verificar se uma cópia local de skill diverge da referência canônica central, utilize o utilitário `diff`:

### Exemplo 1: Comparar `whmcs-development` no WHMCS com a fonte canônica
```bash
diff -ru <WORKSPACE_ROOT>/clientes/hostweth/whmcs/.agents/skills/whmcs-development \
         <CATALOG_ROOT>/whmcs-development
```

### Exemplo 2: Comparar `whmcs-development` no MCP Server com a fonte canônica
```bash
diff -ru <WORKSPACE_ROOT>/mcp-server/.agents/skills/whmcs-development \
         <CATALOG_ROOT>/whmcs-development
```

Se a saída for vazia ou indicar apenas diferenças insignificantes (ex.: quebras de linha no final do arquivo), as árvores estão sincronizadas. Se houver blocos `+` e `-`, analise cada alteração antes de mesclar.

---

## 6. Procedimento de Atualização Manual (Sem Perda de Customizações)

Para evitar sobrescritas cegas ou quebra de dependências em repositórios que possuem branches e ciclos de deploy independentes, a sincronização é **estritamente manual**:

### Passo a Passo:
1. **Auditoria Prévia (Diff):** Execute o comando de `diff -ru` comparando a versão local com a versão canônica central.
2. **Identificação de Customizações:** Separe o que é evolução de padrão compartilhado (ex.: nova regra de compatibilidade WHMCS 9.1+) do que é ajuste específico do repositório (ex.: notas sobre clientes HTTP do MCP ou hooks do tema).
3. **Merge Consciente:**
   - Se a evolução canônica trouxer melhorias gerais, incorpore-as ao arquivo local mantendo as anotações específicas do projeto.
   - Se o projeto local desenvolveu uma regra arquitetural útil para todo o Workspace, promova essa melhoria primeiro para a fonte canônica central (`skills/gemini/`) antes de propagá-la para outros consumidores.
4. **Validação Operacional:** Teste o reconhecimento pelo Antigravity na sessão do projeto antes de comitar alterações no repositório correspondente.

---

## 7. Como Adicionar Novas Skills a Projetos Consumidores

Ao disponibilizar uma nova competência a um subprojeto (ex.: adicionar `frontend-ui-engineering` ou um especialista do Agency Agents):

1. **Avaliar a Frequência e Natureza da Demanda:**
   - Se a demanda for ocasional, utilize o **Progressive Disclosure**: o agente de coordenação pode consultar a skill diretamente em seu caminho central via leitura de arquivo (`skills/gemini/...`), sem criar links ou cópias locais.
   - Se a competência for de uso permanente e diário no subprojeto, prossiga para a disponibilização local.
2. **Escolher o Método de Disponibilização:**
   - **Link Simbólico:** Recomendado para ambientes de desenvolvimento no Workspace host onde o repositório permanece no monorepo local:
     ```bash
     ln -s <CATALOG_ROOT>/<nome-da-skill> \
           <WORKSPACE_ROOT>/<projeto>/.agents/skills/<nome-da-skill>
     ```
   - **Cópia Física Versionada:** Obrigatório se o subprojeto for versionado e clonado externamente em outros hosts sem acesso a `<WORKSPACE_ROOT>/`.
3. **Atualizar o [AGENTS.md](file://<WORKSPACE_ROOT>/AGENTS.md) do Subprojeto:**
   - Adicionar o roteamento e a descrição da nova especialidade nas regras operacionais locais.

---

## 8. Precedência dos 4 Gates na Governança WETH

Em qualquer sessão operando sob governança WETH, a precedência dos **4 Gates de Aprovação Humana Obrigatória** sobrepõe-se a qualquer recomendação de skill ou decisão operacional autônoma:

1. **Gate 1 — Arquitetura e Escopo:** aprovação inicial do plano/spec, mudanças arquiteturais relevantes, alterações em contratos públicos, mudanças em regras de negócio críticas ou plano inviável.
2. **Gate 2 — Segurança e Permissões:** alteração de controles de segurança, acesso/exposição/manipulação de credenciais, mudanças de ACLs e permissões, ou execução fora do ambiente autorizado/sandbox (`--dangerously-skip-permissions` é proibido).
3. **Gate 3 — Dados e Integridade:** operações destrutivas (`rm -rf`, `git reset --hard`, `git worktree remove --force`, `DROP`), migrações e alterações estruturais de banco de dados, backfills/mutações relevantes de dados, alterações em workflows ativos ou modificações que afetem a integridade de informações.
4. **Gate 4 — Infraestrutura e Integração Externa:** alterações em serviços e infraestrutura, instalação de pacotes/dependências no ambiente, deploy e publicação externa, integrações com efeitos externos ou `git push` / integração remota em branch principal compartilhada.

Nenhuma skill do catálogo (Tier 0, Tier 1 ou Tier 2) autoriza pular ou converter um Gate em `Ruling` unilateral: a aprovação humana prévia é mandatória antes da execução da ação crítica.
