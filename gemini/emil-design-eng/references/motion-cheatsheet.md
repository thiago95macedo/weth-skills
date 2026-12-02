# Motion Cheatsheet: Timings, Béziers & Implementation Patterns

Guia rápido de referência técnica para engenharia de movimento em CSS, JavaScript e frameworks de animação web.

---

## 1. Tokens de Duração (Duration Scale)

Defina tokens semânticos de duração em variáveis CSS para manter a consistência em todo o projeto:

```css
:root {
  /* Microinterações rápidas (hover, toggle, active) */
  --motion-duration-instant: 100ms;
  --motion-duration-fast: 150ms;
  
  /* Transições médias (dropdowns, tooltips, tabs) */
  --motion-duration-normal: 200ms;
  --motion-duration-moderate: 250ms;
  
  /* Transições espaciais (modais, painéis laterais, drawers) */
  --motion-duration-slow: 300ms;
  
  /* Curvas cinemáticas */
  --motion-ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --motion-ease-in: cubic-bezier(0.4, 0, 1, 1);
  --motion-ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --motion-ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}
```

---

## 2. Padrões de Componentes Comuns

### 2.1. Tooltips e Popovers Flutuantes
* **Entrada:** Escala de `0.96` para `1.0` + opacidade de `0` para `1`. Duração: `150ms`. Easing: `--motion-ease-out`.
* **Saída:** Apenas opacidade de `1` para `0` (sem reversão de escala ou movimento lento). Duração: `100ms`. Easing: `ease`.

```css
.popover {
  opacity: 0;
  transform: scale(0.96) translateY(4px);
  transition: 
    opacity var(--motion-duration-fast) var(--motion-ease-out),
    transform var(--motion-duration-fast) var(--motion-ease-out);
  pointer-events: none;
}

.popover.is-open {
  opacity: 1;
  transform: scale(1) translateY(0);
  pointer-events: auto;
}
```

### 2.2. Modal / Dialog Central
* **Backdrop:** Fade simples de opacidade (`200ms`).
* **Conteúdo do Modal:** Entrada com deslocamento sutil de `translateY(8px)` para `translateY(0)` e escala de `0.98` para `1.0`. Duração: `250ms`. Easing: `--motion-ease-out`.

```css
.modal-dialog {
  opacity: 0;
  transform: translateY(8px) scale(0.98);
  transition: 
    opacity var(--motion-duration-moderate) var(--motion-ease-out),
    transform var(--motion-duration-moderate) var(--motion-ease-out);
}

.modal-dialog.is-active {
  opacity: 1;
  transform: translateY(0) scale(1);
}
```

### 2.3. Gaveta Lateral (Slide-over / Offcanvas)
* **Princípio:** Transição 100% via `transform: translateX(...)`.
* **Duração:** `250ms` a `300ms`. Easing: `--motion-ease-out`.

```css
.drawer-panel {
  transform: translateX(100%);
  transition: transform var(--motion-duration-slow) var(--motion-ease-out);
}

.drawer-panel.is-open {
  transform: translateX(0);
}
```

---

## 3. Gestão de Performance e GPU

### Quando usar `will-change`
* Aplique `will-change: transform, opacity` apenas em elementos com animações frequentes ou complexas (como modais ou painéis de navegação).
* **Não** aplique `will-change` em centenas de elementos simultaneamente para não esgotar a memória da GPU.
* Remova a propriedade quando a animação terminar se o elemento não for mais interativo.

### Otimização de Animação com Tailwind CSS
Se o projeto utilizar Tailwind CSS, aproveite os utilitários nativos e estenda a configuração com segurança:
```js
// tailwind.config.js (exemplo)
module.exports = {
  theme: {
    extend: {
      transitionTimingFunction: {
        'natural-out': 'cubic-bezier(0.16, 1, 0.3, 1)',
        'snappy': 'cubic-bezier(0.4, 0, 0.2, 1)',
      },
      transitionDuration: {
        '150': '150ms',
        '250': '250ms',
      }
    }
  }
}
```
E use nos componentes com a diretiva de redução de movimento:
```html
<button class="transition-transform duration-150 ease-natural-out active:scale-95 motion-reduce:transform-none">
  Salvar
</button>
```
