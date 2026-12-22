# UX Psychology, Flow Engineering, Forms & Microcopy

Evidence-based HCI rules, KLM flow budgeting, 14-state unhappy-path coverage, form/checkout ergonomics, and crisp interface writing.

---

## 1. Quantitative HCI Laws (Actionable Thresholds)

| Law | Numeric / Engineering Rule |
|---|---|
| **Fitts's Law** | Acquisition time scales with distance/size. Minimum touch target: **`44×44pt`** (iOS) / **`48×48dp`** (Android) / **`24×24 CSS px`** WCAG 2.2 AA web pointer floor (or 24px non-overlapping center circle). Place primary CTA where the eye finishes scanning; isolate destructive actions spatially from frequent safe actions. |
| **Hick-Hyman Law** | Decision time rises logarithmically with options. Cap top-level nav at **`5–7` items**; strictly **`1` primary CTA per viewport/task region** (`4+` equal CTAs = defect); tuck `>3` secondary actions into an overflow menu. |
| **Miller's / Cowan's Law** | Working memory holds **`4–7` chunks**. Cluster form inputs into groups of **`3–5`** rather than flat 12-field walls. |
| **Doherty Threshold** | Acknowledge user actions in **`<400ms`** (ideal instant tactile/optimistic receipt **`≤100ms`**). Operations `>1s` show visible progress; `>10s` require status text, timeout handling, and a cancel/leave-and-return path. |
| **Jakob's Law** | Honor established mental models (`⌘K` command bar, Escape closes overlays, pull-to-refresh, standard tab semantics) unless a novel interaction is measurably faster and immediately recoverable. |
| **Peak-End Rule** | Users remember emotional peaks and endings — invest extra craft into **onboarding**, **error recovery**, **empty states**, and **completion confirmations**. |
| **Postel's Law** | Accept messy user input liberally (card/phone spaces, dashes, mixed case, pasted whitespace) and normalize silently behind the scenes. |
| **Tesler's & Von Restorff Laws** | Absorb irreducible complexity in smart defaults rather than user settings; keep `≥90%` of product chrome quiet so 1 distinctive focal action or alert stands out instantly. |

---

## 2. Flow Engineering: Happy Path Budgets (KLM) & 14 Unhappy States

### Keystroke-Level Model (KLM) Flow Audit
Compare flow options objectively before building:
- `K` (Keystroke) = `0.28s` · `P` (Point) = `1.1s` · `BB` (Click) = `0.2s` · `H` (Hand switch mouse↔kbd) = `0.4s` · `M` (Mental decision/new screen) = `1.35s`. A click on a new screen costs **`2.65s`**.
- **9 Friction-Reduction Levers** (ordered by leverage):
  1. **Remove step** (replace confirmation modal with instant action + Undo toast)
  2. **Infer / Default** (timezone, currency, locale, sensible pre-selection)
  3. **Defer** (progressive profiling — ask when the value is clear, not at signup)
  4. **Merge** (inline edit instead of opening a modal)
  5. **Smarter input** (visible radios over dropdown for `≤5` options; `autocomplete="one-time-code"`)
  6. **Shorten route** (deep-link notifications directly to the target item)
  7. **Eliminate waits** (prefetch on intent, optimistic UI, parallel requests)
  8. **Keyboard flow** (logical focus, `Enter` submits, `⌘K` jumps anywhere)
  9. **Eliminate context switches** (passkeys / magic links / browser autofill)
- **Endpoint Discipline**: Define the observable "done" screen first and delete every extra screen or branch past it. Distinguish *"received"* vs. *"completed"*; never claim *"Saved"* or *"Sent"* unless persisted and confirmed.

### Mandatory 14-State Unhappy-Path Matrix
Audit every flow step against all 14 states — a dead end with no recovery is a **P0 Blocker**:
1. **Loading**: Layout-matched skeletons sized to full **`line-height`** (not `font-size`), shown only after `150–300ms`; retain previous data (`keepPreviousData`) during filter/sort/page changes.
2. **Slow**: `>1s` working indicator; `>10s` honest status + cancel/retry.
3. **Empty**: Name what belongs here, why it matters, and offer **1 primary creation action**. Filtered empty states name the active query and offer `"Clear filters"`. **Never disguise a failed fetch as an empty state.**
4. **Validation Error**: Inline directly below/beside the invalid field (`aria-describedby` + `aria-invalid="true"`), preserve 100% of entered values, focus the first invalid field, and show a top summary on long forms.
5. **Server Error (`4xx`/`5xx`)**: `400` inline keeping input; `401` re-auth returning with draft intact; `403` state who grants access; `404` clear exit route; `429` show retry backoff; `500` isolate failing widget + retry button.
6. **Offline**: Explicit banner/inline failure + retry without losing user text.
7. **Permission Denied**: Hide unusable controls or explain clearly how to request access.
8. **Session Expired**: Mid-form re-authentication must never wipe unsaved draft state.
9. **Double Submit**: Guard in-flight triggers (`aria-busy="true"` + idempotent server key + `AbortController`).
10. **Refresh / Back / Deep Link**: Sync search, filters, sort, and pagination into URL query params; deep-linking mid-wizard redirects gracefully.
11. **Concurrent Edit**: Detect version conflict and show diff — never silently overwrite peer changes.
12. **Disabled Controls**: Prefer validating on submit over silently disabling Submit buttons; if a control must be disabled, explain *why* and *what unlocks it* (never attach hover-only tooltips to natively `disabled` elements — use adjacent text or `aria-disabled="true"`).
13. **Extreme Data & Stress**: Survive 1-char names, 90-char unbreakable emails (`overflow-wrap: anywhere`), missing optional fields (zero orphaned `—` separators), counts of `0` / `1` / `1,000+` (virtualize `>150` complex rows), broken images (`onError` → initials fallback via `Intl.Segmenter`), and `+40%` i18n string growth.
14. **Partial Bulk Success**: Name the exact failed items and provide a targeted `"Retry failed (3)"` action.

---

## 3. Forms, File Uploads & Checkout Craft

- **8-Step Form Order**: Remove → Infer → Default → Defer → Ask simply → Explain why → Validate humanely → Recover gracefully.
- **Persistent Visible Labels**: Always top-aligned `<label for>`. Placeholders show format examples ONLY — never replace labels. Mark the **minority** case (`"Optional"` when most fields are required).
- **Validation Timing**: Validate on **`blur`** or **`submit`** — never scold mid-keystroke (except non-blocking password strength/character counters). Once an error is shown, clear it **live** the instant the value becomes valid.
- **Input Ergonomics**:
  - Set exact `type`, `inputmode` (`numeric`/`decimal` for OTP/amounts/cards instead of `type="number"`), `autocomplete` (`email`, `one-time-code`, `cc-number`, `street-address`), `autocapitalize="none"`, `enterkeyhint`.
  - **Never block paste** (`onPaste` `preventDefault` breaks password managers and fails WCAG 2.2 SC 3.3.8).
  - Prefer a **"Show password"** toggle over a redundant confirm-password field.
  - Set `font-size: 16px` (`1rem`) minimum on mobile inputs to prevent iOS Safari focus zoom.
- **Drop Zones by Default**: Every file upload ships with both a visible drop zone AND a real `<button>`/"Choose file" trigger, showing accepted types/limits at rest, distinct non-color drag-over state (immune to child-element dragleave flicker), explicit rejection reasons, per-file progress, preview/replace, and safe prevention of accidental drops outside the zone (omit "drag" phrasing on touch-only devices).
- **Checkout Clarity**: Strip distracting navigation off-ramps; support guest checkout / post-purchase account creation; keep an editable order summary & final total visible; follow natural order (Contact → Delivery → Shipping → Payment → Review); keep promo codes tucked/secondary; state exact consequence on the final CTA (`"Pay $48.00"`).

---

## 4. UX Microcopy & Information Architecture

### The Copy Information Test
For every subtitle, eyebrow, helper line, or tooltip, ask: **"What specific fact would the user lose if this sentence disappeared?"**
- Delete page narration (`"Manage your notification preferences here"`).
- Delete toggle paraphrases (`"Turn dark mode on or off"`).
- Delete celebratory toasts for effects already visible on screen (**silent success**; reserve toasts for errors, background completion, and Undo).

### Exact Microcopy Rules
- **Verb + Object Buttons**: `"Delete project"`, `"Send invoice"`, `"Export CSV"` — never `"OK"`, `"Yes/No"`, `"Submit"`, `"Click here"`, or repeated bare `"Learn more"`.
- **Toggles Describe the ON State**: `"Send read receipts"` (never double-negative `"Disable read receipts"`).
- **Undo Beats Confirmation**: Execute reversible actions immediately with `"Project archived. Undo"`. Confirm ONLY irreversible, bulk, or multi-user destructive actions: title names action + object (never `"Are you sure?"`), body states exact consequence/count, primary button repeats verb + object (`"Delete 14 files"`), and require typing the name for workspace/repo deletion.
- **Human Errors (`What happened → Why → How to fix`)**: Zero blame, zero `"Oops!"`, zero exclamation marks, zero raw HTTP codes. Phrase hints positively (`"Use at least 8 characters"`).
- **Localizable Strings**: Never concatenate `"You have " + n + " items"` or hack `n === 1 ? "" : "s"`. Use `Intl.PluralRules`, `Intl.NumberFormat`, and `Intl.DateTimeFormat`. Switch relative timestamps (`"412 days ago"`) to absolute dates past 7 days.
- **Tone Scales With Stakes**: Warm/helpful (onboarding/milestones) → Neutral/concise (routine tools/settings) → Calm/plain, zero humor (errors/billing) → Explicit/serious (security/permanent deletion).
- **Match Pattern to Task**: **Tables** (compare, sort, filter, bulk-edit) · **Cards** (visually distinct, self-contained browsable items) · **Split View** (high-frequency list + detail without context loss) · **Wizard** (unfamiliar sequential flows — never for expert repeat work). Breadcrumbs reflect **hierarchy**, not click history.
