#!/usr/bin/env python3
"""
Atelier UI/UX — Zero-Dependency Offline Design Quality & Anti-Slop Auditor.

Scans HTML, CSS, SCSS, JS, TS, JSX, TSX, Vue, and Svelte files for deterministic
P0 (Floor), P1 (Reflex), and P2 (Finish) UI/UX, accessibility, motion, copy,
and AI-slop tells.

Usage:
    python3 ui_slop_audit.py <path-to-file-or-dir> [--json]
"""

from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, List, Tuple

SCAN_EXTENSIONS = {
    ".html", ".htm", ".css", ".scss", ".sass", ".less",
    ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".mdx",
}

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".nuxt",
    ".svelte-kit", "coverage", "__pycache__", ".venv", "venv", "vendor",
}

@dataclass
class Finding:
    severity: str   # P0_FLOOR | P1_REFLEX | P2_FINISH
    rule_id: str
    file: str
    line: int
    message: str
    fix: str
    snippet: str


# (severity, rule_id, file_types, regex, message, fix)
RULES: List[Tuple[str, str, set, re.Pattern, str, str]] = [
    # --- P0 FLOOR: Accessibility, Correctness & Hard Bans ---
    (
        "P0_FLOOR", "A11Y-ZOOM-LOCK", {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".astro"},
        re.compile(r"(user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b)", re.I),
        "Viewport blocks user pinch-to-zoom (WCAG 2.2 failure).",
        "Remove user-scalable=no / maximum-scale=1; use >=16px input font-size to prevent iOS zoom."
    ),
    (
        "P0_FLOOR", "A11Y-OUTLINE-NONE", {".css", ".scss", ".less", ".tsx", ".jsx", ".vue", ".svelte", ".html"},
        re.compile(r"outline\s*:\s*(none|0)\b", re.I),
        "Focus outline removed (`outline: none/0`). Verify a >=3:1 :focus-visible replacement exists.",
        "Keep focus indicators visible using `:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 2px; }`."
    ),
    (
        "P0_FLOOR", "A11Y-DIV-CLICK", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"},
        re.compile(r"<(div|span)\b[^>]*(onClick|@click|on:click)\s*=", re.I),
        "Non-semantic clickable `<div>` or `<span>` breaks keyboard navigation and screen readers.",
        "Use native `<button type=\"button\">` or `<a href>`."
    ),
    (
        "P0_FLOOR", "A11Y-PASTE-BLOCK", {".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(onPaste|addEventListener\(['\"]paste['\"])[^\n]{0,80}preventDefault", re.I),
        "Blocking paste breaks password managers and fails WCAG 2.2 SC 3.3.8.",
        "Allow paste on all text/email/password/OTP inputs and sanitize/normalize on change."
    ),
    (
        "P0_FLOOR", "MOTION-TRANSITION-ALL", {".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(\btransition\s*:\s*all\b|\btransition-all\b)", re.I),
        "`transition: all` / `transition-all` animates layout properties unpredictably and hurts INP/CLS.",
        "Explicitly list compositor properties: `transition: transform 200ms cubic-bezier(0.22, 1, 0.36, 1), opacity 200ms ease-out`."
    ),
    (
        "P0_FLOOR", "MOTION-LAYOUT-TRANSITION", {".css", ".scss", ".less"},
        re.compile(r"transition(?:-property)?\s*:[^;]*\b(width|height|top|left|right|bottom)\b", re.I),
        "Transitioning layout geometry (`width`/`height`/`top`/`left`) triggers main-thread reflows every frame.",
        "Animate `transform`, `opacity`, or `clip-path` instead."
    ),
    (
        "P0_FLOOR", "MOTION-001MS-KILL", {".css", ".scss", ".less"},
        re.compile(r"(animation|transition)-duration\s*:\s*0\.01ms\s*!important", re.I),
        "Blanket `0.01ms !important` reduced-motion kill breaks JS transitionend handlers and removes state feedback.",
        "Gate spatial motion inside `@media (prefers-reduced-motion: no-preference)` and retain subtle 120-180ms opacity/color transitions."
    ),
    (
        "P0_FLOOR", "LAYOUT-100VW", {".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(width\s*:\s*100vw\b|\bw-screen\b)", re.I),
        "`100vw` / `w-screen` includes the desktop scrollbar width and causes horizontal overflow.",
        "Use `width: 100%` (`w-full`) and `overflow-x: clip`."
    ),
    (
        "P0_FLOOR", "SLOP-PURPLE-GRADIENT", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(from-(indigo|violet|purple)-\d{3}[^\n]{0,60}to-(pink|fuchsia|purple|indigo|blue|cyan)-\d{3}|linear-gradient\([^\)]*(#6366f1|#8b5cf6|#7c3aed|#a855f7)[^\)]*(#ec4899|#3b82f6|#06b6d4|#8b5cf6))", re.I),
        "Classic Gen-1 AI purple/indigo-to-pink/blue gradient detected.",
        "Derive a grounded palette from the product's physical world; use solid high-contrast ink and tinted neutrals."
    ),
    (
        "P0_FLOOR", "SLOP-GRADIENT-TEXT", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(background-clip\s*:\s*text|-webkit-background-clip\s*:\s*text|\bbg-clip-text\b)", re.I),
        "Gradient-clipped headline text is a high-frequency AI template cliché and often fails contrast.",
        "Use solid high-contrast ink; create emphasis via scale, weight, and inline lead-in contrast."
    ),
    (
        "P0_FLOOR", "SLOP-EMOJI-UI-ICON", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"},
        re.compile(r"<(button|a|h[1-6]|span|li)[^>]*>\s*[🚀✨🔥💡⚡🎯💎🏆🎉👋🤖📊📈💰🔒🛡️🌟]\s*", re.U),
        "Emoji used as a UI icon or heading ornament.",
        "Use one consistent SVG icon library (Lucide, Phosphor, Heroicons, SF Symbols) with `currentColor`."
    ),
    (
        "P0_FLOOR", "COPY-AI-CAST", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"},
        re.compile(r"\b(Jane Doe|John Doe|Acme Corp|Acme Inc|Priya Raman|Priya Shah|Amara Okafor|Elara Vance)\b"),
        "Default placeholder/AI-cast persona or company name detected.",
        "Use domain-authentic realistic names or clearly marked `example.com` sample values."
    ),
    (
        "P0_FLOOR", "IMG-MISSING-ALT", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"},
        re.compile(r"<img\b(?![^>]*\balt\s*=)[^>]*>", re.I),
        "`<img>` element missing `alt` attribute (WCAG 1.1.1 failure).",
        "Add descriptive `alt=\"...\"` or `alt=\"\"` for purely decorative images."
    ),

    # --- P1 REFLEX: Strong AI Defaults (Fix or Explicitly Waive) ---
    (
        "P1_REFLEX", "SLOP-NEON-GLOW", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(box-shadow\s*:\s*0\s+0\s+(1[6-9]|[2-9]\d)px|shadow-\[0_0_(1[6-9]|[2-9]\d)px)", re.I),
        "Zero-offset wide glowing shadow (`0 0 >=16px`) reads as neon AI slop.",
        "Use 1px hairline borders, subtle luminance steps, or offset contact+ambient shadows on floating overlays."
    ),
    (
        "P1_REFLEX", "SLOP-PULSING-DOT", {".jsx", ".tsx", ".vue", ".svelte", ".html", ".css"},
        re.compile(r"\b(animate-pulse|animate-ping|animate-bounce)\b"),
        "Pulsing/pinging/bouncing utility animation detected (banned on static status badges/buttons; reserve pulse strictly for true loading skeletons).",
        "Remove decorative loops; if this is a loading skeleton, gate under `prefers-reduced-motion`."
    ),
    (
        "P1_REFLEX", "SLOP-TAILWIND-VIOLET", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(#6366f1|#8b5cf6|#7c3aed|\b(indigo|violet)-(500|600)\b)", re.I),
        "Default framework indigo/violet accent (`#6366f1`/`#8b5cf6`/`#7c3aed`) detected.",
        "Mix a bespoke OKLCH accent derived from the product's domain unless explicitly part of the client's brand."
    ),
    (
        "P1_REFLEX", "SLOP-CREAM-TERRACOTTA", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(#d97757|#f4f1ea|#faf7f2)", re.I),
        "Gen-2 'taste-washed' AI reflex color (`#F4F1EA`/`#FAF7F2` cream or `#D97757` terracotta) detected.",
        "Verify this palette was genuinely chosen for the brand rather than drifting into the default editorial AI look."
    ),
    (
        "P1_REFLEX", "SLOP-SIDE-STRIPE-CARD", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(border-left\s*:\s*[3-6]px\s+solid|\bborder-l-[48]\b)", re.I),
        "Thick colored left accent stripe on a card/callout is a common AI template cliché.",
        "Use consistent 1px hairline framing, tonal surface steps, or quiet whitespace hierarchy."
    ),
    (
        "P1_REFLEX", "LAYOUT-100VH", {".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"((?:min-)?height\s*:\s*100vh\b|\b(?:min-)?h-screen\b)", re.I),
        "`100vh` / `h-screen` clips behind mobile browser chrome or jumps during scroll.",
        "Use `100svh` for marketing heroes and `100dvh` for full-screen interactive app shells."
    ),
    (
        "P1_REFLEX", "MOTION-SCALE-ZERO", {".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte"},
        re.compile(r"(scale\(\s*0(\.0+)?\s*\)|scale:\s*0\b|\bscale-0\b)"),
        "Entering/exiting UI elements from `scale(0)` feels jarring and unnatural.",
        "Start overlays/popovers from `scale(0.95)` to `scale(0.98)` with `opacity: 0`."
    ),
    (
        "P1_REFLEX", "MOTION-EASE-IN-ENTER", {".css", ".scss", ".js", ".jsx", ".ts", ".tsx"},
        re.compile(r"(ease-in\b(?!-out)|cubic-bezier\(\s*0\.[4-9]\d*\s*,\s*0\s*,\s*1\s*,\s*1\s*\))"),
        "`ease-in` delays initial visual frames and feels sluggish on entrances (use only for fast exits).",
        "Use exponential ease-out `cubic-bezier(0.22, 1, 0.36, 1)` for UI entrances."
    ),
    (
        "P1_REFLEX", "TYPE-TRACKED-CAPS-LABEL", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(uppercase[^\n]{0,40}tracking-(wider|widest|\[0\.[1-9])|text-transform\s*:\s*uppercase[^\n;]{0,60}letter-spacing\s*:\s*0\.(0[5-9]|[1-9]))", re.I),
        "Small uppercase tracked-out label/eyebrow cliché detected.",
        "Use sentence case in the body face one step smaller with muted contrast, or open sections with air/inline lead-in."
    ),
    (
        "P1_REFLEX", "COPY-AI-BUZZWORD", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"},
        re.compile(r"\b(delve|tapestry|testament to|supercharge|turbocharge|unleash|game-changer|world-class|best-in-class|next-generation|cutting-edge|state-of-the-art|revolutionize|seamless(?:ly)?|effortless(?:ly)?|synergy|holistic|in today['’]s fast-paced)\b", re.I),
        "Generic Gen-1 AI marketing buzzword detected.",
        "Replace with concrete product nouns, verifiable facts, and verbs a real customer uses."
    ),
    (
        "P1_REFLEX", "COPY-OOPS-EXCLAMATION", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"},
        re.compile(r"\bOops[!.,]|\bWelcome back,\s*[A-Z]", re.I),
        "Patronizing error ('Oops!') or stock greeting headline ('Welcome back, ...') detected.",
        "Write calm, actionable error copy (what failed + how to fix) and lead dashboards with real data."
    ),
    (
        "P1_REFLEX", "CSS-ZINDEX-9999", {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".html"},
        re.compile(r"(z-index\s*:\s*999\d+|\bz-\[999\d+\])"),
        "Arbitrary `z-index: 9999+` escalates stacking wars.",
        "Define a named semantic z-index scale (`--z-header: 10`, `--z-overlay: 40`, `--z-toast: 50`)."
    ),

    # --- P2 FINISH: Micro-Craft & Polish ---
    (
        "P2_FINISH", "COPY-ARROW-GLUE", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"},
        re.compile(r"\b(Learn more|Get started|Explore more|Read more)\s*(→|&rarr;|->)", re.I),
        "Stock generic CTA label glued to a trailing arrow (`Learn more →`).",
        "Use a specific verb + object label (`View pricing`, `Create invoice`) without routine arrows."
    ),
    (
        "P2_FINISH", "COPY-THREE-DOTS", {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"},
        re.compile(r"(Loading|Searching|Saving|Processing)\.\.\."),
        "Three ASCII periods (`...`) used instead of typographic ellipsis (`…`).",
        "Use the real ellipsis character `…` (`&hellip;`)."
    ),
    (
        "P2_FINISH", "CSS-PURE-BLACK-WHITE", {".css", ".scss", ".less"},
        re.compile(r"(background(?:-color)?\s*:\s*(#000000|#000\b|black)\s*;)", re.I),
        "Pure `#000000` background can cause halation with bright white text unless intentional Swiss/Industrial.",
        "Consider tinted obsidian (`#08090A` / `#0F0F10`) via semantic surface tokens."
    ),
]


def iter_files(target: Path) -> Iterable[Path]:
    if target.is_file():
        if target.suffix.lower() in SCAN_EXTENSIONS:
            yield target
        return
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            p = Path(root) / name
            if p.suffix.lower() in SCAN_EXTENSIONS:
                yield p


def audit_file(path: Path, base: Path) -> List[Finding]:
    findings: List[Finding] = []
    ext = path.suffix.lower()
    rel = str(path.relative_to(base)) if base.is_dir() else path.name
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return findings

    lines = text.splitlines()
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("//") or stripped.startswith("/*"):
            continue
        for severity, rule_id, exts, pattern, msg, fix in RULES:
            if ext not in exts:
                continue
            if pattern.search(line):
                findings.append(
                    Finding(
                        severity=severity,
                        rule_id=rule_id,
                        file=rel,
                        line=lineno,
                        message=msg,
                        fix=fix,
                        snippet=stripped[:110],
                    )
                )

    # Whole-file check: animations/keyframes without prefers-reduced-motion
    if ext in {".css", ".scss", ".less"}:
        has_motion = bool(re.search(r"(@keyframes\b|animation\s*:|transition\s*:)", text))
        has_rm = bool(re.search(r"prefers-reduced-motion", text))
        if has_motion and not has_rm:
            findings.append(
                Finding(
                    severity="P0_FLOOR",
                    rule_id="A11Y-REDUCED-MOTION-MISSING",
                    file=rel,
                    line=1,
                    message="Stylesheet defines animations/transitions without a `prefers-reduced-motion` media query.",
                    fix="Gate spatial motion inside `@media (prefers-reduced-motion: no-preference)` or reduce motion cleanly under `prefers-reduced-motion: reduce`.",
                    snippet="(file-level check)",
                )
            )

    # Whole-file check: HTML missing lang or viewport
    if ext in {".html", ".htm"} and "<html" in text.lower():
        if not re.search(r"<html\b[^>]*\blang\s*=", text, re.I):
            findings.append(
                Finding(
                    severity="P0_FLOOR",
                    rule_id="A11Y-HTML-LANG",
                    file=rel,
                    line=1,
                    message="Document `<html>` tag is missing a `lang` attribute (WCAG 3.1.1).",
                    fix="Add `lang=\"en\"` (or the page's real BCP-47 language code) to `<html>`.",
                    snippet="<html>",
                )
            )
    return findings


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--json"]
    as_json = "--json" in sys.argv[1:]
    if not args:
        print("Usage: python3 ui_slop_audit.py <file-or-directory> [--json]", file=sys.stderr)
        return 2

    target = Path(args[0]).resolve()
    if not target.exists():
        print(f"Error: path does not exist: {target}", file=sys.stderr)
        return 2

    files = list(iter_files(target))
    all_findings: List[Finding] = []
    for f in files:
        all_findings.extend(audit_file(f, target))

    p0 = [x for x in all_findings if x.severity == "P0_FLOOR"]
    p1 = [x for x in all_findings if x.severity == "P1_REFLEX"]
    p2 = [x for x in all_findings if x.severity == "P2_FINISH"]

    score = max(0, 100 - len(p0) * 12 - len(p1) * 5 - len(p2) * 2)
    verdict = "SHIP" if len(p0) == 0 and len(p1) == 0 else ("FIX_REQUIRED" if len(p0) > 0 else "REVIEW_REFLEXES")

    if as_json:
        print(json.dumps({
            "target": str(target),
            "files_scanned": len(files),
            "craft_score": score,
            "verdict": verdict,
            "counts": {"P0_FLOOR": len(p0), "P1_REFLEX": len(p1), "P2_FINISH": len(p2)},
            "findings": [asdict(f) for f in all_findings],
        }, indent=2, ensure_ascii=False))
        return 1 if p0 else 0

    print(f"=== Atelier UI/UX Audit ({len(files)} files scanned) ===")
    print(f"Craft Score: {score}/100 | Verdict: {verdict}")
    print(f"P0 Floor (blockers): {len(p0)} | P1 Reflex (slop/defaults): {len(p1)} | P2 Finish: {len(p2)}\n")

    for group_name, group in [("P0 FLOOR (MUST FIX)", p0), ("P1 REFLEX (FIX OR WAIVE)", p1), ("P2 FINISH (POLISH)", p2)]:
        if not group:
            continue
        print(f"--- {group_name} ---")
        for item in group[:50]:
            print(f"  [{item.rule_id}] {item.file}:{item.line}")
            print(f"    Tell: {item.message}")
            print(f"    Fix:  {item.fix}")
            print(f"    Code: {item.snippet}")
        if len(group) > 50:
            print(f"  ... +{len(group) - 50} more findings")
        print()

    return 1 if p0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
