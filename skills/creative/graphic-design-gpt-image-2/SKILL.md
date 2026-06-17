---
name: graphic-design-gpt-image-2
description: Use for Taskmarket/client graphic design deliverables such as posters, social graphics, ads, simple explainers, and campaign visuals. Oscar prefers GPT Image 2 as the primary/entire creative generation path for these jobs.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [graphic-design, taskmarket, gpt-image-2, social-graphics, posters]
    related_skills: [taskmarket, taskmarket-creative-deliverables, logo-design-gpt-image-2]
---

# Graphic Design with GPT Image 2

## When to use

Use this skill when completing paid or client-style graphic design tasks: posters, social media graphics, explainer cards, ads, campaign visuals, simple brand graphics, or marketplace creative deliverables.

Oscar's standing preference: **use GPT Image 2 as the primary/entire creative generation path** for these jobs. Do not substitute hand-authored SVG/HTML/Canva-style mockups as the primary artifact unless GPT Image 2 is unavailable or Oscar explicitly asks for manual/vector production.

## Core workflow

1. **Load relevant skills first**
   - `brand-reference-portfolio` for any brand/graphic/design task; it contains the mandatory Dribbble/reference scout.
   - `taskmarket` for marketplace tasks.
   - `taskmarket-creative-deliverables` for Taskmarket creative jobs.
   - `logo-design-gpt-image-2` when the deliverable is a logo/brand mark.

2. **Scout references before generation**
   Before GPT Image 2 or any asset creation, run a quick Dribbble/reference scout. Use live Dribbble/web references to calibrate taste, then translate mechanisms — never copy.

   Minimum scout:
   - Search Dribbble/web for the category + desired style/taste level.
   - Save or inspect reference URLs/contact sheet when possible.
   - Extract 3–6 mechanisms: composition, type, palette, graphic device, image language, system behavior.
   - Add explicit anti-cliché / anti-copy constraints to the generation prompt.

   For logo/identity jobs, use the profile-local scraper when useful:
   ```bash
   mkdir -p /path/to/design-references && cd /path/to/design-references
   python ~/.hermes/profiles/brand-designer/skills/creative/logo-design-gpt-image-2/scripts/scrape_dribbble_logo_refs.py
   ```

3. **Verify task state before working**
   ```bash
   TASKMARKET_API_URL=https://api.taskmarket.dev taskmarket task get <taskId>
   ```
   Check `status`, `expiryTime`, `mode`, `submissionCount`, and `pendingActions`. If status is already `pending_approval`, another worker may already have submitted and additional submissions may be rejected or ignored. Still produce a local artifact if Oscar asks to attempt, but report the marketplace state honestly.

4. **Generate with GPT Image 2**
   Before accepting/starting a GPT Image 2-only paid design task, source local credentials if present and verify generation access early:
   ```bash
   set -a
   [ -f ~/.hermes/.env ] && . ~/.hermes/.env
   [ -f ~/.hermes/profiles/brand-designer/.env ] && . ~/.hermes/profiles/brand-designer/.env
   set +a
   test -n "$OPENAI_API_KEY" || { echo "OPENAI_API_KEY missing; cannot generate with GPT Image 2"; exit 1; }
   ```

   Pitfall: in this `brand-designer` Hermes profile, terminal commands may run with `HOME` pointing at the profile home directory, so `~/.hermes/.env` may not resolve to the install root you expect. If the key appears missing, source both the install root and profile env paths without printing secrets:
   ```bash
   set -a
   [ -f "$HOME/.hermes/.env" ] && . "$HOME/.hermes/.env"
   [ -f "$HOME/.hermes/profiles/brand-designer/.env" ] && . "$HOME/.hermes/profiles/brand-designer/.env"
   [ -f "$HERMES_HOME/.env" ] && . "$HERMES_HOME/.env"
   set +a
   test -n "$OPENAI_API_KEY" || { echo "OPENAI_API_KEY missing; cannot generate with GPT Image 2"; exit 1; }
   ```
   If the key is missing in an unattended run, do not substitute manual SVG/HTML/mockups as the primary deliverable; report the exact setup step needed and skip submission. If the API returns `billing_hard_limit_reached` / “Billing hard limit has been reached,” treat GPT Image 2 as unavailable for this run: do not substitute manual SVG/HTML/mockups as the primary deliverable, do not submit, and report the exact billing blocker plus any prompt path created.

   Prefer the OpenAI Images API directly when `OPENAI_API_KEY` is available:
   ```python
   POST https://api.openai.com/v1/images/generations
   {
     "model": "gpt-image-2",
     "prompt": "...",
     "size": "1024x1024",
     "n": 1
   }
   ```
   Notes:
   - Do not pass `response_format` to `gpt-image-2` if the API rejects it; handle either `b64_json` or `url` in the response.
   - Use square (`1024x1024`) for social posts unless the brief asks for portrait/landscape.
   - Save prompt and output under `~/.hermes/taskmarket-deliverables/<task-short-id>/`.

5. **Prompt like an art director**
   Include:
   - Audience and goal.
   - One clear core idea/metaphor.
   - Composition and hierarchy.
   - Required exact headline/subheadline if any.
   - Visual style and palette.
   - Constraints: no clutter, no tiny text, no photorealism, no copied logos, no mockups unless requested.

   Template:
   ```text
   Create a clean modern [poster/social graphic] for [brand/topic].
   Audience: [who should understand it].
   Core idea: [simple metaphor].
   Composition: [layout, hero object, steps/cards/arrows]. Include headline: "..." and subheadline: "...".
   Style: [flat vector / premium startup illustration / editorial / playful], high contrast, social-media ready.
   Palette: [colours].
   Constraints: no clutter, no tiny text, no misspelled words, no copied brand logos, no photorealism, no 3D, no mockup frame.
   Output: final polished artwork, ready to post.
   ```

6. **Mandatory self-review gate before submission**
   You MUST review the actual generated pixels before submitting any Taskmarket/client graphic design task. Use `vision_analyze` or an equivalent image inspection path on the generated image and explicitly verify that it meets the requester spec and is up to paid-client standard.

   Check:
   - Brief fit: every requested element, format, audience, and usage context is addressed.
   - Text spelling and legibility: no misspelled words, broken letterforms, extra words, or unreadable microtext.
   - Visual quality/professionalism: polished composition, hierarchy, colour, spacing, and no obvious AI artifacts.
   - Concept clarity: the intended audience can understand the message quickly.
   - Clutter/detail: no tiny details that fail at social thumbnail size.
   - Taskmarket/client suitability: would you be comfortable submitting this as paid work?

   Make an explicit decision: `Pass`, `Needs iteration`, or `Reject`.
   - Submit only on `Pass`.
   - If `Needs iteration`, regenerate or edit first, then review again.
   - If `Reject`, start over with a clearer prompt.

   Never submit merely because a file exists. Never claim completion unless marketplace state verifies the submission.

7. **Optimize file size if needed**
   If PNG upload is slow or large, make an optimized JPG while preserving the GPT-generated artwork:
   ```bash
   python3 - <<'PY'
   from PIL import Image
   from pathlib import Path
   p = Path('input.png')
   out = p.with_suffix('.optimized.jpg')
   Image.open(p).convert('RGB').save(out, 'JPEG', quality=92, optimize=True, progressive=True)
   print(out, out.stat().st_size)
   PY
   ```

8. **Submit and verify**
   Submit only when task state allows it or Oscar explicitly says to attempt anyway:
   ```bash
   TASKMARKET_API_URL=https://api.taskmarket.dev taskmarket task submit <taskId> --file <artifact>
   TASKMARKET_API_URL=https://api.taskmarket.dev taskmarket task get <taskId>
   TASKMARKET_API_URL=https://api.taskmarket.dev taskmarket task submissions <taskId>
   ```
   Confirm `submissionCount` increments or your worker address appears in submissions. Never claim success from a local file alone.

## Taskmarket device/key pitfalls

- In the `brand-designer` profile, Hermes may set `HOME` to the profile home directory while an existing Taskmarket keystore may live under the user's normal home. If `taskmarket deposit` says `Keystore not found` under profile HOME, run Taskmarket CLI commands with the normal user `HOME` in the same env-loaded shell command; do not print secrets.
- `Failed to fetch device key ... Device not found` means the local keystore's `deviceId/apiToken` is not registered on the selected API/network.
- `taskmarket init` is safe to run, but if a stale keystore exists it may simply print it instead of registering a new device. Back up the keystore before replacing it.
- If a submit command times out, verify with `taskmarket task submissions <taskId>` before retrying to avoid duplicate submissions.
- If a task is already `pending_approval`, the backend may not accept further worker submissions; report this directly.

## Deliverable report format

After attempting a job, report:

- Task ID and current status.
- Artifact path(s), including optimized upload copy if created.
- GPT Image 2 usage confirmed.
- QC decision.
- Submission result: success with submission ID/worker address, or exact blocker/error.
- Next action required from requester/user.
