# Catálogo de Skills Gemini — archify (Registro de Incompatibilidade)

Documento técnico de catalogação, análise de viabilidade e registro formal de incompatibilidade do projeto Archify com o ecossistema Google Gemini / Antigravity no ambiente WETH.

---

## 1. Nome e Finalidade

* **Nome do Projeto:** Archify
* **Finalidade Original:**
  - Geração automatizada de diagramas de arquitetura técnica a partir de bases de código.
  - Modelagem de fluxos de execução, jornadas de usuário e chamadas de serviço.
  - Diagramas de sequência e interações entre componentes distribuídos.
  - Modelagem visual de esquemas de banco de dados e diagramas entidade-relacionamento (ERD).
  - Documentação arquitetural visual interativa com visualizador web integrado.

---

## 2. Repositório de Origem

* **URL Canônica:** `https://github.com/tt-a1i/archify`
* **Autor / Organização:** tt-a1i
* **Versão Avaliada:** `1.1.0` (lançamento oficial de suporte a harnesses externos)

---

## 3. Licença

* **Licença Oficial:** **Dual-License: Apache License 2.0 / MIT License**
* **Arquivos de Licença Upstream:** `LICENSE` (Apache 2.0) e `LICENSE-MIT` (MIT).

---

## 4. Versão ou Commit Utilizado

* **Commit Hash Avaliado:** `11b0d6031853bdae89eed57e7979aabbf0034097`
* **Data do Commit:** `Mon Nov 9 00:53:35 2026 +0800`
* **Mensagem:** `docs(dsh): record the published 1.1.0 release (#1294)`
* **Ramo:** `main`

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **INCOMPATÍVEL NO MOMENTO (NÃO INTEGRADO)**
* **Justificativa Técnica da Incompatibilidade:**
  - A inspeção do repositório revela que o Archify implementa integrações e harnesses específicos para outros agentes em `integrations/`:
    - `integrations/deepseek-harness/` (DeepSeek)
    - `integrations/hermes-agent/` (Hermes Agent)
  - **O projeto não fornece especificação de skill (`SKILL.md`), regras (`GEMINI.md` ou `AGENTS.md`) nem compatibilidade homologada para o Google Gemini ou Antigravity.**
  - Além disso, o repositório empacota arquivos binários pesados e estruturas de visualização monorreferenciais (`archify.zip` de 5.4 MB na raiz, ferramentas atreladas a harnesses proprietários) que não seguem o protocolo de progressive disclosure do Antigravity.
* **Decisão Governamental WETH:** Conforme determinação do usuário, **a instalação NÃO foi forçada**. O projeto permanece exclusivamente documentado e catalogado, aguardando suporte oficial ou autorização futura para adaptação controlada.

---

## 6. Estrutura de Arquivos Upstream

A estrutura original do repositório upstream consiste em:

```text
archify/
├── README.md                          # Visão geral upstream
├── integrations/
│   ├── deepseek-harness/              # Harness exclusivo para DeepSeek
│   └── hermes-agent/                  # Integração exclusiva para Hermes
├── tools/
│   └── contributor-cards/
├── viewer/                            # Interface web do visualizador de diagramas
├── website/                           # Documentação estática
├── archify.zip                        # Pacote distribuível comprimido (5.4 MB)
├── package.json
└── LICENSE
```

*Nenhum destes arquivos foi inserido em `/home/arcanus/Workspace/skills/gemini/archify/` para não poluir o repositório canônico com ferramentas incompatíveis.*

---

## 7. Dependências

* O projeto upstream requer runtime Node.js >= 18 / npm, além de geradores de AST e renderizadores SVG para seu visualizador proprietário.

---

## 8. Como Baixar (Procedimento de Consulta Futura)

Para fins de inspeção e validação de versões futuras:

```bash
# Baixar apenas para consulta em área temporária descartável
git clone --depth 1 https://github.com/tt-a1i/archify /tmp/archify-eval
cd /tmp/archify-eval
git log -1
```

---

## 9. Como Instalar ou Disponibilizar ao Antigravity

* **Situação Atual:** **Não instalada nem disponibilizada.**
* **Requisitos para Futura Integração:**
  1. O projeto lançar suporte oficial a Antigravity / Gemini com estrutura `SKILL.md` padronizada; ou
  2. A equipe WETH aprovar uma adaptação controlada gerando um `SKILL.md` próprio que invoque os comandos do Archify de maneira padronizada e segura.
  3. Quando homologada, a pasta deverá ser criada em `skills/gemini/archify` e linkada simbolicamente em `.agents/skills/archify`.

---

## 10. Como Utilizar (Alternativa Homologada no Antigravity)

Enquanto o Archify não é suportado nativamente, **utilizar os recursos nativos de diagramação do Antigravity**:

1. **Diagramas Mermaid Nativos:**
   O Antigravity possui suporte completo a renderização de diagramas Mermaid em Markdown e artefatos:
   - `flowchart TD` / `flowchart LR` (arquiteturas e fluxos de rede);
   - `sequenceDiagram` (comunicação entre serviços, APIs e Caddy);
   - `erDiagram` (modelagem de bancos de dados relacionais MariaDB/PostgreSQL);
   - `stateDiagram-v2` (máquinas de estado e transições de ciclo de vida).
2. **Exemplo de Solicitação Alternativa:**
   > *"Crie um diagrama de sequência Mermaid em um artefato demonstrando o fluxo de requisição HTTPS desde o Caddy até o container web e a consulta ao banco de dados no backend_net."*

---

## 11. Como Verificar Novas Versões

1. Acompanhar as *releases* no GitHub: `https://github.com/tt-a1i/archify/releases`.
2. Monitorar a pasta `integrations/` no repositório upstream para verificar se uma subpasta `gemini` ou `antigravity` foi adicionada.
3. Testar a compatibilidade em diretório temporário antes de propor a integração ao catálogo canônico.

---

## 12. Limitações e Cuidados de Segurança

* Não executar os scripts do Archify diretamente no Workspace, pois dependem de ambientes não homologados no Ubuntu do host.
* Evitar inclusão de arquivos `.zip` ou binários compilados no repositório central de skills.
