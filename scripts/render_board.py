#!/usr/bin/env python3
"""Render a validated candidate interview JSON spec into a standalone Apple Freeform HTML board."""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = SKILL_ROOT / "resources" / "template.html"
DEFAULT_OUT_DIR = Path.home() / "Documents" / "InterviewBoards"


def collect_markup_refs(resume: dict) -> tuple[set[str], set[str]]:
    anchors: set[str] = set()
    hl_qids: set[str] = set()
    anchor_re = re.compile(r"\{\{anchor:([a-zA-Z0-9_-]+)\|")
    hl_re = re.compile(r"\{\{hl:(?:strength|risk):([a-zA-Z0-9_-]+)\|")

    def scan(value):
        if isinstance(value, str):
            anchors.update(anchor_re.findall(value))
            hl_qids.update(hl_re.findall(value))
        elif isinstance(value, list):
            for item in value:
                scan(item)
        elif isinstance(value, dict):
            for item in value.values():
                scan(item)

    scan(resume)
    return anchors, hl_qids


def sanitize_filename(text: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|\s]+', "_", text.strip())
    return cleaned.strip("_") or "candidate"


def validate_data(data: dict) -> list[str]:
    errors: list[str] = []
    for key in ("meta", "resume", "questions"):
        if key not in data:
            errors.append(f"Missing required top-level key: {key}")

    if errors:
        return errors

    lang = data.get("meta", {}).get("lang")
    if lang is not None and lang not in ("zh", "en", "es"):
        errors.append(f"Unsupported meta.lang `{lang}` (expected `zh`, `en`, or `es`).")

    verdict = data.get("verdict")
    if isinstance(verdict, dict):
        tone = verdict.get("badgeTone")
        if tone is not None and tone not in ("recommend", "strong", "caution", "pass"):
            errors.append(f"Invalid verdict.badgeTone `{tone}` (expected recommend/strong/caution/pass).")

    questions = data.get("questions", [])
    if not isinstance(questions, list) or not questions:
        errors.append("`questions` must be a non-empty list.")
        return errors

    anchors, hl_qids = collect_markup_refs(data["resume"])
    seen_qids: set[str] = set()

    for idx, q in enumerate(questions, start=1):
        qid = q.get("id")
        if not qid:
            errors.append(f"Question #{idx} missing `id`.")
        elif qid in seen_qids:
            errors.append(f"Duplicate question id: {qid}")
        else:
            seen_qids.add(qid)

        side = q.get("side")
        if side is not None and side not in ("left", "right"):
            errors.append(f"Question {qid or idx} has invalid `side` `{side}` (expected `left` or `right`).")

        minutes = q.get("minutes")
        if minutes is not None and (isinstance(minutes, bool) or not isinstance(minutes, (int, float)) or minutes <= 0):
            errors.append(f"Question {qid or idx} `minutes` must be a positive number.")

        anchor_id = q.get("anchorId")
        if not anchor_id:
            errors.append(f"Question {qid or idx} missing `anchorId`.")
        elif anchor_id not in anchors:
            errors.append(
                f"Question {qid or idx} references anchorId `{anchor_id}` not found in resume markup."
            )
        extra_aids = q.get("anchorIds")
        if extra_aids is not None:
            if not isinstance(extra_aids, list):
                errors.append(f"Question {qid or idx} `anchorIds` must be a list.")
            else:
                for extra_aid in extra_aids:
                    if extra_aid not in anchors:
                        errors.append(
                            f"Question {qid or idx} references anchorIds entry `{extra_aid}` not found in resume markup."
                        )

        levels = q.get("levels", [])
        if not isinstance(levels, list) or not levels:
            errors.append(f"Question {qid or idx} must have at least 1 level.")
            continue
        for l_idx, lvl in enumerate(levels, start=1):
            if not lvl.get("question"):
                errors.append(f"Question {qid or idx} level #{l_idx} missing `question` text.")
            if not isinstance(lvl.get("info"), dict):
                errors.append(f"Question {qid or idx} level #{l_idx} missing `info` dict.")
            else:
                cp = lvl["info"].get("counterProbe")
                if cp is not None and not isinstance(cp, str):
                    errors.append(f"Question {qid or idx} level #{l_idx} `info.counterProbe` must be a string.")
            lvl_aids = []
            if lvl.get("anchorId"):
                lvl_aids.append(lvl["anchorId"])
            raw_lvl_aids = lvl.get("anchorIds")
            if raw_lvl_aids is not None:
                if not isinstance(raw_lvl_aids, list):
                    errors.append(f"Question {qid or idx} level #{l_idx} `anchorIds` must be a list.")
                else:
                    lvl_aids.extend(raw_lvl_aids)
            for laid in lvl_aids:
                if laid not in anchors:
                    errors.append(
                        f"Question {qid or idx} level #{l_idx} references anchor `{laid}` not found in resume markup."
                    )

    orphan_hl = sorted(qid for qid in hl_qids if qid not in seen_qids)
    for qid in orphan_hl:
        errors.append(f"Highlight marker references unknown question id `{qid}`.")

    # Verify all {{anchor:...}} / {{hl:...}} markers are well-formed with zero leftover braces
    token_re = re.compile(r"\{\{(anchor|hl):([a-zA-Z0-9_:-]+)\|([^{}]*)\}\}")

    def check_well_formed(value, path_label="resume"):
        if isinstance(value, str):
            text = value
            for _ in range(8):
                nxt = token_re.sub(r"\3", text)
                if nxt == text:
                    break
                text = nxt
            if "{{" in text or "}}" in text:
                errors.append(f"Malformed or unclosed markup token in `{path_label}`: {value[:80]}")
        elif isinstance(value, list):
            for i, item in enumerate(value):
                check_well_formed(item, f"{path_label}[{i}]")
        elif isinstance(value, dict):
            for k, item in value.items():
                check_well_formed(item, f"{path_label}.{k}")

    check_well_formed(data["resume"])

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Render Ask Board HTML file.")
    parser.add_argument("--input", "-i", required=True, help="Path to candidate JSON file.")
    parser.add_argument(
        "--output-dir",
        default=str(DEFAULT_OUT_DIR),
        help="Output directory when --output is omitted.",
    )
    parser.add_argument("--output", "-o", help="Explicit output HTML file path.")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.is_file():
        print(f"[ERROR] Input JSON not found: {input_path}", file=sys.stderr)
        return 1

    if not TEMPLATE_PATH.is_file():
        print(f"[ERROR] Template HTML not found: {TEMPLATE_PATH}", file=sys.stderr)
        return 1

    try:
        data = json.loads(input_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[ERROR] Invalid JSON: {exc}", file=sys.stderr)
        return 1

    errors = validate_data(data)
    if errors:
        print("[ERROR] Schema validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    meta = data.get("meta", {})
    candidate = meta.get("candidateName") or data.get("resume", {}).get("name") or "Candidate"
    role = meta.get("role") or "Interview"
    date_str = meta.get("date") or datetime.date.today().strftime("%Y-%m-%d")
    compact_date = date_str.replace("-", "")
    page_title = meta.get("boardTitle") or f"{candidate} · {role} · 面试画布"

    if args.output:
        out_path = Path(args.output).expanduser().resolve()
    else:
        out_dir = Path(args.output_dir).expanduser().resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        fname = f"{compact_date}_{sanitize_filename(candidate)}_{sanitize_filename(role)}.html"
        out_path = out_dir / fname

    out_path.parent.mkdir(parents=True, exist_ok=True)

    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    json_blob = json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    safe_title = (
        page_title.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )

    html = template.replace("__PAGE_TITLE__", safe_title).replace("__BOARD_DATA_JSON__", json_blob)
    out_path.write_text(html, encoding="utf-8")

    print(f"[OK] Rendered {len(data['questions'])} questions -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
