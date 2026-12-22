# Motion Engineering, Interaction Physics & Gestures

Synthesized from Emil Kowalski (`emil-design-eng`, `animate`, `gestures`, `choreograph`, `animation-performance`), Jakub Krehel (`better-motion`), Apple WWDC web physics, Oil Motion, and Vercel React `<ViewTransition>`.

---

## 1. The Frequency Gate — Decide IF It Should Move First

Every animation must name one concrete purpose: **Feedback**, **Spatial continuity**, **State indication**, **Preventing jarring change**, **Explanation**, or **Delight** (rare milestones only).

| Usage Frequency / Context | Rule |
|---|---|
| **100+×/day & ALL keyboard actions** (shortcuts, command palettes like Raycast, arrow nav, focus rings, core tabs/list selection) | **ZERO animation. Ever.** (Exception: high-frequency command/context menus may skip enter and animate only exit; hover background swaps `≤150ms` opacity/color only.) |
| **Tens of times/day** (row hovers, frequent toggles, accordions) | Color/opacity `≤150ms` or remove movement entirely. |
| **Data visualizations & tables** | NEVER redraw from zero or animate counters on mount/refresh. Animate ONLY user-triggered deltas. |
| **Fast async loads (`<300ms`)** | Delay spinners/skeletons `150–300ms` so fast loads never flash; once shown, hold `≥300ms` to prevent flicker. |
| **Scroll reveals & idle loops** | Banned on `Operate`/`Read` apps. On `Persuade`, reveal `33–50%` of sections max (`14–16px` rise), never identical fade-up on every block. Max 1 peripheral ambient loop (`≥2s` period), paused off-screen (`IntersectionObserver`) and in hidden tabs (`visibilitychange`). |
| **Static fallback invariant** | Motion is NEVER the sole indicator of state — pair every transition with a static cue (color, icon, or label). |

---

## 2. Exact Curves, Durations & Spring Physics

**Never use `ease-in` on UI entrances** (delays the first frames the eye watches) and **never write `transition: all`**. Keep **1 primary enter curve + 1 faster exit curve** per surface:

| Context | Curve / Spring | Duration |
|---|---|---|
| **Default snappy UI enter** | `cubic-bezier(0.22, 1, 0.36, 1)` *(21.5% travel at Frame 1 / 16ms)* or `cubic-bezier(0.23, 1, 0.32, 1)` | `150–250ms` |
| **Accelerated exit** (always `60–70%` of enter) | `cubic-bezier(0.55, 0, 1, 0.45)` or `cubic-bezier(0.3, 0, 1, 1)` | `100–160ms` |
| **On-screen move / morph (`ease-in-out`)** | `cubic-bezier(0.77, 0, 0.175, 1)` | `200–300ms` |
| **iOS edge-attached sheet / drawer (CSS)** | `cubic-bezier(0.32, 0.72, 0, 1)` (floating drawer: `cubic-bezier(0.165, 0.84, 0.44, 1)` in `200ms`) | `350–500ms` |
| **Button press (`:not(:disabled):active`)** | `scale(0.97)` (`0.96–0.98`, never `<0.95`) with `ease-out` | `100–160ms` |
| **Tooltip / popover** | `scale(0.95–0.97)` + `opacity`, `transform-origin: var(--transform-origin)` | `125–200ms` |
| **Distance-scaled height resize** | `clamp(0.15s, Math.abs(Δheight) / 500, 0.27s)` | Dynamic |
| **Hold-to-confirm / progress / marquee** | `linear` (press `2s linear`, cancel snap-back `200ms ease-out`) | Asymmetric |
| **Critically damped spring (default UI)** | `{ type: "spring", duration: 0.3, bounce: 0 }` (`0.4` tabs/PiP, `0.45` drawer) | `300–450ms` |
| **Velocity-seeded drag release ONLY** | `{ type: "spring", duration: 0.5, bounce: 0.15–0.2 }` (button-closed same sheet = `bounce: 0`) | `400–500ms` |

### Why Cubic-Bezier Beats CSS `linear()` Springs on Clicks
- Zero-initial-velocity CSS `linear()` springs have slope `0` at $t = 0$ (moving only `1.8–5.2%` by 16ms vs. `21.5%` for `cubic-bezier(0.22, 1, 0.36, 1)`), which feels sluggish on button clicks.
- **Rule**: Use exponential `cubic-bezier` for clicks, hovers, and panels; reserve springs for velocity-carrying drag releases, gestures, and interruptible layout moves. **Never put springs on `color` or `opacity`.**

---

## 3. Scale, Origin, Blur & Clip-Path Craft

- **Never start from `scale(0)`**: Tooltips/popovers/dropdowns enter from `scale(0.95–0.97) + opacity: 0`; large modals from `scale(0.98–0.99)` (exiting to `0.99`).
- **Origin discipline**: Popovers/dropdowns expand from their trigger (`transform-origin: var(--transform-origin)`); modals stay `transform-origin: center`.
- **Short travel**: Text swaps `4–6px`; page transitions `8px`; dropdowns `8–16px`; exits `-12px translateY + opacity: 0` over `150ms`.
- **Contextual icon & label morphs** (Copy → Check, Play → Pause):
  - Icon crossfade: `opacity: 0 → 1`, `scale: 0.25 → 1`, `filter: blur(4px) → blur(0px)` over `300ms` (`bounce: 0` spring or `cubic-bezier(0.2, 0, 0, 1)`).
  - Label swap: `y: +6px → 0 → -6px` + `filter: blur(3px) → blur(0px)` over `220ms`. Never use `blur(>20px)` (expensive in Safari).
- **Zero-flicker card hover lift**: Never translate the hovered box itself (shifts out from under the cursor on edge hover). Translate an inner child inside `@media (hover: hover) and (pointer: fine)`:
  ```css
  @media (hover: hover) and (pointer: fine) {
    .card:hover .card-surface { transform: translateY(-2px); }
  }
  ```
- **Warm toolbar tooltips**: First tooltip waits `500–800ms` on hover (`0ms` on keyboard `:focus-visible`); once one tooltip in a toolbar is open, adjacent tooltips switch in `0ms` until pointer leaves the group.
- **Cross-aspect-ratio morphs & sidebars**: Never animate `width`/`height` or non-uniform `scale(sx, sy)` on text/media. Use uniform `scale(0.96 → 1)` + `clip-path: inset(...)`. For collapsing sidebars, fade inner content (`80–120ms`) or clip fixed-width inner content with `overflow: hidden` + `transform` so text never reflow-squishes.
- **Seamless synchronized tab indicator**: Duplicate the active tab row and animate `clip-path: inset(0 R% 0 L%)` (`250ms cubic-bezier(0.77, 0, 0.175, 1)`) so text contrast and background pill shift on the exact same pixel.
- **Pure CSS scroll-driven edge fade**:
  ```css
  @property --fade-t { syntax: '<length-percentage>'; inherits: false; initial-value: 0px; }
  @property --fade-b { syntax: '<length-percentage>'; inherits: false; initial-value: 0px; }
  .scroll-mask {
    mask-image: linear-gradient(to bottom, transparent 0, #000 var(--fade-t), #000 calc(100% - var(--fade-b)), transparent 100%);
    animation: fade-top linear both, fade-bottom linear both;
    animation-timeline: scroll(self y);
    animation-range: 0px 24px, calc(100% - 24px) 100%;
  }
  ```
- **Soft mask truncation over `...`**: `overflow: hidden; white-space: nowrap; mask-image: linear-gradient(to right, #000 80%, transparent);`.
- **Zero theme-toggle smear**: On manual dark/light switch, temporarily disable all transitions (`*,*::before,*::after{transition:none!important}`), force `void document.body.offsetHeight`, then remove on nested `requestAnimationFrame(() => requestAnimationFrame(...))`.

---

## 4. Interruptibility, Direct Manipulation & Touch Gestures

- **State changes on pointerdown/click, NEVER on animation end.** Delete `isAnimating` locks.
- **Prefer CSS transitions (`@starting-style` / `data-open`) & springs over `@keyframes`** for toggleable UI — transitions retarget smoothly mid-flight; keyframes snap-restart.
- **Clean overlay unmount**: Apply `pointer-events: none` immediately on close start so background clicks pass through; wait on `transitionend` (filtering exact `propertyName`) instead of brittle `setTimeout`.
- **Two-Phase Gesture Split**:
  1. **Track phase (pointer down)**: Strict **1:1** tracking via direct `el.style.transform` or `useMotionValue` (`transition: none` while `[data-swiping]`), preserving grab offset (`e.clientY - rect.top`), calling `setPointerCapture(e.pointerId)`, guarding single active `pointerId` against multi-touch, and cleaning up on **all 4 exit paths**: `pointerup`, `pointercancel`, `lostpointercapture`, and `window.blur`.
  2. **Release phase (pointer up)**: Dismiss if distance `≥40–50%` **OR** flick velocity `> 0.11 px/ms` (`> 500 px/s`). Hand velocity directly into a spring.
- **Apple Momentum Projection (exact exponential decay)**:
  ```ts
  // d = 0.998 (standard scroll/sheet) or 0.99 (snappier detent)
  const project = (vPxPerSec: number, d = 0.998) => (vPxPerSec / 1000) * d / (1 - d);
  // Pick snap point closest to currentPos + project(velocity)
  ```
- **Apple Rubber-Banding (for overscroll / drawer bounds)**:
  ```ts
  const rubberband = (overshoot: number, dim: number, c = 0.55) =>
    (overshoot * dim * c) / (dim + c * Math.abs(overshoot));
  ```
- **Spatial consistency**: Always enter and exit along the same axis (bottom toast → swipe down to dismiss).

---

## 5. Choreography, GPU Budget (`8.3ms` @ 120Hz) & React `<ViewTransition>`

- **Casting roles**: Assign each element **Lead** (moves first/furthest), **Support** (shorter), **Decoration** (fade/static), or **Static**. **Hard rule: One entrance per container** (never animate both a panel AND stagger its children).
- **Shrinking stagger gaps**: Uniform `i * 100ms` feels robotic. Use shrinking gaps (`0, 50, 90, 120ms`), total `≤240–300ms`, capped at first 5 items. Exits happen simultaneously, never reverse-staggered.
- **Compositor-only properties**: `transform`, `opacity`, `clip-path`. Swap animated `box-shadow` → opacity fade on a pre-rendered pseudo-element shadow layer.
- **Never drive drag transforms via parent CSS custom properties** (`--swipe-y` inherits and forces full-subtree style recalc on every frame). Mutate `el.style.transform` directly, never React `setState`.
- **Zero layout thrashing**: Batch DOM reads before DOM writes inside `requestAnimationFrame`; stop rAF loops when `|current - target| < 0.0005`. Use `will-change: transform` ONLY as a verified last resort, never globally.
- **React `<ViewTransition>` Rules (`vercel-react-view-transitions`)**:
  - Place `<ViewTransition>` **before** any DOM node (wrapping inside `<div>` breaks enter/exit).
  - Timing tokens: `--duration-exit: 150ms`, `--duration-enter: 210ms`, `--duration-move: 400ms`.
  - **Fix text morph raster ghosting**: `::view-transition-old(.text-morph) { display: none; }` and `::view-transition-new(.text-morph) { animation: none; object-fit: none; object-position: left top; }`.
  - **Keep page interactive during transitions**: `::view-transition { pointer-events: none; }`.
  - **Prevent pinned navbar `backdrop-filter` flash**: `::view-transition-old(persistent-nav) { display: none; }`. Never combine fade-out page exits with shared element morphs.
- **Reduced Motion (`prefers-reduced-motion`)**:
  - Gate spatial movement (`translate`, `scale`, `blur`) inside `@media (prefers-reduced-motion: no-preference)`.
  - **NEVER** blanket-override `animation-duration: 0.01ms !important` (breaks JS `transitionend` and destroys feedback). Keep crisp `120–180ms` opacity/color transitions.
  - Disable press scale with `scale: none; transform: none;` (**NOT `scale: 1`** — Chromium animates `none → 1`).
  - Note: Framer/Motion `<MotionConfig reducedMotion="user">` does NOT strip `filter: blur()`, so branch manually with `useReducedMotion()`.
