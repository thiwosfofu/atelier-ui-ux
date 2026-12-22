# Mobile & Platform-Native Craft (2026: iOS 26/27, Android 16 & Mobile Web)

Platform-specific standards for Apple **iOS 26/27 Liquid Glass**, Google **Android 16 Material 3 Expressive**, adaptive foldables/tablets, and **"Feels Installed" Mobile Web**.

---

## 1. iOS 26/27+ Liquid Glass (SwiftUI / UIKit / Apple HIG)

### The #1 Law: Strict Two-Layer Hierarchy
- **Functional / Navigation Layer (Liquid Glass)**: Tab bars, toolbars, floating action pills, compact overlays, sheets, inset sidebars.
- **Content Layer (Opaque)**: Cards, list rows, tables, media, reading panes.
- **NEVER apply Liquid Glass to content cards. NEVER stack glass on glass.** Remove custom opaque backgrounds behind native tab/navigation bars so system glass refracts cleanly.

### Execution Details
- **Glass Variants**: Use **Regular** glass by default (automatic blur + dynamic luminosity adaptation). Use **Clear** glass ONLY over rich full-bleed photos/video, paired with a **`35%` dark dimming layer** when bright media scrolls underneath.
- **Group Controls in `GlassEffectContainer`**: Always wrap adjacent glass buttons/capsules in `GlassEffectContainer` so they share a single GPU render pass and morph/merge fluidly. Apply `.interactive()` ONLY to primary tappable glass controls (GPU cost).
- **Floating Capsule Navigation & Scroll-Edge Craft**:
  - Adopt floating bottom capsule tab bars (3–5 core destinations) paired with a detached circular search/action button (as seen in 2026 `Linear Mobile` and `Cursor Mobile`).
  - Tab bars shrink to compact form on scroll-down and expand smoothly on scroll-up; content scrolls beneath chrome with soft scroll-edge blur transitions.
  - Action sheets and alerts spring directly **from their triggering control**, not blindly from the bottom screen edge.
- **Geometry, Tint & Typography**:
  - Match hardware corner curvature with `ConcentricRectangle`; inset half-sheets use larger corner radii and generous vertical padding.
  - **Sparing tint on glass**: Reserve tinted glass for **1** prominent completion action (e.g., `Done`) or live status — keep brand color primarily on the content layer.
  - **Title-case section headers (NO ALL-CAPS)**, `≥11pt` absolute minimum, left-aligned expressive headlines, full **Dynamic Type** scaling via SF Pro body.
  - **SF Symbols 7**: Favor crisp symbols over verbose text in toolbars; use Draw / Variable Draw / Magic Replace transitions.
- **Multimodal Haptics**: Fire subtle light impact on glass materialization and medium impact **on the exact same frame** as morph completion.
- **Mandatory iOS 26/27 Accessibility Verification**:
  - Verify `4.5:1` / `3:1` contrast against **scrolling** content (prevent rapid dark/light "blinking UI" flips).
  - Test **both** Clear and Tinted user Liquid Glass settings (iOS 26.1 / iOS 27 opacity slider), **Reduce Transparency** (clean opaque `.identity` fallback), **Reduce Motion** (disable morphing/lensing/elastic), **Increase Contrast**, Light & Dark appearances, and `44×44pt` touch targets.

---

## 2. Android 16+ Material 3 Expressive (Jetpack Compose)

### Physics, Shape & Visual Emphasis
- **Springs Everywhere — Zero Linear Tweens**: Replace `tween(durationMillis)` with `MaterialTheme.motionScheme`:
  - **Spatial specs** (expressive bounce, damping `~0.6`): position, size, rotation, shape morphs (`fastSpatialSpec` for switches/buttons, `defaultSpatialSpec` for sheets/drawers, `slowSpatialSpec` for full-screen transitions).
  - **Effects specs** (critically damped, damping `= 1.0`): **color and opacity ONLY** — never put spatial bounce on alpha or color.
- **Deliberate Shape Variety & Morphing**:
  - Pair soft shapes with angular tension using the 35 `MaterialShapes` (`Pill`, `Diamond`, `Cookie9Sided`, `SoftBurst`, `Clover4Leaf`, etc.) and smooth `Morph` between `RoundedPolygon` states.
  - **FABs default to rounded squares**, not flat circles.
  - Limit expressive hero combinations (e.g., bold `headlineLargeEmphasized` + shape morph + vivid container) to **1–2 focal moments per screen**; keep surrounding chrome calm.
- **48-Role Color & 30-Style Typography**:
  - Use all **48 `ColorScheme` roles**, including **12 fixed accents** (invariant across light/dark) and **5 `surfaceContainerLowest` → `surfaceContainerHighest`** tonal elevation levels (replacing legacy white-opacity dark elevation). Support Android 12+ `dynamicLightColorScheme` / `dynamicDarkColorScheme` harmonized via Material Color Utilities.
  - Pair **15 `*Emphasized` typography tokens** with standard body styles for scannable hierarchy.
- **Modern Component Replacements**:
  - `SegmentedButton` → **`ButtonGroup`**
  - `BottomAppBar` → **Docked / Floating Toolbar**
  - Stacked mini FABs → **`FloatingActionButtonMenu`** (`ToggleFloatingActionButton`)
  - Adopt **`SplitButtonLayout`**, wavy progress indicators, and polygon-morphing **`LoadingIndicator`**.
- **Mandatory Edge-to-Edge, Predictive Back & Foldables (`Android 16`)**:
  - Handle full edge-to-edge `WindowInsets` and honor system **Predictive Back** gesture previews.
  - Android 16 ignores fixed portrait orientation locks on screens **`≥600dp`** → implement adaptive Window Size Classes unconditionally:
    - **Compact (`<600dp`)**: Bottom navigation bar, single pane.
    - **Medium (`600–840dp`)**: Navigation rail, dual-pane list/detail.
    - **Expanded (`≥840dp`)**: Permanent navigation drawer, multi-pane workspace.
- **Android Performance & Accessibility**: Keep `48×48dp` minimum hit targets even mid-morph; read animated values inside `graphicsLayer { ... }` lambdas to avoid Compose recomposition; fall back to `snap()` / Standard motion when `ANIMATOR_DURATION_SCALE == 0`; support `UiModeManager.getContrast()`.

---

## 3. Mobile Web "Feels Installed" Baseline

Ship these exact foundations before building the first component (never UA-sniff — rely on CSS feature media queries and test on real touch devices):

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content" />
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff" />
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#08090a" />
<meta name="color-scheme" content="light dark" />
```

```css
html {
  -webkit-tap-highlight-color: transparent;
  -webkit-text-size-adjust: 100%;
  overflow-x: clip;
  scrollbar-gutter: stable;
}

/* Suppress desktop rubber-banding without breaking mobile pull-to-refresh */
@media (pointer: fine) {
  html { overscroll-behavior: none; }
}

/* Isolate inner scrollers, sheets, and modals cleanly */
.sheet, .modal, .drawer {
  overscroll-behavior: contain;
  padding-bottom: env(safe-area-inset-bottom, 0px);
}

/* Kill sticky hover states on touchscreens */
@media (hover: hover) and (pointer: fine) {
  .interactive:hover { background: var(--bg-hover); }
}

/* Instant tap response & clean gesture axes */
button, a, [role="button"] {
  touch-action: manipulation;
  user-select: none;
  -webkit-touch-callout: none; /* ONLY on controls, never on body! */
}
.horizontal-carousel { touch-action: pan-y; }
.vertical-sheet      { touch-action: pan-x; }

/* Prevent iOS Safari input auto-zoom WITHOUT blocking user pinch-zoom */
@media (pointer: coarse) {
  input, textarea, select { font-size: 16px; }
}
```

- **Viewport Units**: Use **`100svh`** for marketing heroes (never jumps when mobile URL bars collapse), **`100dvh`** for full-screen app shells/drawers (tracks virtual keyboard via `interactive-widget=resizes-content`), and **`width: 100%`** (never `100vw`, which causes horizontal scrollbars on desktop).
- **Never Block Pinch-to-Zoom**: `user-scalable=no` and `maximum-scale=1` are strict WCAG 2.2 P0 accessibility failures.
- **Thumb-Zone & Safe-Area Ergonomics**: Place primary frequent navigation and composers in the lower third with `env(safe-area-inset-bottom)` clearance; keep primary mobile headers single-row (`≤56px`) with direct `Log in` / action access alongside a crisp 2-line (`=`) menu trigger.
