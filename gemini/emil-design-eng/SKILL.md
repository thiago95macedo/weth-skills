---
name: emil-design-eng
description: "Design engineering guidelines for fluid web motion, micro-interactions, physics-based transitions, and high-performance UI feedback. Use when animating components, crafting hover/active/focus states, orchestrating entrances/exits, configuring modal/popover kinematics, or optimizing CSS/JS transitions for 60fps GPU performance and reduced-motion accessibility."
---

# Emil Design Engineering: Fluid Motion & Micro-Interactions

## 1. Operating Mode & Purpose

This skill codifies the principles of **high-craft design engineering** for web interfaces. It bridges visual design and software engineering, focusing on how interfaces feel, move, react, and respond to human touch and pointer interactions.

Great motion design in software is functional, subtle, and fast. It clarifies spatial relationships, confirms user actions, and makes digital tools feel tangible and responsive.

### When to Apply
- Designing and implementing interactive component states (hover, focus, active, loading, disabled).
- Animating overlays, dropdowns, popovers, tooltips, dialogs, drawers, and sheets.
- Orchestrating list staggers, tab switches, and page transition choreography.
- Tuning CSS transitions, CSS `@keyframes`, GSAP timelines, or Framer Motion/Motion variants.
- Auditing UI interactions for jank, sluggishness, excessive motion, or accessibility compliance.

### When NOT to Apply
- Static layout composition, color systems, or typography pairing (use `frontend-design` and `ui-ux-pro-max`).
- Native mobile development targeting React Native/Expo or UIKit/SwiftUI (this skill is focused on modern Web Standards).
- Non-interactive animation, 3D WebGL scenes, or narrative video work.

---

## 2. Core Principles of Web Motion

### 1. Fast & Unobtrusive (Speed Wins)
- Micro-interactions must feel immediate. If a user has to wait for an animation to finish before interacting, the animation is an obstacle.
- **Micro-interactions (buttons, chips, checkboxes, toggles):** 100ms to 200ms.
- **Medium transitions (dropdowns, tooltips, popovers):** 150ms to 250ms.
- **Large spatial transitions (dialogs, side-drawers, sheet panels):** 250ms to 350ms.
- *Rule of thumb:* When in doubt, make it 30% faster.

### 2. Physical Kinematics (Natural Easing)
- Real-world objects do not start instantly and stop abruptly, nor do they start slowly when arriving on screen.
- **Entering the screen:** Always use `ease-out` (deceleration) or a spring curve. The element arrives quickly and settles smoothly into place.
- **Veto on `ease-in` for entrances:** Never use `ease-in` (acceleration) for elements appearing on screen. Starting slowly makes the interface feel sluggish and unresponsive.
- **Exiting the screen:** Use `ease-in` (acceleration) or a quick linear/ease-in curve. Elements should leave the screen faster than they arrived (typically 20% to 30% shorter duration).

### 3. Spatial Continuity & Restrained Scale
- Overlays, popovers, and tooltips should expand from an existing scale, not inflate from zero.
- **Correct Popover Scale:** Transition from `scale(0.96)` to `scale(1.0)` combined with `opacity: 0` to `opacity: 1`.
- **Bad Popover Scale (Veto):** Transitioning from `scale(0)` or `scale(0.2)`. It distorts text and looks like a cartoon balloon.

---

## 3. Performance & The 60fps GPU Pipeline

Modern browsers render smooth 60fps (and 120fps) animations only when properties can be handled entirely by the Compositor thread on the GPU without triggering Layout or Paint recalculations.

### The Compositor-Only Rule (Zero Layout Reflows)
- **Always Animate:**
  - `transform` (`translate3d`, `scale`, `rotate`)
  - `opacity`
  - `filter` (with moderation; avoid heavy blur changes on large areas)
- **Never Animate (Strict Veto on Transitions):**
  - `width`, `height`, `min-width`, `max-height` (triggers Layout recalculation on every frame)
  - `top`, `left`, `bottom`, `right` (use `transform: translate()` instead)
  - `margin`, `padding`
  - `border-width`

```css
/* BAD: Forces layout reflow on every frame */
.drawer {
  transition: right 0.3s ease;
  right: -300px;
}
.drawer.open {
  right: 0;
}

/* GOOD: Composite-only, runs on GPU without reflow */
.drawer {
  transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  transform: translateX(100%);
  will-change: transform;
}
.drawer.open {
  transform: translateX(0);
}
```

---

## 4. Micro-Interactions & Interactive Feedback

Interactive elements must give immediate sensory confirmation:

### 1. Button Press Feedback (Active State)
- Provide tactile pointer feedback on mouse down / active:
  ```css
  .btn {
    transition: transform 0.1s ease, filter 0.1s ease, background-color 0.15s ease;
  }
  .btn:hover {
    filter: brightness(1.05);
  }
  .btn:active {
    transform: scale(0.98);
  }
  ```

### 2. Focus Visible Rings
- Focus indicators must be prominent for accessibility but subtle for mouse users.
- Use `:focus-visible` with a high-contrast offset ring:
  ```css
  .interactive-elem:focus-visible {
    outline: 2px solid var(--color-brand, #2563eb);
    outline-offset: 2px;
  }
  ```

### 3. List Staggering (Sequential Entrances)
- When revealing a list of cards or rows, stagger items by **15ms to 35ms** per item.
- Cap the stagger delay after 6 to 8 items so later items do not appear sluggish.
- Example CSS variable calculation: `animation-delay: calc(var(--index) * 25ms);`.

---

## 5. Accessibility: Respecting `prefers-reduced-motion`

Animations must never induce vestibular discomfort, nausea, or disorientation. Respecting the user's system preferences is mandatory.

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
  
  /* Fallback to simple cross-fades where state changes must still be noticeable */
  .fade-reduced {
    transition: opacity 0.15s ease !important;
    transform: none !important;
  }
}
```

---

## 6. Recommended Curves (The Cubic-Bézier Palette)

Different UI movements require distinct physical curves:

| Usage | CSS Curve | Description |
| :--- | :--- | :--- |
| **Standard UI Entrance** | `cubic-bezier(0.16, 1, 0.3, 1)` | Swift entrance with gentle, natural landing. |
| **Micro-Interactions (Hover/Active)** | `cubic-bezier(0.4, 0, 0.2, 1)` | Standard snappy ease-out for buttons and small elements. |
| **Quick Exit** | `cubic-bezier(0.4, 0, 1, 1)` | Accelerating departure that gets out of the user's way fast. |
| **Subtle Spring / Overshoot** | `cubic-bezier(0.34, 1.56, 0.64, 1)` | Very subtle overshoot for badges or playful toggles (use with restraint). |

---

## 7. Motion Audit Checklist

Before declaring component interaction finished, verify:

1. [ ] **Speed Check:** Does the transition finish under 300ms? Does it feel snappy?
2. [ ] **GPU Execution:** Are transitions limited to `transform` and `opacity`? No animating `width`/`height`/`top`/`left`?
3. [ ] **No `ease-in` on Entrances:** Do entering elements decelerate into place smoothly?
4. [ ] **Restrained Scale:** Do popovers/modais open from ~`scale(0.96)`, avoiding `scale(0)` cartoon inflation?
5. [ ] **Pointer Feedback:** Do buttons react noticeably on `:hover` and `:active`?
6. [ ] **Accessible Motion:** Does the component gracefully handle `@media (prefers-reduced-motion: reduce)`?

---

## 8. References & Further Reading

- [Motion Cheatsheet: Timings, Béziers & Framework Patterns](references/motion-cheatsheet.md)
