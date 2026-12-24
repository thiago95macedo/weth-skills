# Protocolo Dinâmico de Resolução de Caminhos

Protocolo transversal para que agentes conversacionais, scripts Python e scripts shell localizem dinamicamente skills, catálogo, workspace, projeto e ferramentas externas **sem depender de caminhos absolutos fixos** (como `/home/<user>/Workspace/...` ou `~/projetos_weth/...`).

**Princípios inegociáveis:**
* Nunca presumir que `PWD`, `$HOME` ou `WORKSPACE_ROOT` equivalem a `PROJECT_ROOT` ou `SKILL_ROOT`.
* Sempre resolver symlinks (`realpath` / `Path.resolve()`) antes de navegar por diretórios pais (`..`).
* Nunca inventar caminhos nem escolher silenciosamente entre múltiplos candidatos válidos.
* Overrides de ambiente são **opcionais** e devem ser validados antes do uso.

---

## 1. Os Cinco Tipos de Caminho

| Identificador | O que representa | Marcador de Validação |
| :--- | :--- | :--- |
| **`SKILL_ROOT`** | Diretório raiz da skill em uso (contém `SKILL.md`, `references/`, `scripts/`). | `SKILL.md` presente no diretório. |
| **`CATALOG_ROOT`** | Diretório raiz do catálogo compartilhado (`gemini/`), pai das skills e de `catalog/`. | `catalog/skills-index.json` presente. |
| **`WORKSPACE_ROOT`** | Diretório raiz opcional que agrupa múltiplos projetos e infraestrutura compartilhada. | Presença física de `infraestrutura/` ou estrutura multi-repositório validada. |
| **`PROJECT_ROOT`** | Raiz do repositório ou projeto alvo da tarefa atual. | `.git`, `AGENTS.md` ou manifesto de projeto compatível com o alvo. |
| **`TOOL_BIN`** | Caminho de executável ou runtime externo (`python3`, `graphify`, `docker`, etc.). | Arquivo executável válido (`test -x` / `os.access(..., X_OK)`). |

---

## 2. Regras de Descoberta, Precedência e Fallback

### A. `SKILL_ROOT` (Raiz da Skill)
1. **Agente conversacional:**
   - Usar o caminho físico do `SKILL.md` já carregado no contexto.
   - Se o contexto não expor o caminho físico da skill, resolver primeiro `CATALOG_ROOT` e derivar `<CATALOG_ROOT>/<canonical_path_dir>` a partir de `catalog/skills-index.json`.
   - Para arquivos internos da skill, usar sempre caminhos relativos a `SKILL_ROOT` (`references/...`, `scripts/...`).
2. **Scripts Python / Shell:**
   - Python: `Path(__file__).resolve().parent` (subindo até encontrar `SKILL.md`).
   - Shell: `dirname "$(readlink -f "$0")"` (subindo até encontrar `SKILL.md`).

### B. `CATALOG_ROOT` (Catálogo Compartilhado)
1. **Override opcional:** `$WETH_SKILLS_CATALOG` — se definido, validar `catalog/skills-index.json`. Se inválido/inexistente, **alertar explicitamente** antes de recorrer ao fallback.
2. **Derivação via symlink/skill:** Resolver fisicamente `weth-agent-coordination/SKILL.md` (ex.: a partir de `~/.gemini/config/skills/weth-agent-coordination` ou `<projeto>/.agents/skills/weth-agent-coordination`) e subir para o diretório pai (`dirname(realpath(SKILL.md))/..`).
3. **Derivação estrutural:** Verificar `<PROJECT_ROOT>/skills/gemini` (quando o projeto ativo for o próprio catálogo) ou `<WORKSPACE_ROOT>/skills/gemini`.
4. **Ambiguidade:** Se múltiplos catálogos válidos forem encontrados em paralelo (e nenhum override estiver definido), **confirmar com o usuário** qual catálogo utilizar.

### C. `WORKSPACE_ROOT` (Workspace Compartilhado — Opcional)
1. **Override opcional:** `$WETH_WORKSPACE_ROOT` — validar existência física do diretório.
2. **Derivação via `CATALOG_ROOT`:** Subir a partir de `CATALOG_ROOT` (ex.: `.../skills/gemini` → `.../skills` → pai) e verificar se há evidência física de workspace compartilhado (ex.: diretório `infraestrutura/`).
3. **Clone isolado (sem Workspace):** Se não houver evidência física de workspace compartilhado, **não inferir nem fabricar `WORKSPACE_ROOT`**. Declarar `WORKSPACE_ROOT` ausente e não aplicar premissas de infraestrutura compartilhada.

### D. `PROJECT_ROOT` (Projeto Ativo)
1. **Alvo explícito:** Caminho informado diretamente pelo usuário.
2. **Repositório Git:** `git -C <dir_alvo_ou_cwd> rev-parse --show-toplevel`.
3. **Projeto sem Git:** Subir a partir do arquivo alvo (ou `PWD` apenas se o usuário estiver operando nele) buscando `AGENTS.md` ou manifestos locais (`package.json`, `pyproject.toml`, `composer.json`, `go.mod`).
4. **Monorepos e subprojetos:** Quando um diretório pai contém subprojetos internos com `.git` ou `AGENTS.md` próprios, selecionar o subprojeto mais específico que contém o arquivo/alvo da tarefa. Se a tarefa for transversal e houver ambiguidade entre raiz do monorepo e subprojeto, **esclarecer com o usuário**.

### E. `TOOL_BIN` (Ferramentas Externas e Executáveis)
1. **Override opcional:** Variável específica quando aplicável (ex.: `$GRAPHIFY_BIN`, `$PYTHON_BIN`), validada com `test -x`.
2. **Descoberta padrão:** `command -v <ferramenta>` (shell) ou `shutil.which("<ferramenta>")` (Python) via `$PATH`.
3. **Fallback conhecido do runtime:** Apenas se o item 2 falhar, verificar caminhos conhecidos do runtime (ex.: `$ANTIGRAVITY_APP_DATA_DIR/scratch/graphify-venv/bin/graphify`) validando `test -x`.
4. **Indisponibilidade:** Se nenhum executável válido existir, reportar que a ferramenta está indisponível sem simular sua execução.

---

## 3. Agente Conversacional vs. Scripts

| Aspecto | Agente Conversacional | Scripts Python / Shell |
| :--- | :--- | :--- |
| **Descoberta de `SKILL_ROOT`** | Metadata da skill carregada ou consulta a `skills-index.json` via `CATALOG_ROOT`. | `Path(__file__).resolve()` / `readlink -f "$0"` (zero dependência de CWD). |
| **Descoberta de `CATALOG_ROOT`** | Override `$WETH_SKILLS_CATALOG`, `realpath` da skill de coordenação ou busca estrutural. | Mesmo algoritmo via `os.environ.get("WETH_SKILLS_CATALOG")` + `Path(__file__).resolve()`. |
| **Descoberta de `PROJECT_ROOT`** | Pedido explícito, `git rev-parse --show-toplevel`, ou `AGENTS.md` mais próximo do alvo. | Argumento CLI explícito ou `git rev-parse --show-toplevel` a partir do CWD/alvo. |
| **Tratamento de ambiguidade** | Interromper e perguntar ao usuário antes de assumir caminho. | Falhar com código de saída não-zero e mensagem explícita listando os candidatos. |

