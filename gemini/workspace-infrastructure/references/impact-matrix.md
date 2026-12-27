# Matriz de Avaliação de Impacto — WETH Infrastructure

Antes de propor, criar ou alterar qualquer recurso na infraestrutura WETH (Dokploy, Traefik, DNS, PostgreSQL compartilhado), preencha este checklist de verificação de impacto.

---

## 1. Categorias de Avaliação de Risco

### A. Camada de Borda e Proxy Reverso (Traefik / Dokploy)
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| O domínio segue o padrão oficial? | `.infra` (serviços compartilhados), `.dev` (desenvolvimento/homologação), `.prod` (produção). | **Bloquear.** Ajustar para o padrão oficial (ou justificar exceção). |
| O domínio entra em conflito com rotas existentes? | Único em `/etc/dokploy/traefik/dynamic/*.yml` e nas labels Traefik. | **Bloquear.** Ajustar nome do domínio. |
| O alias do container está declarado na `dokploy-network`? | Traefik deve apontar para alias único e estável (ex.: `<projeto>-dev-api:<porta>`), nunca para nome genérico (`connect-api`). | Ajustar `aliases` na rede `dokploy-network`. |
| Há tentativa de reintroduzir o Caddy (`weth_proxy`) ou outro proxy? | Caddy (`weth_proxy`) foi substituído pelo `dokploy-traefik` (único nas portas `80/443` em IPv4/IPv6). Sem containers, imagens ou volumes `caddy`/`weth_proxy` no inventário atual. Não reintroduzir proxy concorrente sem decisão arquitetural explícita. | **Bloquear.** Não disputar portas `80/443`. |

---

### B. Camada de Redes e Portas (Docker)
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| Bancos de dados entram na `dokploy-network`? | **TERMINANTEMENTE PROIBIDO.** `dev-postgres` e `prod-postgres` operam exclusivamente em `dev_postgres_net` e `prod_postgres_net`. | **Veto absoluto.** Remover da rede de borda. |
| Há publicação desnecessária de portas no host? | Apenas `dokploy-traefik` (`80/443`), `dokploy` (`3000`) e `weth_dns` (`127.0.0.1:5300`) precisam expor portas. Novos apps/bancos devem usar `dokploy-network` / `*_postgres_net`. | Remover `ports:` desnecessários. |
| A separação entre `DEV` e `PROD` foi respeitada? | Apps `DEV` nunca conectam em `prod_postgres_net`; apps `PROD` nunca conectam em `dev_postgres_net`. | **Veto absoluto.** Corrigir rede. |

---

### C. Camada de Bancos Compartilhados e Persistência
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| O projeto está tentando criar um Postgres próprio sem justificativa? | Deve reutilizar `dev-postgres` (DEV) e `prod-postgres` (PROD) com database + role isolados. Exceção exige justificativa técnica (LGPD, versão, alta carga). | Usar `create-project-db.sh` no Postgres compartilhado. |
| Há risco de tocar em `dokploy-postgres`? | Exclusivo do núcleo do Dokploy. Nunca compartilhar com apps nem editar via SQL direto. | **Veto absoluto.** |
| Há risco de perda de dados? | Proibido `docker volume prune`, `docker system prune -a`, ou `docker compose down -v` em ambientes com dados. Para desligar `DEV`, usar `docker compose stop`. | **Veto absoluto.** |
| Os segredos e `.env` estão protegidos? | Permissão `0600`, fora do Git, nunca exibidos em logs/respostas. | Aplicar `chmod 600` e mascarar saídas. |

---

### D. Camada de DNS Local, TLS e Host
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| Há tentativa de editar `/etc/hosts`? | **TERMINANTEMENTE PROIBIDO.** Todo roteamento usa `weth_dns` (`dnsmasq`) + `weth0` (`systemd-resolved`). | **Veto absoluto.** |
| O escopo do `weth0` preserva a resolução externa? | Apenas `~infra ~dev ~prod` apontam para `127.0.0.1:5300` em `weth0`, com `default-route no`. | Jamais alterar interface física ou default-route. |
| Os certificados usam a CA local correta? | Certificado SAN emitido pela `WETH Infra Local Root CA` cobrindo `*.infra`, `*.dev` e `*.prod`. Não assumir Let's Encrypt público para TLDs internos. | Usar `/etc/dokploy/traefik/dynamic/weth-tls.yml`. |

---

### E. Dokploy (Organizações e API Keys)
| Pergunta de Verificação | Critério de Aceitação | Ação se Violado |
| :--- | :--- | :--- |
| O recurso está na Organização correta? | `INFRA` (compartilhados), `WETH` (apps internos), `<Cliente>` (clientes). | Mover/recriar na org correta usando a chave de escopo certo. |
| A API Key tem o escopo correto? | Chaves em `.secrets/dokploy.txt` (`DOKPLOY_API_KEY_WETH`, `DOKPLOY_API_KEY_INFRA`) são por Organização. Validar sempre o `organizationId` retornado pela API. | Gerar/selecionar a chave da organização alvo. |
| Há risco de `Deploy` acidental sobre PROD rodando externamente? | Não disparar `compose.deploy` em serviços legados/externos antes de migrar `.env`, redes e volumes para o Dokploy. | Manter apenas registrado até migração controlada. |

---

## 2. Níveis de Autorização

1. **Autônomo (sem consulta prévia):** `docker ps`, `docker stats`, `docker logs`, `resolvectl`, `curl` de validação, consultas `GET` na API do Dokploy.
2. **Exige aprovação explícita (Gate 4):** alterações em `PROD`, `prod-postgres`, `weth-stone-bridge`, rotas Traefik/DNS, redes Docker globais, instalação/remoção de serviços permanentes, alterações em `~/.gemini/config/`.
3. **Veto inegociável:** `docker system prune -a`, `docker volume prune`, `down -v` em bancos com dados, SQL direto em `dokploy-postgres`, exposição de segredos em logs/respostas.
