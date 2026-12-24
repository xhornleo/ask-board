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
   - **Active focus layer (per-level & multi-point strokes)**: Stepping to a question clears previous strokes, glides the camera to the target anchor(s), and animates crimson Apple Pencil strokes for Level 1. Expanding Level 2 or Level 3 automatically draws matching cobalt-blue (L2) or plum-purple (L3) circles and arrows onto any distinct resume phrases that follow-up probes, and supports circling multiple resume points (`anchorIds`) for a single question layer.
3. **1 → 2 → 3 Branching Follow-Up Tree**:
   - **Level 1**: Ultra-short, spoken, zero-leak primary question pinned outside the resume margin.
   - **Level 2**: Expandable hand-drawn branch for deeper probing once the candidate answers.
   - **Level 3**: Expandable hand-drawn branch for stress-testing, red-line checking, or scenario transfer.
   - **Private `i` Cheat Sheet Popover**: Every layer carries an `i` button revealing the resume anchor, benchmarks, and pass/red-flag listen cues without cluttering the canvas or leaking strategy.
4. **Minimal Pure Cue-Board**: No form inputs, scoring widgets, or distractions. Only step navigation, L2/L3 branch expansion, `i` popovers, pan/zoom, and one-click Overview mode.
5. **Strictly Scoped to Provided Inputs**: Base every question and cheat sheet strictly on the **candidate's resume**, the **explicitly provided JD**, and any **reference materials or custom questions given for this interview**. NEVER pull unrelated benchmarks, prior candidates, or leftover assumptions from earlier chat turns unless the user explicitly asks to include them.

## Workflow

### Step 1: Parse the Resume Faithfully (Zero Compression & Full Links)
- If the resume is a tall or compressed screenshot where small print is hard to read, slice and upscale it into readable bands before transcribing. Never guess blurry numbers, company names, or dates.
- **Preserve 100% of the resume content without summarizing or dropping projects**: transcribe every section, company background, project, movie/product title, bullet detail, skill item, and metric verbatim or lightly normalized for typography so the interviewer NEVER has to switch back to the original PDF during the interview.
- **Preserve EVERY portfolio, demo, GitHub, Figma, Notion, Feishu, or personal website link**: keep all visible URLs verbatim using `[Label](https://...)` or full `https://...` URLs in `contacts`, `tags`, or `bullets` so they render as clickable links on the board. When the input is a local PDF file, also extract any embedded PDF `/URI` hyperlink annotations (e.g., behind underlined words like "作品集" or "Demo") and preserve them as `[显示名](URL)`. Never strip or omit candidate links.

### Step 2: Design the Interview Tree & Resume Annotations
- Read [references/schema.md](./references/schema.md) for the exact JSON structure and [references/questioning_playbook.md](./references/questioning_playbook.md) for the **Who/Topgrading + Behavioral Funnel + Bar Raiser + Google Pivot** questioning framework.
- **Strict Grounding Rule**: Ground every question, follow-up, and cheat sheet ONLY in the current candidate's resume, the provided JD, and explicitly supplied reference docs. Do NOT inject unrequested history or metrics from previous conversations.
- **Strict 3-Phase Progression & Module Locality (Zero Random Jumping, Zero Cross-Page Lines)**:
  1. **Phase 1 · 开场暖场 (1 group)**: Anchored strictly in the top header/summary. NEVER jump down to recent jobs or dates during warm-up.
  2. **Phase 2 · 项目经历 · 由远及近、一家聊透 (Core body, chronological oldest → newest)**: Move strictly from earliest experience to most recent experience. **Finish ALL questions about one company/module before moving to the next**—NEVER scatter one company's questions across Q1, Q4, and Q6. If the most recent company needs 2 groups, place them strictly back-to-back.
  3. **Phase 3 · 个人能力与创新 (1–2 groups)**: Anchored strictly in portfolio, skills, or research sections at the end—never jump back into earlier job entries.
  4. **Same-Module Locality for L1/L2/L3**: All anchors (`anchorId`/`anchorIds`) within one question group MUST sit inside the **same company/section or immediately adjacent bullets** (within ~350px vertically). NEVER draw a cross-page arrow from Page 2 back up to Page 1 inside a single question!
- **One-Point Natural Spoken Chinese (Zero Mental Translation)**:
  - **One question = ONE single ask**: NEVER cram two questions into one sentence (e.g., never ask "是不是你自己做的，爆款选题怎么定？"—ask the first in L1, the second in L2).
  - **Talk like a real person chatting, not reading a PPT**: 12–20 spoken characters, plain everyday words, easy to read aloud verbatim without any mental conversion. Strictly ban stiff written jargon (such as 矩阵、拉开层次、实证落地、链路、杠杆、闭环、抓手、赋能、颗粒度).
  - **Ban generic water questions**: Never waste a main question on cliché HR filler ("最大短板是什么", "最头疼的一件事", "适应小团队吗"). Every question must probe a specific fact, decision, trade-off, or missing proof on THIS resume + JD + reference doc.
- **Scale question count to interview duration (default 40 minutes)**:
  - **15–20 min quick screen**: 4–5 groups × 2 levels (8–10 spoken questions)
  - **30–40 min standard interview (default)**: 7–8 groups × 3 levels (21–24 spoken questions)
  - **45–60 min deep-dive / final round**: 9–11 groups × 3 levels (27–33 spoken questions)
- Include a `minutes` estimate on each group whose sum matches `meta.interviewDuration`.
- **Strict 1-to-1 Semantic Anchor Alignment (Zero Misplaced Circles)**:
  - **Level 1's `anchorId` / `anchorIds` MUST wrap the exact resume phrase that Level 1's question directly asks about**—NEVER bind Level 1 to a phrase that belongs to Level 2 or Level 3.
  - **Whenever Level 2 or Level 3 probes a different resume phrase (or multiple phrases), ALWAYS attach `anchorId` / `anchorIds` on that level** so expanding L2 draws cobalt-blue circles and expanding L3 draws plum-purple circles directly on the exact facts they ask about.
  - Before rendering, cross-check every level's spoken question against its anchored resume text to confirm they refer to the exact same fact.
- Place exact inline anchor markers (`{{anchor:q1|...}}`) and optional persistent highlight markers (`{{hl:strength:q2|...}}` or `{{hl:risk:q1|...}}`) inside the resume text.
- Keep spoken questions zero-leak; place all private evaluation criteria, JD alignment points, pass/warn cues, and optional `counterProbe` ("打太极补刀") phrasing inside each layer's `info` object.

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
