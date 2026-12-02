# Anti-Patterns & Visual Heuristics in Modern Web Design

Este documento detalha heurísticas visuais práticas e anti-padrões recorrentes observados em implementações geradas por IA ou templates genéricos, apresentando a contrapartida técnica recomendada.

---

## 1. Tipografia e Ritmo de Leitura

### Anti-Padrão 1: O "Bloco de Texto Monótono"
* **Sintoma:** Todos os títulos e textos utilizam a mesma fonte sans-serif genérica, com pequenas variações de tamanho (ex: `font-size: 18px` para H2 e `16px` para texto corrido) e tracking neutro. O conteúdo parece um documento Word sem diagramação.
* **Solução:**
  * Introduzir salto de escala evidente: se o corpo é `16px`, o subtítulo deve ser `20px-24px` e o título principal `36px-48px` ou superior.
  * Ajustar `letter-spacing`: títulos grandes pedem `tracking-tight` (`-0.025em`), enquanto pequenas etiquetas em uppercase (badges/kicker) pedem `tracking-wider` (`0.05em` a `0.1em`).
  * Utilizar `line-height` inverso ao tamanho da fonte: fontes grandes usam entrelinha compacta (`1.1` a `1.2`), enquanto textos de leitura longa pedem `1.5` a `1.65`.

### Anti-Padrão 2: Parágrafos sem Limite de Largura
* **Sintoma:** Parágrafos de texto ocupando 100% da largura de uma tela widescreen (1440px+). O olho humano cansa ao saltar de uma linha para outra.
* **Solução:** Limitar a largura de leitura a no máximo `65ch` a `70ch` (aprox. `640px` a `720px`) com classes de contenção de leitura (`max-w-prose` ou `max-w-2xl`).

---

## 2. Cores, Superfícies e Profundidade

### Anti-Padrão 3: O "Gradiente Roxo/Azul Genérico" (AI Slop Clássico)
* **Sintoma:** Fundos escuros com manchas difusas de roxo, rosa neon e ciano aplicadas sem motivação de marca, criando a impressão de template gamer ou criptomoeda genérica.
* **Solução:**
  * Em projetos corporativos e editoriais, trabalhar com planos limpos de cor: fundos brancos (`#FFFFFF`) e off-white (`#F8FAFC` ou `#F5F8FC`), com alto contraste tipográfico (`#0F172A`).
  * Reservar cores vivas para elementos funcionais: botões de ação principal, status de alerta/sucesso e badges informativos.

### Anti-Padrão 4: Sombras Pretas Duras e Pesadas
* **Sintoma:** Cards com sombras opacas e recortadas (`box-shadow: 0 10px 20px rgba(0,0,0,0.4)`), gerando aspecto amador e sujo.
* **Solução:**
  * Sombras suaves em múltiplas camadas translúcidas (`multi-stop diffuse shadows`):
    ```css
    box-shadow: 
      0 1px 3px rgba(15, 23, 42, 0.04),
      0 6px 16px -4px rgba(15, 23, 42, 0.06);
    ```
  * Combinar a sombra com uma borda sutil de 1px com tonalidade translúcida (`border: 1px solid rgba(203, 213, 225, 0.6)` ou `#E2E8F0`), definindo os limites do card mesmo em monitores de baixo contraste.

---

## 3. Composição e Arquitetura de Layout

### Anti-Padrão 5: A "Tríade de Cards Idênticos" Repetitiva
* **Sintoma:** Três colunas simétricas de cards idênticos, cada um com um ícone dentro de um círculo colorido, título de 3 palavras e parágrafo de 3 linhas. Repetido em quase todas as seções da página.
* **Solução:**
  * Quebrar a simetria com arquitetura **Bento Grid**: destacar o diferencial principal em um card maior (col-span 2 ou 3), variando alturas e densidades de informação.
  * Alternar composições: mesclar seções de duas colunas assimétricas (55% texto/valor, 45% visual/mockup) com listas de atributos diretas e respiro editorial.

### Anti-Padrão 6: Ícones como Substitutos de Conteúdo
* **Sintoma:** Encher a tela de ícones aleatórios sem legendas claras, ou usar emojis soltos como ícones de sistema em produtos corporativos.
* **Solução:**
  * Utilizar conjuntos vetoriais SVG consistentes (ex: Lucide, Phosphor, Heroicons) com a mesma espessura de traço (`stroke-width: 1.5px` ou `2px`).
  * O ícone deve ser auxiliar à leitura, nunca o único transmissor de significado crítico.

---

## 4. Botões e Estados de Ação

### Anti-Padrão 7: Concorrência Visual de Botões
* **Sintoma:** Quatro botões com o mesmo peso e cor chamando a atenção no mesmo bloco visual.
* **Solução:**
  * Hierarquia estrita de chamadas:
    1. **Ação Primária:** Sólida, alto contraste, única por bloco de visão.
    2. **Ação Secundária:** Outline sutil ou fundo neutro suave.
    3. **Ação Terciária:** Link em texto com seta ou sublinhado indicativo.
