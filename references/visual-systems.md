# Visual Systems: OKLCH Color, Typography Precision, Depth & Global i18n

Exact mathematical rules for color ramps, dark mode, optical typography, concentric geometry, depth, and international scripts (Latin, Turkish, RTL Arabic/Hebrew, CJK).

---

## 1. Perceptual Color Architecture (OKLCH)

Build color systems in **OKLCH** (perceptually uniform lightness `L`, chroma `C`, hue `H`) rather than HSL:

### A. Tonal Ramp Construction
- Hold perceived hue `H` constant end-to-end across a ramp.
- **Taper chroma near white and black** — uniform chroma at extremes causes muddy pastels and neon darks.
- **Finer light steps**: Space steps `50–200` by `0.04–0.05` OKLCH `L`; mid-ramp by `0.07–0.10` `L`. Drop adjacent steps closer than `0.03 L`.
- **Never use pure `#000000` or `#FFFFFF` at ramp ends** (unless intentionally executing Swiss/Gallery Monochrome) — avoids glare and halation.
- **Tinted neutrals**: Keep chroma at **`0.005–0.03`** (above `0.06` reads chromatic). Tint muted text from the surface hue, never flat mid-gray.
- **Semantic hue separation**: Hues within **`15°` OKLCH** read as the same color — keep status hues (success, warning, danger, info) `≥15°` away from the brand accent.
- **Avoid the banned AI violet zone**: Do not default to OKLCH hues **`265°–330°`** (`#6366F1`, `#8B5CF6`, `#7C3AED`) unless explicitly brand-supplied.
- **Wide-gamut safety**: Always declare sRGB fallback tokens before `@media (color-gamut: p3)` overrides.

### B. 4 Proven Tinted Neutral Starter Worlds
Keep **one neutral hue** across all surfaces; shift only lightness:

| World | Best For | Dark Mode Ramp (`sidebar → canvas → card → raised`) | Dark Text (`pri / sec / muted`) | Light Mode Ramp (`well → canvas → raised`) | Light Text (`pri / sec / muted`) |
|---|---|---|---|---|---|
| **Graphite** | Dashboards, dev tools, dense SaaS | `#0F0F10 → #141415 → #19191B → #232325` | `#EDEDED / #A1A1A6 / #85858B` | `#FAFAFA → #FFFFFF → #F4F4F5` | `#171717 / #525252 / #737373` |
| **Obsidian** *(Linear)* | Pro productivity, dark-first software | `#08090A → #0F1012 → #141518 → #1C1D21` | `#F7F8F8 / #8A8F98 / #62666D` | `#F8FAFC → #FFFFFF → #F1F5F9` | `#0F172A / #475569 / #64748B` |
| **Warm Stone** *(Cursor/Craft)* | Writing, consumer, food, editorial | `#12110F → #161513 → #1C1A18 → #262421` | `#F2EFE9 / #A8A29A / #7E7870` | `#F2F1EC → #FDFBF7 → #EFE9DF` | `#181715 / #57534E / #78716C` |
| **Deep Ink** *(Fintech/Telemetry)* | Night apps, audio, analytics | `#07080D → #0B0D14 → #11141C → #1A1E28` | `#F1F5F9 / #94A3B8 / #64748B` | `#F5F7FA → #FFFFFF → #ECEFF4` | `#0A2540 / #425466 / #697386` |

### C. Color Postures & Dark Mode Rules
- **4 Postures**: `Restrained` (`≤5–10%` accent; mandatory floor for `Operate`/`Read`), `Committed` (`30–60%` one signature color), `Full Palette` (`3–4` named roles), `Drenched` (ground itself is saturated color).
- **Dark Mode Is Composition, Not Inversion**:
  - Set `color-scheme: dark` on `<html>`, matching `<meta name="theme-color">`, and explicit `background-color` + `color` on native `<select>` (Windows legibility).
  - Lower accent chroma and desaturate semantic colors (`#4CC38A` positive / `#E5484D` negative on dark vs `#16A34A` / `#DC2626` on light).
  - Elevate via subtle luminance steps (`~3–7%`) + hairline borders (`rgba(255,255,255,0.06–0.10)`) + `1px` top-edge specular highlight (`inset 0 1px 0 rgba(255,255,255,0.12)`).
  - Keep **inputs slightly darker (inset)** than their parent surface; keep **sidebars on the canvas color** separated by a hairline (never a different hue world).
  - Off-white primary buttons (`#F4F4F5` w/ `#0A0A0B` ink) on dark themes often feel calmer and sharper than saturated buttons, reserving accent for selection and key states.
  - **Never gray text on colored surfaces** — tint secondary ink from the surface hue.
  - **Brand-colored marketing bands**: At most 1 section (`≤1.2` screens) at page end, muted (`OKLCH C 0.04–0.11`), content filling `≥43%`, NEVER behind a form.

---

## 2. Typography Precision & Optical Alignment

### A. Scale, Families & Hierarchy
- **Family cap**: `1` tuned sans family for `Operate`/`Read` (+ mono strictly for code/keys/commands); max `2` families for `Persuade`/`Experience`.
- **Avoid default AI display faces without strong reason**: `Inter`/`Roboto`/`Space Grotesk`/`Plus Jakarta Sans`/`Fraunces`/`Playfair` as default display clichés. Reserve serif for genuine editorial/cultural/brand identity, never default SaaS.
- **Mathematical Scale Ratios**:
  - `1.125–1.2` (`Operate` dense tools — fixed `rem`, never shrinking `clamp()` in sidebars)
  - `1.25` (Standard product UI: `12 · 14 · 16 · 18 · 22 · 28 · 44+`)
  - `1.333` (`Persuade` expressive: hero `3–5×` body, max `6rem`; keep `h1 ≤ 2 lines` and `<5` words if `≥80px`)
- **4-Level Hierarchy Beats Size Proliferation**: Max 3–5 sizes per view. A single `14px` text size carries 3 clear tiers via weight + contrast (`600 / primary`, `500 / secondary`, `400 / muted`).
- **Hard Size & Weight Floors**:
  - Body prose: `16px` (`1rem`) web, `14–15px` dense app UI, **`≥16px` on mobile inputs** (prevents iOS Safari auto-zoom).
  - Functional UI floor: **`12px`** preferred, **`11px` absolute hard floor** (never `8–10px` functional text).
  - Weight `≥400` below `18px` (`100–300` only at `≥28px` after contrast check). Avoid `800–900` ultra-heavy Latin headings (prefer `500–650`); CJK naturally uses `600–700`.

### B. Tracking, Leading, Measure & Wrapping
- **Unitless `line-height` always**: Display `1.02–1.12` (uppercase wrapping display `≥1.02`) · Headings `1.2–1.3` · Body `1.5–1.65` (anything wrapping `≥3` lines needs `≥1.4`).
- **Dark-mode halation compensation**: Add `+0.05` line-height and `+0.005em` tracking on light text over dark surfaces.
- **Size-specific tracking (ALWAYS `em`)**:
  - `<16px`: `0` (NEVER negative tracking on small text; NEVER tracked-out ALL-CAPS labels `≤15px` past `0.03em`).
  - `24–55px`: `-0.01em` to `-0.02em`.
  - `≥56px`: `-0.02em` to `-0.04em` (hard floor `-0.04em`).
- **Measure & Line Breaks**:
  - Cap prose at **`60–68ch`** (`45–75ch` absolute range; set `max-width` on the element carrying that font-size).
  - Headings & short centered copy: `text-wrap: balance`. Body paragraphs: `text-wrap: pretty`.
  - Long tokens (emails/URLs): `overflow-wrap: anywhere` (never `word-break: break-all` on headings).
  - Never justify narrow app columns without `hyphens: auto`.

### C. Optical Micro-Craft (What Separates Principal Design Engineers)
```css
/* 1. Root font smoothing — set ONCE on root, never per component */
html {
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  font-optical-sizing: auto;
}

/* 2. Tabular numerals on ALL dynamic metrics, prices, counters, tables */
.metric, td, time, .price {
  font-variant-numeric: tabular-nums lining-nums;
}

/* 3. Cap-height optical button centering (MUST be on inner block span, NOT inline-flex button) */
.btn-label {
  display: block;
  text-box: trim-both cap alphabetic;
}

/* 4. Optical icon padding — shave 2–4px on the icon side */
.btn { padding-inline: 16px; }
.btn:has(> [data-icon="start"]) { padding-inline-start: 14px; }
.btn:has(> [data-icon="end"])   { padding-inline-end: 14px; }

/* 5. Crisp underlines & browser chrome theming */
a { text-underline-position: from-font; text-decoration-thickness: from-font; }
::selection { background: var(--accent-selection); color: var(--ink-primary); }
input, textarea { caret-color: var(--accent-primary); }
input:-webkit-autofill {
  -webkit-box-shadow: 0 0 0 1000px var(--bg-inset) inset;
  -webkit-text-fill-color: var(--ink-primary);
}
```
- **Asymmetric glyph nudge**: Shift triangular play icons `translateX(2px)` (5–10% width toward visual lightness; physical — do NOT mirror in RTL).
- **Even-in-even pixel parity**: Center `16px` icons in `32px`/`40px` boxes (not `35px`) to avoid half-pixel subpixel blur.
- **No fake synthesis**: Use `font-synthesis: none` on loaded headings; never request `font-variant-caps: small-caps` on Google Fonts WOFF2 lacking `smcp`.
- **Real punctuation**: Curly quotes (`“ ”`), true apostrophe (`’`), ellipsis (`…`), non-breaking spaces before units (`10&nbsp;MB`, `⌘&nbsp;K`).

---

## 3. Depth, Hairlines, Layered Rings & Concentric Radii

Commit to **ONE** depth strategy across a product:

1. **Hairline Grid (`Linear` / `Stripe` / `Cosmos`)**:
   - `1px solid rgba(0, 0, 0, 0.08)` (light) / `1px solid rgba(255, 255, 255, 0.08)` (dark).
   - Keep visible `1px` divider lines `≤7` per `1440×900` viewport so the screen never dissolves into wireframe clutter.
2. **Adaptive Layered Ring Shadows (`Jakub` / `Ibelick`)**:
   - **Light elevated surface**:
     `box-shadow: 0 0 0 1px oklch(0 0 0 / 0.06), 0 1px 2px -1px oklch(0 0 0 / 0.06), 0 2px 4px oklch(0 0 0 / 0.04);`
   - **Light floating popover/modal** (max 2 ambient layers + ring):
     `box-shadow: 0 0 0 1px oklch(0 0 0 / 0.06), 0 4px 16px oklch(0 0 0 / 0.08), 0 16px 40px oklch(0 0 0 / 0.06);`
   - **Dark elevated surface**: Collapses cleanly to `box-shadow: 0 0 0 1px oklch(1 0 0 / 0.08);` (plus optional `inset 0 1px 0 oklch(1 0 0 / 0.10)`).
   - **Mandatory accessibility pairing**: Always add `border: 1px solid transparent;` alongside ring shadows so Windows `forced-colors` mode draws a visible boundary!
3. **Neutral Content Image Outlines**:
   - `outline: 1px solid oklch(0 0 0 / 0.1); outline-offset: -1px;` (light) or `oklch(1 0 0 / 0.1)` (dark) — pure black/white alpha only so bright edges never pick up a tinted fringe.
4. **Concentric Border Radius Formula**:
   - **`innerRadius = Math.max(4, outerRadius - padding - borderWidth)`**
   - Cap at **3 radius tokens** (`sm / md / lg`) plus `0` and `9999px`. Never reuse the exact same radius on a card and a nested element inside it.
5. **Iconography Rules**:
   - Single icon set (`Lucide` / `Phosphor` / `Heroicons` / `SF Symbols`), `currentColor` only, max 2 stroke weights (`1.5px` beside regular text, `2px` beside semibold/small 16px icons), max 3 sizes (`16 / 20 / 24px`), outline at rest → filled when active, fixed icon-box width in menus/sidebars so text labels align on a razor-vertical rail.

---

## 4. Layout Geometry, Container Queries & Global i18n

- **Proximity Ladder**: `within control (4–8px) < between items (12–16px) < between groups (≥2× item gap: 24–32px) ≤ container padding (24–32px desktop, 16–20px mobile)`. Container padding is **never** smaller than internal gaps.
- **Borderless Control Clearance**: `≥12px` between bordered buttons; `≥24px` between visible glyphs of borderless text/icon actions.
- **Component-Scoped Container Queries**: Inside reusable cards/widgets, prefer `@container` (`container-type: inline-size` on a definite-width wrapper) over viewport `@media`.
- **Logical Properties Everywhere**: Use `margin-inline`, `padding-block`, `inset-inline-start`, `text-align: start` (keep physical `safe-area-inset-left/right` and `translateX` with `[dir="rtl"]` overrides). Visual order MUST equal DOM order (no `order` / `row-reverse` accessibility traps).
- **Turkish (`tr`) & European Expansion**:
  - Budget **`+30–40%`** horizontal text expansion (German/Turkish/Russian labels) without clipping or button wrapping (`white-space: nowrap` + concise copy).
  - Always use locale-aware casing: `str.toLocaleUpperCase('tr-TR')` (`i → İ`, `I → ı`, never bare `.toUpperCase()`).
- **RTL (`ar` / `fa` / `ur` / `he`)**:
  - `<html dir="rtl">`, **zero `letter-spacing` on Arabic** (breaks cursive ligatures), no fake italic, Arabic body `line-height: 1.6–1.8` (headings `1.3–1.4`), Hebrew headings `1.15–1.25` (room for descenders `קךןףץ`).
  - Wrap mixed Latin/URLs in `<bdi>` (`unicode-bidi: isolate`) and signed figures (`+12%`) in `<bdi dir="ltr">`. Email/URL/code inputs remain `dir="ltr"` with `text-align: end`. Preserve ZWNJ (`U+200C`) in Persian/Kurdish.
- **CJK (`ja` / `ko` / `zh`)**:
  - Native script stacks (`Pretendard`, `Noto Sans JP/SC/TC`), headings `600–700`, body `line-height: 1.5–1.7`, no italic, Korean `word-break: keep-all; overflow-wrap: anywhere;`, Japanese/Chinese `line-break: strict;`, and guard keyboard shortcuts against IME composition (`if (e.isComposing || e.keyCode === 229) return;`).
