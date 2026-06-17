---
name: logo-design-gpt-image-2
description: Use when designing modern, minimal, aesthetic logos with GPT Image 2 or another high-quality image-generation backend; covers strategy, prompt construction, iteration, critique, and final deliverable guidance.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [logo-design, branding, gpt-image-2, image-generation, minimal-design]
    related_skills: [gemini-direct-image-generation, popular-web-designs, nano-banana-infographic-qc]
---

# Logo Design with GPT Image 2

## Overview

This skill is for creating **modern, minimal, aesthetic logos** using GPT Image 2 (or the configured image-generation backend when the exact model is abstracted by Hermes). The goal is not to make a busy illustration; it is to produce a mark that works as a brand asset: simple, memorable, legible at small sizes, adaptable across light/dark backgrounds, and easy to translate into vector form.

A good logo should survive the **squint test**: if you blur it, shrink it, or see it for half a second, the silhouette and core idea still register. Prioritize restraint, geometry, negative space, strong composition, and a limited palette.

## When to Use

Use this skill when the user asks for:

- A new logo, wordmark, app icon, brand mark, or mascot-style mark
- Variations of a logo concept
- Modern/minimal/aesthetic brand identity assets
- GPT Image 2 prompts for logo generation
- Critique and refinement of generated logo candidates
- A logo for a Taskmarket submission or client deliverable

Do **not** use this skill for:

- Full illustration scenes, posters, or complex hero images
- Production vector tracing only — use a design/vector workflow after concept selection
- Trademark/legal clearance — flag that this requires a separate search/review

## Design Principles for Modern Minimal Logos

### 1. Start with brand strategy, not decoration

Before generating images, define:

- **Brand name**: exact spelling and casing
- **Industry/category**: coffee shop, AI agent, finance app, wellness brand, etc.
- **Audience**: premium, playful, technical, local, enterprise, youth, luxury
- **Personality**: calm, sharp, friendly, futuristic, organic, rebellious
- **Core metaphor**: one or two ideas only, e.g. `coffee + sunrise`, `agent + compass`, `security + vault`
- **Usage contexts**: app icon, storefront sign, social avatar, website header, packaging

If the user gives almost no context, make 2-3 distinct assumptions and generate directions rather than one overfit concept.

### 2. Prefer one clear concept

Modern logos usually fail when they try to communicate everything. Choose one primary visual idea and maybe one subtle secondary idea through negative space.

Good:
- Coffee cup silhouette with a sun rising in the steam
- Abstract monogram where the counterform suggests a leaf
- Simple geometric fox head built from 3 triangles

Bad:
- Coffee cup + beans + mountain + sunrise + handwritten slogan + mascot + ornate border

### 3. Make it recognisable in one colour

A strong logo should work in black and white first. Colour should enhance the identity, not carry all meaning.

Always consider:
- Monochrome version
- Reversed white-on-black version
- Small favicon/app-icon version
- Horizontal lockup with wordmark
- Mark-only version

### 4. Use distinctive silhouette and negative space

Strong minimal logos often come from:

- A memorable outer shape
- A simple cutout/negative-space trick
- A unique angle, notch, or rhythm
- A balanced relationship between symbol and wordmark

Avoid generic icon-library shapes unless they are transformed by a strong compositional idea.

### 5. Typography matters

For generated logos, text often comes out imperfect. Treat image generation as concept exploration, then plan final typography separately.

Recommended directions:
- Premium/minimal: geometric sans, high tracking, custom small cuts
- Friendly/cafe: rounded sans or soft serif, warm spacing
- Technical/AI: precise grotesk, modular geometry, restrained futuristic details
- Luxury: elegant serif or high-contrast wordmark, lots of whitespace

If the model struggles with exact text, prompt for **symbol-only** or **clean wordmark placeholder**, then add final type manually later.

## GPT Image 2 Prompt Formula

Use concise, art-director-style prompts. Avoid overly verbose scene descriptions.

### Base prompt structure

```text
Create a modern minimal logo for [brand name], a [category].
Concept: [one clear metaphor].
Style: [3-5 style terms].
Composition: [symbol-only / symbol + wordmark / app icon / horizontal lockup].
Palette: [1-3 colours], works in monochrome.
Constraints: flat vector-like design, strong silhouette, negative space, no gradients unless specified, no mockups, no photos, no 3D, no complex illustration, no tiny details.
Background: plain white or transparent-feeling white.
Output: clean centered logo, high contrast, professional brand identity.
```

### Modern minimal prompt template

```text
Create a modern, minimal, premium logo for "{BRAND}", a {BUSINESS_TYPE}.
Use a simple geometric symbol based on {CORE_METAPHOR}. The mark should feel {PERSONALITY_WORDS}.
Design it as a flat vector-style brand mark with clean negative space, balanced proportions, and a distinctive silhouette.
Use a restrained palette: {PALETTE}. It must also work as a single-colour black logo.
Include {TEXT_INSTRUCTION}.
Avoid: photorealism, 3D, gradients, shadows, busy illustration, tiny details, generic clipart, mockup scenes, extra words, misspelled text.
Center the logo on a plain white background.
```

### Symbol-only prompt template

Use this when exact text is likely to be a problem or when exploring the mark first:

```text
Create a modern minimal symbol-only logo mark for "{BRAND}", a {BUSINESS_TYPE}.
Do not include any text. Build a simple geometric icon from {CORE_METAPHOR} with clever negative space.
The mark should be memorable at favicon size, balanced, premium, and easy to vectorize.
Palette: black and off-white with one accent colour ({ACCENT}).
Flat vector style, crisp edges, no gradients, no 3D, no shadows, no mockup, no scene, no tiny details.
Centered on a plain white background.
```

### Wordmark + symbol prompt template

```text
Create a modern minimal logo lockup for "{BRAND}".
Business: {BUSINESS_TYPE}.
Symbol: a clean geometric mark inspired by {CORE_METAPHOR}.
Wordmark: simple custom geometric sans typography, exact text "{BRAND}", high legibility, balanced spacing.
Style: premium, minimal, contemporary, calm, highly polished.
Palette: {PALETTE}; must work in monochrome.
Flat vector-like logo on plain white background. No mockup, no extra text, no tagline, no 3D, no shadows, no clutter.
```

## Reference Moodboards

**Mandatory for the brand-designer profile:** before generating logo concepts, scout contemporary references first — Dribbble by default. This prevents generic AI/SaaS outputs and improves taste calibration. Do not copy references; extract mechanisms only.

Minimum logo scout:

1. Search for the brand category and 2–3 adjacent taste references, e.g. `site:dribbble.com/shots premium enterprise AI logo identity editorial`, `site:dribbble.com/shots fintech wordmark system`, or the client category plus `brand identity`.
2. Create or inspect a reference moodboard/contact sheet before writing final prompts.
3. Identify what mechanisms to borrow: silhouette, negative-space rule, typography attitude, palette discipline, system expansion, motion/readability.
4. Write explicit anti-cliché constraints into the GPT Image 2 prompt.

When the user asks for logo inspiration or design references, create a reference-only moodboard directory rather than mixing third-party work into deliverables. Dribbble may return AWS WAF / empty pages to direct scraping from servers; a reliable fallback is DuckDuckGo image search constrained to `dribbble.com/shots`, then download the `cdn.dribbble.com` assets with source URLs preserved.

Use the bundled script when appropriate:

```bash
mkdir -p /path/to/design-references && cd /path/to/design-references
python ~/.hermes/profiles/brand-designer/skills/creative/logo-design-gpt-image-2/scripts/scrape_dribbble_logo_refs.py
```

It creates `dribbble-top-logos/` containing `images/`, `metadata.json`, `README.md`, `index.html`, and `contact-sheet.jpg`. Always state that these are **reference-only** and copyright remains with original creators; do not copy, redistribute, or submit them as original work. After scraping, inspect the contact sheet to verify it actually contains logo/branding references.

## Recommended Workflow

### Step 0 — Scout contemporary references

Before Step 1 or any image generation, run the Dribbble/reference scout described above. The output of this step should influence the directions and the prompt constraints.

Deliver a short scout note:

- Sources inspected / contact sheet path
- 3–6 mechanisms worth translating
- 3–6 clichés to ban from prompts
- Which reference mechanisms map to each proposed direction

### Step 1 — Define directions

Create 3 distinct design directions before generating:

1. **Literal minimal** — simple icon based on the obvious category object
2. **Abstract premium** — geometric or monogram-based mark
3. **Clever negative-space** — hidden symbol or dual metaphor

For sparse marketplace/client briefs such as “create me a logo for a design company,” do not overfit a single arbitrary mark. Make reasonable assumptions explicit and package either (a) 2–3 distinct concepts, or (b) one polished concept plus source/preview/readme if the user asks to move quickly. A submission ZIP should include editable vector source, a raster preview, and concise rationale/palette/usage notes.

Example for a coffee shop:

- Direction A: cup + steam forms a sunrise
- Direction B: circular monogram based on initials, with warm bean-shaped counters
- Direction C: minimal bird/leaf formed from steam lines, suggesting morning ritual

### Step 2 — Generate batches

Generate 2-4 candidates at a time. Each candidate should vary only a few dimensions:

- Symbol concept
- Palette
- Typography treatment
- Lockup orientation

Do not ask for 20 conflicting ideas in one prompt; it dilutes the output.

### Step 3 — Critique rigorously

Evaluate each candidate against:

- Is the silhouette distinctive?
- Does it work at 32px?
- Does it still work in one colour?
- Is it too generic or clipart-like?
- Is the composition balanced?
- Is any text misspelled or unusable?
- Would it be easy to vectorize?
- Does it fit the user's requested vibe?

### Step 4 — Iterate with precise edits

Good refinement prompts are specific:

```text
Refine this logo to be simpler and more premium. Remove small details, make the icon more geometric, increase whitespace, use only black and warm cream, and keep the same coffee-steam sunrise concept. Do not add extra text.
```

Bad refinement prompts are vague:

```text
Make it better.
```

### Step 5 — Reflection gate: decide if the output is good enough

Before delivering or submitting the logo, perform a short reflection pass on the actual output, not just the prompt or intent. Inspect the rendered image/file and decide whether it is good enough to send.

Use the checklist below and make an explicit decision:

- **Pass** — deliver/submit it now.
- **Needs iteration** — revise/regenerate before delivery.
- **Reject** — start over with a clearer concept.

Reflection criteria:

- Does it satisfy the brief and category? If the brief is sparse, did you make sensible assumptions?
- Is the first impression professional, intentional, and brand-like rather than placeholder/clipart?
- Is the silhouette distinctive and readable at small size?
- Does it work in one colour / black-and-white?
- Are typography and any rendered text correct, legible, and free of spelling/artifact issues?
- Is it simple enough to vectorize and use in production?
- Are there obvious AI artifacts, clutter, extra words, weird shapes, mockup contamination, or tiny details?
- Would you be comfortable submitting this as paid client work? If not, iterate.

**Contemporary design-thinking retrospective:** after the basic craft check, step back and reason about the *meta* of design today. Ask whether the strongest direction reflects current high-quality design language rather than only the literal brief. For design-company or creative-studio briefs, lean toward marks that signal contemporary design practice: systems thinking, generative/AI-era creativity, modularity, editorial restraint, motion-readiness, flexible identity systems, distinctive negative space, and a confident point of view. A logo for a design company should not just depict a pencil or tool; it should feel like it was made by a studio that understands what design is now: adaptive systems, taste, intelligence, clarity, and culture.

Use this retrospective to choose between technically good options:

- **Literal-fit score:** Does the concept communicate the category quickly?
- **Contemporary-taste score:** Does it feel current, sophisticated, and design-literate?
- **Ownable-system score:** Could this expand into a flexible brand identity, motion language, grid, pattern, or campaign system?
- **Cultural-risk score:** Is it generic Dribbble/SaaS sameness, dated, or too obvious?
- **Client-signal score:** Would this make the requester look more ambitious, not merely adequately served?

When these conflict, do not blindly pick the most literal option. Prefer the direction that balances brief-fit with contemporary design intelligence. For a design company specifically, the winner may be the more meta/systemic mark rather than the obvious pencil/pen mark, if it still reads as intentional and professional.

If the reflection says **Needs iteration** or **Reject**, do not submit anyway just because a file exists. Fix the issue first. If time or tooling prevents improvement, clearly label the limitation and ask the user before submitting.

For marketplace/client submissions, include the reflection decision in your private working notes or final summary, and prefer submitting a small pack of 2–3 polished concepts when the brief is broad.

### Step 6 — Deliver final guidance

When presenting results, include:

- The recommended concept and why it works
- Reflection decision: Pass / Needs iteration / Reject, with one sentence why
- Where it may need cleanup (especially typography)
- Suggested final palette with hex colours
- Suggested type direction
- Notes for vectorization/export

## Style Vocabulary

Use these terms in prompts when appropriate:

### Premium minimal

- modern, minimal, premium, refined, restrained, elegant
- geometric, clean negative space, balanced proportions
- editorial, high-end, quiet luxury, timeless

### Friendly modern

- warm, approachable, soft geometry, rounded, calm
- inviting, human, local, handcrafted but polished

### Futuristic technical

- precise, modular, monoline, grid-based, intelligent
- subtle sci-fi, not cyberpunk, clean interface aesthetic

### Organic natural

- botanical, flowing, soft, sustainable, earthy
- simple leaf geometry, natural asymmetry, calm palette

### Bold startup

- distinctive, high-contrast, iconic, energetic
- app-icon ready, simple silhouette, memorable geometry

## Palette Guidance

Modern minimal logos usually work best with 1-3 colours.

Reliable palettes:

- **Premium black/cream**: `#111111`, `#F7F1E8`, optional `#C89B5E`
- **Coffee warmth**: `#2B1A12`, `#F4E7D3`, `#B66A3C`
- **AI/technical**: `#0B1020`, `#EAF6FF`, `#00D4FF`
- **Organic**: `#1F3A2E`, `#F3EFE2`, `#8EA604`
- **Luxury navy**: `#071A2D`, `#F5F0E6`, `#D6B36A`
- **Playful modern**: `#1C1C1C`, `#FFF7E6`, `#FF6B4A`

Always ask whether the user wants a light/dark version if the final asset will be used across channels.

## Avoid These Logo Mistakes

1. **Too much detail** — logos are not illustrations. Remove small lines, texture, shadows, and micro-elements.
2. **Generic clipart** — transform common objects through geometry, negative space, or a distinctive silhouette.
3. **Bad text from image models** — generate symbol-only when exact typography matters, then add text separately.
4. **Gradient dependency** — gradients can look modern but often fail in print, embroidery, and single-colour use.
5. **Mockup contamination** — prompts must say no mockups, no signage, no business cards, no product packaging unless specifically requested.
6. **No small-size check** — every logo must be judged at favicon/social-avatar size.
7. **Overfitting to trend** — avoid logos that look like a generic 2020s SaaS icon unless that is explicitly desired.
8. **Trademark risk** — do not intentionally mimic famous logos; mention that final marks need legal clearance before commercial launch.

## Example Prompts

### Coffee shop

```text
Create a modern minimal logo for "Morrow Coffee", a neighbourhood specialty coffee shop.
Concept: a simple coffee cup where the steam forms a rising sun.
Style: warm, premium, calm, geometric, refined.
Composition: symbol plus clean wordmark, exact text "Morrow Coffee".
Palette: espresso brown #2B1A12, warm cream #F4E7D3, muted copper #B66A3C. Must also work as a single-colour black logo.
Constraints: flat vector-like design, strong silhouette, clean negative space, no gradients, no shadows, no 3D, no photorealism, no mockups, no tiny details, no extra words.
Center on a plain white background.
```

### AI agent product

```text
Create a modern minimal symbol-only logo for "Lucid Relay", an AI agent coordination product.
Concept: a geometric compass/relay node mark, using negative space to suggest an intelligent path.
Style: precise, premium, technical, calm, trustworthy.
Palette: deep navy #071A2D, off-white #F5F0E6, cyan accent #00D4FF. Must work in one colour.
No text. Flat vector-like mark, crisp edges, balanced proportions, app-icon ready. No gradients, no 3D, no shadows, no mockups, no complex circuit-board details.
Centered on plain white background.
```

### Wellness brand

```text
Create a modern minimal logo lockup for "Solace Studio", a premium wellness and breathwork studio.
Symbol: a simple circular mark combining a soft leaf shape and a breathing wave through negative space.
Wordmark: exact text "Solace Studio", elegant modern sans-serif, spacious tracking.
Style: calm, refined, organic, minimal, premium.
Palette: forest green #1F3A2E, warm ivory #F3EFE2, muted sage #8EA604. Must work in monochrome.
Flat vector-style logo on plain white background. No mockups, no photos, no gradients, no extra text, no tiny details.
```

## Hermes Image Generation Notes

- For logo generation work in this environment, **prefer GPT Image 2 via the OpenAI Images API** when `OPENAI_API_KEY` is available. Do not substitute hand-authored SVG as the primary concept generator unless the user explicitly asks for pure vector/manual output or GPT Image 2 is unavailable.
- If the environment exposes a model-specific GPT Image 2 tool or CLI, use it directly and request square output for logo concepts.
- If only Hermes `image_generate` is available, use that tool only after checking whether it is configured to route to GPT Image 2; otherwise call the OpenAI Images API directly with model `gpt-image-2`.
- Prefer `aspect_ratio: square` for marks, icons, and initial logo exploration.
- Use `aspect_ratio: landscape` only for horizontal lockups or wordmark-focused concepts.
- After generating, use vision/QC to inspect text accuracy, silhouette, clutter, and small-size viability before presenting.
- For client/marketplace logo tasks, use GPT Image 2 to produce 2–3 polished concepts, run the reflection gate, then package the best concept(s) with a README and optional vector cleanup/export notes.

## Deliverable Format

When returning logo concepts to the user, structure the response like:

```markdown
## Recommended direction
[1-2 sentence rationale]

## Generated concepts
1. Concept A — [why it works / concern]
2. Concept B — [why it works / concern]
3. Concept C — [why it works / concern]

## Suggested final system
- Mark: [description]
- Wordmark: [type direction]
- Palette: [hex colours]
- Usage: [light/dark/small icon notes]

## Next iteration
[Specific prompt/edit recommendation]
```

## Verification Checklist

Before calling a logo concept final:

- [ ] Works as a simple silhouette
- [ ] Still readable at 32px / favicon size
- [ ] Can work in black and white
- [ ] No misspelled or extra text
- [ ] No photorealistic/mockup/background contamination
- [ ] No tiny details that will vanish in production
- [ ] Distinct from obvious famous logos
- [ ] Palette has exact hex suggestions
- [ ] Final recommendation includes vectorization/export notes
