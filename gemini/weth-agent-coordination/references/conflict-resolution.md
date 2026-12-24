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
[Nível 5] Recomendações Externas (documentação, Agency Agents, Mantis e práticas de terceiros)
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

### Caso 3: Sugestão de Exposição de Portas vs Infraestrutura Compartilhada
* **Cenário:** Uma recomendação externa sugere adicionar `"3000:3000"` no bloco `ports` do Compose em um projeto integrado à infraestrutura compartilhada do Workspace.
* **Conflito:** O Nível 2 (`workspace-infrastructure`) proíbe `ports:` públicos em containers integrados à rede compartilhada (`host_bind: none`).
* **Resolução:** Prevalece a regra global de infraestrutura compartilhada: tráfego roteado pelo Caddy via `weth_proxy_net` e domínio `*.test`.

### Caso 4: Convenções Nativas Apple vs Interfaces Web
* **Cenário:** A skill `apple-design` sugere cantos squircle contínuos proprietários em um dashboard corporativo web.
* **Conflito:** O Nível 3/4 (stack web do projeto + `impeccable` Modo Operate / `frontend-ui-engineering`) exige componentes web standards e densidade de dados.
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
