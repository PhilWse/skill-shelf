#!/usr/bin/env python3
"""Check a handover file (HANDOFF.md) against the handover skill's template.

Usage:
    python check_handoff.py <handover-file> [--max-words 1200]

Prints ERROR / WARN / OK lines and a summary.
Exit code: 0 = no errors (warnings possible), 1 = errors found, 2 = usage problem.
Standard library only, so it runs wherever Python 3.8+ is available.
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_KEYS = ["type", "project", "date", "revision", "mode", "coverage", "sensitive"]
ALLOWED = {
    "mode": {"write", "update"},
    "coverage": {"full", "partial"},
    "sensitive": {"none", "unpublished-data", "third-party-personal-data", "both"},
    "status": {"active", "paused", "done"},
}
LABELS = re.compile(r"\[(verified|inferred|belegt|vermutet)\]", re.IGNORECASE)
NONE_MARKERS = re.compile(r"^\s*[-*]?\s*(none|keine|nothing|nichts)\b", re.IGNORECASE)
PLACEHOLDER = re.compile(r"<[A-Za-zÄÖÜäöü…][^<>\n]{0,60}>")
NUMBERED_HEADING = re.compile(r"^##\s+(\d)\.\s+(.+)$")
PROMPT_HEADING = re.compile(r"^##\s+.*prompt.*$", re.IGNORECASE)

SECRETS = [
    ("GitHub token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}")),
    ("OpenAI/Anthropic-style key", re.compile(r"\bsk-(ant-)?[A-Za-z0-9_\-]{20,}")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("Password assignment", re.compile(r"(?i)\b(password|passwort|pwd)\s*[:=]\s*\S{4,}")),
]
POSSIBLE_IBAN = re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b")


def split_front_matter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    raw = text[3:end].strip("\n")
    body = text[end + 4:]
    fm = {}
    for line in raw.splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fm[key.strip()] = value.strip()
    return fm, body


def split_sections(body):
    """Return (ordered list of numbered sections, prompt section text, body before prompt)."""
    lines = body.splitlines()
    sections = []  # (number, title, [lines])
    prompt_lines = None
    current = None
    pre_prompt = []
    in_prompt = False
    for line in lines:
        numbered = NUMBERED_HEADING.match(line)
        if not in_prompt and PROMPT_HEADING.match(line) and not numbered:
            in_prompt = True
            prompt_lines = []
            current = None
            continue
        if in_prompt:
            prompt_lines.append(line)
            continue
        pre_prompt.append(line)
        if numbered:
            current = (int(numbered.group(1)), numbered.group(2).strip(), [])
            sections.append(current)
        elif line.startswith("## "):
            current = None
        elif current is not None:
            current[2].append(line)
    return sections, prompt_lines, "\n".join(pre_prompt)


def content_lines(lines):
    """Bullets and table data rows, without table header/separator rows."""
    out = []
    table_row_index = 0
    for line in lines:
        s = line.strip()
        if s.startswith("|"):
            table_row_index += 1
            if table_row_index <= 2:  # header + separator
                continue
            out.append(s)
        else:
            table_row_index = 0
            if s.startswith(("-", "*")) or re.match(r"^\d+\.", s):
                out.append(s)
    return out


def word_count(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    return len(re.findall(r"\w[\w'’\-]*", text))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file")
    parser.add_argument("--max-words", type=int, default=1200)
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"ERROR: file not found: {path}")
        return 2
    text = path.read_text(encoding="utf-8")
    errors, warns, oks = [], [], []

    # Front matter
    fm, body = split_front_matter(text)
    if fm is None:
        errors.append("No YAML front matter at the top of the file.")
        fm = {}
    else:
        missing = [k for k in REQUIRED_KEYS if not fm.get(k)]
        if missing:
            errors.append(f"Front matter is missing: {', '.join(missing)}")
        if fm.get("type") and fm["type"] != "handover":
            errors.append(f"Front matter 'type' should be 'handover', found '{fm['type']}'.")
        for key, allowed in ALLOWED.items():
            if fm.get(key) and fm[key] not in allowed:
                warns.append(f"Front matter '{key}: {fm[key]}' is not one of {sorted(allowed)}.")
        if fm.get("revision") and not fm["revision"].isdigit():
            warns.append("Front matter 'revision' should be an integer.")
        if not missing:
            oks.append("Front matter complete.")

    # Sections
    sections, prompt_lines, pre_prompt = split_sections(body)
    numbers = [n for n, _, _ in sections]
    if numbers != [1, 2, 3, 4, 5, 6]:
        errors.append(f"Expected sections '## 1.' to '## 6.' in order, found {numbers or 'none'}.")
    else:
        oks.append("Sections 1-6 present and in order.")
    if prompt_lines is None:
        errors.append("No resume prompt section ('## Resume prompt' / '## Einstiegs-Prompt') after section 6.")
    elif not "".join(prompt_lines).strip():
        errors.append("Resume prompt section is empty.")
    else:
        oks.append("Resume prompt present.")

    by_number = {n: (title, lines) for n, title, lines in sections}
    for n in range(1, 7):
        if n in by_number and not "".join(by_number[n][1]).strip():
            msg = f"Section {n} ({by_number[n][0]}) is empty."
            (errors if n == 6 else warns).append(msg + (" Write 'None'/'Keine' if nothing applies." if n == 5 else ""))

    # Evidence labels in sections 4 and 5
    for n in (4, 5):
        if n not in by_number:
            continue
        rows = [r for r in content_lines(by_number[n][1]) if not NONE_MARKERS.match(r.strip("| "))]
        unlabelled = [r for r in rows if not LABELS.search(r)]
        if unlabelled:
            warns.append(f"Section {n}: {len(unlabelled)} of {len(rows)} entries lack a [verified]/[inferred] "
                         f"([belegt]/[vermutet]) label, e.g. '{unlabelled[0][:70]}'.")
        elif rows:
            oks.append(f"Section {n}: all {len(rows)} entries labelled.")

    # Length (front matter and resume prompt excluded)
    words = word_count(pre_prompt)
    if words > args.max_words:
        warns.append(f"Body has {words} words (budget {args.max_words}). Cut changelog detail first; never cut sections 5 and 6.")
    else:
        oks.append(f"Length {words} words (budget {args.max_words}).")

    # Leftover placeholders
    placeholders = sorted(set(PLACEHOLDER.findall(text)))
    if placeholders:
        warns.append(f"Possible unfilled placeholders: {', '.join(placeholders[:5])}")

    # Secrets
    for name, pattern in SECRETS:
        if pattern.search(text):
            errors.append(f"Possible credential in file ({name}). Remove the value; note only that it was exposed.")
    if POSSIBLE_IBAN.search(text):
        warns.append("Something that looks like an IBAN/account number appears in the file. Check and remove if real.")

    # Sensitive flag consistency
    if fm.get("sensitive") and fm["sensitive"] != "none" and "⚠" not in body:
        warns.append("'sensitive' is set but no ⚠ warning callout was found under the title.")
    if fm.get("coverage") == "partial" and "ℹ" not in body:
        warns.append("'coverage: partial' is set but no ℹ callout names the gap.")

    for line in oks:
        print(f"OK:    {line}")
    for line in warns:
        print(f"WARN:  {line}")
    for line in errors:
        print(f"ERROR: {line}")
    print(f"\nSummary: {len(errors)} error(s), {len(warns)} warning(s), {words} words.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
