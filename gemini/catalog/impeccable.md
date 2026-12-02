# Catálogo de Skills Gemini — impeccable

Documentação técnica da suíte de design e refinamento de interfaces Impeccable para o ecossistema Google Gemini / Antigravity no ambiente WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `impeccable`
* **Nome de Exibição:** Impeccable Design & Craft Suite
* **Finalidade:**
  - Direção de arte visual de alto nível técnico e rigor estético.
  - Construção, refinamento e polimento fino de interfaces (UI/UX).
  - Crítica especializada de experiência de usuário, hierarquia e layouts.
  - Auditoria visual e técnica de conformidade com padrões de craft.
  - Acessibilidade aplicada, contraste e estados visuais completos.
  - Definição, captura e documentação de sistemas de design (`DESIGN.md`, tokens).
* **Foco Especial no Modo Operate (Painéis, Dashboards e Ferramentas):**
  - O Impeccable classifica superfícies em quatro modos de visitante: *Persuade*, *Experience*, *Read* e *Operate*.
  - **O modo Operate é o padrão mandatório para dashboards, ferramentas administrativas, consoles e aplicações de operação técnica no WETH.**
  - No modo Operate, o usuário acessa a ferramenta para **completar tarefas e tomar decisões**. A densidade de dados, escaneabilidade, consistência, expectativas nativas de plataforma e ergonomia cognitiva sobrepõem-se à expressão artística exuberante. A ambição e o craft manifestam-se através de **precisão milimétrica, contenção visual, tipografia funcional e estabilidade de layout**.

---

## 2. Repositório de Origem

* **URL Canônica:** `https://github.com/pbakaus/impeccable`
* **Autor / Organização:** Paul Bakaus (pbakaus)
* **Ecossistema:** Suíte multi-agente e multi-ferramenta voltada a engenharia de design de software.

---

## 3. Licença

* **Licença Oficial:** **Apache License 2.0**
* **Arquivo de Licença:** Preservado na íntegra no diretório canônico (`LICENSE` e `NOTICE.md`). Permite uso, modificação e distribuição interna sob os termos da licença Apache 2.0.

---

## 4. Versão ou Commit Utilizado

* **Versão:** `4.8.1`
* **Commit Hash:** `a90602e9f6fed600d6d9b18cf78275d66cac7a6c`
* **Data do Commit:** `Sun Nov 8 17:20:32 2026 -0800`
* **Mensagem:** `Merge pull request #1342 from pbakaus/needs-you/agents-engine-hook-options`
* **Ramo:** `main`

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível e Otimizado para Gemini**
* **Mecanismo de Ativação:** O upstream do Impeccable inclui suporte de primeira classe ao ecossistema Gemini (`.gemini/skills/impeccable/SKILL.md`), utilizando o formato de invocação de slash commands do Gemini (`/impeccable`) e caminhos adequados para os agentes Google:
  ```yaml
  ---
  name: impeccable
  description: "Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboards, product UI, components, forms, settings, onboarding, empty states, and native iOS or Android screens. Handles UX review, hierarchy, layout, typography, color, motion, UX copy, accessibility, responsive behavior, edge cases, and capturing or documenting design systems (DESIGN.md, tokens). Also for making bland UI bolder, loud UI quieter, or ambitious visual effects. Not for backend-only or non-UI tasks."
  version: 4.8.1
  ---
  ```

---

## 6. Estrutura de Arquivos

A skill canônica reside em `/home/arcanus/Workspace/skills/gemini/impeccable/`:

```text
skills/gemini/impeccable/
├── SKILL.md                           # Ponto de entrada canônico com diretrizes e comandos
├── LICENSE                            # Licença Apache 2.0
├── NOTICE.md                          # Atribuições e avisos formais
├── reference/                         # Guias táticos e playbooks específicos (28 documentos)
│   ├── mode-operate.md                # Diretrizes mandatórias para dashboards e ferramentas
│   ├── craft-floor.md                 # Padrões mínimos inegociáveis de qualidade visual
│   ├── new-work.md                    # Metodologia de criação de novas superfícies
│   ├── audit.md                       # Protocolo de auditoria de interface
│   ├── doctor.md                      # Diagnóstico e integridade de artefatos de design
│   ├── polish.md                      # Procedimentos de refinamento fino
│   ├── simplify.md                    # Redução de complexidade e ruído visual
│   ├── colorize.md                    # Gestão e aplicação de cor
│   ├── layout.md                      # Estrutura espacial e composições
│   ├── typography.md                  # Tipografia e hierarquia de leitura
│   ├── tokens.md                      # Extração e gestão de design tokens
│   ├── hooks.md                       # Documentação de hooks do detector
│   └── ... (arquivos complementares de suporte)
└── scripts/
    ├── impeccable                     # Script de lançamento (launcher CLI compatível com Linux/macOS)
    └── impeccable.cmd                 # Script de lançamento para ambientes Windows
```

---

## 7. Dependências

* **Modo Padrão (Leitura e Orientação pelo Antigravity):** **Zero dependências.** O Antigravity interpreta as regras, referências e playbooks Markdown nativamente sem necessidade de compilar código ou baixar ferramentas.
* **Modo Motor / Ferramental CLI Opcional:**
  - O script em `scripts/impeccable` tenta localizar um binário compilado nativo (Rust/Cargo) ou efetuar download na primeira execução caso acionado.
  - O Node.js não é estritamente obrigatório para o launcher nativo, mas utilitários auxiliares upstream usam `bun` ou `node` se rodados do repositório completo.

---

## 8. Como Baixar (Procedimento Reproduzível)

```bash
# 1. Clonar o repositório original em diretório temporário
git clone https://github.com/pbakaus/impeccable /tmp/impeccable
cd /tmp/impeccable
git checkout a90602e9f6fed600d6d9b18cf78275d66cac7a6c

# 2. Criar o diretório canônico da skill no Workspace
mkdir -p /home/arcanus/Workspace/skills/gemini/impeccable

# 3. Copiar os arquivos da skill Gemini e as licenças
cp -a .gemini/skills/impeccable/* /home/arcanus/Workspace/skills/gemini/impeccable/
cp -a LICENSE NOTICE.md /home/arcanus/Workspace/skills/gemini/impeccable/

# 4. Remover diretório temporário
rm -rf /tmp/impeccable
```

---

## 9. Como Instalar ou Disponibilizar ao Antigravity

Disponibilizada via link simbólico no diretório descoberto pelo Antigravity:

```bash
ln -s /home/arcanus/Workspace/skills/gemini/impeccable /home/arcanus/Workspace/.agents/skills/impeccable
```

---

## 10. Como Utilizar (Exemplos de Solicitações)

### Exemplo 1: Aplicação do Modo Operate em Dashboard Administrativo
> *"Estou projetando a tela de monitoramento de servidores no Dashboard Web. Aplique as diretrizes do modo Operate da skill Impeccable para definir a disposição dos cartões de métricas, garantindo alta escaneabilidade, contenção de cor e previsibilidade nos gráficos."*

### Exemplo 2: Auditoria de Craft e Refinamento de Interface
> *"Faça uma auditoria de craft em `src/components/DataTable.tsx` utilizando a referência `craft-floor.md` e `audit.md` do Impeccable. Aponte ruídos visuais, problemas de alinhamento e falta de feedback de estado."*

### Exemplo 3: Extração de Design System e Tokens
> *"Analise o CSS existente do nosso portal e gere uma proposta de `DESIGN.md` com tokens para cores semânticas, escalas de espaçamento e tipografia de acordo com o padrão Impeccable."*

---

## 11. Como Ativar Recursos Avançados Posteriormente e suas Consequências

Por determinação expressa de governança WETH, **nenhum dos seguintes comandos foi executado automaticamente** durante a instalação:

* `npx impeccable install`
* Inicialização de projetos (`impeccable init`)
* Hooks de detecção automática pós-salvamento (`impeccable hooks on`)
* Comandos ao vivo ou servidores de visualização

### Como Ativar e Consequências de Cada Recurso:

1. **Inicialização de Projeto (`impeccable init`):**
   - **Comando:** `/home/arcanus/Workspace/skills/gemini/impeccable/scripts/impeccable init`
   - **O que faz:** Inicia uma entrevista interativa para mapear o propósito do produto, personas e princípios visuais, criando os arquivos `PRODUCT.md` e `DESIGN.md` na raiz do projeto.
   - **Consequência:** Modifica o projeto adicionando documentação normativa que o agente passa a respeitar obrigatoriamente em futuras edições de UI.
2. **Hooks de Detecção Automática (`impeccable hooks on`):**
   - **Comando:** `/home/arcanus/Workspace/skills/gemini/impeccable/scripts/impeccable hooks on`
   - **O que faz:** Registra um script pós-edição para inspecionar arquivos CSS/TSX alterados e reportar desvios de design em tempo real.
   - **Consequência:** Aumenta o tempo de ciclo de cada salvamento de arquivo e pode interromper o fluxo se regras de detector forem violadas.
3. **Doctor de Integridade (`impeccable doctor`):**
   - **Comando:** `/home/arcanus/Workspace/skills/gemini/impeccable/scripts/impeccable doctor`
   - **O que faz:** Avalia a coerência entre `PRODUCT.md`, `DESIGN.md`, arquivos de configuração e o código.
   - **Consequência:** Puramente analítico (leitura), exceto quando solicitado o reparo explícito.

---

## 12. Opções de Telemetria e Privacidade

O motor nativo do Impeccable possui recursos de telemetria upstream para estatísticas anônimas de uso de comandos e regras de detector.

### Como Desativar a Telemetria (Recomendado para WETH):

1. **Via Variável de Ambiente:**
   Exportar a seguinte variável na sessão de desenvolvimento ou nos perfis locais de shell:
   ```bash
   export IMPECCABLE_NO_TELEMETRY=1
   ```
2. **Via Configuração Local do Projeto (`.impeccable/config.json`):**
   No arquivo de configuração do projeto hospedeiro, declarar a chave `telemetry` como `false`:
   ```json
   {
     "$schema": "https://impeccable.dev/schema/config.json",
     "telemetry": false
   }
   ```
3. **Privacidade e Isolamento:**
   Mesmo sem o motor compilado ativo, o Antigravity utiliza o Impeccable de forma 100% local e puramente documental através dos arquivos Markdown, sem realizar chamadas de rede ou compartilhamento de dados de projetos.
