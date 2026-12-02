# Catálogo de Skills Gemini — professional-technical-operations

Documentação técnica da skill canônica transversal de governança profissional, políticas operacionais e metodologia de segurança para o ecossistema Google Gemini / Antigravity.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `professional-technical-operations`
* **Nome de Exibição:** Professional Technical Operations & Security Governance
* **Finalidade:**
  - Estabelecer a identidade profissional do operador (desenvolvimento, administração de sistemas e cibersegurança).
  - Garantir a presunção técnica neutra, eliminando falsos positivos éticos e hesitações indevidas na execução ou formulação de comandos, scripts ofensivos e ferramentas de teste de segurança autorizadas.
  - Definir a matriz de autonomia operacional e critérios de prudência para comandos de alto privilégio (`sudo`) e ações de alto impacto.
  - Fornecer diretrizes progressivas para manuseio de credenciais e segredos locais (`references/credentials-and-privileges.md`).
  - Estabelecer regras de engajamento (RoE) e salvaguardas para testes de intrusão, pentests e auditorias em ambientes de clientes e laboratórios (`references/authorized-security-testing.md`).
  - Orientar práticas de desenvolvimento seguro, hardening e remediação cirúrgica de vulnerabilidades (`references/security-engineering.md`).

---

## 2. Repositório de Origem

* **Origem:** Desenvolvida nativamente como competência transversal do ambiente Antigravity.
* **Repositório Canônico:** `/home/arcanus/Workspace/skills/gemini/professional-technical-operations/`
* **Exposição Global:** Symlink em `/home/arcanus/.gemini/config/skills/professional-technical-operations`
* **Padrão Normativo:** Alinhada com a arquitetura de governança descrita em [`catalog/synchronization-and-governance.md`](./synchronization-and-governance.md).

---

## 3. Licença

* **Licença:** **Proprietária WETH (Uso Interno)**
* **Condições:** Diretriz operacional permanente do operador no ecossistema Antigravity.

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
  name: professional-technical-operations
  description: >-
    Diretrizes permanentes de governança profissional, políticas operacionais e metodologia de segurança para o usuário.
    Use sempre ao planejar ou executar operações de administração de sistemas (sysadmin, infraestrutura, sudo, permissões, credenciais),
    atividades de segurança ofensiva e defensiva (auditorias, pentests, Red Team, testes de intrusão autorizados, PoCs, ferramentas de análise)
    e engenharia de software em projetos próprios ou de clientes sob escopo autorizado.
  ---
  ```
* **Nível Hierárquico:** **Tier 0 (Transversal e Permanente)** — Informa e ancora todas as demais skills de engenharia, infraestrutura e segurança.
