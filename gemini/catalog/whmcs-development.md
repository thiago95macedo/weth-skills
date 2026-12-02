# Catálogo de Skills Gemini — whmcs-development

Documentação técnica da skill canônica de desenvolvimento, extensão e segurança do WHMCS para o ecossistema Google Gemini / Antigravity no ambiente WETH.

---

## 1. Nome e Finalidade

* **Identificador da Skill:** `whmcs-development`
* **Nome de Exibição:** WHMCS Development, Extension & Security Guidelines
* **Finalidade:**
  - Desenvolvimento, manutenção e evolução de módulos de provisionamento (*server modules*), gateways de pagamento e módulos complementares (*addon modules*) para o WHMCS.
  - Implementação de ganchos de ciclo de vida (*hooks*) de automação para eventos de faturamento, tickets e clientes.
  - Criação de integrações e clientes de API consumindo `localAPI()` e rotas externas.
  - Governança rigorosa de banco de dados utilizando `WHMCS\Database\Capsule` (Eloquent ORM) em conformidade com o schema oficial.
  - Segurança de extensões: prevenção de replay attacks (HMAC + Timestamp + Nonce), controle de acesso RBAC e auditoria via `logActivity()`.

---

## 2. Repositório de Origem

* **Origem:** Desenvolvida nativamente pela equipe WETH durante a arquitetura da plataforma HostWETH e servidores MCP.
* **Repositório Canônico:** `/home/arcanus/Workspace/skills/gemini/whmcs-development/`
* **Versão de Produção Alvo:** WHMCS **9.0.4** sobre **PHP 8.3** com ionCube Loader.

---

## 3. Licença

* **Licença Oficial:** **Proprietária WETH (Uso Interno)**
* **Condições:** Restrita ao ecossistema HostWETH / WETH. É proibida a redistribuição ou publicação externa de código derivado do núcleo WHMCS.

---

## 4. Versão ou Commit Utilizado

* **Versão:** `1.0.0`
* **Data de Criação:** `08 de Novembro de 2026`
* **Rastreabilidade:** Promovida a partir de `/home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/whmcs-development/`.

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Totalmente Compatível (Nativa)**
* **Mecanismo de Ativação:** Reconhecimento pelo Antigravity via YAML frontmatter padronizado:
  ```yaml
  ---
  name: whmcs-development
  description: Use when developing, extending, securing, or auditing WHMCS integrations, hooks, addon modules, provisioning modules, API clients, or bridges for the WETH platform.
  ---
  ```

---

## 6. Estrutura de Arquivos

A skill canônica reside em `/home/arcanus/Workspace/skills/gemini/whmcs-development/`:

```text
skills/gemini/whmcs-development/
├── SKILL.md                           # Ponto de entrada canônico com diretrizes e princípios
└── references/
    ├── api.md                         # Arquitetura de API e padrões de localAPI()
    ├── compatibility.md               # Matriz de compatibilidade WHMCS 9.0.4 / PHP 8.3
    ├── database.md                    # Capsule DBAL e Eloquent ORM (regras de consulta)
    ├── hooks.md                       # Ciclo de vida e registro de hooks com add_hook()
    ├── modules.md                     # Guia de desenvolvimento de Addons e Server Modules
    └── security.md                    # Padrões de segurança, RBAC, anti-replay e auditoria
```

---

## 7. Dependências

* **Ambiente de Execução:** Container PHP 8.3 com extensão `ionCube Loader` e extensão PDO MySQL ativa.
* **Servidores MCP Complementares:** `whmcs`, `whm` e `cpanel` (em `/home/arcanus/Workspace/mcp-server/`).

---

## 8. Como Baixar ou Reproduzir

Sendo uma skill nativa WETH, sua fonte canônica é mantida centralmente no Workspace. Para reproduzir em nova estação:

```bash
mkdir -p /home/arcanus/Workspace/skills/gemini/whmcs-development/references
# Copiar arquivos SKILL.md e references/*.md a partir do backup canônico
```

---

## 9. Como Instalar ou Disponibilizar ao Antigravity

A skill é disponibilizada via link simbólico no diretório central de skills do Workspace e nos subprojetos que a consomem:

```bash
# Na raiz do Workspace:
ln -s /home/arcanus/Workspace/skills/gemini/whmcs-development /home/arcanus/Workspace/.agents/skills/whmcs-development

# No subprojeto WHMCS:
ln -s /home/arcanus/Workspace/skills/gemini/whmcs-development /home/arcanus/Workspace/clientes/hostweth/whmcs/.agents/skills/whmcs-development

# No subprojeto MCP Server:
ln -s /home/arcanus/Workspace/skills/gemini/whmcs-development /home/arcanus/Workspace/mcp-server/.agents/skills/whmcs-development
```

---

## 10. Como Utilizar (Exemplos de Solicitações)

### Exemplo 1: Criação de Hook de Faturamento
> *"Crie um hook em `includes/hooks/invoice_paid.php` que notifique a API do portal quando uma fatura for liquidada, respeitando os padrões de Capsule DBAL e auditoria via logActivity() da skill whmcs-development."*

### Exemplo 2: Módulo Addon com localAPI
> *"Desenvolva a estrutura de um addon module para sincronização de DNS no WHMCS 9.0.4, consumindo a localAPI() para obter dados do cliente sem alterar o núcleo criptografado."*

---

## 11. Como Atualizar

1. Ao atualizar o WHMCS de produção para uma versão futura (ex.: WHMCS 9.1+), verificar a matriz de breaking changes em [developers.whmcs.com](https://developers.whmcs.com).
2. Atualizar o documento `references/compatibility.md` com as novas funções ou depreciações.
3. Manter a integridade de `references/api.md` e `references/database.md`.

---

## 12. Limitações e Regras Inegociáveis de Segurança

> [!IMPORTANT]
> **Princípios Inegociáveis WETH para WHMCS:**
> 1. **Nunca Tocar no Núcleo ionCube:** O código central do WHMCS é criptografado e proprietário. Toda customização deve residir exclusivamente em `includes/hooks/`, `modules/addons/`, `modules/servers/` ou endpoints dedicados em `bridge/`.
> 2. **Proibição de SQL Helpers Legados:** É terminantemente proibido utilizar funções legadas como `select_query()` ou `update_query()`. Usar exclusivamente `WHMCS\Database\Capsule`.
> 3. **Auditoria Obrigatória:** Todas as mutações e transações financeiras devem registrar eventos de auditoria com `logActivity()`.
