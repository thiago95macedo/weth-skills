# Catálogo de Ferramentas — mobile-mcp (Servidor MCP Opcional)

Documento técnico de catalogação e especificação do servidor de protocolo de contexto de modelo (MCP) Mobile-MCP para o ecossistema WETH.

---

## 1. Nome e Finalidade

* **Identificador da Ferramenta:** `mobile-mcp`
* **Nome de Exibição:** Mobile MCP Server (Appium / Emuladores / Dispositivos Reais)
* **Natureza Técnica:** **Servidor MCP (Model Context Protocol)**, não uma skill convencional baseada em Markdown.
* **Finalidade:**
  - Automação completa de testes em aplicações móveis (Android e iOS).
  - Interação direta do agente com emuladores (Android Studio AVD, iOS Simulator) e dispositivos físicos conectados via USB/Wi-Fi (ADB / xcrun simctl).
  - Captura de telas, reconhecimento óptico e orientação de coordenadas para cliques e gestos (tap, swipe, scroll, input de texto).
  - Execução e validação de jornadas ponta a ponta (E2E) em aplicativos nativos e híbridos.
* **Classificação no Ambiente WETH:** **Ferramenta Opcional Documentada.** Não instalada e sem configuração MCP adicionada nesta etapa, visto que o Dashboard Web opera exclusivamente em navegadores desktop/web responsivos.

---

## 2. Repositório de Origem

* **URL Canônica:** `https://github.com/mobile-next/mobile-mcp`
* **Autor / Organização:** mobile-next
* **Especificação Técnica:** Protocolo MCP implementado sobre Node.js / TypeScript / Playwright Mobile / Appium.

---

## 3. Licença

* **Licença Oficial:** **Apache License 2.0**
* **Arquivo de Licença Upstream:** `LICENSE` (Apache 2.0 completo).

---

## 4. Versão ou Commit Utilizado

* **Commit Hash Avaliado:** `3b51952bcd83955f3a743f731f5a9beaebecdab7`
* **Data do Commit:** `Sat Nov 7 09:39:19 2026 +0100`
* **Mensagem:** `fix: match the tap hint to the screenshot's orientation (#454)`
* **Ramo:** `main`

---

## 5. Compatibilidade com Gemini/Antigravity

* **Status:** **Compatível via Camada MCP (Não Ativado no Momento)**
* **Mecanismo de Integração Futuro:**
  - No Antigravity, servidores MCP são registrados no arquivo de configuração do usuário ou projeto (`mcp_config.json` ou `plugins`).
  - O `mobile-mcp` fornece endpoints stdio e SSE compatíveis com a especificação Model Context Protocol.
* **Situação Atual na Instalação WETH:** **Não configurado.** O ambiente atual já possui servidores MCP estáveis e ativos dedicados à infraestrutura e hospedagem (`whm`, `whmcs`, `cpanel`, `chrome-devtools`). Adicionar `mobile-mcp` agora aumentaria desnecessariamente o overhead e exigiria SDKs móveis no host.

---

## 6. Estrutura de Arquivos Upstream

```text
mobile-mcp/
├── package.json                       # Metadados do projeto Node.js
├── server.json                        # Definição do manifesto MCP
├── manifest.json
├── Dockerfile                         # Containerização do servidor MCP
├── src/                               # Código-fonte TypeScript das ferramentas MCP
│   ├── android.ts                     # Conectores ADB e emuladores Android
│   ├── ios.ts                         # Conectores simctl para iOS
│   ├── index.ts                       # Entrada do servidor MCP
│   └── tools.ts                       # Definição das ferramentas exportadas (tap, swipe, etc.)
├── skills/                            # Habilidades complementares upstream
├── docs/                              # Manuais de configuração de dispositivos
└── LICENSE
```

---

## 7. Dependências do Sistema (Host)

Caso venha a ser ativado no futuro, o host ou container de suporte exigirá:

* Node.js >= 18 e npm/npx;
* **Para Android:** Android SDK Command-line Tools, platform-tools (`adb`), e emulador configurado (`emulator`);
* **Para iOS:** macOS host com Xcode Command Line Tools e `xcrun simctl` (não aplicável nativamente dentro do host Linux Ubuntu WETH, exigindo ponte de rede com máquina macOS se iOS for necessário).

---

## 8. Como Obter e Compilar (Procedimento Reproduzível)

```bash
# Apenas para testes futuros em diretório isolado
git clone --depth 1 https://github.com/mobile-next/mobile-mcp /tmp/mobile-mcp-eval
cd /tmp/mobile-mcp-eval
git log -1
# Instalação futura de dependências (NÃO executar agora):
# npm install
# npm run build
```

---

## 9. Como Integrar Futuramente ao Antigravity (Quando Necessário)

Quando o projeto WETH demandar testes móveis automatizados, o servidor poderá ser adicionado à configuração de MCP do Antigravity (ex.: em `~/.gemini/config/mcp_config.json` ou sidecar de projeto):

```json
{
  "mcpServers": {
    "mobile-mcp": {
      "command": "npx",
      "args": ["-y", "@mobile-next/mobile-mcp"],
      "env": {
        "ANDROID_HOME": "/opt/android-sdk",
        "PATH": "/opt/android-sdk/platform-tools:${PATH}"
      }
    }
  }
}
```

*Nota: Não modificar as configurações MCP existentes na etapa atual.*

---

## 10. Como Utilizar Futuramente (Cenários de Uso)

### Cenário 1: Teste de Responsividade e Toque em Dispositivo Real
> *"Conecte ao dispositivo Android via mobile-mcp, abra o navegador Chrome no endereço `https://dashboard.test` e verifique se o botão de login responde adequadamente ao toque na orientação vertical."*

### Cenário 2: Validação de Notificações e Fluxo Nativo
> *"Inicie o emulador Android, instale o APK de desenvolvimento e execute a jornada de autorização de dois fatores (2FA)."*

---

## 11. Como Atualizar

1. Consultar lançamentos em `https://github.com/mobile-next/mobile-mcp/releases`.
2. Verificar compatibilidade com as versões correntes de Android SDK e do protocolo MCP.
3. Atualizar o commit registrado nesta documentação.

---

## 12. Limitações e Cuidados de Segurança

* **Acesso a Dispositivos:** Servidores MCP com comandos de execução em dispositivos têm acesso privilegiado via `adb root` ou `shell`. Devem operar estritamente em emuladores locais de teste ou dispositivos de bancada dedicados, nunca em aparelhos pessoais contendo dados sensíveis.
* **Isolamento de Portas:** Emuladores Android e bridges ADB utilizam portas locais (ex.: 5554, 5555, 5037). Essas portas devem permanecer vinculadas à interface de loopback (`127.0.0.1`), respeitando as regras inegociáveis de rede WETH (`Zero Bind Público`).
