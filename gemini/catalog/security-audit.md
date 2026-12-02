# Catálogo de Skills Gemini — security-audit

Documentação técnica da skill de auditoria de segurança e análise defensiva da Cloudflare para o ecossistema Google Gemini / Antigravity no ambiente WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `security-audit`
* **Nome de Exibição:** Cloudflare Security Audit & Vulnerability Review
* **Finalidade:**
  - Análise rigorosa e defensiva de vulnerabilidades em bases de código, APIs e microsserviços.
  - Mapeamento e validação de limites de confiança (*trust boundaries*).
  - Verificação de controle de acesso, autorização e autenticação.
  - Isolamento de dados, ciclo de vida de credenciais e segurança de segredos.
  - Auditoria de segurança de APIs REST/GraphQL/RPC e aplicações web.
  - Validação estrita de evidências baseada em código e reproduções controladas (rejeição de suposições sem comprovação factual).

---

## 2. Repositório de Origem

* **URL Canônica:** `https://github.com/cloudflare/security-audit-skill`
* **Autor / Organização:** Cloudflare
* **Abordagem Técnica:** Metodologia *source-first* defensiva, com foco em impacto real e correção com o menor delta efetivo.

---

## 3. Licença

* **Licença Oficial:** **BSD 3-Clause License**
* **Arquivo de Licença:** Preservado na íntegra no diretório canônico da skill (`LICENSE`). Permite uso, modificação e distribuição de código e binários em conformidade com as condições BSD 3-Clause.

---

## 4. Versão ou Commit Utilizado

* **Commit Hash:** `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8`
* **Data do Commit:** `Mon Sep 14 20:28:54 2026 +0100`
* **Mensagem:** `Clarify guidance and full audit modes`
* **Ramo:** `main`

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível (Nativo)**
* **Mecanismo de Ativação:** Reconhecimento pelo Antigravity via YAML frontmatter padronizado:
  ```yaml
  ---
  name: security-audit
  description: Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, focused reviews, vulnerability research, security audits, or pen tests. Run the complete workflow only for explicit codebase audit or pen-test requests, full/comprehensive/end-to-end reviews, or requested report artifacts.
  ---
  ```
* **Separação de Modos de Operação (Regra Mandatória WETH):**
  1. **Modo de Orientação (*Guidance Mode* — Ativo):** Utilizado para responder dúvidas pontuais de segurança, revisar trechos de código em edição, triar achados de scanners e sugerir boas práticas de autorização e sanitização. Não gera artefatos de relatório e não requer sandbox isolado.
  2. **Modo de Auditoria Completa (*Full Audit Mode* — Condicional):** Executa as seis fases completas (reconhecimento, caça, validação, relatório estruturado). **Só pode ser acionado quando todos os requisitos de isolamento seguro da seção 12 forem comprovadamente atendidos no host.**

---

## 6. Estrutura de Arquivos

A skill reside canonicamente em `/home/arcanus/Workspace/skills/gemini/security-audit/`:

```text
skills/gemini/security-audit/
├── SKILL.md                           # Ponto de entrada canônico e definição do fluxo
├── LICENSE                            # Licença BSD 3-Clause
├── README.upstream.md                 # Documentação original da Cloudflare
├── AI-AND-LLM.md                      # Diretrizes de segurança para integrações de IA e LLMs
├── ATTACK-CLASSES.md                  # Taxonomia e classes de ataques comuns
├── CLIENT-SIDE.md                     # Vetores de ataque no cliente web (XSS, CSRF, DOM clobbering)
├── CLOUD-AND-DEPLOYMENT.md            # Segurança em nuvem e infraestrutura
├── DATA-ISOLATION-AND-LIFECYCLE.md    # Proteção de dados sensíveis e tenancy
├── DESKTOP-MOBILE-AND-LOCAL-IPC.md    # Segurança de IPC, desktop e mobile
├── HUNTING.md                         # Técnicas sistemáticas de caça a vulnerabilidades
├── MEMORY-SAFETY-AND-BINARY.md        # Segurança de memória e baixo nível
├── PROTOCOLS-RPC-AND-MESSAGING.md     # Protocolos de mensageria e RPC
├── RECONNAISSANCE.md                  # Metodologia de reconhecimento de superfície de ataque
├── RESOURCE-EXHAUSTION-AND-AVAILABILITY.md # Mitigação de DoS e exaustão de recursos
├── SUPPLY-CHAIN-AND-RELEASE.md        # Cadeia de suprimentos e dependências
├── VALIDATION-AND-REPORTING.md        # Formatação de achados e validação formal
├── WEB-PROTOCOL-AND-AUTH.md           # Segurança HTTP, TLS, cookies e tokens de sessão
├── report-schema.json                 # JSON Schema para relatórios estruturados
├── validate-coverage-ledger.cjs       # Validador de cobertura de auditoria (Node.js)
├── validate-coverage-ledger.test.cjs  # Testes do validador de cobertura
├── validate-findings.cjs              # Validador de esquemas de achados (Node.js)
└── validate-findings.test.cjs         # Testes do validador de achados
```

---

## 7. Dependências

* **Modo de Orientação (Guidance Mode):** Zero dependências. Leitura direta de Markdown pelo Antigravity.
* **Validação de Relatórios em Modo Completo:** Node.js runtime para execução dos scripts `validate-findings.cjs` e `validate-coverage-ledger.cjs`.

---

## 8. Como Baixar (Procedimento Reproduzível)

```bash
# 1. Clonar repositório temporariamente
git clone https://github.com/cloudflare/security-audit-skill /tmp/security-audit-skill
cd /tmp/security-audit-skill
git checkout c1c8a8c1471069fb0e188eeaff69b8e8db6564a8

# 2. Criar diretório canônico da skill
mkdir -p /home/arcanus/Workspace/skills/gemini/security-audit

# 3. Copiar a pasta da skill e licenças preservando arquivos auxiliares
cp -a skills/security-audit/* /home/arcanus/Workspace/skills/gemini/security-audit/
cp -a LICENSE /home/arcanus/Workspace/skills/gemini/security-audit/
cp -a README.md /home/arcanus/Workspace/skills/gemini/security-audit/README.upstream.md

# 4. Limpar temporário
rm -rf /tmp/security-audit-skill
```

---

## 9. Como Instalar ou Disponibilizar ao Antigravity

Disponibilizada via link simbólico no diretório descoberto pelo Antigravity:

```bash
ln -s /home/arcanus/Workspace/skills/gemini/security-audit /home/arcanus/Workspace/.agents/skills/security-audit
```

---

## 10. Como Utilizar (Exemplos de Solicitações)

### Exemplo 1: Orientação em Rota de API e Autenticação (Guidance Mode)
> *"Revise a rota de validação de token em `src/api/auth.ts`. Quais são as boas práticas recomendadas pela skill security-audit para prevenir timing attacks na comparação de hashes?"*

### Exemplo 2: Análise de Limite de Confiança e Permissões
> *"Em nossa arquitetura multi-tenant, como garantir que uma requisição com permissão de operador de suporte não consiga acessar chaves de API de outro cliente? Consulte `DATA-ISOLATION-AND-LIFECYCLE.md` da skill security-audit."*

### Exemplo 3: Avaliação de Headers de Segurança e Cookies
> *"Verifique a configuração de cookies de sessão no Caddy e no Express contra as diretrizes de `WEB-PROTOCOL-AND-AUTH.md` da security-audit (SameSite, HttpOnly, Secure, prefixos __Host-)."*

---

## 11. Como Atualizar

1. Monitorar o repositório oficial da Cloudflare (`https://github.com/cloudflare/security-audit-skill`).
2. Clonar nova tag/commit em `/tmp/` e comparar eventuais alterações nas taxonomias ou nos scripts CJS.
3. Copiar os novos arquivos para `skills/gemini/security-audit/`.
4. Atualizar o commit registrado neste catálogo e no `README.md`.

---

## 12. Limitações e Cuidados de Segurança (Regras Obrigatórias WETH)

> [!CAUTION]
> **Condições Estritas para Execução de Auditoria Completa (*Full Audit Mode*):**
> 1. Uma auditoria de segurança completa **NUNCA** deve ser executada sem solicitação expressa do operador humano.
> 2. **Isolamento de Execução Obrigatório:** O modo completo exige execução de código em sandbox imposto pelo sistema operacional contendo:
>    - Ausência de rede externa (rede de saída bloqueada, permitindo apenas loopback namespace se estritamente necessário);
>    - Ambiente limpo com allowlist restrita de variáveis;
>    - Sistema de arquivos do alvo montado estritamente como *read-only*;
>    - Escrita limitada exclusivamente a diretório efêmero temporário (`scratch/`);
>    - Limites estritos de CPU, memória, tempo de execução e tamanho de arquivos.
> 3. **Proibição de Falso Positivo de Auditoria:** Se o ambiente local não puder garantir todos os controles de isolamento acima, o agente está **formalmente proibido de declarar a conclusão de uma auditoria completa**. Ele deve operar exclusivamente no modo de orientação (*Guidance Mode*) e apontar os pontos que necessitam validação assistida.
> 4. **Nenhuma auditoria foi realizada durante esta etapa de catálogo e instalação.**
