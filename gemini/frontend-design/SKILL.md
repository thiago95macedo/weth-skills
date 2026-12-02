---
name: frontend-design
description: "Intentional frontend design principles to create distinctive, production-grade web interfaces and eliminate generic AI aesthetic patterns (anti-AI slop). Use when establishing visual direction, typography pairings, color systems, layout hierarchy, editorial compositions, or reviewing interfaces for aesthetic differentiation, contrast, and craft. Brand- and stack-agnostic."
---

# Frontend Design: Intentional Aesthetics & Anti-Slop Direction

## 1. Operating Mode & Purpose

This skill establishes the aesthetic and architectural principles necessary to build distinctive, memorable, and human-crafted user interfaces. 

Its primary purpose is to **eliminate the generic AI aesthetic ("AI slop")**: interfaces that rely on default typography, unmotivated purple/indigo gradients, predictable 3-column feature grids, lifeless placeholder cards, and superficial visual noise that fails to communicate product identity.

### When to Apply
- Defining visual hierarchy, composition, typography, and color systems for a page or component.
- Guiding the creative direction of landing pages, marketing sites, institutional portals, and product surfaces.
- Elevating utilitarian UI into polished, distinctive editorial design.
- Auditing existing interfaces for generic AI clichés, poor visual rhythm, or weak focal points.

### When NOT to Apply
- Low-level HTML semantic validation or ARIA syntax checking (use `frontend-ui-engineering` and `a11y-debugging`).
- General engineering workflows, server-side architecture, or database logic.
- Platform-specific Apple HIG replication (use `apple-design`).

---

## 2. The Core Imperative: Distinctive Intent vs. AI Slop

AI-generated interfaces frequently converge toward a bland, sterile average. Every design decision must stem from an intentional reason rooted in the product's narrative and user context:

| AI Slop Pattern (Veto) | Intentional Design (Required) |
| :--- | :--- |
| **Monotonous Typography:** Defaulting to Inter or system-ui for all elements without weight contrast or personality. | **Deliberate Typography Hierarchy:** High-contrast pairings (e.g., expressive editorial serif/geometric display with refined, legible body text). |
| **Purple/Indigo Default:** Unmotivated violet gradients or blue-purple glow effects on dark surfaces. | **Curated Palette with Purpose:** 4 to 6 named semantic tokens grounded in brand positioning and physical domain reality. |
| **Predictable 3-Card Grid:** Repetitive symmetrical cards with icon-title-paragraph format. | **Asymmetric & Editorial Composition:** Varied visual scale, bento layouts, hero callouts, dynamic spacing, and deliberate negative space. |
| **Decorative Noise:** Random blob shapes, decorative glassmorphism, or non-functional glowing borders. | **Functional Depth & Restraint:** Clear surface layers, subtle borders (1px subtle tint), crisp elevations, and clean separation of concerns. |
| **Divergent Light/Dark Hybrids:** Inconsistent dark-mode sections awkwardly patched into light interfaces. | **Atmospheric Coherence:** Strict thematic consistency governed by brand and environment rules. |

---

## 3. Pre-Implementation Contract: The Visual Identity Brief

Before writing any markup or styling, define a compact **Visual Identity Contract** (persisted in notes or `DESIGN.md`):

1. **Brand Character & Tone:** 2–3 defining adjectives (e.g., *Editorial, Precision-Engineered, Authoritative* vs. *Vibrant, Playful, Casual*).
2. **Dominant Focal Point:** The single element that must capture immediate visual attention upon landing.
3. **Core Semantic Tokens (4–6 Values):**
   - `--surface-canvas`: Base background color.
   - `--surface-card`: Foreground surface for elevation and grouping.
   - `--text-primary`: High-contrast dominant text.
   - `--text-secondary`: Supporting descriptive text.
   - `--brand-primary`: Structural brand anchor.
   - `--brand-accent`: Actionable call-to-action or status highlight.
4. **Typographic Rhythm:** Selected heading typeface, body typeface, and proportional scale ratio (e.g., 1.25 Major Third or 1.333 Perfect Fourth).

---

## 4. Typography & Spatial Rhythm

Typography is the foundation of interface craft. Great interfaces can be built with typography and whitespace alone.

### Rules of Typographic Craft
- **Contrast over uniformity:** Distinguish headings from body copy through weight, tracking, line-height, and scale. An `h1` should not look like an enlarged body paragraph.
- **Tight display tracking:** Display headings (>32px) require tighter letter spacing (`tracking-tight` / `-0.02em` to `-0.03em`) and tighter line-height (`1.1` to `1.2`).
- **Comfortable body reading:** Body text (15–18px) demands generous line height (`1.5` to `1.65`) and normal tracking (`0` to `0.01em`). Never justify web text; use ragged-right alignment.
- **Line length constraint (Measure):** Cap body text paragraphs between 50 and 75 characters (`max-w-prose` / `60ch` to `65ch`). Text that spans the full viewport width is unreadable.
- **Tabular figures for data:** Always use `font-variant-numeric: tabular-nums` or `tabular-nums` for numbers, prices, timestamps, and data tables to prevent horizontal jitter.

---

## 5. Composition, Surfaces & Hierarchy

Interfaces should feel architectural, not like random components pasted together.

### 1. Intentional Grid & Asymmetry
- Break the monotony of identical columns. Use 12-column grids with asymmetrical column spans (e.g., 7/5 or 8/4 splits) to create natural reading momentum.
- Anchor primary actions and key insights with larger footprint or distinct visual treatment (bento grid hierarchy).

### 2. Surface Layering & Elevation
- Define depth through clear surface relationships:
  - **Level 0 (Canvas):** The foundation background.
  - **Level 1 (Section / Recessed):** Subtle alternation for rhythm and breathing room.
  - **Level 2 (Cards / Panels):** Elevated content holders, demarcated by crisp 1px borders or subtle, diffuse multi-stop shadows.
  - **Level 3 (Overlays / Modals):** Floating surfaces with backdrop filters and distinct elevation.
- Avoid heavy black shadows. Use multi-layered ambient shadows with low opacity (e.g., `box-shadow: 0 1px 2px rgba(15,23,42,0.04), 0 4px 12px rgba(15,23,42,0.06)`).

### 3. Deliberate Whitespace
- Whitespace is an active design element, not empty space to be filled.
- Establish a consistent spacing scale (e.g., 4px, 8px, 12px, 16px, 24px, 32px, 48px, 64px, 96px).
- Generous section padding (64px to 120px on desktop) creates confidence and editorial maturity.

---

## 6. Color Systems & Visual Atmosphere

- **Restraint First:** 80% neutral surfaces and high-contrast typography, 15% structural brand color, 5% high-impact accent for CTAs and critical states.
- **Semantic Consistency:** Don't use brand accent colors for non-interactive decorative borders if that accent is already reserved for primary buttons.
- **Contrast Truth:** Contrast must be measured and verified. White text on light blue or gray text on slightly lighter gray fails usability immediately.
- **Avoid Muddy Gradients:** Avoid multi-color gradients that cross neutral muddy gray midpoint bands. Prefer subtle single-hue tonal progressions (e.g., from blue-600 to blue-700) or clean solid planes.

---

## 7. Pre-Delivery Visual Audit Checklist

Before finalizing any frontend interface design, execute this heuristic review:

1. [ ] **No Generic Slop:** Does this page look like a custom-crafted product, or does it resemble an off-the-shelf template / AI hallucination?
2. [ ] **Typographic Personality:** Is there a clear, distinctive hierarchy between display headers and body copy?
3. [ ] **Content-Driven Layout:** Does the layout reflect the specific content, or was content forced into generic cards?
4. [ ] **Focal Point:** Can a user scanning for 3 seconds immediately identify the primary message and next action?
5. [ ] **Micro-Details:** Are borders crisp (1px subtle tint)? Are shadows layered and soft? Are button states well-defined?
6. [ ] **Brand Alignment:** Does the aesthetic strictly respect project rules (e.g., light-mode mandate, brand colors)?

---

## 8. References & Further Reading

- [Anti-Patterns & Visual Heuristics](references/anti-patterns-and-heuristics.md)
