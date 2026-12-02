# WHMCS Hooks Architecture & Best Practices

## Visão Geral

Os **Hooks** representam o mecanismo primário e recomendado pela WHMCS para interceptar eventos do ciclo de vida da aplicação e estender funcionalidades sem modificar o núcleo codificado com ionCube.

---

## 1. Localização e Estrutura dos Arquivos

Os arquivos de hook devem residir exclusivamente em:
* `/includes/hooks/` (ex: `/includes/hooks/weth_custom_hooks.php`).
* Ou em subdiretórios de módulos (`modules/addons/<modulo>/hooks.php`).

### Regras de Nomenclatura e Execução
* O arquivo deve ter extensão `.php`.
* Para desativar temporariamente um arquivo de hook sem excluí-lo, utilize o prefixo underscore: `_desativado.php`.
* Todo arquivo de hook **deve** iniciar com salvaguarda contra acesso HTTP direto:
  ```php
  <?php
  if (!defined('WHMCS')) {
      die('This file cannot be accessed directly');
  }
  ```

---

## 2. Registro de Hooks com `add_hook`

A assinatura padrão da função oficial de registro é:

```php
add_hook(string $hookPoint, int $priority, string|callable $functionName);
```

* **`$hookPoint`**: Ponto de interceptação do evento no WHMCS (ex: `AfterModuleCreate`, `InvoicePaid`, `ClientAdd`).
* **`$priority`**: Inteiro definindo a ordem de execução. Menores números executam primeiro (padrão: 1 a 100; padrão recomendado: 10).
* **`$functionName`**: Nome da função nomeada ou função anônima (`Closure`). Recomenda-se prefixar funções nomeadas com `weth_` para prevenir colisões de escopo global.

### Exemplo de Hook Estruturado

```php
<?php

if (!defined('WHMCS')) {
    die('This file cannot be accessed directly');
}

use WHMCS\Database\Capsule;

function weth_on_invoice_paid($vars)
{
    $invoiceId = $vars['invoiceid'];
    
    // Registra no log de auditoria
    logActivity("WETH Hook: Fatura {$invoiceId} paga. Iniciando processamento de provisionamento.", 0);
    
    // Executa regras de negócio adicionais com Capsule
    try {
        $invoice = Capsule::table('tblinvoices')->where('id', $invoiceId)->first();
        // Lógica complementar...
    } catch (\Exception $e) {
        logActivity("WETH Hook Erro na fatura {$invoiceId}: " . $e->getMessage(), 0);
    }
}

add_hook('InvoicePaid', 10, 'weth_on_invoice_paid');
```

---

## 3. Principais Pontos de Hook para a Operação WETH

| Hook Point | Momento do Disparo | Variáveis Disponíveis | Casos de Uso WETH |
| :--- | :--- | :--- | :--- |
| `AfterModuleCreate` | Após a criação da conta cPanel no WHM | `serviceid`, `userid`, `params` | Confirmação de cotas CloudLinux e envio de notificações |
| `AfterModuleSuspend` | Após suspensão de conta no WHM | `serviceid`, `userid`, `params` | Atualização de status e alertas de cobrança |
| `InvoicePaid` | Após a quitação integral de uma fatura | `invoiceid` | Disparo e liberação de provisionamento automático |
| `OrderPaid` | Após um pedido ser marcado como pago | `orderid`, `invoiceid` | Validação de catálogo e consistência de pacotes |
| `PreModuleCreate` | Antes de invocar a criação de conta no WHM | `params` | Validação de restrições ou bloqueio de abusos pré-execução |

---

## 4. Retorno de Dados e Controle de Fluxo

* Determinados hooks suportam cancelamento ou sobrescrita do comportamento padrão (ex: `PreModuleCreate` retornando array com erro `['abortwithmessage' => 'Motivo']` interrompe o provisionamento).
* Sempre consulte a documentação oficial do hook point específico antes de retornar valores para evitar efeitos colaterais no fluxo de faturamento.

