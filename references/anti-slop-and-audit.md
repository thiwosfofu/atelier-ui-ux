# Anti-Slop Blacklist, WCAG 2.2 / APCA, CLS Prevention & Steering Playbooks

The complete enforcement manual for eliminating Gen-1 and Gen-2 AI slop, meeting WCAG 2.2 AA/AAA + APCA + Core Web Vitals, and executing surgical design steering passes.

---

## 1. The 65-Rule Anti-Slop Blacklist

### A. Visual, Color & Surface Slop (1–15)
1. **Purple/indigo/violet-to-pink or cyan-on-dark gradients** (OKLCH hues `265°–330°`, Tailwind `indigo-500`/`violet-600`) when not brand-mandated.
2. **Gen-2 "Taste-Washed" Reflex**: Cream/parchment paper (`#F4F1EA`) + italic high-contrast serif (`Fraunces`/`Newsreader`) + terracotta (`#D97757`) on unthemed builds.
3. **Zero-offset chromatic glow halos** (`box-shadow: 0 0 24px rgba(139,92,246,0.5)`), floating aurora orbs, or radial spotlight fog behind text.
4. **Gradient text (`background-clip: text`)** across headlines, keywords, or KPI numbers.
5. **Side-tab colored border stripes** (`border-left: 4px solid accent` on rounded cards).
6. **Hairline + wide diffuse drop shadow** on every resting card in a row; mixing incompatible depth strategies.
7. **Decorative glassmorphism / `backdrop-filter`** stamped onto content cards or unreadable over busy photography.
8. **Pure `#000000` / `#FFFFFF` raw literals** outside token blocks or intentional Swiss/Gallery worlds.
9. **Gray text on colored backgrounds** (must tint secondary ink from surface hue).
10. **Broadsheet / Codex technical costume**: `>7` visible `1px` hairlines/viewport, 2-axis CSS grid-line backgrounds, or decorative repeating stripes with nothing functional under them.
11. **Different-hue "sidebar world"** or inconsistent neutral hues across elevation layers.
12. **White/pale slab panels slapped on dark/colored pages**, or colored ground slabs behind forms.
13. **Faked physical bevels/embossing** or hard offset `4px 4px 0` shadows outside genuine neobrutalism.
14. **Unthemed browser surfaces**: missing `::selection`, `caret-color`, `color-scheme`, or unstyled native `<select>` on dark Windows.
15. **Arbitrary `z-index: 9999`** instead of a named semantic z-index ladder (`header: 10`, `sticky: 20`, `overlay: 40`, `toast: 50`).

### B. Typography & Label Slop (16–26)
16. **Eyebrow kickers & hero biscuit pills** (`✨ Introducing v2.0`, tiny tracked ALL-CAPS label above every heading).
17. **Tracked-out ALL-CAPS micro-labels (`≤15px`, tracking `>0.03em`)** — use sentence case, body face, a step smaller.
18. **Decorative section ordinals** (`01 / 02 / 03`) on non-sequential marketing blocks.
19. **Single-word accented/italicized headlines** inside an otherwise roman heading.
20. **Monospace as costume** on non-code labels/captions when mono isn't the system's real material.
21. **Template punctuation**: `A · B · C` middle-dot strings, `Learn more →` glued arrows, decorative colored status dots before labels, `WORD — fragment` labels.
22. **Full-sentence `<h1>` blown up to `≥80px`** (`≥5` words wrapping 3+ lines) OR flat `<1.25×` heading-to-body ratio.
23. **Ultra-heavy `800–900` Latin display weights** or `<400` thin weights below `18px`.
24. **Crushed display tracking (`<-0.04em`)** or negative tracking on `<16px` text.
25. **Functional text under `11px`** (floor `12px` preferred) or prose lines exceeding `75–80ch`.
26. **Missing `tabular-nums`** on changing metrics, prices, countdowns, or financial tables.

### C. Layout, Chrome & Component Slop (27–38)
27. **Nested cards** (cards inside cards — zero exceptions).
28. **3-column icon-in-a-tinted-box-above-heading feature grid** (the #1 AI landing-page template).
29. **All-centered stacked hero + 3 features + testimonial trio + pricing + email capture + 4-col footer** template.
30. **Repeating split sections** (`≥3` alternating text-beside-image splits after the hero).
31. **Stat-strip / fake sparkline spam** (progress rings, mini bar charts, and `"+12%"` without reference period crammed into every tile).
32. **Hand-drawn macOS traffic-light window bars** or thick fake phone bezels (`>8px`) with floating satellite toast cards hovering beside them.
33. **Badge spam** (`PRO`, `New ✨`, `Beta 🚀`, `"Most popular"` on middle pricing tier, `"No card required"` under every button).
34. **Twin CTAs**: Identical CTA button visible in fixed header AND hero simultaneously.
35. **Stock email-capture close** on pages whose real job isn't a newsletter.
36. **Two `position: sticky; top: 0` layers colliding** (section headings sliding under fixed navbars).
37. **Missing `min-width: 0` / `minmax(0, 1fr)`** causing flex/grid overflow blowouts, or `100vh`/`100vw` scroll bugs.
38. **Modals used where inline disclosure or Undo belongs.**

### D. Icons & Imagery Slop (39–45)
39. **Emojis or Unicode symbols (`🚀 ✨ 🔥 ⚠️ 💡`) standing in for UI icons.**
40. **Sparkle `✨` for AI** or brand logo rendered as a gradient rounded square / glowing orb.
41. **Mixed icon libraries or inconsistent stroke weights** on the same screen.
42. **AI visual filler**: glossy 3D blobs, purple nebulas, liquid chrome, glowing brains, stock robots, unDraw/Humaaans flat isometric people.
43. **Primitive-shape inline SVG illustrations (`>64–120px`)** pretending to be art instead of real product UI, photography, or genuine data diagrams.
44. **Organic multi-vertex `clip-path` blobs** or hard-edged screenshots pasted onto mismatched dark/light backgrounds without masking.
45. **Built mockups pretending to be proof** when real screenshots/product UI exist, or broken/uncredited stock images.

### E. Motion Slop (46–52)
46. **`transition: all`** or animating layout properties (`width`, `height`, `top`, `left`, `margin`, `padding`).
47. **Identical fade-and-slide-up on every section**, scroll-jacking, gratuitous parallax, or auto-scrolling marquees with no hover/focus pause.
48. **Pulsing static dots (`animate-pulse` / `animate-ping`)**, fake blinking typing cursors, floating idle loops, or shimmering headings.
49. **Bounce/elastic easing on routine UI**, `ease-in` on entrances, or entering from `scale(0)`.
50. **Hover lift on every card** or translating the hovered container itself (edge-flicker bug).
51. **Animating 100×/day or keyboard-initiated actions**, fading in `:focus-visible` rings, or hiding content at `opacity: 0` when JS fails.
52. **Missing `prefers-reduced-motion` support** OR using destructive `animation-duration: 0.01ms !important` global overrides.

### F. Copy, Fake Data & Technical Slop (53–65)
53. **Gen-1 Buzzwords**: `delve`, `tapestry`, `realm`, `embark`, `beacon`, `paradigm`, `myriad`, `plethora`, `meticulous`, `elevate`, `unlock`, `unleash`, `empower`, `harness`, `supercharge`, `seamless`, `effortless`, `cutting-edge`, `revolutionary`, `transformative`, `holistic`, `next-generation`, `world-class`, `best-in-class`, `game-changer`, `synergy`, `leverage`, `reimagine`, `robust`, `unparalleled`, `magic`, `AI-powered`.
54. **Gen-2 Structural Copy Tells**: `≥3` aphoristic rebuttals (`"Not a feature. A platform."`, `"X. No Y."`), virtue self-labeling (`"honest"`, `"calm"`, `"thoughtful"`, `"intentional"`), em-dash saturation (`≥8`), `"-ing"` filler riders, `"In today's fast-paced world"`, greeting headlines (`"Welcome back! 👋"`), `"Oops!"`, exclamation marks in UI.
55. **Default AI Cast Names**: `Jane Doe`, `Priya Raman/Shah`, `Amara Okafor`, `Elara`, `Marcus`, `Sarah J.`, `Acme`, `Nexus`, `Lumen`, `Nimbus`, `Apex`, `Zenith`, `Vertex`, `Fieldnote`, `Kestrel`, `Halcyon`.
56. **Fabricated Proof & Fake Sends**: Invented `"Trusted by 10,000+ teams"`, `"3x faster"`, fake testimonials, or forms printing `"Sent!"` without a real backend request.
57. **`user-scalable=no` / `maximum-scale=1`** blocking pinch zoom.
58. **Blocking `onPaste`** on password/email/OTP fields.
59. **`outline: none` without a `≥3:1` `:focus-visible` replacement**, or focus obscured behind sticky headers (`scroll-padding-block-start` missing).
60. **`<div onClick>` / `<span onClick>`** instead of semantic `<button>` / `<a href>`.
61. **Unvirtualized lists `>150` complex items**, layout reads inside render, or `<img>` missing `width`/`height`/`aspect-ratio`.
62. **`loading="lazy"` on above-the-fold LCP hero images** (must use `loading="eager"` + `fetchpriority="high"`).
63. **Missing `aria-live="polite"`** on toasts/async status updates, or decorative `<svg>` missing `aria-hidden="true"`.
64. **Pre-disabling submit buttons blindly** or wiping entered form inputs on validation/server error.
65. **Hardcoded currency/dates/plurals** instead of `Intl.*` or missing `isComposing` IME guard on keyboard shortcuts.

---

## 2. WCAG 2.2 AA/AAA + APCA + Core Web Vitals Checklist

### Contrast & Accessibility Floors (Any Violation = P0 Blocker)
- **Normal text**: **`≥4.5:1`** WCAG AA (`≥7:1` AAA / APCA **`Lc 75`** body, **`Lc 60`** labels).
- **Large text (`≥24px` or `≥18.67px` bold), UI edges, meaningful icons, focus rings**: **`≥3:1`** (APCA **`Lc 45`**).
- **Text over photos**: Measure against darkest/brightest 5% of underlying pixels (apply scrim targeting `7:1` where lightness spread `>24`).
- **Touch/Pointer Targets**: `44×44px` ideal (`48×48dp` Android, `24×24px` WCAG 2.2 AA floor); expand small visual icon buttons via centered `::after` pseudo-element.
- **Reflow & Zoom**: Zero horizontal body scroll at **`320px` width** and **`200%` text resize** (`rem` units, `min-height`, never fixed text-box heights).
- **Dragging Alternative (WCAG 2.2 SC 2.5.7)**: Every drag/reorder/swipe must expose a single-pointer click or menu alternative.
- **Modal/Dialog**: Native `<dialog>.showModal()` (or `inert` background + focus trap + Escape close + return focus to trigger).
- **Color Independence**: Never convey status, errors, diffs, or selections by color alone — pair with icon, shape, or text.

### Core Web Vitals & Complete CLS (`≤0.1`) Prevention
- **LCP `≤2.5s`**: SSR initial HTML, preload hero image (`fetchpriority="high"`, `loading="eager"`, AVIF/WebP `srcset`), self-host/preload above-fold fonts.
- **INP `≤200ms`**: Break JS tasks `>50ms`, zero layout thrashing, `content-visibility: auto; contain-intrinsic-size: auto 400px;` on long feeds, virtualize large lists.
- **CLS `≤0.1` (Fix Causes, Never Hide Content)**:
  1. Metric-matched fallback `@font-face` (`size-adjust`, `ascent-override`, `descent-override`) + `font-display: swap`/`optional`.
  2. Explicit `width` & `height` (or `aspect-ratio`) on every image, video, iframe, avatar wrapper, and embed slot.
  3. Text skeletons sized to full **`line-height`**; `table-layout: fixed` on data tables.
  4. **Zero-jitter stateful buttons**: `display: inline-grid` stacking all button labels (`Save` / `Saving…` / `Saved`) in `grid-area: 1 / 1` with inactive states `visibility: hidden` so button width never jumps.
  5. **Zero bold-on-hover shift**: Reserve bold width via `::after { content: attr(data-text); font-weight: 600; visibility: hidden; height: 0; display: block; overflow: hidden; }`.
  6. `scrollbar-gutter: stable` on `html`; cookie-backed SSR auth/sidebar/theme state (no post-mount flash or banner injection).

---

## 3. The 16 Surgical Steering Modes

| Mode | Scope & Exact Procedure |
|---|---|
| **`design`** | Full Direction Contract → `DESIGN.md` → tokens → hero-first build → sections → `ui_slop_audit.py` + live browser check. |
| **`deslop`** | Triage (*Heavy* = full 9-pass, *Light* = polish audit hits only, *Clean* = max 2–3 micro-tweaks). Invariant 9-pass order: **1. Spacing → 2. Color → 3. Icons → 4. Copy → 5. Type → 6. Layout → 7. Details → 8. Visuals → 9. Motion**. |
| **`critique`** | Judge-only UX review: Nielsen's 10 Heuristics, cognitive load (≤4 chunks), Peak-End journey, 5 personas (power, first-timer, a11y, stress, distracted mobile), Swap/Squint/Signature tests. Output P0–P3 findings (`file:line`). |
| **`audit`** | Technical 0–20 score across Accessibility, Performance/CWV, Theming/Tokens, Responsive/i18n/Gestures, and Implementation Integrity + run `ui_slop_audit.py`. |
| **`polish`** | Final pre-ship craft pass preserving brand identity: optical alignment, cap-height trim, icon-side padding, concentric radii, focus rings, autofill/selection chrome, real punctuation. |
| **`distill`** | Ruthless subtraction: flatten card nesting, replace cards with whitespace/hairlines, cap type/color counts, move secondary controls into progressive disclosure. |
| **`bolder`** | Scoped amplification using ONLY the existing system's strongest moves (scale contrast, asymmetry, focal product moment) — zero unasked new fonts/colors. |
| **`quieter`** | De-escalate: lower saturation 15–30%, soften heavy weights (`800→600`), shorten motion travel (`40px→12px`), let tinted neutrals carry structure. |
| **`colorize`** | Architect OKLCH tonal ramps, verify AA/APCA pairs in light & dark, remove gray-on-color, ensure non-color state redundancy. |
| **`typeset`** | Rebuild scale ratio, fix leading/tracking/measure (`65ch`), apply `balance`/`pretty`/`tabular-nums`/`text-box-trim`, strip eyebrows & tracked caps. |
| **`layout`** | Fix proximity ladder, `min-width: 0`, container queries, heading rhythm (`≥2×` space above), sticky stacking, and DOM/focus order parity. |
| **`animate`** | Apply Frequency Gate, remove wasteful/keyboard animations, replace `transition: all` with `transform`/`opacity` + exponential ease-out, add reduced-motion handling. |
| **`clarify`** | Apply Copy Information Test, rewrite generic buttons to Verb+Object, upgrade errors to 3-part actionable copy, replace confirms with Undo, fix plurals via `Intl`. |
| **`adapt`** | Rethink layout/controls for Mobile (`390px`), Narrow (`320px`), Tablet (`600–840dp`), Desktop (`1440px+`), coarse vs fine pointers, Print, RTL/Turkish/CJK. |
| **`harden`** | Test all 14 Unhappy States (slow/offline/4xx/5xx/double-submit/deep-link/concurrent edit/extreme strings/`1,000+` rows/broken images). |
| **`onboard`** | Optimize time-to-value first run: 5-part actionable empty states, sample data marked honestly, skippable progressive guidance, versioned state keys. |
