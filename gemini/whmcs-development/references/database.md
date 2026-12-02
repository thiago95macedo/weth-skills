# WHMCS Database Access & Capsule ORM Reference

## Visão Geral

Desde o WHMCS 6.0+, todo o acesso ao banco de dados MySQL deve utilizar a camada **Capsule DBAL / Eloquent ORM** (baseada no componente de banco de dados do framework Laravel).

Funções legadas de consulta SQL (`select_query()`, `update_query()`, `insert_query()`, `full_query()`) estão **obsoletas (deprecated)** e são terminantemente proibidas no código WETH.

---

## 1. Importação e Inicialização

Para scripts executados fora do runtime imediato do WHMCS, carregue `init.php`. Em hooks ou módulos, utilize diretamente a declaração `use`:

```php
use WHMCS\Database\Capsule;
```

---

## 2. Query Builder (`Capsule::table`)

O método `Capsule::table('nome_tabela')` fornece acesso fluente e seguro ao query builder.

### Consultas (SELECT)

```php
// Busca um registro único
$product = Capsule::table('tblproducts')->where('id', $pid)->first();

// Busca múltiplos registros com projeção de colunas
$servers = Capsule::table('tblservers')
    ->select('id', 'name', 'ipaddress', 'hostname', 'type', 'active')
    ->where('disabled', 0)
    ->get();

// Verificação de existência
$exists = Capsule::table('tblpricing')
    ->where('type', 'product')
    ->where('relid', $pid)
    ->where('currency', $currencyId)
    ->exists();
```

### Inserções e Atualizações (INSERT / UPDATE)

```php
try {
    // Atualização com sanitização automática por PDO
    Capsule::table('tblproducts')
        ->where('id', $pid)
        ->update([
            'name' => 'WETH Start',
            'configoption1' => 'host5803_weth_start',
            'autosetup' => 'payment',
            'updated_at' => date('Y-m-d H:i:s'),
        ]);

    // Inserção de registro
    Capsule::table('tblpricing')->insert([
        'type' => 'product',
        'currency' => 1,
        'relid' => $pid,
        'msetupfee' => 0.00,
        'monthly' => 29.90,
        'quarterly' => 85.22,
        'annually' => 304.98,
    ]);
} catch (\Exception $e) {
    logActivity("Erro ao persistir dados: " . $e->getMessage(), 0);
}
```

### Transações Atômicas (Transactions)

Para operações que afetam múltiplas tabelas simultaneamente (ex: produto + precificação), use transações automáticas:

```php
try {
    Capsule::connection()->transaction(function () use ($pid, $updateData, $pricingData) {
        Capsule::table('tblproducts')->where('id', $pid)->update($updateData);
        Capsule::table('tblpricing')->where('relid', $pid)->where('type', 'product')->update($pricingData);
    });
} catch (\Exception $e) {
    // Rollback automático disparado pelo Capsule em caso de exceção
    logActivity("Transação abortada para produto {$pid}: " . $e->getMessage(), 0);
    throw $e;
}
```

---

## 3. Schema Builder (`Capsule::schema`)

Utilizado para criação e modificação de tabelas auxiliares em Addon Modules:

```php
try {
    if (!Capsule::schema()->hasTable('mod_weth_audit')) {
        Capsule::schema()->create('mod_weth_audit', function ($table) {
            $table->increments('id');
            $table->string('operator_username', 50);
            $table->string('action', 50);
            $table->text('payload');
            $table->string('ip_address', 45);
            $table->timestamps();
        });
    }
} catch (\Exception $e) {
    logActivity("Erro ao criar schema: " . $e->getMessage(), 0);
}
```

---

## 4. Diretrizes de Governança e Boas Práticas WETH

1. **Nunca alterar o schema de tabelas nativas (`tbl*`):** A estrutura de tabelas padrão do WHMCS não deve sofrer alterações de colunas, índices ou chaves estrangeiras para evitar conflitos em upgrades oficiais.
2. **Tratamento obrigatório de exceções:** Todas as chamadas de escrita (`insert`, `update`, `delete`, `transaction`) devem ser envolvidas em blocos `try/catch`.
3. **Escapamento e Injeção SQL:** O Capsule utiliza PDO prepared statements internamente, garantindo proteção contra SQL Injection desde que não sejam utilizadas concatenações diretas em `DB::raw()`.

