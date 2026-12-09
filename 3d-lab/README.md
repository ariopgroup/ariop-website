# 3D lab

A sandbox for the 3D and motion toolkit. It is **not** part of the live website: no page on
ariop.co.uk links to it or loads anything from it, it is marked `noindex`, and `robots.txt`
keeps search engines out. The live site stays plain HTML from `tools/build_site.py` until Bea
approves a specific design.

## Commands

```bash
npm install          # once
npm run 3d:dev       # live preview at http://localhost:5173
npm run 3d:build     # production bundle in 3d-lab/dist/ (git-ignored)
npm run 3d:check     # build, screenshot at 1440 and 390 px, fail on any third-party request or error
```

Screenshots land in `screenshots/3d-lab/`. Add `--reduced-motion` to the check
(`npm run 3d:build && node tools/check-3d-lab.mjs --reduced-motion`) to see the still version.

## The toolkit

All free. Versions are pinned exactly in `package.json`; update them on purpose, one at a time,
and re-run `npm run 3d:check`.

| Tool | Package (pinned) | Licence | Use it for | Example |
|---|---|---|---|---|
| Three.js | `three` 0.186.0 | MIT | The 3D engine under everything else. | `src/components/ThreeScene.jsx` |
| React Three Fiber | `@react-three/fiber` 9.8.2 | MIT | Writing Three.js scenes as React components. | `ThreeScene.jsx` |
| Drei | `@react-three/drei` 10.7.9 | MIT | Ready-made helpers: Float, ContactShadows, OrbitControls, useGLTF, RoundedBox. | `ThreeScene.jsx`, `BlenderModel.jsx` |
| GSAP | `gsap` 3.15.1 + `@gsap/react` 2.1.2 | GSAP Standard "no charge" licence (free for commercial use, all plugins) | Scroll-linked timelines (ScrollTrigger). | `GsapReveal.jsx` |
| Motion (formerly Framer Motion) | `motion` 15.0.2 | MIT | Small UI transitions: enter, hover, layout. Import from `motion/react`. | `MotionReveal.jsx` |
| Spline | `@splinetool/react-spline` 4.2.0 + `@splinetool/runtime` 2.0.235 | MIT (runtime); the Spline app has a free plan | Scenes designed visually in the Spline app. | `SplineScene.jsx` |
| Blender | nothing to install in the repo (free desktop app, GPL) | — | Modelling; export `.glb` and load it with Drei `useGLTF`. | `BlenderModel.jsx` |
| Liquid glass | `liquid-glass-react` 1.1.1 | MIT | Apple-style refractive glass on small panels or buttons. | `GlassPanel.jsx` |
| ShaderGradient | `@shadergradient/react` 2.4.20 | MIT | Animated mesh-gradient backgrounds in brand colours. | `BrandGradient.jsx` |
| Liquid Logo (Paper) | `@paper-design/shaders-react` 0.0.84 (`LiquidMetal`) | Apache-2.0 | Paper's Liquid Logo effect on the **official** logo file. | `LiquidLogo.jsx` |

Pick GSAP for long scroll stories and Motion for small interface movement; don't use both on
the same element.

`three` is held at 0.186.0 because ShaderGradient 2.4.20 still uses a shader chunk that
three 0.187 removed. Upgrade `three` only after ShaderGradient supports it.

## Brand and privacy rules (from DESIGN.md and CLAUDE.md)

- Colours come only from `src/brand.js` (Indigo, Coral, Ink, warm white). No violet or purple.
- Logos: import `assets/ariop-logo.svg` / `ariop-logo-white.svg` (or the division/icon files) as they are.
  Never redraw, trace or model the logo in 3D, and never use any `ariop-logo-standard*` file.
  Liquid Logo and liquid glass are treatments *around* the official file; each use needs Bea's approval.
- No request may leave ariop.co.uk. That means: no Drei `<Environment preset>` (downloads HDRs from a CDN),
  ShaderGradient with `lightType="3d"` (its `"env"` mode downloads HDRs), Spline scenes self-hosted as
  `.splinecode` (never a `prod.spline.design` URL), and the Draco decoder served from `./draco/`.
  `npm run 3d:check` fails if anything slips through.
- Every effect has a still version for `prefers-reduced-motion`, and important content never lives only
  inside a canvas (give it `aria-label` or real HTML).
- No stock photos, AI people, invented facts or new animations on the live site without Bea's approval.

## Spline (design app)

1. Design the scene at https://spline.design (free plan). Use brand colours only.
2. Export → Code → React, then download the `.splinecode` file (don't copy the hosted URL).
3. Save it as `3d-lab/public/spline/<name>.splinecode`.
4. Use `<SplineScene scene="./spline/<name>.splinecode" label="What the scene shows" />`.
5. Run `npm run 3d:check`. If the runtime calls `cdn.spline.design` (fonts, physics), remove that
   feature from the scene or self-host the file it asks for.

## Blender (desktop app)

1. Model in Blender (free, https://www.blender.org). Keep scenes light: under ~2 MB per `.glb` for the web.
2. File → Export → glTF 2.0. Format: glTF Binary (`.glb`). Include: selected objects, apply modifiers,
   +Y up. Compression: Draco on for large meshes.
3. Save as `3d-lab/public/models/<name>.glb`.
4. Use `<BlenderModel url="./models/<name>.glb" label="What the model shows" />`.
5. Run `npm run 3d:check`.

## Taking an effect to the live site (only after Bea approves it)

1. Make one small entry file per effect (for example `src/entries/home-hero.jsx`) that mounts into an
   element such as `<div data-ariop-3d="home-hero">` and leaves the existing static HTML in place as
   the fallback.
2. Build that entry into `assets/3d/` (a second Vite config with `build.outDir: '../assets/3d'` and
   that entry as `build.rollupOptions.input`), and commit the built files: GitHub Pages serves the
   repository as it is and does not run a build.
3. Add the mount element and `<script type="module" src="/assets/3d/....js">` in `tools/build_site.py`,
   run `python3 tools/build_site.py`, then `npm run screenshots` and `npm run 3d:check`.
4. Load 3D only where it earns its weight (the lab bundle is ~1.8 MB before gzip because it holds every
   tool; a single effect should be far smaller). Lazy-load canvases below the fold.
