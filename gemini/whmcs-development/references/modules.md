# WHMCS Modules Architecture & Implementation

## Visão Geral

O ecossistema modular do WHMCS divide-se em quatro categorias fundamentais:

1. **Provisioning Modules (Server Modules)**: Comunicação com servidores e painéis de controle (ex: cPanel/WHM, Plesk, SolusVM).
2. **Addon Modules**: Módulos administrativos e portais internos para ferramentas customizadas da WETH.
3. **Payment Gateways**: Gateways de pagamento bancário, PIX e cartão.
4. **Domain Registrars**: Integração com registros de domínio (Registro.br, eNom, ResellerClub).

---

## 1. Provisioning Modules (`/modules/servers/`)

Localizados em `/modules/servers/<nome_modulo>/<nome_modulo>.php`.

### Funções Obrigatórias do Ciclo de Vida

Todo módulo de provisionamento deve implementar as 7 funções principais:

```php
<?php

if (!defined('WHMCS')) {
    die('This file cannot be accessed directly');
}

function seumodulo_MetaData() {
    return [
        'DisplayName' => 'WETH Custom Provisioning',
        'APIVersion' => '1.1',
        'RequiresServer' => true,
    ];
}

function seumodulo_ConfigOptions() {
    return [
        'package_name' => [
            'FriendlyName' => 'Pacote WHM',
            'Type' => 'text',
            'Size' => '32',
            'Description' => 'Ex: host5803_weth_start',
        ],
    ];
}

function seumodulo_CreateAccount(array $params) {
    try {
        // Invoca API do painel remoto
        // Sucesso deve retornar estritamente a string "success"
        return 'success';
    } catch (\Exception $e) {
        return $e->getMessage();
    }
}

function seumodulo_SuspendAccount(array $params) {
    // Retorna "success" ou mensagem de erro
    return 'success';
}

function seumodulo_UnsuspendAccount(array $params) {
    return 'success';
}

function seumodulo_TerminateAccount(array $params) {
    return 'success';
}

function seumodulo_ChangePassword(array $params) {
    return 'success';
}

function seumodulo_ChangePackage(array $params) {
    return 'success';
}
```

### Regras Críticas de Retorno
* **Sucesso Obrigatório:** A função DEVE retornar exatamente a string literal `"success"`.
* **Falha:** Qualquer retorno diferente de `"success"` é tratado pelo WHMCS como falha e exibido como mensagem de erro para o operador no painel administrativo.
* **Logging:** Utilizar obrigatoriamente `logModuleCall('nomemodulo', 'CreateAccount', $requestData, $responseData, $processedData, $replaceVars)` para auditoria de chamadas de rede externas.

---

## 2. Addon Modules (`/modules/addons/`)

Localizados em `/modules/addons/<nome_addon>/<nome_addon>.php`. Ideal para criar ferramentas administrativas proprietárias, painéis de auditoria e rotas seguras dentro do painel do WHMCS.

### Estrutura Padrão

```php
<?php

if (!defined('WHMCS')) {
    die('This file cannot be accessed directly');
}

function weth_admin_tools_config() {
    return [
        'name' => 'WETH Admin Tools',
        'description' => 'Ferramentas de governança e catálogo WETH',
        'version' => '1.0.0',
        'author' => 'WETH Tecnologia',
        'fields' => [
            'api_token' => [
                'FriendlyName' => 'Token Secreto',
                'Type' => 'password',
                'Size' => '40',
            ],
        ],
    ];
}

function weth_admin_tools_activate() {
    return ['status' => 'success', 'description' => 'Módulo ativado com sucesso.'];
}

function weth_admin_tools_deactivate() {
    return ['status' => 'success', 'description' => 'Módulo desativado com sucesso.'];
}

function weth_admin_tools_output($vars) {
    // Renderiza a interface interna no painel administrativo
    echo '<h2>Painel Administrativo WETH</h2>';
}
```

---

## 3. Padrão de Integração WETH

* Para operações comerciais cPanel, o WHMCS utiliza nativamente o módulo oficial `/modules/servers/cpanel/cpanel.php`.
* A ponte `weth_api_bridge.php` preenche lacunas da API de catálogo sem substituir ou alterar o módulo de provisionamento cPanel nativo.

