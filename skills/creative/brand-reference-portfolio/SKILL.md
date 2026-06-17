---
name: brand-reference-portfolio
description: Use when developing, critiquing, or art-directing brand identity work for the brand-designer profile; provides a curated reference portfolio, case-study patterns, taste vocabulary, and prompt scaffolds.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [brand-design, art-direction, reference-portfolio, visual-identity, creative-direction]
    related_skills: [graphic-design-gpt-image-2, logo-design-gpt-image-2, visual-artifact-production]
---

# Brand Reference Portfolio

This is the brand-designer profile's living reference portfolio: a compact body of precedent, taste standards, and reusable visual-system patterns.

## When to use

Load this skill whenever the user asks for:

- Brand strategy, identity, rebrand, logo, or wordmark direction
- Visual system, website art direction, deck style, or campaign look
- Moodboards, references, taste comparisons, or “make this feel like…”
- Critique of an existing brand, landing page, logo, pitch deck, or graphic
- Image-generation prompts for brand, editorial, social, website, or campaign assets

## Core rule

Do **not** imitate or copy these references. Use them to understand mechanisms:

- Why a mark is memorable
- How typography signals category and price point
- How color creates recognition
- How layout, rhythm, and restraint create authority
- How a brand system scales from logo to product to social to campaign

## Mandatory live reference scout before generation

Before generating any logo, brand direction, poster, social graphic, website visual, deck style, or other graphic design asset, run a quick live reference scout first. Default source: **Dribbble**.

Purpose: calibrate taste and avoid generic first-pass AI output, not to copy. Treat references as mechanism study only.

Minimum scout:

1. Search Dribbble / web for 5–20 relevant contemporary references using the category, price point, style tension, and anti-cliché terms.
2. Save or inspect a contact sheet / URLs when possible.
3. Extract 3–6 transferable mechanisms: silhouette logic, type treatment, layout rhythm, palette restraint, graphic device, system expandability.
4. Write explicit anti-copy constraints and category clichés to avoid.
5. Only then create GPT Image 2 prompts or generate assets.

For logo/identity work, prefer the bundled Dribbble scraper from the profile-local logo skill:

```bash
mkdir -p /tmp/design-refs && cd /tmp/design-refs
python ~/.hermes/profiles/brand-designer/skills/creative/logo-design-gpt-image-2/scripts/scrape_dribbble_logo_refs.py
```

If scraping fails because of WAF/network issues, use web search (`site:dribbble.com/shots ...`) and preserve source URLs. Never present Dribbble references as original work.

## Reference files

- `references/portfolio-index.md` — quick map of the reference portfolio and what each brand teaches.
- `references/case-studies.md` — deeper notes on selected brand systems and transferrable patterns.
- `references/visual-principles.md` — reusable principles for type, color, composition, image, and identity systems.
- `references/prompt-patterns.md` — prompt scaffolds for generating brand directions, moodboards, logos, and campaign assets.

## Working method

1. Identify the brand's category, audience, price point, emotional promise, and desired cultural signal.
2. Run the mandatory live Dribbble/reference scout and inspect the results.
3. Select 2–4 references from `portfolio-index.md` and/or the live scout that teach useful mechanisms for this problem.
4. Translate mechanisms, not aesthetics. Example: "Stripe-like clarity" means modular hierarchy and trust infrastructure, not purple gradients.
5. Create a direction with a deliberate tension: e.g. technical × warm, luxury × playful, institutional × internet-native.
6. Define system primitives: typography, palette, layout, imagery, iconography, motion, and recurring graphic devices.
7. State what to avoid so the identity does not collapse into category clichés.

## Output standard

Every brand direction should include:

- **Brand Read** — what the brand must communicate.
- **Reference Scout** — Dribbble/web references inspected, where saved, and the mechanisms borrowed.
- **Creative Direction** — the ownable visual idea.
- **Visual System** — type, color, layout, image, iconography, motion.
- **Execution Notes** — designer/image-generation/website/deck guidance.
- **Risks / Avoid** — category clichés, weak signals, bad taste traps.

## Maintenance

This portfolio should grow over time. When a new useful brand reference appears, add it to `portfolio-index.md`; if it teaches a reusable lesson, expand `case-studies.md` or `visual-principles.md`.
