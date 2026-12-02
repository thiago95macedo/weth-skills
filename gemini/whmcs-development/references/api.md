# WHMCS API & Authentication Architecture

## Visão Geral

O WHMCS disponibiliza duas modalidades primárias de interface de programação:

1. **Remote API (`/includes/api.php`)**: Endpoint HTTP público para automações externas e integrações remotas (utilizado pelo `whmcs-mcp`).
2. **Internal API (`localAPI()`)**: Função nativa PHP para chamadas internas executadas dentro do runtime do WHMCS (hooks, módulos de provisionamento, scripts administrativos).

---

## 1. Remote API (`/includes/api.php`)

### Métodos de Autenticação

A partir do WHMCS 7.2+, a autenticação oficial é realizada via **API Credentials** geradas no painel administrativo (*Setup > Staff Management > API Credentials*):

* **`identifier`**: Chave pública identificadora da credencial (32 caracteres alfanuméricos).
* **`secret`**: Chave secreta de autenticação (armazenada com hash bcrypt na tabela `tbldeviceauth`).
* **`action`**: Nome da ação a ser executada (ex: `GetProducts`, `AddProduct`, `GetClientsDetails`).
* **`responsetype`**: Formato de retorno (`json` ou `xml`). Recomendado: `json`.

```php
// Exemplo de chamada remota via cURL
$postfields = [
    'identifier' => $apiIdentifier,
    'secret' => $apiSecret,
    'action' => 'GetProducts',
    'responsetype' => 'json',
    'gid' => 1,
];
```

### Controle de Acesso e Permissões (RBAC)

No WHMCS 9.0.4:
* As credenciais de API são associadas a um administrador e a um conjunto de papéis de API (`tblapi_roles`).
* O WHMCS valida se a ação solicitada (`action`) está habilitada para o papel da credencial.
* O IP de origem da requisição precisa estar autorizado na lista branca de IPs da API (*API IP Access Restriction* em *Setup > General Settings > Security*).

---

## 2. Internal API (`localAPI()`)

Quando o código PHP é executado dentro do próprio runtime do WHMCS (ex: hooks em `includes/hooks/`, módulos em `modules/` ou scripts com `require 'init.php'`), deve-se preferir a função `localAPI()`:

```php
require_once 'init.php';

$command = 'GetProducts';
$values = [
    'pid' => 1,
];
$adminUser = 'admin_username'; // Usuário administrador que assina a operação

$results = localAPI($command, $values, $adminUser);

if ($results['result'] === 'success') {
    // Processa retorno
} else {
    // Trata erro: $results['message']
}
```

### Vantagens do `localAPI()`
* Não realiza requisições HTTP adicionais (elimina latência e overhead de rede).
* Registra automaticamente no log de atividades (`tblactivitylog`) sob o usuário administrativo informado.
* Valida nativamente as permissões do administrador sem expor segredos de API na rede.

---

## 3. Limitações Conhecidas do Catálogo de APIs (WHMCS 9.0.4)

* **Ações Nativas Suportadas:** `AddProduct`, `GetProducts`, `AddOrder`, `AcceptOrder`, `CreateInvoice`, `GetClientsProducts`, `ModuleCreate`, `ModuleSuspend`, etc.
* **Ações Ausentes no Núcleo Remoto:** O WHMCS 9.0.4 **não possui** a rota remota `UpdateProduct` ou `DeleteProduct` em sua tabela nativa de permissões de API (`tblapi_roles`).
* **Padrão WETH para Extensões Não Nativas:**
  * Para atualizações avançadas de catálogo, utilizar extensões oficiais (Addon Module com controllers protegidos ou Hooks dedicados).
  * Pontes auxiliares devem implementar obrigatoriamente autenticação HMAC com anti-replay, validação estrita de administrador ativo e trilha de auditoria via `logActivity()`.

