# WHMCS Security, Authorization & Hardening Standards

## Visão Geral

Este documento estabelece as regras de governança e segurança obrigatórias para qualquer código PHP personalizado da WETH operando junto ao WHMCS (pontes, hooks, módulos e scripts auxiliares).

---

## 1. Princípios de Proteção de Endpoints

### 1.1. Restrição de Origem e Filtragem de Rede
* **Nenhum endpoint administrativo deve ficar irrestrito na internet pública.**
* Qualquer script auxiliar acessível via HTTP (como `weth_api_bridge.php`) deve implementar validação rigorosa de IP:
  * Restrição em nível de aplicação (verificação de `$_SERVER['REMOTE_ADDR']` contra uma allowlist estrita).
  * Ou restrição no servidor web Apache via `.htaccess` (`Require ip <IP_AUTORIZADO>`).

### 1.2. Não Exposição de Metadados Internos
* Respostas de API e endpoints **não devem retornar** detalhes sensíveis da topologia de infraestrutura:
  * Endereços IP internos ou de servidores WHM (`tblservers.ipaddress`).
  * Hostnames de nós de backend.
  * Estruturas completas de banco de dados ou dumps de configuração.

---

## 2. Autenticação e Controle de Acesso Baseado em Papéis (RBAC)

A mera validação de hash bcrypt contra uma chave estática **NÃO** constitui autorização suficiente.

### Regras Obrigatórias de Validação:
1. **Verificação de Administrador Ativo:**
   * O identificador (`identifier`) em `tbldeviceauth` deve ser cruzado com o registro do administrador em `tbladmins`.
   * Deve-se confirmar se o administrador existe e se não está suspenso/inativo (`tbladmins.disabled = 0`).
2. **Autorização Específica por Operação:**
   * Operações de alteração de catálogo (`UpdateProduct`) exigem que o administrador possua a permissão explícita correspondente (ex: permissão de gerenciamento de produtos ou papel de API correspondente).
   * Operações destrutivas (`DeleteProduct`) devem exigir token de autorização específica em duas etapas e nunca permitir exclusão cega de itens essenciais (`pid = 1`).

---

## 3. Proteção Contra Ataques de Replay

Requisições administrativas não devem trafegar credenciais estáticas de forma reutilizável.

### Padrão de Assinatura Criptográfica WETH:
1. **Timestamp:** O cliente deve enviar `timestamp` da requisição em UTC. Requisições com desvio temporal superior a 60 segundos devem ser rejeitadas (`http_response_code(400)`).
2. **Nonce Único:** Cada requisição deve conter um `nonce` aleatório. O servidor deve verificar se o nonce já foi utilizado no intervalo de validade para impedir replay.
3. **Assinatura HMAC-SHA256:**
   * O cliente assina a concatenação de `timestamp + nonce + action + payload` utilizando o segredo compartilhado como chave HMAC.
   * O servidor calcula a assinatura esperada com `hash_hmac('sha256', ..., $secret)` e compara utilizando `hash_equals()`.

---

## 4. Auditoria Nativa e Rastreabilidade

Todas as operações — sejam elas concluídas com sucesso ou tentativas de acesso negadas — **devem ser registradas no log nativo do WHMCS**:

```php
// Registro de operação com sucesso
logActivity("WETH Bridge: Produto ID {$pid} atualizado com sucesso pelo operador {$adminUser}.", 0);

// Registro de falha ou tentativa não autorizada
logActivity("WETH Bridge ALERTA: Tentativa não autorizada na ação '{$action}' a partir do IP {$clientIp}.", 0);
```

As entradas gravadas via `logActivity()` tornam-se imediatamente auditáveis no painel administrativo do WHMCS (*Billing & System Logs > System Activity Log*).

---

## 5. Fronteira do Núcleo ionCube

* O código do núcleo do WHMCS é binário criptografado com ionCube e propriedade intelectual restrita por EULA.
* **Nunca tentar descompilar, injetar código no runtime do ionCube ou quebrar validações de licença.**
* Todo desenvolvimento deve operar estritamente dentro das interfaces públicas documentadas (Hooks, Addon Modules, Server Modules, Capsule ORM e `localAPI`).

