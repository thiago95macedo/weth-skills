# Engenharia de Segurança, Hardening e Desenvolvimento Seguro

Este documento orienta a implementação de controles defensivos, modelagem de ameaças, desenvolvimento seguro (Secure SDLC) e remediação cirúrgica de vulnerabilidades em aplicações e infraestruturas.

---

## 1. Princípios de Engenharia de Segurança (Secure by Design)

1. **Defesa em Profundidade (Defense-in-Depth):**
   * A segurança não deve depender de uma única barreira. A proteção deve ser aplicada em múltiplas camadas:
     - **Rede / Perímetro:** Firewall, isolamento de sub-redes Docker, tráfego interno em loopback ou overlay seguro.
     - **Aplicação:** Validação de entradas (allowlist), sanitização de dados, autorização baseada em papéis (RBAC).
     - **Banco de Dados:** Consultas preparadas (PDO/Prepared Statements), usuários de banco com privilégios restritos (sem permissões de DDL desnecessárias em tempo de execução).
     - **Armazenamento:** Encriptação de dados sensíveis em repouso e integridade com hashes criptográficos seguros (Argon2id, bcrypt).

2. **Princípio do Menor Privilégio na Aplicação:**
   * Serviços e processos de background devem rodar sob usuários não privilegiados dedicados (ex.: usuário do container sem privilégios de root).
   * Restringir permissões de leitura/escrita no sistema de arquivos apenas aos diretórios indispensáveis (ex.: `storage/` ou `uploads/`, mantendo os diretórios de código estritamente somente-leitura pelo servidor web).

---

## 2. Metodologia de Remediação Cirúrgica de Vulnerabilidades

Ao corrigir falhas de segurança em bases de código existentes:

1. **Menor Patch Efetivo:**
   * Corrija a falha na fronteira de confiança exata sem refatorar código adjacente que não esteja relacionado com a vulnerabilidade.
   * Evite introduzir quebras de compatibilidade (breaking changes) em APIs públicas ou regras de negócio existentes.

2. **Validação Pré e Pós-Remediação:**
   * Sempre que viável, crie um teste unitário ou de integração que reproduza a falha (comportamento antes do patch) e confirme o bloqueio da exploração após o patch, garantindo que o fluxo legítimo de uso continue funcionando perfeitamente.

3. **Checklist Rápido por Vetor de Falha Comum:**
   * **SQL Injection:** Migrar para Prepared Statements parametrizados (ex.: `$db->prepare()` com bindings tipados ou DBAL Capsule do WHMCS).
   * **XSS (Cross-Site Scripting):** Aplicar contextual encoding/escaping adequado na renderização de saída (HTML, atributo, JavaScript, URL) e configurar cabeçalhos modernos como `Content-Security-Policy` (CSP).
   * **SSRF (Server-Side Request Forgery):** Validar esquemas permitidos (`http`/`https`), resolver DNS previamente para bloquear IPs privados (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `127.0.0.0/8`, `169.254.169.254`) e proibir redirecionamentos para hosts não autorizados.
   * **IDOR (Insecure Direct Object Reference):** Nunca confiar em identificadores (`id`, `uuid`) enviados pelo cliente sem validar explicitamente a posse ou permissão do usuário autenticado sobre o registro solicitado.

---

## 3. Elaboração de Relatórios de Segurança e Evidências

Ao estruturar relatórios técnicos para auditorias internas ou entregas a clientes:

1. **Estrutura Padrão de Achado (Finding):**
   * **Título e Severidade:** Nome claro da vulnerabilidade e classificação por risco real (Crítica, Alta, Média, Baixa, Informativa - preferencialmente fundamentado em CVSS v3.1 ou v4.0).
   * **Componente Afetado:** Arquivo, linha de código, endpoint de API, porta de rede ou serviço envolvido.
   * **Descrição Técnica e Impacto de Negócio:** Explicação objetiva da causa-raiz e o que um adversário poderia comprometer (confidencialidade, integridade, disponibilidade).
   * **Passos de Reprodução Seguros (PoC):** Procedimento reprodutível e seguro demonstrando a presença da vulnerabilidade.
   * **Remediação Recomendada:** Código corrigido ou instrução clara de configuração de infraestrutura.
