# Skills used on this repository

Copied unchanged from their official sources and pinned to a known version, so they cannot change under us. Each folder keeps its original licence.

| Folder | Source | Version / commit | Licence |
|---|---|---|---|
| `design-taste-frontend/` | https://github.com/Leonxlnx/taste-skill (`skills/taste-skill`) | 2.5.1, commit `952435f63acece7d2fcb4b4d3c1786c1c43603e0` | MIT |
| `web-design-guidelines/` | https://github.com/vercel-labs/agent-skills (`skills/web-design-guidelines`); rules from https://github.com/vercel-labs/web-interface-guidelines | agent-skills commit `5a37a6329fbad3666c3207392a6a7c0110e92efb`; rules commit `434b7f91364665f2f733b310ec54809bf8f37937` (SHA-256 checked) | MIT |
| `playwright-cli/` | https://github.com/microsoft/playwright-cli (`skills/playwright-cli`) | `@playwright/cli` 0.1.25, commit `bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2` | Apache-2.0 |
| `ponytail/`, `ponytail-review/`, `ponytail-audit/`, `ponytail-debt/` | https://github.com/DietrichGebert/ponytail (`skills/`) | commit `c01848810e995f356b91dfcf5d1d24fa8c5dda67` (14 Dec 2026) | MIT |
| `caveman/` | https://github.com/JuliusBrussee/caveman (`skills/caveman`) | commit `c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97` (8 Dec 2026) | Apache-2.0 |
| `unslop/` | https://github.com/theclaymethod/unslop (`SKILL.md`, `references/`, `presets/`, `scripts/`, `assets/`) | 2.3.0, commit `0f4a07f5ca8bb400b4d4450b00d67c6e4a30b85a` | MIT (stated in its README and SKILL.md; the repository has no separate licence file) |
| `claude-automation-recommender/` | https://github.com/anthropics/claude-plugins-official (`plugins/claude-code-setup`), Anthropic's official "Claude Code Setup" plugin | commit `2495147df4e7bba2ecf3365c8ddd2a5e0e3bf7c5` | Apache-2.0 |

`DESIGN.md` at the repository root follows the open format at https://github.com/google-labs-code/design.md (version alpha).

To update a skill: copy the new folder from the same source, review the changes, and update this table.

Notes:

- The taste skill needs Node 22+ and Chrome or Chromium to run its checks. It adds a finish check (a Stop hook) that only does anything after one of its own builds has been started in a folder (a `.taste-skill/` folder exists).
- The Playwright CLI is installed with `npm install` (it is listed in `package.json`); then run `npx playwright-cli`.
- Only the plain skill files were copied from ponytail and caveman. Their installers, hooks, status lines and background services were left out on purpose, so nothing runs on its own.
- `ponytail` switches itself on for coding tasks (smallest change that fully works). `caveman` only switches on when asked ("caveman mode", `/caveman`) and stays on until "stop caveman" or "normal mode". `unslop`'s helper scripts are local Python scanners; `wiki_sync.py` and `contribute.py` are for its own maintainers and are not needed.
- `claude-automation-recommender` is read-only: it suggests Claude Code hooks, skills and tools for a project and changes nothing.
