# Planejamento de Governança e Integração de Skills de Web Design & Frontend
**Documento de Análise Técnica, Avaliação de Procedência e Arquitetura Canônica**  
**Data:** 09 de Novembro de 2026 | **Ambiente:** Antigravity 2.0 / CLI 1.5.3  
**Status:** Avaliação e Planejamento Concluídos — Aguardando Autorização do Usuário  

---

## Sumário Executivo

Este documento estabelece o estudo de governança técnica, análise de procedência, verificação de dependências de runtime e matriz de compatibilidade para a incorporação de três conjuntos de *skills* especializadas no catálogo canônico central ([`/home/arcanus/Workspace/skills/gemini/`](file:///home/arcanus/Workspace/skills/gemini/)):

1. **`ui-ux-pro-max`**: Mecanismo de inteligência de design local baseado em BM25 e catálogos estruturados.
2. **`frontend-design`**: Diretrizes conceituais e atitude estética da Anthropic contra interfaces padronizadas (*anti-AI slop*).
3. **`emil-design-eng`**: Engenharia de movimento, cinemática de microinterações e acabamento de interface de Emil Kowalski.

> [!IMPORTANT]
> **Salvaguarda de Governança e Disciplina Operacional (Modo High):**  
> Em estrito cumprimento às instruções da Fase 3, **nenhum arquivo foi copiado, movido ou instalado** nesta etapa. O catálogo canônico, as configurações globais do Antigravity, os 4 agentes homologados (`web-researcher`, `creative-director`, `frontend-engineer`, `visual-qa-reviewer`), o projeto WHMCS e o projeto WETH Website foram preservados intactos.

---

## 1. Inventário Detalhado e Procedência das Novas Skills

| Parâmetro | `ui-ux-pro-max` | `frontend-design` | `emil-design-eng` |
| :--- | :--- | :--- | :--- |
| **Origem / Autor** | Padrão *UI Pro Max Design Intelligence* com curadoria interna WETH / Claude Code | Anthropic (`anthropics/claude-code`) | Emil Kowalski (`emilkowalski/skills`) |
| **Caminho Atual / Repositório** | [`/home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/ui-ux-pro-max/`](file:///home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/ui-ux-pro-max/) | Repositório público Anthropic Claude Skills / ecossistema de prompts | Repositório público GitHub `emilkowalski/skills` |
| **Licença de Uso** | Componentes abertos (Google Fonts sob OFL/Apache 2.0; Phosphor Icons sob MIT; dados e scripts sob licença permissiva MIT/WETH) | Diretriz pública / permissiva para agentes Claude/Antigravity | Licença MIT explícita |
| **Formato / Estrutura** | Híbrida: `SKILL.md` + 13 bases CSV em `data/` + 22 arquivos de stack + scripts em Python 3 puro em `scripts/` | Normativa: `SKILL.md` (diretrizes de prompt e contratos cognitivos estruturados em Markdown) | Normativa: `SKILL.md` + referências de animação/microinterações |
| **Scripts Executáveis** | `search.py`, `core.py`, `design_system.py`, `reasoning_contract.py`, `validate_data.py` | Nenhum script executável | Nenhum script executável (orientações normativas de CSS/JS/GSAP/Framer Motion) |
| **Requisitos de Runtime** | Python 3.8+ (apenas biblioteca padrão: `csv`, `difflib`, `re`, `pathlib`, `collections`, `argparse`, `sys`, `io`) | Zero dependências de runtime | Zero dependências de runtime |
| **Acoplamento de Ambiente** | Hardcoded `$CLAUDE_PLUGIN_ROOT` no `SKILL.md` herdado; scripts internos são independentes | Nomes de prompts orientados ao Claude Code no texto original | Menções a ecossistemas específicos (Reanimated/Expo, Sonner) no repositório maior |
| **Versão / Data Identificada** | Catálogo com 79 estilos, 192 paletas e 22 stacks (Novembro/2026) | Versão 2025/2026 oficial Anthropic | Versão estável 2025/2026 (`emilkowalski/skills`) |

---

## 2. Licenças de Uso, Redistribuição e Integridade Legal

### 2.1. `ui-ux-pro-max`
* **Status Legal:** Verificado e compatível.
* **Detalhamento:** Conforme atestado no arquivo de auditoria `data/data-provenance.json` localizado na cópia do projeto WHMCS:
  * As tipografias listadas provêm do repositório aberto Google Fonts, protegidas sob licenças Open Font License (OFL) ou Apache 2.0.
  * O catálogo de ícones deriva do Phosphor Icons Upstream, disponibilizado sob licença MIT.
  * O motor de busca (`search.py` / `core.py`) é uma implementação autoral de BM25 sem código proprietário restritivo, plenamente licenciável para uso corporativo interno e multi-projetos.

### 2.2. `frontend-design` (Anthropic)
* **Status Legal:** Verificado como diretriz aberta; uso permitido como skill/prompt.
* **Detalhamento:** A Anthropic disponibiliza suas diretrizes oficiais de desenvolvimento frontend para guiar assistentes e coding agents. Trata-se de conhecimento metodológico e normativo sem restrições de propriedade industrial impeditivas para incorporação em sistemas de governança de agentes.

### 2.3. `emil-design-eng` (Emil Kowalski)
* **Status Legal:** Licença MIT confirmada no repositório `emilkowalski/skills`.
* **Detalhamento:** Permite expressamente uso comercial, modificação, distribuição e adaptação privada, contanto que o aviso de copyright original seja preservado no cabeçalho dos arquivos canônicos.

---

## 3. Avaliação Técnica Detalhada de `ui-ux-pro-max`

### 3.1. Desacoplamento do Projeto WHMCS
A versão atualmente alocada em [`/home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/ui-ux-pro-max/`](file:///home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/ui-ux-pro-max/) foi submetida a teste estático e dinâmico de dependências:

1. **Lógica de Negócio e Domínio:** Não existe **nenhuma** referência a bancos de dados WHMCS, modelos Eloquent/Capsule, chamadas de API WHMCS ou arquivos de template Smarty (`.tpl`). Os dados tratam de teoria das cores, padrões de landing pages, tipos de gráficos, boas práticas de UX e matrizes CSS de 22 tecnologias modernas (Astro, Laravel, Next.js, React, Tailwind, Vue, etc.).
2. **Resolução de Caminhos dos Scripts:**
   No arquivo [`scripts/core.py`](file:///home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/ui-ux-pro-max/scripts/core.py#L15), a localização da base de dados é resolvida de forma 100% relativa ao diretório do script:
   ```python
   DATA_DIR = Path(__file__).parent.parent / "data"
   ```
   Isso garante portabilidade total. Qualquer que seja o diretório de destino da skill, o motor BM25 sempre localizará a pasta `data/` anexa.
3. **Ponto Único de Acoplamento Identificado:**
   No arquivo [`SKILL.md`](file:///home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/ui-ux-pro-max/SKILL.md#L42), a instrução de invocação contém:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/search.py" "<query>" --domain <domain>
   ```
   **Correção necessária para versão canônica:** Substituir pela sintaxe agnóstica do catálogo canônico:
   ```bash
   python3 "/home/arcanus/Workspace/skills/gemini/ui-ux-pro-max/scripts/search.py" "<query>" --domain <domain>
   ```
   ou via resolução relativa ao root de workspace quando instalada localmente no projeto.

---

## 4. Avaliação Técnica de `frontend-design` e `emil-design-eng`

### 4.1. `frontend-design` (Anthropic): Combate ao "AI Slop"
* **Propósito:** Quebrar o padrão medíocre e previsível gerado por IAs (fundos roxo-azulados, tipografia Inter/Roboto sem personalidade, cantos arredondados excessivos, cartões com gradientes clichês e falta de hierarquia real).
* **Fórmula Operacional:**
  1. **Análise de Contexto e Nicho:** Obriga o agente a identificar o público, objetivo do produto e posicionamento de marca antes de escrever qualquer tag HTML.
  2. **Contrato Prévio de Tokens:** Exige o planejamento de uma paleta intencional de 4 a 6 tokens de cor semânticos e a definição expressa da hierarquia tipográfica antes do código.
  3. **Restrição Estrutural:** Prioriza respiro, divisores nítidos, contraste alto e tipografia expressiva em vez de poluição visual decorativa.
* **Beneficiário Principal:** Agente `creative-director` (definição conceitual e geração de `DESIGN.md`) e `frontend-engineer` (disciplina de CSS variables).

### 4.2. `emil-design-eng` (Emil Kowalski): Cinemática e Microinterações
* **Propósito:** Trazer acabamento de nível "Design Engineer de Produto" (padrão Linear, Vercel, Apple) para componentes interativos.
* **Regras Chave de Engenharia:**
  1. **Duração Máxima:** Transições de microinterações devem ocorrer em **menos de 300ms** (ideal 150ms a 200ms).
  2. **Veto à Curva de Entrada:** Banimento de `ease-in` para elementos que entram em tela (usar sempre `ease-out` ou curvas customizadas de mola/spring).
  3. **Cinemática de Escala:** Popovers, modais e tooltips não devem animar de `scale(0)` para `scale(1)`. O padrão correto é transição curta de `scale(0.95)` para `scale(1.0)` com `opacity(0)` para `opacity(1)`.
  4. **Performance Crítica (Zero Layout Reflow):** É estritamente proibido animar propriedades que forçam recalculo de layout (`width`, `height`, `top`, `left`, `margin`, `padding`). Animar **exclusivamente** propriedades processadas na GPU (`transform`, `opacity`).
  5. **Acessibilidade:** Suporte mandatório à diretiva `@media (prefers-reduced-motion: reduce)`.
* **Beneficiário Principal:** Agente `frontend-engineer` (implementação de UI) e `visual-qa-reviewer` (verificação de fidelidade de movimento).

### 4.3. Comparativo de Sobreposição: `frontend-design` vs. `emil-design-eng`
> [!NOTE]
> **Complementaridade Total, Não Duplicação:**
> * `frontend-design` atua na **dimensão estática**: direção de arte, contraste, hierarquia visual, tipografia e identidade semântica.
> * `emil-design-eng` atua na **dimensão dinâmica**: física do movimento, microinterações, tempos de resposta e performance de renderização na GPU.
> Ambas se fundem harmonicamente sem conflitos conceituais.

---

## 5. Análise de Sobreposição com o Catálogo de Skills Existente

| Skill Existente no Catálogo | Escopo Principal | Relação com as Novas Skills | Risco de Conflito |
| :--- | :--- | :--- | :--- |
| [`frontend-ui-engineering`](file:///home/arcanus/Workspace/skills/gemini/frontend-ui-engineering/SKILL.md) | Fundações sólidas de HTML5 semântico, acessibilidade base, botões nativos, CSS limpo sem `!important`. | As novas skills operam **sobre** esta base. `frontend-design` adiciona estética; `emil-design-eng` adiciona movimento. | **Baixo:** A semântica continua soberana. |
| [`impeccable`](file:///home/arcanus/Workspace/skills/gemini/impeccable/SKILL.md) | Craft floor, modos de produto (*Persuade, Operate, Read, Experience*), auditoria heurística. | `frontend-design` reforça o modo *Persuade*; `emil-design-eng` aprofunda o craft floor de animações. | **Médio:** `impeccable` utiliza um binário auxiliar próprio. As novas skills oferecem regras diretas e leves. |
| [`apple-design`](file:///home/arcanus/Workspace/skills/gemini/apple-design/SKILL.md) | Padrões do Human Interface Guidelines (HIG) para ecossistemas Apple e web desktop refinada. | Conecta-se às paletas e layouts de `ui-ux-pro-max` (estilo bento-grid, neutral surfaces). | **Nenhum:** Escopo específico para estética Apple. |
| `a11y-debugging` (Chrome DevTools) | Auditoria técnica de contrastes, ARIA, foco e árvore de acessibilidade em tempo de execução. | Valida em tempo real as regras de contraste de `ui-ux-pro-max` e motion de `emil-design-eng`. | **Sinergia Positiva:** Ferramenta de QA para validar as skills. |

---

## 6. Matriz de Decisão de Incorporação

| Skill Candidata | Decisão Recomendada | Justificativa Técnica |
| :--- | :--- | :--- |
| **`ui-ux-pro-max`** | **Adaptar para versão canônica** | O motor BM25 em Python puro e os 13 catálogos CSV são excelentes e auto-contidos. Necessita apenas da substituição da referência legada `$CLAUDE_PLUGIN_ROOT` no `SKILL.md` pelo padrão do catálogo canônico Antigravity. |
| **`frontend-design`** | **Adaptar para versão canônica** | Adotar os princípios estruturais anti-slop, a obrigatoriedade do contrato prévio de tokens e a autocrítica estética, adaptados ao formato de instruções para `creative-director` e `frontend-engineer`. |
| **`emil-design-eng`** | **Incorporar parcialmente** | Adotar as regras nucleares de engenharia de interfaces web (curvas de animação, timing <300ms, propriedades de GPU, *prefers-reduced-motion*). Descartar sub-skills externas irrelevantes para o ecossistema (ex: Reanimated para React Native e biblioteca Sonner, a menos que requisitadas). |

---

## 7. Arquitetura Canônica Proposta

As três skills devem ser estruturadas dentro do catálogo central ([`/home/arcanus/Workspace/skills/gemini/`](file:///home/arcanus/Workspace/skills/gemini/)) respeitando o padrão Tier 1 (skills fundamentais de engenharia):

```text
/home/arcanus/Workspace/skills/gemini/
├── ui-ux-pro-max/                     # Versão canônica desacoplada
│   ├── SKILL.md                       # Frontmatter padronizado com caminho canônico
│   ├── data/                          # 13 CSVs + 22 Stacks (preservados integralmente)
│   ├── references/                    # pro-rules.md, quick-reference.md
│   └── scripts/                       # core.py, search.py, design_system.py (Python 3 stdlib)
├── frontend-design/                   # Versão canônica Antigravity
│   └── SKILL.md                       # Princípios anti-slop, token system e direção visual
└── emil-design-eng/                   # Versão canônica focada em web
    ├── SKILL.md                       # Cinemática, microinterações e regras de animação GPU
    └── references/
        └── motion-cheatsheet.md       # Curvas bézier, timings e patterns de transição
```

### 7.1. Matriz de Associação com a Equipe Especializada de Agentes

| Agente Especializado | Skills Associadas Prioritariamente | Papel Operacional |
| :--- | :--- | :--- |
| **`web-researcher`** | `ui-ux-pro-max` (`--domain product, landing, style`) | Enriquecer pesquisas do Inspo MCP com referências formais de estilo e paletas catalogadas. |
| **`creative-director`** | `frontend-design` + `ui-ux-pro-max` (`--design-system`, `color`, `typography`) + `apple-design` | Conceber identidades visuais exclusivas, gerar `DESIGN.md` com tokens intencionais e vetar clichês estéticos. |
| **`frontend-engineer`** | `frontend-ui-engineering` + `emil-design-eng` + `ui-ux-pro-max` (`--stack <stack>`) | Implementar código com semântica HTML5 nativa, tokens CSS organizados e microinterações cinematográficas <300ms. |
| **`visual-qa-reviewer`** | `a11y-debugging` + `emil-design-eng` (regras de motion) | Auditar contraste, navegação por teclado, estabilidade de layout e ausência de travamentos de animação. |

---

## 8. Governança e Salvaguarda: Respeito às Regras do Projeto

> [!CAUTION]
> **Precedência Absoluta das Regras de Negócio do Projeto (`AGENTS.md` / `PROJECT_RULES`):**  
> Nenhuma orientação contida nas skills globais pode sobrepor as diretrizes estratégicas e restrições mandatórias de um projeto específico.

### Exemplo de Conflito e Precedência no Caso Concreto (WETH Website):
* **Cenário:** O motor de busca `ui-ux-pro-max` ou as referências de `frontend-design` podem sugerir paletas de alto contraste com temas escuros (*dark mode*, tons de preto `#000000` ou azul marinho dominante) para empresas de tecnologia.
* **Governança:** A diretriz de identidade do WETH Website estabelecida no [`AGENTS.md`](file:///home/arcanus/Workspace/clientes/weth/weth-website/AGENTS.md) estipula **Veto Absoluto a Fundo Escuro / Estética Dark**.
* **Comportamento Mandatório do Agente:** O agente filtrará ativamente qualquer sugestão incompatível, utilizando exclusivamente a variante *Light Mode* das paletas recomendadas (`#FFFFFF`, `#F5F8FC`, detalhes `#0F172A`), mantendo a estética editorial e clara aprovada pela direção da WETH.

---

## 9. Riscos Identificados e Salvaguardas

1. **Risco de Falha de Execução de Scripts em Ambientes Sem Python:**
   * *Diagnóstico:* `ui-ux-pro-max` requer Python 3 instalado no host.
   * *Salvaguarda:* O interpretador Python 3.12 já está confirmado no ambiente local Linux (`/usr/bin/python3`). A skill utiliza apenas a biblioteca padrão (`csv`, `json`, `pathlib`), dispensando `pip install` ou ambientes virtuais (`venv`).
2. **Risco de Caminhos Absolutos Quebrados:**
   * *Diagnóstico:* Referências legadas a `$CLAUDE_PLUGIN_ROOT` quebram no Antigravity CLI.
   * *Salvaguarda:* O script `core.py` já calcula `DATA_DIR` via `Path(__file__)`. O `SKILL.md` canônico instruirá a invocação via caminho canônico `/home/arcanus/Workspace/skills/gemini/ui-ux-pro-max/scripts/search.py`.
3. **Risco de Conflitos Estéticos Entre Skills:**
   * *Diagnóstico:* Uma skill sugerir animações longas ou efeitos visuais intensos enquanto outra recomenda sobriedade.
   * *Salvaguarda:* A hierarquia da WETH estabelece que `frontend-ui-engineering` dita a semântica e funcionalidade base, `emil-design-eng` limita o teto temporal das animações em 300ms, e a regra do projeto (`AGENTS.md`) define o tom da marca.

---

## 10. Plano de Execução da Fase 4 (Aguardando Autorização)

Quando autorizada pelo usuário, a Fase 4 de implantação física seguirá o seguinte roteiro estrito:

1. **Etapa 4.1 — Criação da Versão Canônica de `ui-ux-pro-max`:**
   * Copiar a pasta de dados e scripts de `clientes/hostweth/whmcs/.agents/skills/ui-ux-pro-max/` para [`/home/arcanus/Workspace/skills/gemini/ui-ux-pro-max/`](file:///home/arcanus/Workspace/skills/gemini/ui-ux-pro-max/).
   * Adaptar o `SKILL.md` canônico com caminhos padronizados e documentação do runtime Antigravity.
   * Executar teste de fumaça via CLI (`python3 .../search.py "corporate landing" --domain landing`).
2. **Etapa 4.2 — Estruturação Canônica de `frontend-design`:**
   * Criar [`/home/arcanus/Workspace/skills/gemini/frontend-design/SKILL.md`](file:///home/arcanus/Workspace/skills/gemini/frontend-design/SKILL.md) sintetizando as diretrizes anti-slop, design token contract e especificações visuais.
3. **Etapa 4.3 — Estruturação Canônica de `emil-design-eng`:**
   * Criar [`/home/arcanus/Workspace/skills/gemini/emil-design-eng/SKILL.md`](file:///home/arcanus/Workspace/skills/gemini/emil-design-eng/SKILL.md) com regras de cinemática de animações, timings <300ms e aceleração por GPU.
4. **Etapa 4.4 — Atualização do Catálogo Central:**
   * Registrar as novas skills no índice geral do repositório em [`/home/arcanus/Workspace/skills/gemini/README.md`](file:///home/arcanus/Workspace/skills/gemini/README.md).
5. **Etapa 4.5 — Teste Piloto Integrado:**
   * Executar uma consulta cruzada simulada demonstrando os 4 agentes operando em harmonia com as novas skills, respeitando integralmente a identidade clara e institucional do WETH Website.
