---
version: alpha
name: Ariop Group — Light
description: Design system of ariop.co.uk, the website of Ariop Group Limited. Light look (chosen by Bea on 16 Dec 2026, after onboardmeetings.com), white and soft lavender with deep indigo text, violet pill buttons and violet-to-coral highlights, set in Inter. Indigo and Coral stay the brand colours. Tokens are taken from styles.css; styles.css stays the source of truth if the two ever differ.
colors:
  brand-indigo: "#23277A"
  brand-coral: "#FF6A4D"
  background: "#FFFFFF"
  tint: "#F6F5FE"
  tint-2: "#EEEBFC"
  ink: "#1B1A4B"
  muted: "#55577A"
  line: "#E4E2F4"
  primary: "#5B4FD9"
  primary-hover: "#4A3FC6"
  primary-text: "#4B3FC9"
  coral-text: "#C24127"
  footer: "#1C1A4E"
  wordmark-group: "#5C5F8F"
typography:
  display:
    fontFamily: Inter
    fontSize: 72px
    fontWeight: 800
    lineHeight: 1.04
    letterSpacing: -0.025em
  headline:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: -0.025em
  title:
    fontFamily: Inter
    fontSize: 21px
    fontWeight: 700
    lineHeight: 1.3
  body:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.65
  button:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 700
    letterSpacing: 0.1em
    textTransform: uppercase
  eyebrow:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 700
    letterSpacing: 0.16em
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
    text: "#FFFFFF"
    hover: "{colors.primary-hover}"
    radius: "{rounded.full}"
    padding: 12px 30px
  button-ghost:
    background: transparent
    border: "{colors.brand-coral}"
    text: "{colors.coral-text}"
    hover-background: "{colors.brand-coral}"
    hover-text: "#FFFFFF"
    radius: "{rounded.full}"
  card:
    background: "#FFFFFF"
    border: "{colors.line}"
    radius: 18px
    padding: 30px
  card-accent:
    background: "linear-gradient(135deg,#5B4FD9,#8A4FE0)"
    text: "#FFFFFF"
  status-pill:
    background: "#FFF0EC"
    text: "{colors.coral-text}"
    dot: "{colors.brand-coral}"
    radius: "{rounded.full}"
  footer:
    background: "{colors.footer}"
    text: "#C9CBEF"
    link: "#DCDDF5"
  focus-ring:
    outline: 3px solid
    color: "{colors.brand-coral}"
    offset: 3px
---

# Ariop Group design system

This file describes how ariop.co.uk looks so that any person or AI agent can extend it without drifting from the brand.

## Overview

Ariop Group Limited is a tech-led holding and operating group with five divisions: Ariop Data & AI, Ariop Labs, Ariop Digital, Ariop Studios and Ariop Store. Tagline: **Build. Innovate. Create. Scale.**

The style is **Light** (chosen by Bea on 16 Dec 2026, replacing "Glow"; modelled on the layout, palette and polish of onboardmeetings.com, without copying its text, pictures or brand): clean white and soft lavender pages, deep indigo text, violet pill buttons and headline words that shine in a violet-to-coral gradient. It should feel modern and less generic, and credible to a charity finance lead or a company director at first glance.

Audience: businesses and organisations of every kind (charities included, but never named as the only sector), worldwide, with a focus on the UK (primary), the US and Canada (Bea, 18 Dec 2026).

## Colors

- **White #FFFFFF** and **lavender #F6F5FE / #EEEBFC** backgrounds; sections alternate between them. Hairlines #E4E2F4.
- **Ink #1B1A4B** for headings and text, **#55577A** for secondary text.
- **Violet #5B4FD9** for primary pill buttons (white text) and links (#4B3FC9 as text). Coral **#FF6A4D** outlines the secondary button (text #C24127, which passes AA on white).
- **Indigo #23277A and Coral #FF6A4D stay the brand colours**: they are the logo, the 3D "A" and the status dots.
- Highlighted words in h1/h2 use `linear-gradient(95deg,#5B4FD9,#8A4FE0 55%,#E8553A)`, never body text.
- The footer is deep indigo #1C1A4E with the white wordmark.

## Typography

- **Inter** only (self-hosted variable font, weights 100–900). Headings 800 with tight tracking; buttons, eyebrows and small links 700 uppercase with wide tracking. Big figures in light 300.
- Heading sizes are fluid: h1 `clamp(2.6rem, 5.6vw, 4.5rem)`, h2 `clamp(2rem, 3.8vw, 3rem)`.
- Fonts are self-hosted from `/fonts/` on purpose: the privacy notice says the site makes no third-party requests. **Never add Google Fonts or any other external font, script or tracker.** (Fraunces is still in `/fonts/` but no longer used.)

## Layout

The page flow follows onboardmeetings.com, filled only with Ariop's own facts:

- **Header:** a small utility row (Company, LinkedIn, hello@, Contact us), then the main bar with the full-colour wordmark, the menu and a violet "Work with us" pill. Sticky white glass.
- **Hero** (`.hero-zone`) on soft lavender with white swooshes. Home: headline left; right, the 3D "A" with a floating white card listing the five divisions and their launch dates. Division pages: the picture with its 3D badge and a floating "At a glance" card overlapping it.
- **Logo strip:** the five official division logos (in place of client logos; there are none yet).
- **Proof tiles:** three picture tiles with a violet overlay and real figures only (5 divisions, 3 markets, founded 2026).
- **Centred sections** (`.center-head`: eyebrow, big headline, text, two pills) and the **showcase** panel with the liquid-metal A.
- **Divisions as alternating feature rows** (`.feature`, `.feature.flip`): picture one side, logo, line, summary and button the other.
- **Tinted cards** (`.tints`), the **mission card** with a picture collage, the **CTA band** with floating cards, and a deep indigo **footer** with four columns and the legal details.
- Content sits in `.wrap` (max 1200px, 32px gutter, 20px under 640px). Sections 110px top and bottom (76px under 980px). Grids collapse 3 → 2 → 1 at 980px and 640px.

## Elevation & Shapes

Soft violet shadows (`0 24px 60px -28px rgba(43,35,140,.35)`) on cards, pictures and floating cards. Pill buttons and status badges; cards 18px, pictures 20px, showcase, mission card and callout 24px.

## Motion & Micro-interaction

Built in `fx/` and served from `assets/fx/`. Pages are complete plain HTML; the effects are added on top and can fail without breaking anything.

- **3D "A"** (Three.js, React Three Fiber, Drei) on the home page, extruded from the paths of the official `assets/ariop-logo.svg` in its own Indigo and Coral.
- **3D badge per division** (one shared canvas): rising bars, a loop, planner pages, a play button, a parcel.
- **Silver liquid metal "A"** (Paper shaders) only in the home page "About the group" showcase. Decorative, never used in place of the logo.
- **Scroll reveals and number count-up** (GSAP), and cards and pictures that lift slightly under the pointer (Motion).
- The moving ShaderGradient background is not used in the light look (the hero background is CSS).
- **Puddle Meadow clips** (`assets/clips/`): short silent loops cut from Ariop Studios' own 3D series (Pip, Fizz, Bobo), on the Studios page (hero and "Meet Puddle Meadow"), the home Studios row, and a "From Ariop Studios" band with a different scene on every page (home: under the logo strip; other pages: right under the hero; privacy: above the footer; the page-to-scene list is `BAND_CLIP` in `tools/build_site.py`). H.264 MP4, 960 or 1280 wide, no sound, each with a `.jpg` still of the same name. They play only on screens wider than 640px, while on screen and while motion is on; phones and "reduce motion" get the still and never download the video. Always labelled "Animation made with AI". Add new clips with `clip()` in `tools/build_site.py`; use only finished Studios footage.
- **Pause motion** button on every page; "reduce motion" in the visitor's settings keeps everything still.
- Every interactive element keeps the visible Coral focus ring.

### 3D, shaders and motion: rules

- Colours only from the tokens above. Logo treatments take the official SVG file as their input; the plain logo stays in the header and footer, and the logo is never modelled by hand, traced or redrawn.
- Text never sits on a moving background without AA contrast ; content is real HTML, not only canvas.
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

- **Logo lockup:** the official full-colour wordmark `assets/ariop-logo.svg` in the header, and the white `assets/ariop-logo-white.svg` in the dark footer, with the word "GROUP" set beside it as text (Inter 500, uppercase, #5C5F8F; #C9CBEF in the footer). The wordmark is the "Ascent" logo: the icon is the letter A, in Indigo and Coral.
- **Division logos:** the light look uses the plain official files `assets/ariop-data-ai.svg` etc.; on dark use the official on-dark files `assets/ariop-data-ai-on-dark.svg`, `ariop-labs-on-dark.svg`, `ariop-digital-on-dark.svg`, `ariop-studios-on-dark.svg`, `ariop-store-on-dark.svg` (the plain versions are for light backgrounds). The icon alone is `assets/ariop-icon.svg`.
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
