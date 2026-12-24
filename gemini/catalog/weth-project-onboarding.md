# Catálogo de Skills Gemini — weth-project-onboarding

Documentação técnica da skill canônica de integração e onboarding de projetos novos e legados para o ecossistema Google Gemini / Antigravity no ambiente de desenvolvimento WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `weth-project-onboarding`
* **Nome de Exibição:** WETH Project Onboarding & Governance Engine
* **Finalidade:**
  - Orientar e executar a integração de novos projetos ou projetos legados sob o modelo **ambiente único, projetos autônomos** (compartilhar recursos globais/Workspace sem acoplar repositórios).
  - Diagnosticar o projeto em 5 eixos (**Ambiente**, **Workspace**, **Projeto**, **Governança** com **4 Gates** adaptados e **Autonomia** documental), assegurando `AGENTS.md` local autossuficiente sem duplicar skills globais desnecessariamente.
  - Operar sob **aprovação humana única do Plano Mínimo de Integração** (Fase 1: Diagnóstico e Planejamento; Fase 2: Execução Integral, Testes e Validação até a conclusão, sem micro-aprovações intermediárias para ações já autorizadas e sem devolver etapas de integração ao usuário).
  - Detectar e remover artefatos legados do orquestrador multiagente `weth_ai_engineering` (`.agents/agents/`, `.agents/hooks*`, `.agents/skills/weth-multi-agent-workflow`) quando executada em projetos existentes.
  - Classificar intervenções estritamente em **Obrigatórias**, **Recomendadas** e **Desnecessárias**, prevenindo intervenções excessivas ou refatorações indevidas.
  - Tratar bancos de dados locais com isolamento de credenciais e conformidade com a política de redes WETH (`<projeto>_backend_net`, persistência determinística em `dados/<projeto>/`).
  - Estabelecer barreiras claras: onboarding não autoriza implementação de funcionalidades nem refatoração de código.

---

## 2. Repositório de Origem

* **Origem:** Desenvolvida nativamente pela equipe de arquitetura e governança WETH.
* **Repositório Canônico:** `<CATALOG_ROOT>/weth-project-onboarding/`
* **Padrão Normativo:** Alinhada com a arquitetura de governança e sincronização de skills descrita em [`catalog/synchronization-and-governance.md`](./synchronization-and-governance.md).

---

## 3. Licença

* **Licença:** **Proprietária WETH (Uso Interno)**
* **Condições:** Restrita ao ecossistema de desenvolvimento WETH.

---

## 4. Versão ou Commit Utilizado

* **Versão:** `1.0.0`
* **Data de Implantação:** `Novembro de 2026`
* **Estado:** Produção ativa.

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível (Nativa)**
* **Mecanismo de Ativação:** Reconhecimento pelo Antigravity via YAML frontmatter:
  ```yaml
  ---
  name: weth-project-onboarding
  description: >-
    Orienta e executa o onboarding e a integração de projetos novos ou legados ao ambiente WETH.
    Use ao iniciar projeto novo, integrar projeto existente, preparar projeto legado, configurar governança WETH, verificar coordenação de agentes ou preparar projeto para desenvolvimento no ecossistema Antigravity.
  ---
  ```

---

## 6. Estrutura de Arquivos

A skill reside canonicamente em `<CATALOG_ROOT>/weth-project-onboarding/`:

```text
skills/gemini/weth-project-onboarding/
└── SKILL.md                           # Ponto de entrada canônico com diretrizes e fluxos A e B
```

---

## 7. Dependências

* **Ambiente de Execução:** Ubuntu 24.04 LTS / Host WETH.
* **Skills Complementares:**
  - `weth-agent-coordination` (Roteamento inteligente de especialistas).
  - `workspace-infrastructure` (Diretrizes de Docker, redes, portas e Caddy HTTPS).
* **Dependências de Rede:** Nenhuma. Opera inteiramente offline e com isolamento local.

---

## 8. Como Baixar ou Reproduzir

Sendo uma skill nativa WETH, sua fonte canônica é mantida centralmente no Workspace:

```bash
mkdir -p <CATALOG_ROOT>/weth-project-onboarding
# O arquivo SKILL.md reside no repositório canônico central
```

---

## 9. Como Instalar ou Disponibilizar ao Antigravity

A skill é disponibilizada globalmente para o Antigravity IDE em qualquer projeto através de link simbólico na pasta de configuração global do usuário:

```bash
# Link global no ambiente do usuário (descoberta permanente no Antigravity):
mkdir -p ~/.gemini/config/skills
ln -s <CATALOG_ROOT>/weth-project-onboarding ~/.gemini/config/skills/weth-project-onboarding
```

E para o Workspace atual raiz:
```bash
ln -s <CATALOG_ROOT>/weth-project-onboarding <WORKSPACE_ROOT>/.agents/skills/weth-project-onboarding
```

---

## 10. Como Utilizar (Exemplos de Solicitações)

### Exemplo 1: Onboarding de Projeto Novo
> *"Estou iniciando o projeto portal-cliente em Node/React. Use a skill weth-project-onboarding para criar o diagnóstico e o plano mínimo de integração ao ambiente WETH."*

### Exemplo 2: Integração de Projeto Legado
> *"Trouxe o repositório legado do sistema de relatórios para o Workspace. Execute a Fase 1 do onboarding para verificar a governança, regras existentes e apontar os ajustes mínimos necessários."*

### Exemplo 3: Preparação para Desenvolvimento
> *"Verifique se o projeto clientes/hostweth/whmcs está adequadamente preparado com a governança WETH antes de iniciarmos novas tarefas."*

---

## 11. Como Atualizar

1. Atualizar o arquivo canônico `<CATALOG_ROOT>/weth-project-onboarding/SKILL.md`.
2. Como todos os subprojetos e o diretório global apontam para a localização canônica por links simbólicos, as atualizações são refletidas instantaneamente sem necessidade de recompilação.

---

## 12. Regras Inegociáveis e Limites Operacionais

> [!IMPORTANT]
> **Princípios Inegociáveis do Onboarding:**
> 1. **Aprovação Única e Execução Integral:** A Fase 1 (Diagnóstico e Planejamento) nunca executa alterações. A aprovação humana do Plano Mínimo de Integração autoriza a execução integral de todas as ações nele descritas (incluindo adaptações técnicas locais, remoção de artefatos legados do `weth_ai_engineering`, testes, validações e correções no escopo aprovado) até o relatório final ao usuário.
> 2. **Autorização Específica Mantida:** Alterações em produção, infraestrutura compartilhada, configurações globais do host/MCPs, instalação de dependências não contemplada no plano, ações fora do escopo aprovado e operações que acionem algum dos 4 Gates continuam exigindo autorização específica.
> 3. **Proibição de Escopo Funcional:** O onboarding nunca implementa código de negócio, funcionalidades ou refatorações de aplicação.
> 4. **Zero Commits:** O processo de onboarding não executa commits no Git.
