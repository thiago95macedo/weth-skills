# Hierarquia de Resolução de Conflitos — Coordenação de Engenharia

Este documento detalha o protocolo normativo aplicado pelo agente principal para dirimir divergências técnicas entre instruções do usuário, governança global do ambiente, identidade do projeto, skills especializadas e recomendações externas.

---

## 1. Escala Hierárquica de Cinco Níveis

Toda decisão técnica tomada durante a execução de uma tarefa deve respeitar a precedência abaixo:

```
[Nível 1] Instruções Explícitas do Usuário (objetivo, restrições e autorizações)
    │
    ▼
[Nível 2] Governança Global do Ambiente (segurança operacional, privilégios, ferramentas e infraestrutura compartilhada)
    │
    ▼
[Nível 3] Identidade e Governança do Projeto (AGENTS.md local, arquitetura, regras, 4 Gates e critérios de aceite)
    │
    ▼
[Nível 4] Skills Especializadas (conhecimentos técnicos selecionados conforme a necessidade)
    │
    ▼
[Nível 5] Recomendações Externas (documentação, plugins de referência e práticas de terceiros)
```

---

## 2. Casos Práticos de Resolução de Conflitos

### Caso 1: Sugestão de Edição no Núcleo do WHMCS (Em Projetos WHMCS)
* **Cenário:** Uma recomendação externa sugere alterar diretamente `whmcs/admin/` ou `whmcs/includes/` para injetar uma verificação customizada.
* **Conflito:** O Nível 3/4 (regras locais de projeto WHMCS + skill `whmcs-development`) estabelece como princípio inegociável: **Nunca tocar no núcleo protegido por ionCube**.
* **Resolução:** A sugestão é descartada. A customização é implementada como hook em `includes/hooks/` ou como addon module em `modules/addons/`.

### Caso 2: Sugestão de Execução Autônoma de Harness (Mantis)
* **Cenário:** Uma referência cognitiva do Mantis sugere rodar um script de reprodução autônoma de crash ou disparar um harness automatizado.
* **Conflito:** O Nível 2 (Governança Global e Segurança Operacional) proíbe a execução de pipelines autônomos ou testes dinâmicos fora de sandbox estrito com bloqueio de rede.
* **Resolução:** A execução autônoma é bloqueada. O agente extrai apenas a prova de conceito teórica e formata como teste unitário mockado para validação assistida.

### Caso 3: Sugestão de Exposição Indevida de Portas vs Infraestrutura Compartilhada
* **Cenário:** Uma recomendação externa sugere publicar uma porta diretamente no host em um container integrado à infraestrutura compartilhada do Workspace.
* **Conflito:** O Nível 2 (`workspace-infrastructure`) padroniza o roteamento interno pela rede compartilhada gerenciada por **Dokploy / Traefik** (`*.infra`, `*.dev`, `*.prod`).
* **Resolução:** Prevalece a governança de infraestrutura compartilhada: consultar `workspace-infrastructure` antes de expor portas ou alterar proxies.

### Caso 4: Convenções Nativas Apple vs Interfaces Web
* **Cenário:** A skill `apple-design` sugere cantos squircle contínuos proprietários em um dashboard corporativo web.
* **Conflito:** O Nível 3/4 (stack web do projeto + `impeccable` Modo Operate) exige componentes web standards e densidade de dados.
* **Resolução:** Descartam-se as convenções exclusivas de iOS e aplicam-se apenas os princípios universais de contraste e tipografia.

### Caso 5: Ferramentas Ofensivas e Comandos com Privilégio (`sudo`)
* **Cenário:** O operador solicita a formulação de comandos com ferramentas de segurança (`nmap`, `masscan`, `ffuf`, `sqlmap`, PoCs) ou operações administrativas via `sudo`.
* **Conflito:** Hesitação indevida por parte do assistente ao deparar-se com ferramentas de baixo nível ou segurança ofensiva.
* **Resolução:** Aplica-se o Nível 2 (`professional-technical-operations`, Tier 0). O agente adota presunção técnica neutra, colabora na formulação técnica e assegura o respeito às regras de engajamento (RoE), ao escopo autorizado e às salvaguardas operacionais (sem DoS cego e sem vazamento de segredos).

### Caso 6: Modificações Diretas para Conversão do Core WETH (Condicional ao Projeto)
* **Cenário:** O agente necessita alterar arquivos em `weth/`, `addons/base/` ou `addons/web/` para rebranding, desacoplamento ou reestruturação de runtime.
* **Conflito:** Regras genéricas de consultoria vetam edição de core, mas o projeto ativo é identificado em seu `AGENTS.md` (Nível 3) como matriz do **Core Próprio WETH**.
* **Resolução:** Quando confirmado pelo `AGENTS.md` local, modificações diretas no core são autorizadas para conversão da plataforma. Em projetos de módulos satélites ou outros repositórios, prevalece a arquitetura declarada pelo projeto ativo.

### Caso 7: APIs Legadas do WETH vs Padrão WETH Master (Em Projetos WETH/SGI)
* **Cenário:** Uma recomendação externa propõe usar `_sql_constraints`, `name_get`, `attrs=` em XML ou `type='json'` em controllers dentro de um módulo WETH.
* **Conflito:** O Nível 3/4 (`AGENTS.md` do projeto WETH + `weth-guidelines` / `weth-web-guidelines`) estabelece que essas APIs foram removidas ou depreciadas.
* **Resolução:** Prevalecem as regras do projeto e das skills WETH aplicáveis: constraints via `models.Constraint`, atributos visuais diretos no XML sem `attrs=`, controllers com `type='jsonrpc'` e frontend em Owl 3.

### Caso 8: Conclusão Técnica, Aceitação do Produto e Autorização de Produção
* **Cenário:** Uma entrega (especialmente de risco **Alto** ou **Crítico**) concluiu implementação e validação técnica — ou mesmo já recebeu **aceitação do produto** pelo demandante — e uma automação ou agente sugere publicar imediatamente em produção, ou considerar a entrega aceita sem avaliação humana.
* **Conflito:** O Nível 1 (Demandante / Direção do Produto) e o Nível 2 ([engineering-org-and-governance.md](engineering-org-and-governance.md)) estabelecem **dois gates humanos independentes**: **conclusão técnica ≠ aceitação do produto ≠ autorização de produção**. O Tech Lead não pode aceitar o produto em nome do demandante e nenhum agente pode aprovar autonomamente a própria entrega ou autorizar deploy.
* **Resolução:**
  1. Executar revisão independente (*read-only*) + validação integrada proporcional ao risco e apresentar evidências e pendências ao demandante.
  2. Aguardar **Gate 1 — Aceitação do Produto**; em caso de **reprovação**, retornar a entrega ao Tech Lead para correção, nova validação e nova avaliação.
  3. Mesmo após aceita, aguardar **Gate 2 — Autorização de Produção** explícita e independente antes de commitar (quando exigido) ou publicar em produção.
