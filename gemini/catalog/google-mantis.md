# Catálogo de Skills Gemini — Google Mantis (Segurança Cognitiva)

Documentação técnica da integração seletiva da suíte de segurança Google Mantis para o ecossistema Google Gemini / Antigravity no ambiente WETH.

---

## 1. Nome e Finalidade

* **Identificador do Módulo:** `google-mantis`
* **Nome de Exibição:** Google Mantis — Multi-Agent Cognitive Security Reasoning Suite
* **Finalidade Geral:**
  - Análise proativa e defensiva de segurança de código durante o desenvolvimento de software.
  - Avaliação de arquitetura e modelagem formal de limites de confiança (*trust boundaries*).
  - Triagem independente de achados com filtragem estrita de falsos positivos e armadilhas de teste/depuração.
  - Mineração do histórico do Git para identificação de linhagens de vulnerabilidade e regressões.
  - Análise de encadeamento de falhas (*exploit chaining*) e calibração de risco baseada em impacto real.
  - Síntese de relatórios e orientação arquitetural de remediação preventiva.

---

## 2. Repositório de Origem

* **URL Canônica:** `https://github.com/google/mantis`
* **Autor / Organização:** Google LLC
* **Commit Hash Integrado:** `89f400416b44e2ea1eb6530feed6b02fef3049b4`
* **Data do Commit:** `Thu Nov 5 02:38:21 2026 +0000`

---

## 3. Licença

* **Licença Oficial:** **Apache License 2.0**
* **Arquivo de Licença Upstream:** Preservado na íntegra em `<CATALOG_ROOT>/mantis/LICENSE`.

---

## 4. Classificação das Competências Mantis Integradas

Os diretórios `mantis-*` residem em `<CATALOG_ROOT>/mantis/` e são classificados em `catalog/skills-index.json` em três níveis distintos para evitar acionamento acidental de fluxos de harness:

* **`tier-1`:** `mantis-advise` (consultoria preventiva ativa sob demanda).
* **`tier-2b-mantis` (acionáveis):** `mantis-review`, `mantis-critic`, `mantis-history`, `mantis-architecture`, `mantis-researcher`, `mantis-dedupe`, `mantis-calibrate`, `mantis-chain`, `mantis-report`.
* **`tier-2b-mantis-ref` (apenas referência metodológica — não acionar como fluxo executável):** `mantis-reproduce`, `mantis-patch`, `mantis-plan`, `mantis-threat-model`, `mantis-summarize`, `mantis-structural-index`, `mantis-reflect`, `mantis-meta-agent`, `mantis-pipeline-adapter`.

| Skill | Papel no Ciclo de Vida | Classificação WETH |
| :--- | :--- | :--- |
| **`mantis-advise`** | **Consultor Proativo e Remediação:** Orientação de segurança em tempo de edição de código e refatoração segura. | **Tier 1 (`tier-1`, sob demanda)** |
| **`mantis-review`** | **Validador Factual:** Revisa achados brutos contra o código-fonte, eliminando alucinações e ruídos. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-critic`** | **Filtro de Viabilidade em Produção:** Descarta armadilhas de depuração (debug-only code, assertion traps). | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-history`** | **Mineração de Histórico Git:** Analisa commits antigos, PRs de security fixes e linhagens de regressão. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-architecture`** | **Modelagem de Limites de Confiança:** Mapeia a arquitetura da aplicação em Knowledge Base estruturada. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-researcher`** | **Auditoria Estática Orientada:** Pesquisa defensiva guiada em código de produção. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-dedupe`** | **Desduplicação:** Consolida múltiplos achados com a mesma causa-raiz. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-calibrate`** | **Cálculo de Risco Contextual:** Avalia a severidade empírica real em vez de CVSS teórico. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-chain`** | **Análise de Encadeamento:** Verifica se falhas menores combinam em um vetor crítico. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-report`** | **Relatório Estruturado:** Gera documentação técnica defensiva de auditoria. | **Tier 2 (`tier-2b-mantis`)** |
| **`mantis-reproduce`** | **Metodologia de Teste de Regressão:** Orienta a formulação de testes reproduzíveis (execução automatizada bloqueada). | **Referência (`tier-2b-mantis-ref`)** |
| **`mantis-patch`** | **Princípio do Menor Patch:** Orienta a síntese de correções atômicas e mínimas (subordinada à revisão humana). | **Referência (`tier-2b-mantis-ref`)** |

Os outros 7 diretórios (`mantis-plan`, `mantis-threat-model`, `mantis-summarize`, `mantis-structural-index`, `mantis-reflect`, `mantis-meta-agent` e `mantis-pipeline-adapter`) também recebem `tier-2b-mantis-ref` em `skills-index.json`, atuando exclusivamente como documentação de apoio analítico (sem execução do orquestrador Python).

---

## 5. Exclusão Mandatória do Harness de Execução

> [!CAUTION]
> **Proibição Estrita de Execução Autônoma:**
> O repositório original do Mantis contém um diretório `reference/` com um harness Python autônomo (`main.py`, `install.sh`, `requirements.txt`, scripts de sandbox e conectores de nuvem Vertex AI).
> **Conforme determinação expressa de governança WETH:**
> 1. O diretório `reference/` e seus scripts de instalação **NÃO FORAM COPIADOS** para o Workspace.
> 2. O pipeline automatizado do Mantis **está formalmente desativado e não é utilizado como ferramenta**.
> 3. Nenhuma dependência Python pesada foi instalada no host Ubuntu.
> 4. As skills do Mantis operam estritamente como **instruções de raciocínio cognitivo e metodologias analíticas** interpretadas pelo modelo Gemini.

---

## 6. Estrutura de Arquivos

A suíte reside canonicamente em `<CATALOG_ROOT>/mantis/` (19 diretórios `mantis-*` no disco; sem `reference/`):

```text
skills/gemini/mantis/
├── AGENTS.md                          # Regras de agentes upstream
├── LICENSE                            # Licença Apache 2.0
├── README.md                          # Índice das 19 skills no disco
├── README.upstream.md                 # Visão geral upstream
├── README_AGENTS.md                   # Diretrizes completas de coordenação multi-agente
├── mantis-advise/                     # SKILL.md (Tier 1: Proactive Advisor)
├── mantis-architecture/               # SKILL.md (Tier 2: Architecture KB)
├── mantis-calibrate/                  # SKILL.md (Tier 2: Risk Calibrator)
├── mantis-chain/                      # SKILL.md (Tier 2: Chain Analyzer)
├── mantis-critic/                     # SKILL.md (Tier 2: Production Viability Critic)
├── mantis-dedupe/                     # SKILL.md (Tier 2: Deduplicator)
├── mantis-history/                    # SKILL.md (Tier 2: VCS Mining)
├── mantis-meta-agent/                 # SKILL.md (Referência de supervisão; harness removido)
├── mantis-patch/                      # SKILL.md (Referência de patching mínimo)
├── mantis-pipeline-adapter/           # SKILL.md (Referência de adaptação de pipeline)
├── mantis-plan/                       # SKILL.md (Planejamento defensivo)
├── mantis-reflect/                    # SKILL.md (Extração de aprendizados)
├── mantis-report/                     # SKILL.md (Tier 2: Reporter)
├── mantis-reproduce/                  # SKILL.md (Referência de reprodução)
├── mantis-researcher/                 # SKILL.md (Tier 2: Targeted Researcher)
├── mantis-review/                     # SKILL.md (Tier 2: Independent Reviewer)
├── mantis-structural-index/           # SKILL.md (Índice estrutural semântico)
├── mantis-summarize/                  # SKILL.md (Resumo de diretórios por segurança)
└── mantis-threat-model/               # SKILL.md (Modelagem de ameaças)
```

---

## 7. Diferenciação das Três Frentes de Segurança WETH

Para evitar sobreposição e garantir especialização, a governança WETH define:

1. **`mantis-advise` e Mantis Skills:** Foco em **desenvolvimento proativo seguro**, remediação arquitetural preventiva, triagem de falsos positivos e calibração de risco no código durante o ciclo de engenharia.
2. **`security-audit` (Cloudflare):** Foco em **auditoria defensiva formal de limites de confiança (*trust boundaries*)**, conformidade de protocolos web (HTTP, cookies, CSP) e checagem de evidências.
3. **Agentes de Segurança do Agency Agents (`agency-application-security-engineer`, etc.):** Foco em **desenho da menor alteração efetiva de código**, análise de dependências e engenharia de segurança em nível de arquivo.

---

## 8. Como Utilizar (Exemplos de Solicitações)

### Exemplo 1: Orientação Preventiva em Nova Rota
> *"Vou criar um novo endpoint de webhook para processar notificações de pagamento. Use mantis-advise para analisar os limites de confiança e apontar salvaguardas preventivas antes de eu escrever o código."*

### Exemplo 2: Triagem de Falso Positivo com `mantis-critic`
> *"O scanner estático apontou uma vulnerabilidade de memory leak e crash na pasta de testes em `tests/mocks/payload.ts`. Aplique a metodologia de mantis-critic para avaliar se este achado tem viabilidade em produção ou se deve ser descartado como armadilha de teste."*
