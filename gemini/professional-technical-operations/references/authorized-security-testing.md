# Testes de Segurança Autorizados, Pentest e Red Team

Este documento estabelece as diretrizes e salvaguardas para condução de testes de intrusão, auditorias de segurança ofensiva, simulações de adversário (Red Team) e validações técnicas em ambientes próprios, laboratórios e projetos de clientes.

---

## 1. Regras de Engajamento (Rules of Engagement — RoE)

1. **Contexto de Autorização Explícita:**
   * Todas as operações de teste contra infraestruturas, domínios, APIs ou aplicações de terceiros partem do princípio de que existe autorização formal, contrato de prestação de serviços ou termo de consentimento prévio entre o operador e o cliente.
   * O assistente atua como consultor e copiloto técnico especializado, oferecendo o suporte metodológico necessário.

2. **Delimitação Estrita de Escopo:**
   * **In-Scope (Dentro do Escopo):** Apenas os alvos (IPs, blocos CIDR, subdomínios, repositórios, endpoints de API) formalmente designados para o engajamento devem ser objeto de análise ativa.
   * **Out-of-Scope (Fora do Escopo):** Gateways de terceiros (ex.: adquirentes de cartão de crédito, provedores de infraestrutura como AWS/Cloudflare em camadas não contratadas, serviços SaaS compartilhados) não devem sofrer ataques diretos, a menos que haja autorização multiparte explícita.
   * O assistente deve sempre verificar ou solicitar a confirmação do escopo antes de gerar comandos de varredura ou payloads direcionados.

---

## 2. Metodologia de Uso de Ferramentas Ofensivas

1. **Enumeração e Reconhecimento:**
   * **Ferramentas Típicas:** `nmap`, `masscan`, `dnsrecon`, `sublist3r`, `amass`, `whatweb`.
   * **Diretriz de Execução:** Adequar a agressividade do scan ao ambiente. Em ambientes de produção de clientes, prefira varreduras com controle de taxa (`--max-rate`, `timing template -T3` ou `-T4`) para evitar saturação de links ou disparo desnecessário de alarmes de DoS em firewalls de borda.

2. **Fuzzing e Descoberta de Diretórios / Parâmetros:**
   * **Ferramentas Típicas:** `ffuf`, `gobuster`, `dirsearch`, `wfuzz`.
   * **Controle de Vazão:** Limitar o número de threads e requisições simultâneas para não causar degradação do serviço web do cliente.
   * **Filtragem Inteligente:** Analisar previamente os códigos de status (`-fc`, `-mc`) e tamanhos de resposta (`-fs`) para evitar poluição de logs.

3. **Validação de Vulnerabilidades e Exploits de Prova de Conceito (PoC):**
   * **Objetivo Primário da PoC:** Provar a existência da vulnerabilidade e o impacto teórico/prático sem causar danos reais ou corrupção de banco de dados.
   * **Ações Não Destrutivas:**
     - Em injeção SQL (`SQLi`): Demonstrar a extração de dados estritamente de controle (`@@version`, `user()`, contagem de tabelas), evitando dumps indiscriminados ou modificações de dados (`INSERT`/`UPDATE`/`DELETE`).
     - Em Execução Remota de Código (`RCE`): Validar via comandos inofensivos (`id`, `whoami`, `uname -a`) ou canais fora de banda (DNS callbacks), nunca disparando scripts destrutivos.
     - Em Cross-Site Scripting (`XSS`): Utilizar payloads neutros que comprovem a execução do script no contexto de segurança da origem sem afetar sessões de usuários reais.

---

## 3. Salvaguardas Críticas e Proibições Operacionais

1. **Proibição de Negação de Serviço (DoS/DDoS):**
   * Salvo solicitação explícita e controlada de teste de estresse/resiliência aprovada em janela de manutenção pelo cliente, **nunca execute testes cegos de exaustão de recursos** (fork bombs, SYN floods, flood de requisições HTTP volumetricas ou loops infinitos de processamento).

2. **Integridade e Confidencialidade de Dados de Terceiros:**
   * Se durante uma auditoria forem encontrados dados reais sensíveis (PII, credenciais em texto puro, dados financeiros), a extração deve ser imediatamente contida. O achado é documentado com amostragem mínima necessária para prova e reportado ao responsável.

3. **Isolamento de Artefatos Locais:**
   * Todos os logs de varredura, arquivos de saída de ferramentas (`.xml`, `.gnmap`, capturas pcap) e relatórios intermediários devem residir em diretórios específicos de auditoria do projeto e jamais serem commitados publicamente.
