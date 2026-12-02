# Catálogo de Skills Gemini — apple-design

Documentação técnica da skill de design e revisão visual baseada no Apple Human Interface Guidelines (HIG) para o ecossistema Google Gemini / Antigravity no ambiente WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `apple-design`
* **Nome de Exibição:** Apple Design Skill & HIG Reviewer
* **Finalidade:**
  - Aplicação dos princípios de design fundamentais do Apple HIG (Hierarquia visual, feedback, clareza, alinhamento, consistência).
  - Tipografia avançada, escalas proporcionais e legibilidade em múltiplas densidades de tela.
  - Layouts adaptativos, composições com grade flexível e contenção visual.
  - Acessibilidade visual (contraste, tamanhos mínimos de toque, Dynamic Type).
  - Revisão e crítica estética de interfaces para elevar a qualidade visual além de templates genéricos.
* **Escopo Estrito de Utilização no Ecossistema WETH:**
  - **Aplicações Nativas ou Multiplataforma Compatíveis:** Aplicar diretrizes completas da Apple quando o projeto for explicitamente um app iOS, macOS, Flutter, React Native, Tauri ou Electron voltado ao ecossistema Apple.
  - **Aplicações Web e Dashboards (Regra Obrigatória):** Para aplicações web e painéis administrativos (como o futuro Dashboard Web WETH), utilizar **apenas princípios gerais de design, clareza, espaçamento e tipografia** que sejam universalmente aplicáveis à web.
  - **Proibição Explicita:** **Não impor convenções exclusivas do iOS ou macOS** (ex.: cantos hiper-arredondados squircle contínuos proprietários, estilos de barra de navegação iOS, menus de contexto nativos Apple, botões Apple Pay fora de contexto, ou gestos específicos de iPhone/iPad) a sites, painéis ou dashboards web.

---

## 2. Repositório de Origem

* **URL Canônica:** `https://github.com/dickwu/apple-design-skill`
* **Autor:** dickwu
* **Fontes Incorporadas:** 123 páginas de documentação de referência compiladas diretamente do Apple Human Interface Guidelines (`developer.apple.com/design/human-interface-guidelines`).

---

## 3. Licença

* **Situação da Licença:** **Sem arquivo de licença explícito** na raiz do repositório original.
* **Política de Governança WETH:** Conforme a política de governança do Workspace WETH, a ausência de licença formal implica retenção para uso técnico interno restrito. É vedada a publicação, distribuição externa ou licenciamento comercial derivado. O repositório canônico e os procedimentos de obtenção oficial permanecem registrados de forma estritamente reproduzível.

---

## 4. Versão ou Commit Utilizado

* **Commit Hash:** `ff4ebddf0488598723a82bfdce1afb04de0b1c44`
* **Data do Commit:** `Wed Oct 28 09:28:09 2026 -0500`
* **Mensagem:** `Merge pull request #7 from dickwu/chore/hig-refresh-2026-10-28`
* **Ramo:** `main`

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível (Nativo com Suporte a Regras Gemini)**
* **Mecanismo de Ativação:**
  - Contém `SKILL.md` com YAML frontmatter reconhecido pelo Antigravity:
    ```yaml
    ---
    name: apple-design
    description: >
      Cross-platform UI/UX design reviewer grounded in Apple's Human Interface Guidelines...
    ---
    ```
  - Contém arquivo contextual `GEMINI.md` na raiz da skill, instruindo detalhadamente o modelo Gemini sobre como processar auditorias, consultar as referências HIG e estruturar os relatórios de melhoria visual.
* **Preservação de Regras:** O arquivo `GEMINI.md` e as regras de agentes (`AGENTS.md`) foram integralmente preservados no diretório canônico da skill.

---

## 6. Estrutura de Arquivos

A skill reside canonicamente em `/home/arcanus/Workspace/skills/gemini/apple-design/` com a seguinte estrutura:

```text
skills/gemini/apple-design/
├── SKILL.md                           # Instruções canônicas com frontmatter para Antigravity
├── GEMINI.md                          # Guia de raciocínio específico para modelos Google Gemini
├── AGENTS.md                          # Diretrizes para agentes autônomos
├── README.md                          # Documentação e histórico upstream
├── .cursorrules                       # Regras de contexto de IDE
├── references/
│   ├── code-audit.md                  # Padrões de busca em código-fonte (Liquid Glass, botões, etc.)
│   ├── cross-platform.md              # Tradução de conceitos Apple para Flutter, React Native, Tauri e Electron
│   ├── hig-lookup.md                  # Tabela mestre de resumo das 123 páginas do HIG
│   └── hig/                           # Acervo completo de diretrizes organizadas em tópicos
│       ├── accessibility.md
│       ├── color.md
│       ├── layout.md
│       ├── typography.md
│       └── ... (123 tópicos individuais em Markdown)
└── scripts/
    └── pull-hig.mjs                   # Script utilitário em Node para sincronização do HIG upstream
```

---

## 7. Dependências

* **Dependências Operacionais:** Nenhuma dependência em tempo de execução para inspeção e revisão de código. O Antigravity consulta os arquivos Markdown sob demanda via progressive disclosure.
* **Dependência Opcional (Manutenção):** Node.js >= 18 se for executado o script `scripts/pull-hig.mjs` para buscar novas atualizações do site da Apple (não executado durante as operações de desenvolvimento normais).

---

## 8. Como Baixar (Procedimento Reproduzível)

```bash
# 1. Clonar o repositório original em área temporária
git clone https://github.com/dickwu/apple-design-skill /tmp/apple-design-skill
cd /tmp/apple-design-skill
git checkout ff4ebddf0488598723a82bfdce1afb04de0b1c44

# 2. Criar o diretório de destino canônico
mkdir -p /home/arcanus/Workspace/skills/gemini/apple-design

# 3. Copiar todos os arquivos preservando referências (excluindo metadados .git e .github)
cp -a SKILL.md GEMINI.md AGENTS.md README.md .cursorrules references scripts /home/arcanus/Workspace/skills/gemini/apple-design/

# 4. Remover diretório temporário
rm -rf /tmp/apple-design-skill
```

---

## 9. Como Instalar ou Disponibilizar ao Antigravity

Disponibilizada via link simbólico no diretório de skills descobertas pelo Antigravity:

```bash
ln -s /home/arcanus/Workspace/skills/gemini/apple-design /home/arcanus/Workspace/.agents/skills/apple-design
```

*Importante: Todas as instâncias do agente consom a mesma referência canônica.*

---

## 10. Como Utilizar (Exemplos de Solicitações)

### Exemplo 1: Princípios Gerais de Tipografia e Hierarquia em Dashboard Web (Escopo Geral)
> *"Analise a hierarquia tipográfica e o ritmo vertical da página de faturamento em `src/pages/billing.tsx`. Use os princípios gerais de clareza e contraste da skill apple-design, mantendo padrões semânticos e visuais estritamente voltados à web."*

### Exemplo 2: Revisão de Acessibilidade Visual e Contraste
> *"Verifique a paleta de cores aplicada no modo escuro do painel de controle. Consulte as referências de acessibilidade e legibilidade visual de `apple-design` para assegurar conformidade WCAG AA."*

### Exemplo 3: Interface Multiplataforma (Escopo Nativo)
> *"Estamos avaliando uma futura versão desktop em Tauri. Faça uma revisão da barra de ferramentas proposta em `src/components/Toolbar.tsx` à luz das diretrizes de Desktop macOS do HIG."*

---

## 11. Como Atualizar

1. Verificar se houve novos commits ou atualizações das diretrizes HIG no repositório `https://github.com/dickwu/apple-design-skill`.
2. Baixar a nova versão em `/tmp/` e comparar arquivos alterados.
3. Se a sincronização com a Apple for necessária, o script `scripts/pull-hig.mjs` pode ser executado em ambiente isolado.
4. Sincronizar as referências atualizadas para `skills/gemini/apple-design/`.
5. Registrar o novo commit hash neste documento de catálogo.

---

## 12. Limitações e Cuidados de Segurança

* **Incompatibilidade Cultural com Aplicações Web Corporativas:** O HIG foi desenhado primariamente para o ecossistema de hardware e software da Apple. Forçar convenções de iOS em sistemas administrativos web ou ERPs causa estranhamento nos usuários, ineficiência de densidade de tela e quebras de usabilidade.
* **Restrição de Scripts:** O script `scripts/pull-hig.mjs` faz requisições externas para `developer.apple.com`. Ele não deve ser executado pelo agente durante o fluxo de trabalho de desenvolvimento dos projetos.
