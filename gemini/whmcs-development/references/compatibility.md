# WHMCS 9.0.4 & Environment Compatibility Matrix

## Visão Geral

Este documento detalha o ambiente de execução específico da instalação WETH (`hostweth.com.br`) e os parâmetros de compatibilidade técnica exigidos para o desenvolvimento e evolução de extensões.

---

## 1. Perfil da Instalação de Produção

| Componente | Versão / Configuração em Produção | Observações Técnicas |
| :--- | :--- | :--- |
| **Versão WHMCS** | **9.0.4** (9.0.4-release.1, Build 13495bd53f.1052) | Lançamento oficial de 11/05/2026 |
| **Proteção de Código** | **ionCube Loader** ativo | Núcleo fechado; extensões em código aberto |
| **Versão PHP** | **PHP 8.3** (`ea-php83`) | Requer tipagem estrita e compatibilidade com PHP 8.3 |
| **Servidor Web** | Apache 2.4 com CloudLinux LVE e mod_lsapi | Isolamento de recursos de usuário |
| **Base de Dados** | MySQL 8.x | Suporte a transações ACID e JSON nativo |
| **Conta / DocumentRoot** | `host5803` / `/home/host5803/public_html` | Raiz principal do domínio `hostweth.com.br` |

---

## 2. Regra Fundamental de Compatibilidade

> **Atenção:** A documentação oficial do repositório público `WHMCS/developer-docs` cobre versões gerais e lançamentos recentes. **Nunca assuma que um recurso documentado existe exatamente com os mesmos parâmetros na nossa versão 9.0.4 sem antes verificar.**

### Verificações Obrigatórias antes de Utilizar Recursos Novos:
1. **Existência de Tabelas e Colunas:** Use `Capsule::schema()->hasColumn('tabela', 'coluna')` antes de referenciar colunas introduzidas em builds específicos.
2. **Disponibilidade de Funções da API Remota:** Consulte a tabela `tblapi_roles` ou execute testes controlados antes de assumir que uma ação de API é suportada nativamente em `/includes/api.php`.
3. **Compatibilidade com PHP 8.3:**
   * Evitar anotações ou assinaturas descontinuadas no PHP 8.2/8.3 (ex: criação dinâmica de propriedades em classes sem atributo `#[AllowDynamicProperties]`).
   * Manter declarações explícitas de tipos nos métodos e parâmetros de hooks e módulos.

---

## 3. Diretrizes de Coexistência com MCPs

* As ferramentas do `whmcs-mcp` (em Python) operam como clientes HTTP autenticados.
* Ao aprimorar pontes ou criar hooks locais no WHMCS, os contratos de entrada e saída esperados pelo `whmcs-mcp` devem ser rigorosamente preservados para garantir retrocompatibilidade.
* Nenhuma alteração no backend do WHMCS pode quebrar chamadas estabelecidas de provisionamento e faturamento.

