---
version: alpha
name: GUMBOUM
description: Pop online shop for supplement gummies — brand turquoise, three formula tints, a toy-like look with ink outlines and offset shadows, and the BOUM signature.
colors:
  brand-teal: "#5eebdb"
  brand-teal-light: "#b4f7ef"
  ink: "#0d4a44"
  ink-deep: "#062c28"
  ink-muted: "#285f5a"
  white: "#ffffff"
  purple: "#8a3ae0"
  lilac: "#9b5cf0"
  orange: "#e0560a"
  orange-card: "#c2480a"
  orange-card-shadow: "#8f3300"
  red: "#e3232c"
  yellow: "#ffd21f"
  boum-light: "#1aa8a6"
  boum-dark: "#052f35"
  formula:
    beauty: "#ff4f7a"
    beauty-deep: "#c8284f"
    beauty-accent: "#b8234a"
    sleep: "#6a24e0"
    sleep-deep: "#1b0750"
    sleep-accent: "#6a24e0"
    energy: "#ff8a00"
    energy-deep: "#c85000"
    energy-accent: "#a84300"
  glass:
    fill: "rgba(255, 255, 255, 0.72)"
    edge: "rgba(255, 255, 255, 0.85)"
    shadow: "rgba(13, 74, 68, 0.16)"
typography:
  display-hero:
    fontFamily: Fredoka
    fontSize: 290px
    fontWeight: 700
    lineHeight: 0.86
    letterSpacing: -0.01em
  display-boum:
    fontFamily: Fredoka
    fontSize: 104px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 0.01em
  headline-xl:
    fontFamily: Anton
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.02
  headline-lg:
    fontFamily: Anton
    fontSize: 58px
    fontWeight: 400
    lineHeight: 1.02
  headline-md:
    fontFamily: Anton
    fontSize: 40px
    fontWeight: 400
    lineHeight: 1.02
  headline-sm:
    fontFamily: Anton
    fontSize: 21px
    fontWeight: 400
    lineHeight: 1.05
  label-rounded:
    fontFamily: Fredoka
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1
  body-lg:
    fontFamily: Outfit
    fontSize: 17px
    fontWeight: 400
    lineHeight: 1.5
  body-md:
    fontFamily: Outfit
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  body-sm:
    fontFamily: Outfit
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
  label-caps:
    fontFamily: Outfit
    fontSize: 12px
    fontWeight: 800
    lineHeight: 1
    letterSpacing: 0.08em
rounded:
  sm: 8px
  icon: 12px
  md: 14px
  lg: 18px
  xl: 24px
  card: 26px
  full: 999px
spacing:
  unit: 4px
  gutter: 18px
  gap-sm: 8px
  gap-md: 12px
  gap-lg: 18px
  section-sm: 56px
  section-lg: 100px
  container-max: 1180px
  tap-target: 44px
motion:
  press:
    duration: 150ms
    timingFunction: ease
  pop:
    duration: 380ms
    timingFunction: cubic-bezier(.3, 1.6, .5, 1)
  formula-change:
    duration: 450ms
    timingFunction: ease
  gallery-fade:
    duration: 200ms
    timingFunction: ease
  reveal:
    duration: 900ms
    timingFunction: ease
  word-in:
    duration: 700ms
    timingFunction: cubic-bezier(.2, .8, .2, 1)
  float:
    duration: 5000ms
    timingFunction: ease-in-out
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    typography: "{typography.headline-sm}"
    rounded: "{rounded.full}"
    height: 56px
    padding: 0 30px
    shadow: 0 5px 0 {colors.ink-deep}
  button-light:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    height: 56px
  icon-button:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.icon}"
    size: 46px
    border: 2.5px solid {colors.ink}
    shadow: 0 3px 0 {colors.ink}
  formula-chip:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    typography: "{typography.label-rounded}"
    rounded: "{rounded.full}"
    height: 44px
  formula-chip-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
  pack-card:
    backgroundColor: "{colors.brand-teal-light}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    border: 2.5px solid {colors.ink}
    shadow: 0 4px 0 {colors.ink}
  pack-card-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
  sticker-formula:
    backgroundColor: "{colors.formula.beauty-deep}"
    textColor: "{colors.white}"
    typography: "{typography.headline-sm}"
  badge-glass:
    backgroundColor: "{colors.glass.fill}"
    textColor: "{colors.ink}"
    typography: "{typography.label-caps}"
    rounded: "{rounded.full}"
    border: 1px solid {colors.glass.edge}
    backdropFilter: blur(14px) saturate(1.4)
  formula-card:
    backgroundColor: "linear-gradient(170deg, {colors.formula.beauty} 0%, {colors.formula.beauty-deep} 48%)"
    textColor: "{colors.white}"
    rounded: "{rounded.card}"
    border: 3px solid {colors.ink}
    shadow: 0 6px 0 {colors.ink}
  why-card:
    backgroundColor: "{colors.orange-card}"
    textColor: "{colors.white}"
    rounded: "{rounded.lg}"
    shadow: 0 6px 0 {colors.orange-card-shadow}
  pourquoi-card:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    border: 3px solid {colors.ink}
    shadow: 0 6px 0 {colors.ink}
  pourquoi-header:
    backgroundColor: "{colors.formula.beauty-deep}"
    textColor: "{colors.white}"
  ticker:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    typography: "{typography.label-rounded}"
  boum-stage:
    backgroundColor: "radial-gradient({colors.boum-light}, {colors.boum-dark})"
    textColor: "{colors.white}"
    rounded: "{rounded.xl}"
    border: 3px solid rgba(255, 255, 255, 0.85)
---

# GUMBOUM — brand sheet

Extracted on 2026-12-12 from the shop pages, in Google's DESIGN.md format (`google-labs-code/design.md`). This is the
reference: every change to the site must follow it. Values come from the code; values darkened for contrast are noted.
Since 2026-12-12 the shop is the **US version** (American English, prices in USD), generated by `outils/generer_us.py`.

## Overview

GUMBOUM sells supplement gummies in 60-count jars, in three formulas: Beauty, Sleep, Energy, plus a limited-edition
Rainbow pouch. The site should feel like a premium candy shop: **pop, joyful, tactile**, never clinical.

- **Toy-like look**: thick ink outlines (2.5–3 px), solid offset shadows (`0 4px 0` ink), buttons that press down.
- **One color per formula**: each formula has a bright tint, a deep tint and an accent; the product page recolors
  itself with the selected formula.
- **The BOUM**: the jar lid pops and the gummies burst out. It is the brand's signature moment (video, yellow
  "BOUM!" outlined in ink).
- **Blender 3D renders** for every product; no stock imagery.
- Audience: 20–40, mobile first, United States first.

## Colors

- **Brand turquoise** (`brand-teal` #5eebdb): background of every page. `brand-teal-light` (#b4f7ef) for light surfaces.
- **Ink** (`ink` #0d4a44): text, outlines, primary buttons, bands. `ink-deep` (#062c28) for button shadows.
  `ink-muted` (#285f5a) for secondary text — **darkened** from #2f6c66 to reach 5:1 on turquoise.
- **Formula tints**: Beauty coral #ff4f7a / deep #c8284f / accent #b8234a; Sleep violet #6a24e0 / night #1b0750 /
  accent #6a24e0; Energy orange #ff8a00 / burnt #c85000 / accent #a84300. Bright tints are for decorative fills;
  **white text sits on the deep tint**, accent text on light tinted backgrounds (all ≥ 4.5:1). White text on a bright
  tint is not allowed (3.2:1 on Beauty, 2.4:1 on Energy).
- **Accents**: purple #8a3ae0 ("Why you'll love it" band, pills), card orange #c2480a (**darkened** from #e0560a),
  yellow #ffd21f (BOUM, column headings), red #e3232c (legacy cart counter).
- **BOUM**: radial gradient #1aa8a6 → #052f35.
- **Frosted glass**: white at 72 % + 14 px blur, 85 % white edge. Badges and the future sticky buy bar only.

## Typography

- **Anton** (h1–h3 of content sections, labels): always UPPERCASE, weight 400, line-height 1.02.
- **Fredoka 700** (arched logo, giant GUMBOUM in the hero and footer, "It goes BOUM", footer headline).
- **Outfit** 400–800 (body 16–17 px, 12–13 px caps labels at 800 with 0.08 em tracking).
- **Lora 700** (product page buy zone headlines only — temporary copy of the THRIVE model requested by Wilco).

No monospace font: numbers in Outfit or Anton.

## Layout

- `.w` container: 1180 px max (1240 px in the buy zone), 18 px side gutters.
- Mobile first. Breakpoints: 560 px (supply cards), 700 px (collection row), 820 px (hero, 3-column cards),
  900 px (two-column product page), 1000 px (desktop navigation).
- Sections: 56–100 px vertical padding (`clamp`). Gaps of 8 / 12 / 18 px.
- **Tap targets of at least 44 × 44 px** for everything touchable.
- No horizontal page scroll at 360, 768 and 1366 px.

## Elevation & Depth

- **Solid offset shadows** (no blur): 3 px icon buttons, 4 px small cards, 5 px primary buttons, 6 px large cards.
  On press, the element moves down by its shadow height and the shadow disappears.
- **Soft shadows** only under 3D renders, around the BOUM video and in the THRIVE-style buy zone.
- **Frosted glass** (inspired by Atmospheric Glass): single level, 14 px blur + 1.4 saturation, 1 px white edge,
  solid white fallback without `backdrop-filter`.

## Shapes

- Radii: 8 px (small buttons, buy-zone cards), 12 px (icon buttons), 14 px (cards), 18 px (cards), 24 px (gallery,
  videos, "Why" cards, legal pages), 26 px (formula cards), pill 999 px (buttons, chips, badges).
- Scalloped edges at the top and bottom of full-width colored bands.

## Motion & Micro-interaction

- **Press**: 150 ms, the element sinks (buttons, chips, cards, cart button).
- **Hover** (mouse only, `@media (hover: hover)`): lift by 2 px, larger shadow.
- **Supply card selection**: 380 ms bounce (`cubic-bezier(.3, 1.6, .5, 1)`).
- **Add to cart**: a gummy flies to the cart, the cart icon wiggles, the counter bounces.
- **Formula switch**: the accent (`--ac`, registered CSS property) fades in 450 ms.
- **Scroll reveal**: fade + 28 px rise in 900 ms, once per section.
- **Floating** jars and gummies: 4–9 s, gentle back and forth. **BOUM video**: loops while on screen, loads only
  when displayed (`preload="metadata"`), "BOUM!" pops on every loop.
- `prefers-reduced-motion`: every animation and transition is turned off and videos do not start on their own.

## Voice & Content Strategy

- American English, short sentences, playful and gourmand. The shop speaks to "you".
- **Health claims**: only the structure/function claims listed in `prompts/version-usa-design-et-pourquoi.md`,
  word for word, followed by `*` and the FDA disclaimer (under "Why GUMBOUM" and in the footer). Never a disease,
  cure or weight-loss claim, an invented number, a review, a rating, a testimonial or a before/after photo.
- **Everything that matters is in the HTML** (formulas, prices, titles): JavaScript only runs interactions.
- "Demo prices and copy — to be validated before launch." stays visible until prices, formulas and claims are validated.
- Unknown facts (US distributor, contact, legal terms) are written **TBD**, never invented.

## Components

- **Primary button** (`.cta`): ink pill, white text, 5 px `ink-deep` shadow; light variant in white.
- **Icon button** (`.ib`): 46 px square, 12 px radius, menu and cart.
- **Formula chip** (`.fm`): white pill with a color dot; current = accent background (links to `#beauty`,
  `#sleep`, `#energy`).
- **Supply card** (`.pk`): 1, 2 or 3 jars, price per jar, struck-through reference price; selected = accent border.
- **Plan card** (`.opt`): Subscribe & Save (accent header bar) or one-time purchase.
- **Glass badge** (`.glass`): "Levitating", "Limited edition", "Discover →", "Formula".
- **Home hero, 3D collection row, ticker**: code taken from the Cute Beauty site, not to be redesigned.
- **Formula card** (`.fc`): gradient from bright tint to deep tint (deep from 48 % under the text).
- **BOUM stage** (`.bstage`): looping video, "BOUM!" on every loop, "Watch the BOUM" button when autoplay is blocked.
- **Product buy zone** (temporary, 2026-12-12): copy of the THRIVE model requested by Wilco — white cards with thin
  borders, tinted backgrounds, `--ac` accent per formula, Lora headlines. See REPRISE, sections 8 and 10.
- **Footer** (`.ft2`): Cute Beauty structure — Fredoka headline + white button, yellow column headings, giant animated
  GUMBOUM with three gummies, ink gradient #062c28 → #0f5a53, FDA disclaimer.
- **"Why GUMBOUM" section** (`.pq`): white card with a deep-tint header, three numbered steps (the problem → the
  GUMBOUM answer → the benefits), reduced cards for the two other formulas, "Why gummies instead of capsules?" block.
- **Trust pages** (`.doc`): white card with ink outline on turquoise; TBD values highlighted in yellow.

## Do's and Don'ts

- **Do** keep ink outlines and solid shadows on every clickable element (outside the THRIVE-style buy zone).
- **Do** put white text on the deep tint, accent text on light tints — never white on the bright tint.
- **Do** check 360 px, 768 px and desktop, and 44 px tap targets.
- **Do** use the Blender renders in `assets/` and keep images in WebP.
- **Do** edit `outils/generer_us.py` or its templates, then regenerate — never edit generated pages by hand.
- **Don't** add any JavaScript or CSS library: everything is native CSS and JS.
- **Don't** use frosted glass anywhere except badges and the sticky buy bar.
- **Don't** redesign the hero, the 3D collection or the ticker taken from Cute Beauty.
- **Don't** write a health claim, review, rating or number that is not in the validated list.
