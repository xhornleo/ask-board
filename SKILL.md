---
name: ask-board
description: >-
  Generate an Apple Freeform and Apple Pencil style interactive single-file HTML
  interview board (Ask Board) from any candidate resume (image, PDF, or text),
  optional JD or business context, and optional custom questions. Use whenever
  the user asks to create an ask board, resume board, visual interview canvas,
  interactive HTML interview guide, or turn a resume into a step-by-step
  annotated questioning board.
---

# Ask Board Skill

Turn any candidate resume (image, PDF, Markdown, or pasted text) plus optional job context and custom questions into a standalone, offline-ready **Apple Freeform + Apple Pencil** interactive HTML interview board saved to `~/Documents/InterviewBoards/`.

## Core Design Contract

1. **Bounded Freeform Canvas**: Light dot-grid pan/zoom canvas with generous finite bounds, zero-jitter wall stops, iPad two-finger pinch zoom, full-page anti-selection lock, a clean unified white resume sheet in the center, and a collapsible verdict card taped above the top edge.
2. **Dual-Layer Pencil Strokes**:
   - **Persistent subtle layer**: Pale mint-green highlighter marks for strengths (`strength`) and coral-red wavy underlines for risks (`risk`) remain quietly on the resume; clicking any mark jumps straight to its linked question.
   - **Active focus layer**: Stepping to a question clears the previous question's crimson circle, connector arrow, and sticky notes, glides the camera to the target resume anchor, and animates a fresh Apple Pencil crimson stroke, curved arrow, and handwritten sticky note.
3. **1 → 2 → 3 Branching Follow-Up Tree**:
   - **Level 1**: Ultra-short, spoken, zero-leak primary question pinned outside the resume margin.
   - **Level 2**: Expandable hand-drawn branch for deeper probing once the candidate answers.
   - **Level 3**: Expandable hand-drawn branch for stress-testing, red-line checking, or scenario transfer.
   - **Private `i` Cheat Sheet Popover**: Every layer carries an `i` button revealing the resume anchor, benchmarks, and pass/red-flag listen cues without cluttering the canvas or leaking strategy.
4. **Minimal Pure Cue-Board**: No form inputs, scoring widgets, or distractions. Only step navigation, L2/L3 branch expansion, `i` popovers, pan/zoom, and one-click Overview mode.
5. **Universal & Context-Aware**: Works for any role, language, or industry. Automatically inherits JD criteria, benchmarks, and peer comparisons already present in the current conversation when available, and incorporates any extra questions supplied by the user.

## Workflow

### Step 1: Parse the Resume Faithfully
- If the resume is a tall or compressed screenshot where small print is hard to read, slice and upscale it into readable bands before transcribing. Never guess blurry numbers, company names, or dates.
- Transcribe the full meaningful text of the resume into structured JSON sections (header, summary, experience, projects, education, skills) so the interviewer can cross-check every detail on the unified paper sheet.

### Step 2: Design the Interview Tree & Resume Annotations
- Read [references/schema.md](./references/schema.md) for the exact JSON structure and inline markup rules.
- Scale question count and follow-up depth to the target interview duration (default to **40 minutes** if unspecified):
  - **15–20 min quick screen**: 4–5 question groups × 2 levels (8–10 spoken questions total), focused on deal-breakers and rapid verification.
  - **30–40 min standard interview (default)**: 8–9 question groups × 3 levels (24–27 spoken questions total), covering key projects, metrics, risks, and transfer scenarios.
  - **45–60 min deep-dive / final round**: 10–12 question groups × 3 levels (30–36 spoken questions total), probing architecture, unit economics, edge cases, collaboration, and leveling.
- Include a `minutes` estimate on each question group whose sum roughly matches `meta.interviewDuration`.
- Place exact inline anchor markers (`{{anchor:q1|...}}`) and optional persistent highlight markers (`{{hl:strength:q2|...}}` or `{{hl:risk:q1|...}}`) inside the resume text.
- Write every spoken question in crisp conversational phrasing with **zero leaks** of internal targets or desired answers; keep all private benchmarks and listen cues strictly inside each layer's `info` object.

### Step 3: Render the Standalone HTML Board
- Write the JSON payload to a temporary file in the conversation's scratch directory.
- Run the bundled renderer script [scripts/render_board.py](./scripts/render_board.py) relative to this skill directory (Python 3 standard library only, zero external packages):
  ```bash
  python3 <skill_dir>/scripts/render_board.py \
    --input /path/to/candidate_data.json \
    --output-dir ~/Documents/InterviewBoards
  ```
- Optional `--output /explicit/path.html` overrides the default naming (`YYYYMMDD_<CandidateName>_<Role>.html`).
- The script validates the JSON schema, verifies every `anchorId` and `hl` highlight `qid`, injects the data into [resources/template.html](./resources/template.html), and outputs a single self-contained HTML file.

### Step 4: Verify & Deliver
- Confirm the renderer exits with code `0` and zero validation errors.
- Share the clickable `file://` link to the generated HTML file along with a concise 2–3 sentence verdict summary and keyboard shortcuts (`←`/`→` 切题、`2`/`3` 展开追问、`I` 小抄、`O` 全景总览).
