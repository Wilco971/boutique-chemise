# CurveSonnet — Design system

## Brand overview
CurveSonnet sells seamless shapewear bodysuits for women, with a fit range from XS to 5XL. The first collection focuses on two distinct cuts: a low-back thong bodysuit for eveningwear and a higher-back bodysuit for everyday outfits. The experience should feel confident, considered, body-positive and premium without making medical or body-transformation promises.

## Design thesis
A quiet, editorial wardrobe studio: warm materials, precise fit information and cinematic product presentation let the garment—not hype—earn trust.

## Colors
- Ink `#311F19`: primary text, navigation, primary buttons and strong contrast.
- Cocoa `#48291F`: deep surfaces and secondary brand fields.
- Ivory `#FFFDF9`: primary page surface and reversed text.
- Sand `#F5EEE7`: measurement panels, cards and soft section backgrounds.
- Clay `#83452F`: accent, secondary actions and emphasis.
- Black `#211E1D`, Espresso `#59352B`, Cappuccino `#BD8869`: product shade swatches only; always show their names.

## Typography
- Baskervville 400, roman and italic: expressive editorial headings and selected emphasis. Serif fallback: Georgia, Times New Roman, serif.
- DM Sans 400–650: body copy, navigation, prices, measurements, labels and controls. Sans fallback: Arial, Helvetica, sans-serif.
- Body copy starts at 16px with comfortable line-height. Keep long text around 55–75 characters per desktop line and 35–45 on mobile. Headings use balanced wrapping; avoid default italic styling outside editorial emphasis.

## Spacing and composition
- Mobile-first, with 18px minimum side gutters and a centered content width around 1180px.
- Section rhythm: 56–100px vertical spacing; internal gaps use 8, 12 and 18px steps.
- Controls and tap targets are at least 44px high. Cards use 14–24px radii; pills are reserved for compact controls.
- The hero is full-width and image-led. Product pages prioritize the garment gallery and a clear purchase/fit column. The size selector and dynamic measurements remain adjacent.
- Use warm, directional light and real product imagery when approved. Current campaign and garment illustrations are AI work-in-progress and must remain clearly identified until replaced by authorized sample photography.

## Components
- Primary button: ink fill, ivory text, strong but restrained contrast; visible focus and disabled states.
- Secondary button: ivory or transparent surface with ink border/text.
- Product card: large image, clear cut name, shade context and honest price/availability.
- Product gallery: responsive portrait media, thumb controls, explicit sample-pending labels where details are unverified.
- Fit selector: all nine sizes XS–5XL, selected state, dynamic bust/waist/hip ranges and inches/cm switch.
- Shade selector: Black, Espresso and Cappuccino, with text labels and visible selected state.
- Trust message: 60-Day Fit Guarantee only with the full exchange/refund terms visible nearby.
- Header: centered vector brand mark/logotype, concise shop navigation, accessible mobile menu and bag.
- Footer: brand statement, Shop/Help/About/Legal link groups and clearly qualified payment status.

## Dos and don'ts
- Do show all sizes XS–5XL consistently in selectors, size charts and product data.
- Do keep American English for the US-facing storefront and use the shop's real currency at checkout.
- Do distinguish confirmed product facts from sample-pending details and AI illustrations.
- Do keep the store in prelaunch mode until currency, shipping origin, stock, legal copy and payments are verified.
- Don't invent reviews, ratings, stock, customer photos, product testing, certifications or shipping promises.
- Don't expose supplier names, internal costs or supplier references.
- Don't use slimming, medical or weight-loss claims.
- Don't claim Stripe is connected or checkout is secure until the payment provider is actually configured and tested.

## Motion philosophy
Motion is editorial and functional: gentle fades and measured transitions for gallery, fit and 3D interactions. Load the 3D experience progressively and retain a static fallback. Respect `prefers-reduced-motion`; never let motion delay product information, size selection or purchase controls.
