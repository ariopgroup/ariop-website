# Working on ariop.co.uk

Static website of Ariop Group Limited, published by GitHub Pages from `main`.

## Before any design or front-end change

1. Read `DESIGN.md`. It describes the brand ("Light", chosen 16 Dec 2026 after onboardmeetings.com: white and soft lavender, deep indigo text, violet pill buttons, Indigo #23277A + Coral #FF6A4D as brand colours, Inter, the official Ascent wordmark). It wins over any skill's defaults.
2. Edit content in `tools/build_site.py`, run `python3 tools/build_site.py`, and commit the regenerated HTML. Shared styles are in `styles.css`.
3. Check the result with `npm run screenshots` (pages served from this folder) and look at the desktop (1440) and phone (390) pictures in `screenshots/local/`. `npm run screenshots:live` captures https://ariop.co.uk instead.

## Skills in `.claude/skills/`

| Skill | Use it for |
|---|---|
| `web-design-guidelines` (Vercel Web Interface Guidelines) | Reviewing pages for accessibility, forms, focus, typography and performance issues. Safe to run on the existing site at any time. |
| `playwright-cli` (Microsoft Playwright CLI) | Opening pages in a real browser, clicking through them, taking screenshots. |
| `design-taste-frontend` (Taste Skill 2.5.1) | Building **new** pages or product sites from scratch (for example a Labs product page). Not for restyling the current site. |
| `ponytail` (+ `ponytail-review`, `ponytail-audit`, `ponytail-debt`) | Keeping code changes as small and simple as possible; reviewing a change or the whole repository. |
| `unslop` | Making website copy, captions and documents read less like AI writing. Never let it change facts, prices, legal text or the company details. |
| `caveman` | Very short replies, only when Bea asks for "caveman mode". Default replies to Bea stay in plain, full English. |
| `claude-automation-recommender` (Anthropic's Claude Code Setup) | Suggesting Claude Code hooks, skills or tools for this repository. Read-only. |

### Rules that override the taste skill on this repository

The taste skill has its own house rules. On this site, `DESIGN.md` and these rules win:

- Keep the DESIGN.md palette (Indigo and Coral are the brand colours; violet is for buttons and highlights) and the self-hosted Inter font. Never load Google Fonts or other third-party files: the privacy notice promises no third-party requests.
- Keep the company number, registered office and Privacy links. UK company law requires them on the website.
- No stock or stand-in photographs, no invented facts, and no new animations or effects without Bea's approval.
- Do not run its deal/start scripts to pick new palettes, fonts or heroes for existing pages.

## 3D and motion toolkit (`3d-lab/`)

Three.js, React Three Fiber, Drei, GSAP, Motion (Framer Motion), Spline, Blender exports, liquid glass,
ShaderGradient and Paper's Liquid Logo are installed and pinned, with one working example each in
`3d-lab/src/components/`. Read `3d-lab/README.md` before using any of them.

- The lab is a sandbox; the live pages do not load it. The approved live effects are in `fx/` (built into
  `assets/fx/` with `npm run fx:build`, and the built files are committed). New effects need Bea's approval.
- Run `npm run 3d:check` after every lab change, and `npm run screenshots` after every `fx/` change. `3d:check` fails on any third-party request, because the privacy
  notice promises none (no Drei environment presets, no hosted Spline URLs, no CDN decoders).
- Colours from DESIGN.md only. Logo effects (Liquid Logo, glass) must load the official SVG
  file; never model, trace or redraw the logo.
- Every effect needs a reduced-motion still version.

## Never

- Redraw, recolour or replace the logos in `assets/`. Never use any `ariop-logo-standard*` file.
- Add trackers, cookies, analytics or external scripts.
- Commit `node_modules/`, `screenshots/` or `.taste-skill/` (they are git-ignored).
