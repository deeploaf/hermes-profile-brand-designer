---
name: infographic-design
description: Use when designing infographics, information posters, visual explainers, charts, diagrams, or Taskmarket infographic deliverables with clean structure, modern aesthetics, and Moebius-inspired visual language.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [infographic, design, information-design, visual-explainer, moebius, taskmarket]
    related_skills: [graphic-design-gpt-image-2, taskmarket-creative-deliverables]
---

# Infographic Design

## Core Direction

Every infographic should combine:

1. **Moebius-inspired visual language** — expansive sci-fi clarity, surreal architecture, fine-line precision, desert/space palettes, clean silhouettes, atmospheric depth, imaginative worlds, and elegant linework. Use this as inspiration, not imitation: do not copy specific Moebius artwork, characters, compositions, or protected IP.
2. **Clean information structure** — hierarchy first, beautiful second. The reader must understand the thesis, sections, sequence, and takeaway at a glance.
3. **Modern aesthetics** — premium editorial polish, restrained typography, confident whitespace, intentional palette, and crisp layout that works at thumbnail and full size.

Default taste target: **Moebius-inspired editorial systems diagram**: lucid, airy, futuristic, precise, and human-readable.

## When to Use

Use this skill for:

- Taskmarket infographic/poster/visual-explainer tasks.
- Market maps, implication diagrams, visual frameworks, one-page explainers.
- Social graphics that need a clear information hierarchy.
- Any brief asking for an infographic, chart, diagram, visual explanation, poster with structured ideas, or visual summary.

If the deliverable is a paid/client graphic, also load and follow `graphic-design-gpt-image-2`. If it is a Taskmarket job, also load `taskmarket-creative-deliverables` and verify/submit according to that flow.

## Design Principles

### 1. Research first, then design

Before generating any infographic, always do a research pass. Do not design from vibes or memory alone.

Research requirements:

- Identify the companies, products, people, market category, and current event in the brief.
- Gather enough current sources to avoid false claims, stale facts, or hallucinated implications.
- Capture source notes in `sources.md` for Taskmarket/client work.
- Separate confirmed facts from reported/rumoured/subject-to-change claims.
- Turn the research into 3–7 concise, defensible points before prompting ChatGPT Image.

### 2. Use the companies' logos where relevant

When an infographic is about named companies or products, always try to include their logos or recognizable brand marks in the design.

Logo rules:

- Prefer official/current logos or accurately described brand marks from company sites, press kits, or trusted public sources.
- If using ChatGPT Image / GPT Image 2, explicitly ask for the relevant company/product logos only when the brief benefits from brand recognition.
- Keep logos secondary to the information hierarchy; do not let them dominate the infographic.
- If the image model cannot render a logo accurately, use a clean text wordmark or labeled brand node rather than a distorted fake logo.
- Do not invent fake logos for real companies. If exact logo use is uncertain, use a tasteful labeled node with brand colours.
- Avoid implying endorsement or partnership beyond what the source material supports.

### 3. Start with the information architecture

Before generating imagery, define:

- **One-sentence thesis**: what should the viewer remember?
- **Primary hierarchy**: title → subtitle/context → 3–7 sections → footer/caveat/source.
- **Reading path**: top-down, orbit, left-to-right, timeline, matrix, funnel, or checklist.
- **Visual grammar**: cards, orbit nodes, map layers, pipeline, constellation, grid, canyon/city cross-section, or annotated system.
- **Evidence/caveat layer**: source notes, confidence labels, or “reported / subject to change” caveats when appropriate.

Do not start with decoration. A beautiful infographic with weak hierarchy fails.

### 4. Use Moebius as inspiration, not a copy target

Good Moebius-inspired cues:

- Fine ink-like linework and precise contours.
- Vast negative space, planetary/desert horizons, sky gradients.
- Futuristic vehicles, towers, circuitry, terrain, or architecture as metaphors.
- Clear silhouettes and calm surrealism.
- Muted sand, pale cyan, coral, lavender, deep navy, ivory, graphite.

Avoid:

- Naming Moebius in public/client deliverables unless useful as an internal art-direction note.
- Direct copies of existing panels, characters, compositions, or costumes.
- Overbusy fantasy clutter that harms legibility.
- “AI art swirl” with no information design.

### 5. ChatGPT Image / GPT Image 2 must produce the full design, text included

For infographic workflows, **ChatGPT Image / GPT Image 2 is the primary and complete design tool**. Do not use it merely as a background or visual-base generator and then typeset the design yourself.

Required rule:

- The final submitted/client-facing infographic must be generated as a complete design by ChatGPT Image / GPT Image 2, including headline, section labels, body text, layout, visual hierarchy, illustration, and styling.
- Do **not** replace the model's typography with deterministic PIL/SVG/HTML text overlays as the main design path.
- Deterministic tools may only be used for file conversion, cropping, compression, or tiny non-design fixes that preserve the ChatGPT Image design.
- Because generated text can fail, the answer is not to bypass image generation; the answer is to **iterate the image prompt** until the full generated design has correct spelling, clean wrapping, and readable text.
- Mandatory QC: inspect every word in the generated image at full size and thumbnail size. If any word is misspelled, malformed, clipped, too small, or semantically wrong, regenerate rather than patching over it manually.

### 6. Build a strong layout system

Default infographic layout:

1. **Hero title block** — short title, subtitle/context, single framing sentence.
2. **Visual metaphor zone** — Moebius-style map/orbit/landscape/system diagram that encodes the thesis.
3. **Information cards** — 3–7 concise implications/steps/facts, each with a label and one compact sentence.
4. **Takeaway footer** — market read, source/caveat, or “what to watch next.”

Typography rules:

- Title: large, high contrast, no more than 5–8 words if possible.
- Section heads: short and parallel.
- Body: one sentence per card, no paragraph slabs.
- Use 2 typefaces max; prefer one sans + one mono/accent.
- Test thumbnail legibility before submission.

## Prompt Template

Use this as an internal full-design prompt for ChatGPT Image / GPT Image 2:

```text
Create a complete premium Moebius-inspired editorial infographic about [topic].
The final image must include all typography and layout inside the generated design.
Inspiration: expansive French sci-fi comic art, fine-line precision, surreal futuristic landscape, clean silhouettes, airy negative space, elegant systems-diagram composition. Do not copy any existing artwork or characters.
Information structure: [timeline/orbit/map/grid/checklist].
Brand/logo treatment: include the relevant company/product logos or clean accurate wordmarks for [companies/products], kept secondary to the information hierarchy. Do not invent fake logos; if exact logos cannot be rendered accurately, use tasteful labeled nodes in brand colours.
Exact text to render clearly:
Title: [short title]
Subtitle: [context]
Sections:
1. [short heading] — [one concise sentence]
2. [short heading] — [one concise sentence]
3. [short heading] — [one concise sentence]
Footer/caveat: [short caveat/source note]
Core metaphor: [metaphor].
Palette: [deep navy / sand / ivory / cyan / coral / lavender / graphite].
Style: modern editorial, crisp, refined, information-design ready, not cluttered.
Constraints: no logos, no fake UI text, no extra words, no misspellings, no tiny labels, no photorealistic people, no chaotic details.
Output: final polished infographic, ready to submit.
```

After generation, QC the actual pixels. If text is wrong, regenerate with shorter copy and stricter typography instructions; do not rebuild the design manually.

## Workflow

1. **Parse the brief and identify brands**
   - Extract required dimensions, format, exact text, audience, deliverables, and judging criteria.
   - Identify every named company/product and whether a logo or brand mark should appear.
   - Identify whether sources/caveats are required.

2. **Research and reduce**
   - Always do a research pass before design generation.
   - Gather enough current evidence to avoid false claims.
   - Check the current logo/brand treatment for named companies/products when logos are relevant.
   - Convert the topic into 3–7 crisp points.
   - Write the title, subtitle, and card copy before final layout.

3. **Choose a structure**
   - Market implications → orbit/map/cards.
   - Process → timeline/pipeline.
   - Comparison → matrix/quadrants.
   - System → layered architecture/constellation.
   - Checklist → vertical cards with clear action verbs.

4. **Generate the complete infographic in ChatGPT Image / GPT Image 2**
   - Use Moebius-inspired prompt language for the complete visual system.
   - Include the final title, labels, section copy, caveat, layout, and illustration in the image-generation prompt.
   - Keep copy short enough that the image model can render it cleanly.
   - Do not create a blank visual base for later manual typography.

5. **Export only; do not redesign manually**
   - Save the generated full-design image as `final.png`.
   - Deterministic tooling is allowed for conversion, compression, resizing, or cropping only.
   - Do not replace the ChatGPT Image typography/layout with PIL/SVG/HTML overlays.

6. **QC before delivery/submission**
   - Check required dimensions and file format.
   - Read every word at 100% and thumbnail size.
   - Confirm no misspellings, overflows, cropped text, or malformed letters.
   - Confirm visual hierarchy reads in under 5 seconds.
   - Confirm the Moebius inspiration is present but not derivative.
   - Confirm claims are honest and sourced/caveated.

## Taskmarket Submission Notes

For Taskmarket infographic jobs:

- Verify task state before working: status, expiry, mode, `pendingActions`, and `submissionCount`.
- Save artifacts under `~/.hermes/taskmarket-deliverables/<task-short-id>/`.
- Keep at minimum:
  - `prompt.txt` — full-design ChatGPT Image / GPT Image 2 prompt, including exact text.
  - `final.png` — final full-design image generated by ChatGPT Image / GPT Image 2.
  - `sources.md` — source/caveat notes when applicable.
  - `top-sheet.md` — direction, process, iterations, assumptions.
- Submit only after QC passes and a worker submit action is valid.
- Verify submission count/status after submit.

## Quality Bar

A passing infographic should be:

- **Readable**: the headline and main sections work at social-feed size.
- **Structured**: every visual element supports the information architecture.
- **Modern**: premium editorial/startup aesthetic, not template slop.
- **Moebius-inspired**: expansive, precise, imaginative, and calm.
- **Accurate**: no unsupported claims; caveats where facts are reported or uncertain.
- **Useful**: a stranger can understand the topic and remember the takeaway.

Reject or iterate if:

- It looks like a generic icon grid.
- The text is misspelled, too small, or clipped.
- The image is beautiful but the argument is unclear.
- The Moebius influence turns into clutter or direct copying.
- It uses stock clichés instead of a clear visual metaphor.
