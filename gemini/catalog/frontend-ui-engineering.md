# Catálogo de Skills Gemini — frontend-ui-engineering

Documentação técnica da skill de engenharia de interfaces para o ecossistema Google Gemini / Antigravity no ambiente de desenvolvimento WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `frontend-ui-engineering`
* **Nome de Exibição:** Frontend UI Engineering Guidelines
* **Finalidade:**
  - Engenharia de interfaces frontend modernas e robustas.
  - Implementação de componentes reutilizáveis, modulares e de fácil manutenção.
  - Acessibilidade web (a11y) nativa e semântica estrita antes de ARIA.
  - Responsividade estrutural estável em diferentes viewports e resoluções reais.
  - Tratamento sistemático de estados de interação (hover, focus-visible, active, disabled, loading, empty, error).
  - Revisão rigorosa de qualidade técnica e visual de interfaces web.

---

## 2. Repositório de Origem

* **URL Canônica:** `https://github.com/lumpinif/frontend-ui-engineering`
* **Autor / Organização:** lumpinif
* **Bases de Referência:** Síntese e modernização dos guias abertos `idiomatic-css` (Nicolas Gallagher) e `frontend-guidelines` (Benjamin De Cock).

---

## 3. Licença

* **Situação da Licença:** **Sem arquivo de licença explícito** no repositório upstream no momento da captura.
* **Política de Governança WETH:** Conforme a política de preservação e direitos autorais do Workspace WETH, a ausência de licença explícita não autoriza redistribuição pública nem republicação externa. O material é mantido exclusivamente para uso interno no ambiente local de desenvolvimento, com instruções reproduzíveis de obtenção a partir da fonte oficial.

---

## 4. Versão ou Commit Utilizado

* **Commit Hash:** `9d9a216adbc996880e2ca15088605a9a8a15f3f4`
* **Data do Commit:** `Sun May 17 11:50:58 2026 +0800`
* **Mensagem:** `Add skills.sh installation command`
* **Ramo:** `main`

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível (Nativo)**
* **Mecanismo de Ativação:** Reconhecimento automático via YAML frontmatter padronizado em `SKILL.md`:
  ```yaml
  ---
  name: frontend-ui-engineering
  description: Modern frontend UI engineering guidelines for building and reviewing clear, accessible, maintainable product interfaces. Use when creating, modifying, or reviewing UI components, pages, layouts, HTML, CSS, JavaScript, TypeScript, accessibility, responsive behavior, interaction states, motion, performance, or frontend UX quality.
  ---
  ```
* **Nível de Integração:** O Antigravity carrega a instrução sob demanda (progressive disclosure) quando o usuário solicita criação ou revisão de componentes, folhas de estilo, acessibilidade ou layouts.

---

## 6. Estrutura de Arquivos

A skill reside canonicamente em `/home/arcanus/Workspace/skills/gemini/frontend-ui-engineering/` e possui a seguinte árvore:

```text
skills/gemini/frontend-ui-engineering/
├── README.md                          # Visão geral e contextualização upstream
├── SKILL.md                           # Instruções canônicas com frontmatter para Antigravity
├── agents/
│   └── openai.yaml                    # Configuração de persona upstream (preservada)
└── references/
    └── review-checklist.md            # Checklist operacional detalhado para revisões de UI
```

---

## 7. Dependências

* **Dependências de Sistema:** Nenhuma dependência externa ou binário obrigatório.
* **Ferramental Recomendado:** Linter e formatador padrão do projeto hospedeiro (ex.: Biome, Prettier, ESLint). A skill orienta que o formatador do projeto comande espaçamentos, deixando o código focado em semântica e clareza.

---

## 8. Como Baixar (Procedimento Reproduzível)

Para obter ou reconstruir a estrutura a partir do repositório original sem aninhar o `.git`:

```bash
# 1. Clonar em diretório temporário
git clone https://github.com/lumpinif/frontend-ui-engineering /tmp/frontend-ui-engineering
cd /tmp/frontend-ui-engineering
git checkout 9d9a216adbc996880e2ca15088605a9a8a15f3f4

# 2. Criar o diretório de destino canônico
mkdir -p /home/arcanus/Workspace/skills/gemini/frontend-ui-engineering

# 3. Copiar os arquivos preservando a árvore (sem o diretório .git)
cp -a SKILL.md README.md agents references /home/arcanus/Workspace/skills/gemini/frontend-ui-engineering/

# 4. Limpar o temporário
rm -rf /tmp/frontend-ui-engineering
```

---

## 9. Como Instalar ou Disponibilizar ao Antigravity

No Workspace WETH, a descoberta de skills pelo Antigravity ocorre em `/home/arcanus/Workspace/.agents/skills/`. A disponibilização é feita exclusivamente por link simbólico apontando para a fonte canônica:

```bash
ln -s /home/arcanus/Workspace/skills/gemini/frontend-ui-engineering /home/arcanus/Workspace/.agents/skills/frontend-ui-engineering
```

*Não crie cópias físicas da skill dentro de projetos individuais.*

---

## 10. Como Utilizar (Exemplos de Solicitações)

O Antigravity ativará a skill automaticamente ao receber prompts relacionados a interfaces. Exemplos práticos:

### Exemplo 1: Construção de Componente Semântico
> *"Crie um componente de tabela de dados responsiva para listar as faturas do cliente, seguindo as diretrizes de frontend-ui-engineering para acessibilidade, navegação por teclado e semântica HTML."*

### Exemplo 2: Revisão de Qualidade e Acessibilidade
> *"Revise o modal de confirmação em `src/components/ConfirmModal.tsx` usando a checklist de `frontend-ui-engineering`. Verifique o aprisionamento de foco, fechamento via ESC e contraste de cores."*

### Exemplo 3: Refatoração de CSS/Layout
> *"Refatore o layout do painel lateral em `src/styles/sidebar.css` priorizando fluxo normal de documento, flexbox estruturado e evitando especificidades altas ou seletores acoplados à árvore DOM."*

---

## 11. Como Atualizar

1. Consultar novas tags ou commits no repositório oficial (`https://github.com/lumpinif/frontend-ui-engineering`).
2. Baixar a nova versão em `/tmp/` para auditoria de diferenças (`diff -u`).
3. Verificar se o frontmatter em `SKILL.md` permaneceu íntegro e compatível com Antigravity.
4. Sincronizar os arquivos para `skills/gemini/frontend-ui-engineering/`.
5. Atualizar este documento de catálogo e o `README.md` geral com o novo commit hash.

---

## 12. Limitações e Cuidados de Segurança

* **Escopo Exclusivo de Frontend:** A skill não cobre regras de backend, modelos de banco de dados ou orquestração Docker.
* **Segurança de Código de Interface:** Não substitui a sanitização de dados no backend; saídas dinâmicas no DOM devem prevenir XSS (`dangerouslySetInnerHTML` ou `v-html` são estritamente desencorajados).
* **Compatibilidade de Navegadores:** Prioriza CSS moderno (Flexbox, Grid, subgrid, variáveis CSS); atentar a requisitos de navegadores legados caso especificado pelo cliente.
