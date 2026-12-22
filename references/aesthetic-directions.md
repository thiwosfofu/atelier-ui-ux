# Aesthetic Directions, 2026 Live Benchmarks & `DESIGN.md` Contract

Use this guide when choosing visual direction, escaping AI template convergence, grounding aesthetics in real-world 2026 craft, or authoring a normative `DESIGN.md`.

---

## 1. Live 2026 Visual Benchmark Findings

Synthesized from live visual audits of **Cosmos (`cosmos.so`)**, **Behance**, **Pinterest**, **`recent.design` (Godly)**, **Awwwards Sites of the Day (2026)**, **Linear**, **Raycast**, **Stripe**, and **2026 iOS App Store screens** (`Cursor Mobile`, `Linear Mobile`, `Flighty`, `Ivory`):

### What Defines World-Class 2026 Interfaces
1. **Architectural Guide-Rails & Shared-Divider Bento Grids (`Linear`, `Stripe`)**:
   - Instead of 3 floating drop-shadow cards with wide gaps, wrap related features in a single architectural container bounded by `1px` low-opacity hairlines (`rgba(255,255,255,0.08)` dark / `#E2E8F0` light) divided internally by shared `1px` rules.
   - Snap interactive tabs and KPI selectors directly onto grid rails with a razor-thin `1px` active edge highlight.
2. **Gallery-Quiet Chrome Letting Content Own Color (`Cosmos`, `recent.design`)**:
   - Ultra-restrained monochrome chrome (`#FFFFFF`, `#F4F4F4` pills, `#111111` ink, `1px rgba(0,0,0,0.08)` borders, zero drop shadows).
   - Contrast tight radii (`2–4px`) on raw media elements against `12–16px` curated frames and `9999px` search/CTA pills.
   - Embed scoped tokens directly inside global search bars (`[collection thumb + title]`) alongside inline visual/color search triggers.
3. **Vignetted Interactive Product Previews (`Linear`, `Raycast`, `Behance Fleet Track / NeutronX`)**:
   - Dissolve live interactive product UI previews into the canvas (`#08090A` or `#F7F7F9`) via vertical gradient opacity masks — never paste raw rectangular screenshots or fake macOS traffic-light frames.
   - Pair hardware-inspired tactile controls (`⌘ K` keycap chips, interactive icon docks) with `1px` top-edge specular highlights (`inset 0 1px 0 rgba(255,255,255,0.16)`).
4. **Editorial "Inline Lead-In" Copy Rhythm (`Linear`, `Raycast`, `Stripe`)**:
   - Merge heading and descriptor into one scannable block using weight + luminance contrast (`#FFFFFF` / `#0A2540` lead-in + `#8A8F98` / `#425466` muted continuation) instead of generic stacked `<h3>` + `<p>` blocks.
5. **Tactile Physicality & Restrained Atmospheric Glows (`Behance`, `Pinterest`, `Cosmos`, `Awwwards`)**:
   - Light surfaces favor warm stone (`#F2F1EC` Cursor Mobile, `#F6F2E8` Cosmos paper, `#F8F8F6` Behance SKILLA) or crisp cool off-white (`#F7F7F9`) paired with ONE sharp functional accent (safety orange `#FF5A00`, acid lime `#C9F83B`, electric cobalt, or Stripe blurple confined strictly to backdrop plates behind pure `#FFFFFF` reading cards).
   - Dark surfaces step delicately through off-black obsidian (`#06070B → #08090A → #0F1012 → #141518 → #191A1D`) with targeted radial lighting tucked behind focal UI — never flooding body text.
6. **Floating Capsule Chrome & Compact Navigation (`Raycast`, `Linear Mobile`, `Cursor Mobile`, `Behance NeutronX`)**:
   - Desktop: Single-row `56–64px` top bar (`≤6` links) OR detached floating `1px`-bordered pill navbar (`16px` radius) OR narrow persistent left rail (`240px`) leaving `≥80%` viewport for content.
   - Mobile: Floating bottom glass pill docks (`4` destinations) paired with a detached circular primary/search button or floating bottom composer (`+ Plan, ask, build…`), replacing heavy edge-to-edge tab bars.
7. **Typography & Indexical Structure (`Awwwards`, `Behance`, `Cosmos`)**:
   - Tight negative tracking (`-0.025em` to `-0.04em`) on solid-ink neo-grotesque display heads; selective editorial serif revival for storytelling/fashion/culture (never by reflex on generic SaaS); `tabular-nums` for all telemetry/financial KPIs; whisper-quiet `1px`-outlined or translucent micro-badges (`4px` radius, `11–12px`, zero glow).

---

## 2. Anti-Convergence Direction Protocol

AI models fall into two traps: **Gen-1 Slop** (dark purple/cyan glow + 3-card icon-tile SaaS grid) and **Gen-2 "Taste-Washed" Slop** (cream `#F4F1EA` + italic Fraunces serif + terracotta `#D97757` + tracked-caps eyebrows). Break convergence systematically:

1. **Derive from the Physical World**: Before choosing tokens, list **5 concrete objects/spaces** from the product's real physical domain (e.g., for an aviation logbook: *sectional chart cyan, aluminum instrument bezel, cockpit night amber, matte checklist card, phosphor altitude tape*).
2. **Generate 7 Candidates Across ≥3 Material Families — Build #3–#7**:
   Never default to your first two instincts or the category's predictable opposite. Sample from physical-world material archetypes:
   - *Editorial & Print*: Swiss Grid Poster · Monotype Specimen · Architectural Monograph · Newsprint Broadsheet · Risograph Zine · Receipt / Thermal Ledger
   - *Hardware & Industrial*: Departure Board · Braun / Dieter Rams Instrument · Studio Display Monochrome · Precision Oscilloscope · Ceramic / Kiln Oxide · Teenage Engineering Panel
   - *Tactile & Atmospheric*: Sunlit Travertine & Frosted Glass · Botanical Field Herbarium · Deep-Sea Telemetry · Darkroom Contact Sheet · Gallery Plinth (`Cosmos` white)
3. **Commit to ONE Aesthetic World (Never Hybridize Contradictory Worlds)**:

| Aesthetic World | Ground & Surface | Typography | Accent & Depth | Breaks If You Add... |
|---|---|---|---|---|
| **1. Obsidian Precision** *(Linear / Raycast)* | `#08090A → #0F1012 → #141518` | Neo-grotesque (`-0.03em` display) + Mono metadata | 1 crisp signal + `1px` `rgba(255,255,255,0.08)` hairlines + `1px` top specular | Heavy drop shadows, neon glows, rainbow gradients |
| **2. Gallery Monochrome** *(Cosmos / Museum)* | `#FFFFFF` + `#F4F4F4` chips + `#111111` ink | Tight geometric sans; lowercase/title restraint | Zero accent on chrome — photography/artifacts carry all color; `1px` `rgba(0,0,0,0.08)` | Saturated chrome, thick card shadows, decorative icons |
| **3. Architectural Light** *(Stripe / Vercel)* | `#FFFFFF` + `#F8FAFC` tinted wells | Clean grotesque + tabular figures | Continuous `1px` guide rails; `4–8px` crisp radii; vivid mesh strictly as isolated backdrop plate | Rounded blob cards, colored body copy, clutter |
| **4. Warm Editorial Stone** *(Cursor / Craft)* | `#F2F1EC` / `#F7F4EE` stone + `#FFFFFF` inset | Humanist sans + selective serif (only where editorial) | Deep charcoal ink `#171614` + 1 grounded accent (cobalt, forest, oxblood) | Terracotta + italic Fraunces cliché, pure `#000` |
| **5. Swiss International** | `#FFFFFF` / `#F7F7F8` | 1 grotesque family; strict mathematical scale | 1 pure primary (`#E4002B`, `#FF4F00`, `#002FA7`); strict asymmetric grid + hairlines | Warm paper, serifs, grain, centered stacks |
| **6. Industrial Telemetry** | `#0B0C0A` matte carbon | Mono display + mono/grotesque UI (`tabular-nums`) | 1 instrument signal (`#00E676`, `#FFB800`, `#FF3B30`); `0–4px` radii, flat `1px` borders | Rounded pill cards, soft shadows, serif type |
| **7. Organic Tactile** | Earth tones (sage `#8B9D83`, clay `#B08B6E`, sand `#E8DCC7` — never cream `#F0–F8`) | Humanist serif + warm sans | `16–28px` radii, subtle `1–3%` SVG noise grain, `300–450ms` unhurried easing | Cold slate grays, sharp `0px` corners, pure `#000`/`#FFF` |
| **8. Liquid Glass Native** *(iOS 26 / Spatial)* | Opaque rich content layer + translucent floating chrome | SF Pro / Dynamic Type + bold left-aligned display | Translucent glass **ONLY** on nav/toolbars/floating pills; `35%` dark dimming on bright media | Glass cards inside glass, low-contrast text over photos |
| **9. Expressive Tactile** *(Android 16 M3E)* | 5 tonal `surfaceContainer` steps | Emphasized display + clean body | Harmonized dynamic palette + deliberate angular-vs-soft `MaterialShapes` + spring physics | Flat linear tweens, monotonous uniform rounded rectangles |
| **10. High-Contrast Neo-Brutalist** | Pure paper/primaries (`#FFFFFF`, `#000000`, bold signal) | Deliberate grotesque/display tension | Hard `4–8px` offset solid borders/shadows, stark exposed structure | Soft blurred shadows, pastel glassmorphism |

---

## 3. Section Rhythm & Opening Without Eyebrow Slop

Never default to `Hero → 3 Icon Cards → Split Feature → Testimonials → Pricing → Email CTA → 4-Col Footer`. Match page anatomy to the visitor's real job, keep marketing pages to **≤450–650 visible words** (≤80 words per 900px screen), and never repeat the same section separator consecutively.

### 12 Ways to Open a Section (Replacing Tracked-Caps Eyebrows)
1. **Air alone**: Generous top gap (`≥2×` bottom gap), heading flush left.
2. **Self-announcing heading**: Put the concrete subject in the first two words.
3. **Inline lead-in**: Heavier/higher-contrast phrase opening the first paragraph.
4. **Structural hairline / double rule**: Continuous architectural rail transitioning seamlessly into content.
5. **Change of ground**: Step onto a contrasting surface tone (`#FFFFFF → #F4F4F5` or `#08090A → #111215`).
6. **Graphic-scale real numeral**: `clamp(5rem, 14vw, 12rem)` ONLY when the number is real and is the point (year, issue, price).
7. **Genuine `<ol>` sequence**: True CSS `counter()` strictly for ordered steps.
8. **Caption below** media/UI instead of a label above it.
9. **Outer marginalia**: Metadata aligned in a dedicated outer grid column beside body text.
10. **Running head / folio**: Continuous chrome at the page edge that persists across sections.
11. **Sticky persistence**: Left-column heading stays fixed while right-column content scrolls past.
12. **Visual-first lead**: Let the live product UI or photograph open the band before a single word appears.

---

## 4. Normative `DESIGN.md` Contract Template

Maintain `DESIGN.md` at the repo root for any multi-screen product so every session emits identical tokens and patterns. Keep `DESIGN.md` strictly out of shipped HTML, comments, and client bundles.

```markdown
# DESIGN.md — [Product Name]

## 1. Direction & Visitor Modes
- **Creative North Star**: [One physical-world metaphor — craft, material, ambient light]
- **Surface Modes**: Marketing = `Persuade` | App = `Operate` | Docs = `Read`
- **Target Qualities**: [3 concrete words] | **Refused Defaults**: [3 banned clichés]
- **Signature Moment**: [The 1 unmistakable product-specific craft detail]

## 2. Color Tokens (OKLCH + Hex, Light & Dark)
| Role | Light | Dark | Functional Job | Min Contrast |
|---|---|---|---|---|
| `--bg-canvas` | `#...` | `#...` | Primary ground | — |
| `--bg-surface` | `#...` | `#...` | Elevated panels / rails | ≥1.3:1 step (dark) |
| `--bg-inset` | `#...` | `#...` | Inputs / wells | — |
| `--ink-primary` | `#...` | `#...` | Headings, active values | ≥7:1 (floor 4.5:1) |
| `--ink-secondary` | `#...` | `#...` | Body copy | ≥4.5:1 (APCA Lc 75) |
| `--ink-muted` | `#...` | `#...` | Metadata, hints | ≥4.5:1 (APCA Lc 60) |
| `--border-hairline` | `rgba(...)` | `rgba(...)` | Structural dividers | ≥3:1 for interactive edges |
| `--accent-primary` | `#...` | `#...` | Primary CTA, focus ring | ≥4.5:1 w/ `--accent-ink` |

*(Tailwind v4 rule: store full `oklch(...)` or `#hex` values in `:root`/`.dark`, NEVER bare HSL triplets, or `@theme inline` compiles to transparent.)*

## 3. Typography & Optical Rules
- **Families**: UI/Display `[Family]` · Mono `[Family]` (code/keys only)
- **Scale & Ratio**: `[1.2 / 1.25 / 1.333]` — list exact `size / unitless lh / weight / em tracking` per role
- **Numeric**: `font-variant-numeric: tabular-nums lining-nums` on all prices, KPIs, tables, timers

## 4. Layout, Spacing & Depth
- **Base Unit**: `4px` (`4, 8, 12, 16, 20, 24, 32, 48, 64, 96`)
- **Depth Strategy**: `[hairline-grid | layered-ring | tonal-steps]`
- **Concentric Radii**: `outer = inner + padding` (`sm: 6px`, `md: 10px`, `lg: 16px`, `pill: 9999px`)

## 5. Components & 8-State Contracts
- Record exact height (`sm 32 / md 40 / lg 48`), padding, radius, and all 8 states (`default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `selected`, `error`) once a pattern reaches 2nd real reuse.

## 6. Motion Language
- **Primary Enter**: `cubic-bezier(0.22, 1, 0.36, 1)` (`150–250ms`) · **Exit**: `60–70%` duration
- **Zero-Motion Zones**: Keyboard shortcuts, command palette open, core tab switches

## 7. Graphic Language & Copy Voice
- **Icon Set**: `[Lucide / Phosphor / SF Symbols]`, stroke `1.5px / 2px`, `currentColor` only
- **Copy Voice**: [Tone by stakes + banned buzzwords + locale rules]

## 8. Evidence Boundaries & Discrepancies
- Explicitly separate marketing vs. app vs. docs tokens so marketing gradients/blurple never bleed into `Operate`/`Read` screens. Log any intentional exception with rationale.
```
