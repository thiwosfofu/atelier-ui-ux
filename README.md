# Atelier UI/UX — Master Design & Interface Engineering Skill

A comprehensive, progressive-disclosure Agent Skill (`SKILL.md` + 6 deep reference guides + zero-dependency Python anti-slop auditor) synthesized from 40+ top GitHub UI/UX design skills (*Anthropic `frontend-design`, `impeccable`, `taste-skill`, `ui-ux-pro-max`, Emil Kowalski, Jakub Krehel, Vercel, Hallmark, Unslop, Interface Design, Google Stitch, Mobile iOS/Android*) and live visual audits of modern 2026 apps and galleries (*Cosmos, Behance, Pinterest, `recent.design`/Godly, Awwwards, Linear, Raycast, Stripe*).

## Structure

```text
atelier-ui-ux/
├── SKILL.md                             # Main agent skill entrypoint
├── references/
│   ├── aesthetic-directions.md          # 2026 live benchmarks, 10 Aesthetic Worlds, DESIGN.md template
│   ├── visual-systems.md                # OKLCH ramps, dark mode, optical typography, concentric radii, i18n
│   ├── motion-and-interactions.md       # Frequency Gate, curves/springs, gestures, 120Hz GPU, View Transitions
│   ├── ux-psychology-and-flows.md       # HCI laws, KLM budgets, 14 unhappy states, forms/checkout, microcopy
│   ├── mobile-platform-native.md        # iOS 26/27 Liquid Glass, Android 16 Material 3 Expressive, Mobile Web
│   └── anti-slop-and-audit.md           # 65-rule Anti-Slop Blacklist, WCAG 2.2/APCA, CLS, 16 steering modes
└── scripts/
    └── ui_slop_audit.py                 # Zero-dependency offline P0/P1/P2 static UI/UX & slop auditor
```

## Installation

### Project-local (Antigravity / Claude Code / Cursor / Codex)
```bash
git clone https://github.com/thiwosfofu/atelier-ui-ux.git .agents/skills/atelier-ui-ux
```

### Global (all projects in Antigravity)
```bash
git clone https://github.com/thiwosfofu/atelier-ui-ux.git ~/.gemini/config/skills/atelier-ui-ux
```

### Vercel Skills CLI
```bash
npx skills add thiwosfofu/atelier-ui-ux
```

## Running the Offline Auditor
```bash
python3 .agents/skills/atelier-ui-ux/scripts/ui_slop_audit.py ./src
```
