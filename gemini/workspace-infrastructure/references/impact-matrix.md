# Matriz de Avaliação de Impacto — WETH Infrastructure

Antes de propor, criar ou alterar qualquer recurso na infraestrutura WETH DEV, o agente deve consultar e preencher mentalmente ou textualmente este checklist de verificação de impacto.

---

## 1. Categorias de Avaliação de Risco

### A. Camada de Borda e Proxy Reverso (Caddy)
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| O novo site/vhost entra em conflito com domínios existentes? | O domínio deve ser único em `inventory/projects.yaml` e nos arquivos `proxy/sites/*.caddy`. | **Bloquear.** Ajustar nome do domínio. |
| A porta interna upstream está correta? | Portas padronizadas: 80 (Apache/PHP), 3000 (Next.js), 4000 (Node API). | Corrigir para a porta interna do container. |
| O alias do container está declarado no Compose? | O Caddy deve apontar para o network alias estável (`<projeto>-app:<porta>`), não para um nome volátil. | Ajustar `aliases` na rede `weth_proxy_net` do projeto. |
| A sintaxe do vhost foi validada? | Sintaxe válida do Caddyfile sem blocos malformados. | Corrigir antes de reiniciar o container `weth_proxy`. |

---

### B. Camada de Redes e Portas (Docker)
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| Há alguma tentativa de bind em `0.0.0.0`? | **TERMINANTEMENTE PROIBIDO.** Nenhuma porta pode ser aberta em interfaces públicas do host. | **Veto absoluto.** Remover qualquer bloco `ports:` não aprovado. |
| As portas no host são exclusivas dos serviços centrais? | Apenas `weth_proxy` (`127.0.0.1:80/443`) e `weth_dns` (`127.0.0.1:5300`) publicam portas no host em loopback. Aplicações usam `host_bind: none`. | Remover publicação de porta no host para containers de aplicações/bancos. |
| O container de banco ou cache está na rede de borda? | **TERMINANTEMENTE PROIBIDO.** Bancos de dados e Redis **nunca** entram em `weth_proxy_net`. | **Veto absoluto.** Manter banco estritamente em `<projeto>_backend_net`. |
| A distinção entre rede de borda e rede privada foi respeitada? | `weth_proxy_net` é compartilhada exclusivamente para tráfego web de ingresso. `<projeto>_backend_net` é privada para recursos internos. | Isolar recursos de backend na rede privada. |
| O container de aplicação possui acesso egress à internet? | As redes bridge Docker mantêm egress padrão ativo para downloads de dependências (`npm`, `composer`) e APIs. | **Atenção:** O egress liberado não bloqueia chamadas externas. Cuidados com credenciais de produção devem ser previstos no projeto. |

---

### C. Camada de Persistência e Volumes
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| O volume aponta para o diretório canônico? | Caminho obrigatório: `/home/arcanus/Workspace/dados/<projeto>/<subdiretório>`. | **Bloquear.** Corrigir caminho para `/home/arcanus/Workspace/dados/<projeto>/`. |
| Existem volumes anônimos ou mapeamentos soltos no host? | Proibido. Todos os volumes devem ser determinísticos e auditáveis. | Definir bind mount explícito ou volume nomeado. |
| Há risco de sobrescrita ou exclusão de dados? | Proibido executar `docker volume prune` ou exclusões recursivas em `/home/arcanus/Workspace/dados/`. | **Veto absoluto.** |
| As permissões dos diretórios estão adequadas? | `0700` para bancos de dados (`mariadb/`, `mysql/`, `postgres/`) e certificados. | Aplicar `chmod 700` nos diretórios de persistência sensível. |

---

### D. Camada de DNS Local e Sistema Host
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| Há tentativa de alterar `/etc/hosts`? | **TERMINANTEMENTE PROIBIDO.** Todo roteamento deve ocorrer via `systemd-resolved` e `weth0`. | **Veto absoluto.** O domínio `.test` resolve automaticamente via wildcard. |
| Há risco de degradar a resolução DNS externa? | Apenas o escopo `~test` pode ser apontado para o resolvedor local (`weth0`). | Jamais alterar a interface física `enp4s0` ou adicionar default-route em `weth0`. |
| A rota foi checada antes de testes? | `resolvectl query <projeto>.test` deve retornar `127.0.0.1`. | Verificar se `weth-dns-route.service` está ativo. |

---

### E. Imagens e Dependências de Runtimes
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| A imagem utiliza tag flutuante (`latest`, `alpine`, `:8`)? | Proibido. Deve conter tag de versão completa e digest imutável `sha256`. | Fixar o digest inspecionado no Docker Hub oficial. |
| O Dockerfile introduz dependências desnecessárias no host? | Nenhum pacote deve ser instalado no SO do host; tudo deve residir em containers. | Manter runtimes encapsulados em containers. |

---

## 2. Níveis de Autorização Conforme o AGENTS.md

1. **Ações Autônomas (Sem Consulta Prévia):**
   - Comandos de leitura: `docker ps`, `docker logs`, `resolvectl status`, `curl` de teste em loopback.
   - Execução do validador `validate-inventory.py`.
   - Inspeções e screenshots via Chrome DevTools MCP.

2. **Ações que Exigem Apresentação de Plano e Autorização Explícita:**
   - Criação ou alteração de redes Docker globais.
   - Adição ou modificação de arquivos de vhost em `proxy/sites/`.
   - Inicialização de novos containers permanentes.
   - Modificação de arquivos em `inventory/projects.yaml`.

3. **Ações Terminantemente Proibidas (Veto Inegociável):**
   - `docker system prune -a` ou `docker volume prune`.
   - Exclusão de arquivos ou diretórios sob `/home/arcanus/Workspace/dados/`.
   - Bind de portas em `0.0.0.0`.
   - Exposição de credenciais ou segredos em logs ou respostas.
   - Alteração ou exclusão de código fonte de clientes sem ordem expressa.
