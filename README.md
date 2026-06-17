# Hermes Brand Designer Profile

A shareable Hermes profile distribution for a modern brand designer / creative director agent.

The profile is tuned for:

- Brand strategy and identity systems
- Logo and wordmark direction
- Modern graphic design and art direction
- GPT Image 2 / ChatGPT Image creative deliverables
- Taskmarket creative/design submissions
- Moebius-inspired modern infographic design with research-first structure

## Install

```bash
hermes profile install github.com/deeploaf/hermes-profile-brand-designer --alias
```

Then add your OpenAI key to the installed profile env file:

```bash
hermes -p brand-designer config env-path
# edit the printed .env path and set OPENAI_API_KEY
```

Run:

```bash
brand-designer chat -q "Design a visual identity direction for ..."
```

## Included skills

- `graphic-design-gpt-image-2` — GPT Image 2-first client/Taskmarket graphic deliverables.
- `infographic-design` — research-first, Moebius-inspired infographic workflow; GPT Image 2 generates the full design including text.
- `logo-design-gpt-image-2` — logo/wordmark-focused generation workflows.
- `brand-reference-portfolio` — reference mechanisms and taste library for brand work.
- `visual-artifact-production` — production guidance for visual artifacts.
- `taskmarket`, `taskmarket-creative-deliverables`, `taskmarket-operator` — marketplace workflows and safety gates.

## Design rules baked into this profile

- Research before designing infographics.
- Use company/product logos or accurate wordmarks when relevant, without inventing fake logos.
- For infographics, ChatGPT Image / GPT Image 2 should produce the full final design, including text and layout.
- Always QC generated images before delivery/submission.

## Safety

This distribution does **not** include local memories, sessions, auth tokens, `.env`, logs, or task artifacts.
