---
name: atelier-ui-ux
description: >-
  Master UI/UX design and design-engineering skill synthesized from 40+ top GitHub
  design skills (Anthropic frontend-design, Impeccable, Taste Skill, UI UX Pro Max,
  Emil Kowalski, Jakub Krehel, Vercel, Hallmark, Unslop, Interface Design, Stitch,
  Mobile iOS/Android) and live visual audits of modern 2026 apps and galleries
  (Cosmos, Behance, Pinterest, recent.design/Godly, Awwwards, Linear, Raycast, Stripe).
  Use whenever designing, building, redesigning, critiquing, auditing, animating, or
  polishing any web app, mobile app, landing page, SaaS dashboard, design system
  (DESIGN.md), component library, or interactive interface.
---

# Atelier UI/UX — Master Design & Interface Engineering System

Craft interfaces that look and feel authored by a principal design engineer — never assembled from AI templates. Every pixel, type ratio, neutral tint, hairline, state, and millisecond of motion must earn its place from the product's real purpose and physical world.

## Progressive Reference Map

Load ONLY the reference file(s) needed for the current task (via `get_skill_resources` or reading relative paths):

- **Direction, 2026 benchmarks & `DESIGN.md`**: [`references/aesthetic-directions.md`](./references/aesthetic-directions.md) — Cosmos/Behance/Linear/Stripe/Raycast/Awwwards 2026 patterns, 10 hard-locked Aesthetic Worlds, Anti-Convergence Deal Protocol, `DESIGN.md` contract template.
- **Color, typography, surfaces & i18n**: [`references/visual-systems.md`](./references/visual-systems.md) — OKLCH ramp math, tinted neutral recipes, dark-mode layering, optical cap-height centering, concentric radii, hairline vs layered-ring depth, RTL/Turkish/CJK craft.
- **Motion, physics & gestures**: [`references/motion-and-interactions.md`](./references/motion-and-interactions.md) — Frequency Gate, exact curves/springs, Apple momentum projection & rubber-banding, two-phase pointer gestures, GPU 8.3ms/120Hz budget, React `<ViewTransition>` & CSS recipes.
- **UX psychology, flows & microcopy**: [`references/ux-psychology-and-flows.md`](./references/ux-psychology-and-flows.md) — Quantitative HCI laws, KLM flow budgeting, 14-state Unhappy-Path Matrix, forms/uploads/checkout, Copy Information Test & UX writing.
- **Mobile & platform-native (2026)**: [`references/mobile-platform-native.md`](./references/mobile-platform-native.md) — iOS 26/27 Liquid Glass, Android 16 Material 3 Expressive, adaptive foldables, Mobile Web "Feels Installed" baseline.
- **Anti-slop blacklist, WCAG 2.2/APCA, CLS & steering**: [`references/anti-slop-and-audit.md`](./references/anti-slop-and-audit.md) — 65-rule Anti-Slop Blacklist, WCAG 2.2 AA/AAA + APCA `Lc` thresholds, Complete CLS prevention, 16 steering modes, dual-pass audit protocol.
- **Automated offline slop scanner**: [`scripts/ui_slop_audit.py`](./scripts/ui_slop_audit.py) — Run `python3 <skill-dir>/scripts/ui_slop_audit.py <target-dir-or-file>` after building or before shipping.

---

## 1. Classify the Surface Mode First (Never Mix Modes)

Pick the mode **per screen/route**, never once for an entire company:

| Mode | Examples | Type Scale | Color Posture | Motion Budget | World Authority |
|---|---|---|---|---|---|
| **`Persuade`** | Landing pages, marketing, pricing, launches | Expressive (`1.25–1.333`, display `3–5×` body, max `6rem`) | Restrained, Committed, Full, or Drenched | 1 authored signature moment; 33–50% sections revealed max | World owns layout topology, cadence & imagery; working primary CTA above fold |
| **`Operate`** | SaaS apps, dashboards, editors, admin, tools | Fixed `rem` (`1.125–1.2`, no shrinking `clamp()` in sidebars) | **Restrained** (`≥90%` neutral so user data carries color) | Fast (`≤200ms`); **0ms** on keyboard/100×-per-day actions; no load choreography | World lends **ONLY 4 things**: type, palette, density, 1 signature detail — NEVER weird nav or custom widgets |
| **`Read`** | Docs, articles, changelogs, essays, blogs | Calm editorial (`16–18px` body, `1.55–1.65` lh, `60–75ch`) | Restrained high-contrast (`≥7:1` body target) | Micro-feedback only; zero scroll theater behind prose | World owns the frame (masthead, rail, code blocks); reading column stays spotless |
| **`Experience`** | Portfolios, galleries, interactive stories, Cosmos-like curation | Oversized display or gallery-quiet captions | Monochrome gallery or atmospheric drenched | Purposeful narrative choreography (`≥60fps`) | Artifact leads from Viewport 1; UI chrome recedes to hairline or floating pill |

---

## 2. Mandatory Design-Before-Code Contract

Before writing component CSS or markup for any new screen or redesign:

1. **Inspect existing truth first**: Read any existing `DESIGN.md`, `tokens.css`, Tailwind config, or component primitives. Reuse native HTML → headless accessible primitives (Radix / Base UI / React Aria / Ark / Vaul / cmdk) → custom ARIA only as last resort.
2. **State a crisp 6-line Direction Contract** (keep out of shipped HTML/comments/DOM):
   - **Mode & Job**: Surface mode (`Persuade` / `Operate` / `Read` / `Experience`) + the exact observable "done" action the visitor came for.
   - **Physical World**: One concrete physical-world referent (material, craft, ambient light — NEVER "modern, clean, sleek, minimal, premium").
   - **Palette & Ground**: Light vs dark derived from real usage environment; neutral tint family (`Graphite`, `Warm`, `Ink`, `Stone`, or domain-derived OKLCH) + 1 intentional accent (`≤5–10%` footprint unless Committed/Drenched).
   - **Typography**: 1–2 families max, scale ratio, `tabular-nums` for all data/prices/timers.
   - **Depth & Geometry**: Commit to **ONE** depth model (`hairline-grid` | `layered-ring` | `tonal-steps` | `liquid-glass-chrome`) + concentric radius scale (`inner = outer - padding`).
   - **Signature & Rejected Defaults**: 1 memorable real product moment visible above the fold + 3 obvious category defaults explicitly refused.
3. **Anti-Convergence Check**: If a competing brand could paste its name over your headline/layout without changing a thing (**Swap Test**), or if your direction drifted into either **Gen-1 Slop** (purple/indigo dark neon + 3-card icon grid) or **Gen-2 "Taste-Washed" Slop** (cream paper + italic Fraunces serif + terracotta + tracked-caps eyebrows), pivot at least two axes immediately. See [`references/aesthetic-directions.md`](./references/aesthetic-directions.md).
4. **Persist the System**: For multi-screen products or new apps, maintain a single normative `DESIGN.md` (with primitive → semantic tokens, component specs, state contracts, and evidence boundaries) updated in the same commit as code tokens.

---

## 3. The Non-Negotiable Craft Floor (Zero-Compromise Laws)

### Visual & Typographic Craft
- **Architectural Grids Over Card Soup** *(Linear / Stripe / Cosmos 2026 standard)*: Group related items with whitespace first, tinted surface steps second, and shared `1px` low-opacity hairline dividers (`rgba(255,255,255,0.08)` dark / `rgba(0,0,0,0.08)` light) third. **Never nest a card inside a card.** Never stamp heavy blurred drop shadows onto flat resting cards.
- **Tinted Neutrals & True Dark Mode**: Avoid raw `#000000` / `#FFFFFF` outside intentional Swiss/gallery worlds. Dark surfaces step subtly upward (`#08090A → #0F1012 → #141518 → #191A1D`, ~3–5% luminance steps) with `1px` top-edge specular highlights (`inset 0 1px 0 rgba(255,255,255,0.12)`) on raised controls and darker inset inputs. Never set gray text on colored backgrounds — tint it from the surface hue.
- **4-Level Text Hierarchy & Optical Polish**: Primary / Secondary / Tertiary / Muted text tokens. Unitless `line-height` (`1.02–1.12` display, `1.2–1.3` headings, `1.5–1.65` body); negative tracking ONLY at `≥24px` (`-0.01em` to `-0.04em` max); `text-wrap: balance` on headings, `text-wrap: pretty` on body; `max-width: 65ch` on prose; `tabular-nums` on every metric/price/table; `-webkit-font-smoothing: antialiased` on root.
- **Inline Lead-In & Honest Copy**: Replace stacked buzzword subheads with crisp inline lead-in contrast (`**Signals.** Understand what your customers actually want.`). Pass the **Copy Information Test** — cut every subtitle, eyebrow, and helper line that repeats a heading or narrates a toggle. Never fabricate metrics, testimonials, logos, or fake `"Sent!"` states without a real backend.
- **Icon & Imagery Integrity**: One SVG icon library (`1.5px` stroke at 24px, `2px` at 16px, `currentColor` only, fixed icon-box alignment, `-2px` optical padding on the icon side of buttons). **Zero emojis as UI icons.** Mask interactive product previews softly into the canvas instead of harsh boxes; never draw >64px primitive-shape SVG clip art where real UI, photography, or crisp schematics belong.

### Layout, Responsive & State Integrity
- **Proximity Ladder**: `inside control (4–8px) < between items (12–16px) < between groups (24–32px) ≤ container padding`. Always `≥2×` more space above a heading than below it. Every flex/grid text child gets `min-width: 0` (`minmax(0, 1fr)`).
- **Zero Viewport & Reflow Bugs**: Use `100svh` for marketing heroes, `100dvh` for app shells, `width: 100%` (never `100vw`), `overflow-x: clip`, `scrollbar-gutter: stable`. Must survive `320px` width and `200%` text zoom with zero horizontal scroll.
- **Complete 8-State Controls & 14-State Flows**: Every control handles `default`, `hover` (inside `@media (hover: hover) and (pointer: fine)`), `focus-visible` (instant `≥3:1` ring, never fades in), `active` (`scale(0.97)`), `disabled`, `loading` (widest-label `inline-grid` to prevent width jump), `selected`, and `error`. Every async view handles loading skeletons (after `≥300ms`), meaningful empty states, inline validation (on blur/submit, clearing live), server/offline recovery, double-submit guards, and extreme data (`0`, `1`, `1,000+` items, long strings, `+40%` i18n expansion).
- **Mobile & Touch Baseline**: `44×44px` touch floor (`48×48dp` Android), `16px` minimum input font-size on mobile (prevents iOS zoom), `touch-action: manipulation`, `env(safe-area-inset-*)`, floating bottom glass capsule docks (iOS 26 Liquid Glass strictly on functional chrome, NEVER on content cards; Android 16 Material 3 Expressive springs + `≥600dp` adaptive layouts).

### Motion & Accessibility Floor
- **The Frequency Gate**: Actions triggered `100+×/day` and ALL keyboard-initiated interactions (shortcuts, command palettes, arrow navigation, focus rings) get **ZERO animation**.
- **GPU-Composited Physics Only**: Animate ONLY `transform`, `opacity`, and `clip-path` (small `<20px` `filter` sparingly). **Never `transition: all`**, never animate `width`/`height`/`top`/`left`, never use `ease-in` on entrances, never start from `scale(0)` (use `0.95–0.98`), never use bounce/elastic on routine UI. Default curve: `cubic-bezier(0.22, 1, 0.36, 1)` (`150–250ms` enter, `60–70%` duration exit). Springs (`bounce: 0`) for interruptible state swaps; velocity-seeded springs (`bounce: 0.15–0.2`) strictly for drag releases.
- **WCAG 2.2 AA + APCA**: Body text `≥4.5:1` (`APCA Lc ≥75`), large text/UI boundaries/focus rings `≥3:1` (`Lc ≥45`). Semantic `<button>`, `<a href>`, `<dialog>`, `<label for>`. Gate spatial motion behind `@media (prefers-reduced-motion: no-preference)` (keep crisp opacity/color transitions — never global `0.01ms` kills). Honor `prefers-reduced-transparency` and `forced-colors` (`border: 1px solid transparent` alongside ring shadows).

---

## 4. Steering Vocabulary (Single-Word Modes)

When working on an existing interface, match the user's intent directly to these surgical passes (full playbooks in [`references/anti-slop-and-audit.md`](./references/anti-slop-and-audit.md)):

- **Create / Rethink**: `design` (new build from Direction Contract) · `adapt` (rethink layout/controls per device, pointer, RTL/i18n) · `onboard` (first-run empty states & time-to-value)
- **Diagnose**: `critique` (UX heuristics, cognitive load, Peak-End, Swap/Squint/Signature) · `audit` (technical WCAG 2.2, CWV/CLS, tokens, states, slop scanner)
- **Refine Aesthetics**: `deslop` (9-pass redline: Spacing → Color → Icons → Copy → Type → Layout → Details → Visuals → Motion) · `distill` (remove cards, chrome & visual noise) · `polish` (final micro-craft & optical alignment) · `bolder` (amplify existing system's strongest move) · `quieter` (de-escalate saturation, weight & travel)
- **Specialist Passes**: `colorize` · `typeset` · `layout` · `animate` · `clarify` (microcopy) · `harden` (edge cases, overflow, i18n, error recovery) · `optimize` (LCP/INP/CLS)

---

## 5. Mandatory Verification Before Shipping

Nothing ships unverified. Complete all 3 verification layers:

1. **Static Automated Audit**: Run `python3 <skill-dir>/scripts/ui_slop_audit.py <target>` and resolve every **P0 Floor** error and every unwaived **P1 Reflex** warning.
2. **Real-Browser Visual Check** (when previewable): Inspect live renders at **Desktop (`1440×900`)**, **Laptop Fold (`1280×800`)**, **Mobile (`390×844`)**, and **Narrow Reflow (`320px`)** in both Light/Dark (if supported) and `prefers-reduced-motion: reduce`. Confirm above-the-fold composition, zero horizontal overflow, real loaded fonts, zero broken images, and crisp focus rings.
3. **The 4 Principal Design Checks**:
   - **Squint Test**: Blur your eyes — does 1 clear focal hierarchy dominate without 5 competing boxes?
   - **Swap Test**: Replace the product name — could a generic competitor wear this page unchanged? If yes, increase specificity.
   - **Signature Test**: Point to the 1 unforgettable, product-authentic moment visible without scrolling.
   - **Information Test**: Read every label, eyebrow, badge, and helper sentence — cut every word that adds zero new facts.
