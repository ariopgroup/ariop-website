---
version: alpha
name: Ariop Group — Glow
description: Design system of ariop.co.uk, the website of Ariop Group Limited. Glow look (approved by Bea on 9 Dec 2026), a near-black indigo background lit by electric blue and violet, with Fraunces serif headings and Inter body text. Indigo and Coral stay the brand colours. Tokens are taken from styles.css; styles.css stays the source of truth if the two ever differ.
colors:
  primary: "#23277A"
  primary-dark: "#1A1D5E"
  on-primary: "#FFFFFF"
  secondary: "#FF6A4D"
  secondary-hover: "#FF7F66"
  secondary-text: "#FF9A85"
  on-secondary: "#1A1C3D"
  ink: "#F4F5FF"
  muted: "#A8ACD6"
  background: "#05061A"
  surface: "#0B0D2C"
  surface-raised: "#11143A"
  line: "rgba(160,170,255,.16)"
  link: "#9DBBFF"
  glow-blue: "#4D8DFF"
  glow-violet: "#9B5CFF"
  glow-cyan: "#5FE3FF"
  wordmark-group: "#C9CBEF"
  on-dark-text: "#E3E4F5"
  footer: "#03040F"
  night: "#1A1C3D"
typography:
  display:
    fontFamily: Fraunces
    fontSize: 68px
    fontWeight: 400
    lineHeight: 1.06
    letterSpacing: -0.015em
  headline:
    fontFamily: Fraunces
    fontSize: 46px
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: -0.015em
  title:
    fontFamily: Fraunces
    fontSize: 23px
    fontWeight: 400
    lineHeight: 1.25
  quote:
    fontFamily: Fraunces
    fontSize: 34px
    fontWeight: 400
    lineHeight: 1.25
  body:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.65
  lead:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 500
    lineHeight: 1.4
  eyebrow:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0.16em
  small:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
rounded:
  sm: 4px
  md: 6px
  lg: 14px
  xl: 16px
  callout: 20px
  full: 999px
spacing:
  xs: 8px
  sm: 12px
  md: 22px
  lg: 30px
  xl: 60px
  section: 104px
  section-mobile: 70px
  gutter: 32px
  gutter-mobile: 20px
  max-width: 1140px
motion:
  hover:
    duration: 150ms
    timingFunction: ease-out
components:
  button-primary:
    background: "{colors.secondary}"
    text: "{colors.on-secondary}"
    hover: "{colors.secondary-hover}"
    radius: "{rounded.md}"
    padding: 14px 24px
  button-ghost:
    background: transparent
    border: "{colors.link}"
    text: "{colors.on-primary}"
    hover-background: "{colors.on-primary}"
    hover-text: "{colors.primary}"
    radius: "{rounded.md}"
  button-on-indigo:
    background: "{colors.secondary}"
    text: "{colors.on-secondary}"
    hover: "{colors.secondary-hover}"
    radius: "{rounded.md}"
  card:
    background: "{colors.surface}"
    border: "{colors.line}"
    radius: "{rounded.lg}"
    padding: 28px
  card-accent:
    background: "{colors.primary}"
    text: "{colors.on-primary}"
    body: "{colors.on-dark-muted}"
  status-pill:
    background: "rgba(255,106,77,.12)"
    text: "{colors.secondary-text}"
    dot: "{colors.secondary}"
    radius: "{rounded.full}"
  band:
    background: "{colors.primary}"
    text: "{colors.on-primary}"
  footer:
    background: "{colors.footer}"
    text: "{colors.muted}"
    link: "{colors.on-dark-text}"
    rule: "{colors.line}"
  focus-ring:
    outline: 3px solid
    color: "{colors.secondary}"
    offset: 3px
---

# Ariop Group design system

This file describes how ariop.co.uk looks so that any person or AI agent can extend it without drifting from the brand.

## Overview

Ariop Group Limited is a tech-led holding and operating group with five divisions: Ariop Data & AI, Ariop Labs, Ariop Digital, Ariop Studios and Ariop Store. Tagline: **Build. Innovate. Create. Scale.**

The style is **Glow** (approved by Bea on 9 Dec 2026, replacing "Clean Corporate"): modern, confident and alive. Pages sit on a near-black indigo background. Electric blue and violet light glows behind the hero and sections, the italic words in headings shine in a blue-to-coral gradient, and real 3D and motion make the site feel like a technology company, while the text stays plain, calm and easy to read. It should still feel credible to a charity finance lead or a company director at first glance.

Audience: organisations and buyers in the UK (primary), the US and Canada.

## Colors

- **Background #05061A** (near-black indigo) on every page. Cards and panels use **#0B0D2C / #11143A** with a faint gradient and a thin blue-tinted border (`rgba(160,170,255,.16–.22)`). The footer is the darkest, #03040F.
- **Text #F4F5FF**, secondary text **#A8ACD6**, links **#9DBBFF**. All pass WCAG AA on the backgrounds above.
- **Indigo #23277A** stays the brand colour: the 3D logo, the band (Indigo into electric blue and violet), callouts and accent cards.
- **Coral #FF6A4D** stays the single strong accent: primary buttons (Ink #1A1C3D text on Coral, 5.9:1), the header "Work with us" button, focus rings and status dots. Small coral **text** on dark uses **#FF9A85**.
- **Glow colours, for light only:** electric blue #4D8DFF, violet #9B5CFF, cyan #5FE3FF. They appear in soft radial glows, the moving hero background, button and card glows, and the heading gradient (`linear-gradient(95deg,#5FE3FF,#4D8DFF 35%,#9B5CFF 70%,#FF6A4D)`). Never use them for body text or large flat blocks.

## Typography

- **Fraunces** (serif, self-hosted, weights 400–600 and italic) for h1–h3, big numbers, quotes and the large email link. Always weight 400 with slight negative letter spacing; emphasis is *italic in the glow gradient*, never bold.
- **Inter** (sans, self-hosted, weights 400–600) for everything else. Navigation 15px/500, buttons 600, eyebrows 13px/600 uppercase with wide tracking in #FF9A85.
- Heading sizes are fluid: h1 `clamp(2.5rem, 6vw, 4.25rem)`, h2 `clamp(2rem, 4.2vw, 2.9rem)`, h3 1.45rem.
- Fonts are self-hosted from `/fonts/` on purpose: the privacy notice says the site makes no third-party requests. **Never add Google Fonts or any other external font, script or tracker.**

## Layout

- Content sits in `.wrap`: max width 1140px, 32px side gutter (20px under 640px).
- Sections are generous: 104px top and bottom on desktop, 70px under 980px, separated by a hairline.
- Every page opens with a **hero zone** (`.hero-zone`) over the moving background. Home: text left, 3D "A" right. Division pages: text left, the division picture with its 3D badge and the "At a glance" panel right. Other pages: text only. Heroes stack to one column under 980px (the home 3D "A" moves above the text).
- Divisions are shown as a numbered list (01–05): picture with 3D badge, the official on-dark division logo, a one-line description and an "Explore division" link.
- Grids of cards use 22px gaps and collapse 3 → 2 → 1 columns at 980px and 640px.

## Elevation & Depth

Depth comes from light, not heavy shadows: soft blue and violet glows behind sections, glowing borders and shadows on cards and pictures (`0 24px 60px -24px rgba(77,141,255,.55)`), a coral glow under primary buttons, and real 3D objects. The sticky header is dark glass (translucent #05061A with blur).

## Shapes

Small radii for controls (buttons 6px, tags 4px), larger soft radii for containers (cards 14px, panels and pictures 16px, callout 20px), full pills for status badges and the pause button, and round 3D badges on pictures.

## Motion & Micro-interaction

Built in `fx/` and served from `assets/fx/` (see "3D, shaders and motion" below). Pages are complete plain HTML; the effects are added on top and can fail without breaking anything.

- **Moving background** (ShaderGradient) behind every hero, in electric blue, violet and near-black.
- **3D "A"** (Three.js, React Three Fiber, Drei) on the home page, extruded from the paths of the official `assets/ariop-logo.svg` in its own Indigo and Coral. It floats and turns gently towards the pointer.
- **3D badge per division** (one shared canvas): rising bars (Data & AI), a loop (Labs), planner pages (Digital), a play button (Studios), a parcel (Store). Blender models can replace them later.
- **Silver liquid metal "A"** (Paper shaders) only in the home page "About the group" section. It is a decorative effect, not a logo, and is never used in place of the logo.
- **Scroll reveals and number count-up** (GSAP), and cards and pictures that lift slightly under the pointer (Motion).
- **Pause motion** button on every page (remembered between visits). With "reduce motion" switched on in the visitor's settings, everything is still and the button says "Motion off". Without WebGL, the 3D parts are replaced by the flat official icon or hidden.
- Every interactive element keeps the visible Coral focus ring.

### 3D, shaders and motion: rules

- Colours only from the tokens above. Logo treatments take the official SVG file as their input; the plain logo stays in the header and footer, and the logo is never modelled by hand, traced or redrawn.
- Text never sits on a moving background without AA contrast (the hero has a dark overlay on the text side); content is real HTML, not only canvas.
- Everything is self-hosted. No Drei environment presets, hosted Spline URLs or CDN decoders.
- After a change in `fx/`, run `npm run fx:build`, commit `assets/fx/`, and check pages with `npm run screenshots`.
- New experiments start in `3d-lab/` (see `3d-lab/README.md`).

### Pictures

Division pictures in `assets/img/` are illustrations made with AI (Higgsfield, 9 Dec 2026) and are labelled as such on the page ("Illustration made with AI"). They show no real people, clients or products. Replace them with real product photos or renders when those exist.

## Voice & Content Strategy

- Plain British English, short sentences, confident but modest. Headline: "Turning ideas into lasting value."
- Say what each division does and who it helps. No hype words, no invented numbers, no testimonials, case studies or client logos until real ones exist.
- No founder name, photo or background on public pages unless Bea supplies the exact wording.
- Prices appear **only** on the Data & AI page ("from" prices in £, $ and C$). Other divisions use "Enquire" links to their own mailbox (data@, labs@, digital@, studios@, store@ ariop.co.uk).
- Legal details stay visible: the footer and Privacy page show the company name, **company number 17598005** and the registered office. These are required by UK company law and must never be removed for style reasons.

## Components

- **Logo lockup:** the official white wordmark `assets/ariop-logo-white.svg` (the full-colour `assets/ariop-logo.svg` only on light backgrounds) with the word "GROUP" set beside it as text (Inter 500, uppercase, #C9CBEF). The wordmark is the "Ascent" logo: the icon is the letter A, in Indigo and Coral.
- **Division logos:** on dark use the official on-dark files `assets/ariop-data-ai-on-dark.svg`, `ariop-labs-on-dark.svg`, `ariop-digital-on-dark.svg`, `ariop-studios-on-dark.svg`, `ariop-store-on-dark.svg` (the plain versions are for light backgrounds). The icon alone is `assets/ariop-icon.svg`.
- **Buttons:** solid Coral primary with Ink text and a soft coral glow; ghost buttons have a light blue outline and white text. Labels are a verb and an object ("Book a consultation").
- **Cards, panels, steps, values, facts table, emails list, callout, band, status pill:** see `styles.css`; reuse existing classes rather than adding new styles.

## Do's and Don'ts

**Do**

- Reuse the tokens above and the classes in `styles.css`.
- Keep text contrast at WCAG AA or better (use #FF9A85 for small coral text on dark).
- Keep pages fast: static HTML from `tools/build_site.py`, one stylesheet, one small script, plus the effects bundle in `assets/fx/` (the heavy 3D part only loads where WebGL works).
- Check changes with screenshots at desktop and phone widths (`npm run screenshots`).

**Don't**

- Never redraw, recolour, stretch or re-export the logos. Never use any file named `ariop-logo-standard*`; the official wordmark is `ariop-logo.svg` / `ariop-logo.png`.
- Don't add colours outside the tokens above, use the glow colours for text or large flat areas, or add a third typeface.
- Don't add stock photographs, realistic AI-generated people, or images presented as real Ariop work, clients or products. AI illustrations must carry the "made with AI" note.
- Don't add external fonts, analytics, cookies, chat widgets or other third-party requests without updating the privacy notice and getting Bea's approval.
- Don't remove the company number, registered office or Privacy page links.
