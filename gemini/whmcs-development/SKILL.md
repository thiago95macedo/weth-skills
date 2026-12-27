---
name: whmcs-development
description: Use when developing, extending, securing, or auditing WHMCS 9.0.4 / PHP 8.3 integrations, HostWETH platforms, cPanel/WHM bridges, hooks, localAPI calls, or Capsule DBAL queries with ionCube protection. Don't use for non-WHMCS PHP apps, WETH ERP addons, or standalone frontend design.
---

# WHMCS Development, Extension & Security Guidelines

## Visão Geral

Este guia direciona o desenvolvimento, manutenção e evolução segura de todas as integrações, extensões e módulos customizados da WETH para o WHMCS.

O WHMCS de produção (`hostweth.com.br`) opera na versão **9.0.4** sobre **PHP 8.3**, com o núcleo proprietário compilado e protegido pelo **ionCube Loader**.

---

## Princípios Inegociáveis

1. **Nunca tocar no núcleo ionCube:** O código do núcleo é proprietário e criptografado. Todas as customizações devem residir em arquivos de extensão próprios (`includes/hooks/`, `modules/servers/`, `modules/addons/` ou endpoints dedicados em `bridge/`).
2. **Documentação Oficial como Referência Primária:** Consulte as referências oficiais em `references/` e o portal [developers.whmcs.com](https://developers.whmcs.com) antes de arquitetar qualquer funcionalidade.
3. **Verificação de Compatibilidade com WHMCS 9.0.4:** Não assuma que recursos documentados para versões posteriores existem na instalação local sem antes validar.
4. **Preferir Mecanismos Nacionais/Oficiais:**
   * Utilizar `localAPI()` para rotas internas.
   * Utilizar Hooks (`add_hook()`) para eventos do ciclo de vida.
   * Utilizar `WHMCS\Database\Capsule` para acesso ao banco de dados (nunca SQL Helper functions legadas).
5. **Segurança e Auditoria por Padrão:**
   * Qualquer endpoint HTTP deve ter restrição de origem/IP e proteção contra replay (HMAC + Timestamp + Nonce).
   * Validar sempre se o administrador associado está ativo (`tbladmins.disabled = 0`) e possui autorização para a ação.
   * Toda mutação deve ser auditada no log nativo via `logActivity()`.

---

## Estrutura do Projeto Local (`<PROJECT_ROOT>`)

Resolva `<PROJECT_ROOT>` dinamicamente conforme `weth-agent-coordination/references/path-resolution.md` (sem presumir localização fixa):

```
<PROJECT_ROOT>/
├── .agents/
│   └── skills/
│       └── whmcs-development/
│           ├── SKILL.md                  # Este guia operacional
│           └── references/
│               ├── api.md                # Arquitetura de API e localAPI()
│               ├── hooks.md              # Ciclo de vida e registro de hooks
│               ├── modules.md            # Provisioning e Addon Modules
│               ├── database.md           # Capsule DBAL e Eloquent ORM
│               ├── security.md           # Padrões de segurança, RBAC e anti-replay
│               └── compatibility.md      # Matriz de compatibilidade WHMCS 9.0.4 / PHP 8.3
├── bridge/                               # Pontes de integração assistidas
│   └── weth_api_bridge.php               # Ponte de operações estendidas
├── hooks/                                # Hooks personalizados da WETH
├── modules/                              # Módulos customizados (addons / servers)
├── tests/                                # Testes automatizados e de regressão
├── docs/                                 # Documentação de arquitetura e ADRs
└── README.md                             # Guia do repositório
```

---

## Fluxo de Trabalho do Agente

Quando solicitado a implementar uma funcionalidade no WHMCS:

1. **Classificar a Demanda:**
   * É um evento de sistema (fatura paga, cliente cadastrado)? -> Criar **Hook** em `hooks/`.
   * É um novo tipo de serviço com automação externa? -> Criar **Provisioning Module** em `modules/servers/`.
   * É uma ferramenta administrativa ou interface interna? -> Criar **Addon Module** em `modules/addons/`.
   * É uma extensão de API remota para o MCP? -> Atualizar ou proteger o script em `bridge/`.
2. **Consultar o Arquivo de Referência Adequado:**
   * Consulte `references/api.md` para chamadas de API.
   * Consulte `references/hooks.md` para mapeamento de eventos.
   * Consulte `references/database.md` para escrita segura via Capsule.
   * Consulte `references/security.md` para validações de segurança e auditoria.
3. **Desenvolver com Salvaguardas:**
   * Sempre incluir salvaguarda contra acesso direto (`if (!defined('WHMCS')) die();`).
   * Manter tratamento de exceções com blocos `try/catch`.
   * Registrar auditoria em `logActivity()`.
4. **Verificar Antes de Publicar:**
   * Rodar testes unitários/mockados localmente.
   * Validar compatibilidade no ambiente de homologação/produção antes de aplicar.

