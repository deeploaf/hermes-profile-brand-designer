---
name: visual-artifact-production
description: "Use when creating visual artifacts: diagrams, infographics, HTML mockups, design systems, p5.js sketches, Excalidraw files, TouchDesigner scenes, and quick design variants."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [design, diagrams, infographics, html, p5js, excalidraw, prototypes]
    related_skills: []
---

# Visual Artifact Production

## Overview

This umbrella covers class-level production of visual artifacts. Choose the output medium from the user's goal, then follow a source-grounded design workflow with concrete verification.

## When to Use

- Architecture/cloud/infra diagrams, flowcharts, maps, or hand-drawn diagrams.
- Infographics, visual explainers, decks, landing pages, or HTML prototypes.
- Quick sketch variants for product/UI decisions.
- Design-token authoring with DESIGN.md.
- Generative/interactive browser art using p5.js or pretext.
- Real-time visual systems with TouchDesigner MCP.

## Medium Selection

- **Architecture diagrams:** dark themed SVG/HTML or Excalidraw depending on polish vs hand-drawn collaboration needs.
- **Infographics:** use layout/style catalogs and structured content; keep claims sourced.
- **HTML design/prototypes:** use context-first design, standalone HTML/CSS/JS when appropriate, and real copy.
- **Design systems:** author and validate DESIGN.md tokens before downstream export.
- **Creative code:** p5.js for canvas/WebGL sketches; pretext for typographic/text-geometry demos.
- **TouchDesigner:** use MCP tools for live node graph construction and record/export when needed.

## Workflow

1. Clarify deliverable dimensions, audience, source material, and target format only when missing.
2. Choose one medium and avoid mixing incompatible workflows.
3. Create the artifact, not just a plan.
4. Verify by opening/rendering/exporting where possible.
5. Provide the final file path, URL, or media handle.

## Common Pitfalls

- Starting from vibes instead of the user's content and audience.
- Producing unverified HTML/SVG/JSON that was never rendered.
- Losing package-specific templates when consolidating; keep original support files archived unless fully re-homed.
- Using Excalidraw for high-polish marketing visuals or polished HTML for collaborative sketching when the opposite was requested.

## Verification Checklist

- [ ] Medium matches the requested artifact type.
- [ ] Source material and claims are represented accurately.
- [ ] Artifact was rendered/opened/exported or a blocker was stated.
- [ ] Final deliverable handle was provided.
