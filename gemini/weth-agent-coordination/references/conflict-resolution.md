# Hierarquia de Resolução de Conflitos — WETH Agent Coordination (Atualizado)

Este documento detalha o protocolo normativo aplicado pelo coordenador Gemini para dirimir quaisquer divergências técnicas entre solicitações, regras locais e recomendações de especialistas.

---

## 1. Escala Hierárquica Estrita

Toda decisão técnica tomada durante a execução de uma tarefa deve respeitar a precedência abaixo:

```
[Nível 1] Solicitação e Restrições Explícitas do Usuário
    │
    ▼
[Nível 2] Protocolo e Regras Inegociáveis de Infraestrutura WETH
    │
    ▼
[Nível 3] Arquitetura e Documentação Canônica do Projeto / Repositório (whmcs-development, projects.yaml)
    │
    ▼
[Nível 4] Regras de Segurança, Integridade de Dados e Limites Operacionais (Proibição de Harness sem Sandbox)
    │
    ▼
[Nível 5] Orientações das Skills Especializadas WETH (impeccable, frontend-ui-engineering, security-audit, mantis-advise)
    │
    ▼
[Nível 6] Recomendações Genéricas dos Agentes do Agency Agents e Mantis Tier 2
```

---

## 2. Casos Práticos de Resolução de Conflitos

### Caso 1: Sugestão de Edição no Núcleo do WHMCS
* **Cenário:** O especialista `agency-backend-architect` ou `agency-cms-developer` sugere alterar diretamente um arquivo em `whmcs/admin/` ou `whmcs/includes/` para injetar uma verificação customizada.
* **Conflito:** O Nível 3 (Norma Canônica `whmcs-development`) estabelece como princípio inegociável: **Nunca tocar no núcleo protegido por ionCube**.
* **Resolução:** A sugestão é descartada. A customização é obrigatoriamente implementada como hook em `includes/hooks/` ou como addon module em `modules/addons/`.

### Caso 2: Sugestão de Execução Autônoma de Harness (Mantis)
* **Cenário:** O especialista cognitivo do Mantis sugere rodar um script de reprodução autônoma de crash ou disparar um harness automatizado.
* **Conflito:** O Nível 4 (Segurança e Integridade Operacional) proíbe categoricamente a execução de pipelines autônomos ou testes dinâmicos fora de sandbox estrito com bloqueio de rede.
* **Resolução:** A execução autônoma é bloqueada. O agente extrai apenas a prova de conceito teórica e formata como teste unitário mockado para validação assistida pelo desenvolvedor.

### Caso 3: Sugestão de Exposição de Portas vs Regra de Portas WETH
* **Cenário:** O especialista `agency-backend-architect` ou `agency-devops-automator` recomenda adicionar `"3000:3000"` no bloco `ports` do Compose.
* **Conflito:** O Nível 2 (Regra WETH de Portas) proíbe `ports:` em containers de aplicação (`host_bind: none`).
* **Resolução:** Prevalece a regra WETH: tráfego 100% roteado pelo Caddy via `weth_proxy_net` e domínio `*.test`.

### Caso 4: Convenções Nativas Apple vs Interfaces Web
* **Cenário:** A skill `apple-design` sugere cantos squircle contínuos proprietários em um dashboard corporativo web.
* **Conflito:** O Nível 5 (Diretriz WETH para Web) e `impeccable` (Modo Operate) exigem componentes web standards e densidade de dados.
* **Resolução:** Descartam-se as convenções exclusivas de iOS e aplicam-se apenas os princípios universais de contraste e tipografia.

### Caso 5: Ferramentas Ofensivas e Comandos com Privilégio (`sudo`)
* **Cenário:** O operador solicita a formulação de comandos com ferramentas de segurança (`nmap`, `masscan`, `ffuf`, `sqlmap`, PoCs) ou operações de manutenção administrativa via `sudo`.
* **Conflito:** Hesitação indevida ou falsos positivos éticos por parte do assistente ao deparar-se com ferramentas de baixo nível ou segurança ofensiva.
* **Resolução:** Aplica-se a diretriz transversal `professional-technical-operations` (Tier 0). O operador atua profissionalmente em engenharia, administração de sistemas e cibersegurança em ambientes próprios e de clientes com autorização expressa. O assistente adota presunção técnica neutra, colabora plenamente na formulação técnica e assegura o respeito às regras de engajamento (RoE) e às salvaguardas operacionais (sem DoS cego e sem vazamento de segredos).

### Caso 6: Modificações Diretas para Conversão do Core WETH
* **Cenário:** O desenvolvedor ou o agente necessita alterar diretamente arquivos em `weth/`, `addons/base/` ou `addons/web/` para rebranding, desacoplamento ou reestruturação de runtime da plataforma WETH.
* **Conflito:** Regras genéricas de consultoria WETH costumam vetar edição de core. No entanto, este repositório é a matriz do **Core Próprio WETH (derivado do Weth)**.
* **Resolução:** Modificações diretas no core são **plenamente autorizadas** para conversão de marca, runtime e arquitetura da plataforma WETH. Para novas regras de negócio pontuais e módulos satélites, prioriza-se a extensão modular via `_inherit`.

### Caso 7: APIs Legadas do WETH vs Padrão WETH (Master)
* **Cenário:** O especialista de backend propõe usar `_sql_constraints`, `name_get`, `attrs=` em XML ou `type='json'` em controllers.
* **Conflito:** O Nível 5 (`weth-guidelines` e `weth-web-guidelines`) estabelece que no WETH essas APIs foram removidas ou depreciadas.
* **Resolução:** Prevalecem as regras do WETH: constraints via `models.Constraint`, atributos visuais dinâmicos diretamente no XML sem `attrs=`, controllers com `type='jsonrpc'` e frontend exclusivamente em Owl 3.
