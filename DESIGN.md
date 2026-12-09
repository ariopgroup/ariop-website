---
version: alpha
name: Ariop Group — Clean Corporate
description: Design system of ariop.co.uk, the website of Ariop Group Limited. Warm white pages, Fraunces serif headings with Inter body text, Indigo for structure and Coral as the single accent. Tokens are taken from styles.css; styles.css stays the source of truth if the two ever differ.
colors:
  primary: "#23277A"
  primary-dark: "#1A1D5E"
  on-primary: "#FFFFFF"
  secondary: "#FF6A4D"
  secondary-hover: "#FF7F66"
  secondary-text: "#C24127"
  on-secondary: "#1A1C3D"
  ink: "#1A1C3D"
  muted: "#5D6080"
  background: "#FBFAF7"
  surface: "#FFFFFF"
  line: "#E4E2DC"
  peach: "#FFF1EC"
  tag-surface: "#ECEDF8"
  wordmark-group: "#5C5F8F"
  on-dark-muted: "#C9CBEF"
  on-dark-text: "#B9BBD6"
  on-dark-link: "#E3E4F5"
  night: "#1A1C3D"
  night-line: "#33365E"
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
    background: "{colors.primary}"
    text: "{colors.on-primary}"
    hover: "{colors.primary-dark}"
    radius: "{rounded.md}"
    padding: 14px 24px
  button-ghost:
    background: transparent
    border: "{colors.primary}"
    text: "{colors.primary}"
    hover-background: "{colors.primary}"
    hover-text: "{colors.on-primary}"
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
    background: "{colors.peach}"
    text: "{colors.secondary-text}"
    dot: "{colors.secondary}"
    radius: "{rounded.full}"
  band:
    background: "{colors.primary}"
    text: "{colors.on-primary}"
  footer:
    background: "{colors.night}"
    text: "{colors.on-dark-text}"
    link: "{colors.on-dark-link}"
    rule: "{colors.night-line}"
  focus-ring:
    outline: 3px solid
    color: "{colors.secondary}"
    offset: 3px
---

# Ariop Group design system

This file describes how ariop.co.uk looks today so that any person or AI agent can extend it without drifting from the brand. It describes the live site; it is not a redesign brief.

## Overview

Ariop Group Limited is a tech-led holding and operating group with five divisions: Ariop Data & AI, Ariop Labs, Ariop Digital, Ariop Studios and Ariop Store. Tagline: **Build. Innovate. Create. Scale.**

The style is **Clean Corporate**: calm, confident and trustworthy, closer to a well-run consultancy than a startup launch page. Pages are spacious, mostly warm white, with an editorial serif for headings, plain sans-serif body text, thin rules instead of heavy boxes, and one deep Indigo band or panel per page for weight. Coral is a small, deliberate accent, never a background for large areas on light pages.

Audience: organisations and buyers in the UK (primary), the US and Canada. The site must feel credible to a charity finance lead or a company director at first glance.

## Colors

- **Indigo (#23277A)** is the brand colour: buttons, links, the band under the hero, accent cards, callouts and the italic words in headings. Darker Indigo (#1A1D5E) is its hover state.
- **Coral (#FF6A4D)** is the single accent: focus rings, the dot in status pills, the active-page underline and the main button on Indigo backgrounds. On light backgrounds, Coral **text** uses the darker #C24127 (eyebrows, numbers like 01, 02, status pills). It meets WCAG AA contrast for small text on warm white (4.9:1), white (5.2:1) and Peach (4.7:1); bright Coral #FF6A4D does not, so it is never used for text on light backgrounds.
- **Ink (#1A1C3D)** is body text and also the **Night** footer background.
- **Muted (#5D6080)** is secondary text: leads, descriptions, table values.
- **Warm white (#FBFAF7)** is the page background; **white (#FFFFFF)** is for cards and alternate "paper" sections; **Line (#E4E2DC)** is every hairline rule and card border.
- **Peach (#FFF1EC)** is only for status pills ("Launching 19 December 2026").
- On Indigo or Night, secondary text uses #C9CBEF / #B9BBD6, links #E3E4F5.

## Typography

- **Fraunces** (serif, self-hosted, weights 400–600 and italic) for h1–h3, big numbers, quotes and the large email link. Always weight 400 with slight negative letter spacing; emphasis is *italic in Indigo*, never bold.
- **Inter** (sans, self-hosted, weights 400–600) for everything else. Navigation 15px/500, buttons 600, eyebrows 13px/600 uppercase with wide tracking in coral text.
- Heading sizes are fluid: h1 `clamp(2.5rem, 6vw, 4.25rem)`, h2 `clamp(2rem, 4.2vw, 2.9rem)`, h3 1.45rem.
- Fonts are self-hosted from `/fonts/` on purpose: the privacy notice says the site makes no third-party requests. **Never add Google Fonts or any other external font, script or tracker.**

## Layout

- Content sits in `.wrap`: max width 1140px, 32px side gutter (20px under 640px).
- Sections are generous: 104px top and bottom on desktop, 70px under 980px. White "paper" sections alternate with the warm background, separated by a hairline.
- Heroes are two-column grids (text left, a panel or short statement right) that stack to one column under 980px.
- Divisions are shown as a numbered list (01–05) with the official division logo, a one-line description and an "Enquire" or "Explore" link, not as a card grid.
- Grids of cards use 22px gaps and collapse 3 → 2 → 1 columns at 980px and 640px.
- Breakpoints: 980px (menu becomes a toggle, grids halve) and 640px (single column).

## Elevation & Depth

The site is flat. Depth comes from colour blocks (Indigo band, Night footer) and 1px rules, not shadows. The only shadows are on the desktop drop-down menu and the mobile menu panel (`0 18px 40px rgba(26,28,61,.12)`). The sticky header uses a translucent warm white with a light blur.

## Shapes

Small radii for controls (buttons 6px, tags 4px), larger soft radii for containers (cards 14px, panels 16px, the Indigo callout 20px), and full pills for status badges. No sharp-cornered boxes, no blob or wave shapes.

## Motion & Micro-interaction

Motion is minimal: colour changes on hover, underlines on links, smooth scrolling for in-page anchors. There are no scroll-triggered animations, parallax, carousels or auto-playing media, and none should be added without Bea's approval. Every interactive element keeps the visible Coral focus ring.

### 3D, shaders and motion (toolkit ready, not yet on the live site)

A 3D and motion toolkit is set up in `3d-lab/` (see `3d-lab/README.md`). It does not change the live
site. When Bea approves an effect for a page, these rules apply:

- Colours only from the tokens above: Indigo and its dark shade carry the scene, Coral is a small accent,
  Night or warm white behind. No violet, purple or rainbow gradients.
- Logo treatments (Paper Liquid Logo, liquid glass) take the official SVG file as their input. The plain
  logo stays in the header and footer, and the logo is never modelled, traced or redrawn.
- One showpiece per page at most, usually in a hero; the rest of the page stays calm and flat.
- Text never sits on a moving background without AA contrast; content is real HTML, not only canvas.
- Every effect has a still state for `prefers-reduced-motion` and a static fallback if WebGL fails.
- Everything is self-hosted (no third-party requests); `npm run 3d:check` enforces it.

## Voice & Content Strategy

- Plain British English, short sentences, confident but modest. Headline: "Turning ideas into lasting value."
- Say what each division does and who it helps. No hype words, no invented numbers, no testimonials, case studies or client logos until real ones exist.
- No founder name, photo or background on public pages unless Bea supplies the exact wording.
- Prices appear **only** on the Data & AI page ("from" prices in £, $ and C$). Other divisions use "Enquire" links to their own mailbox (data@, labs@, digital@, studios@, store@ ariop.co.uk).
- Legal details stay visible: the footer and Privacy page show the company name, **company number 17598005** and the registered office. These are required by UK company law and must never be removed for style reasons.

## Components

- **Logo lockup:** the official wordmark `assets/ariop-logo.svg` (white version `assets/ariop-logo-white.svg` on dark) with the word "GROUP" set beside it as text (Inter 500, uppercase, #5C5F8F; #C9CBEF in the footer). The wordmark is the "Ascent" logo: the icon is the letter A, in Indigo and Coral.
- **Division logos:** `assets/ariop-data-ai.svg`, `ariop-labs.svg`, `ariop-digital.svg`, `ariop-studios.svg`, `ariop-store.svg`.
- **Buttons:** solid Indigo primary and Indigo-outline ghost; on Indigo callouts the primary becomes Coral with Ink text and the ghost becomes a white outline. Labels are a verb and an object ("Book a consultation").
- **Cards, panels, steps, values, facts table, emails list, callout, band, status pill:** see `styles.css`; reuse existing classes rather than adding new styles.

## Do's and Don'ts

**Do**

- Reuse the tokens above and the classes in `styles.css`.
- Keep text contrast at WCAG AA or better (use #C24127, not #FF6A4D, for coral text on light backgrounds).
- Keep pages fast: static HTML from `tools/build_site.py`, one stylesheet, one small script. Approved 3D effects are the only exception, loaded per page from `assets/3d/`.
- Check changes with screenshots at desktop and phone widths (`npm run screenshots`).

**Don't**

- Never redraw, recolour, stretch or re-export the logos. Never use any file named `ariop-logo-standard*`; the official wordmark is `ariop-logo.svg` / `ariop-logo.png`.
- Don't add new colours, gradients, violet or purple tints, drop shadows on cards, or a third typeface.
- Don't add stock photographs, AI-generated people, or images captioned as if they were real Ariop work.
- Don't add external fonts, analytics, cookies, chat widgets or other third-party requests without updating the privacy notice and getting Bea's approval.
- Don't remove the company number, registered office or Privacy page links.
