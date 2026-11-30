"""Build dashboard/index.html from dashboard/page.html and dashboard/sections/*.

Sections are joined in name order. Placeholders filled in every file:
  {{PROJECT_NAME}}    the project name
  {{BUILD_DATE}}      the date of the build (the page replaces it with today's date when opened)
  {{SETTINGS_TABLE}}  the "My settings" block from CLAUDE.md as a table

Run:  .venv/bin/python dashboard/build.py
"""

from __future__ import annotations

import datetime as dt
import html
import re
from pathlib import Path

PROJECT_NAME = "Trading System"

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SECTIONS_DIR = HERE / "sections"
PAGE = HERE / "page.html"
OUT = HERE / "index.html"
RULES = ROOT / "CLAUDE.md"

# Labels in the "My settings" block, in the order they appear.
SETTING_LABELS = [
    "Bar size",
    "Data",
    "Training",
    "Locked test",
    "Study tickers",
    "Market ticker",
    "Engine candidates",
    "Safe candidates",
    "Cash ticker",
    "Studied but never traded",
    "Sleeve tickers",
    "Cost",
    "Starting money",
]


def read_settings(path: Path = RULES) -> list[tuple[str, str]]:
    """Pull the label/value pairs out of the '## My settings' section."""
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^## My settings[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        raise SystemExit("CLAUDE.md has no '## My settings' section")
    block = " ".join(m.group(1).split())
    pattern = "|".join(re.escape(label) for label in sorted(SETTING_LABELS, key=len, reverse=True))
    hits = list(re.finditer(rf"(?<![\w-])({pattern}):", block))
    pairs = []
    for i, hit in enumerate(hits):
        end = hits[i + 1].start() if i + 1 < len(hits) else len(block)
        pairs.append((hit.group(1), block[hit.end():end].strip()))
    found = {label for label, _ in pairs}
    missing = [label for label in SETTING_LABELS if label not in found]
    if missing:
        raise SystemExit(f"CLAUDE.md settings are missing: {', '.join(missing)}")
    return pairs


def settings_table(pairs: list[tuple[str, str]]) -> str:
    rows = "\n".join(
        f"      <tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>" for k, v in pairs
    )
    return f"<table>\n{rows}\n    </table>"


def build() -> Path:
    sections = sorted(p for p in SECTIONS_DIR.iterdir() if p.is_file() and not p.name.startswith("."))
    if not sections:
        raise SystemExit("dashboard/sections is empty")
    body = "\n".join(p.read_text(encoding="utf-8").rstrip() for p in sections)
    page = PAGE.read_text(encoding="utf-8").replace("{{SECTIONS}}", body)
    fills = {
        "{{PROJECT_NAME}}": html.escape(PROJECT_NAME),
        "{{BUILD_DATE}}": dt.date.today().strftime("%A, %B %-d, %Y"),
        "{{SETTINGS_TABLE}}": settings_table(read_settings()),
    }
    for key, value in fills.items():
        page = page.replace(key, value)
    leftover = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", page)))
    if leftover:
        raise SystemExit(f"Unfilled placeholders: {', '.join(leftover)}")
    OUT.write_text(page, encoding="utf-8")
    print(f"Built {OUT.relative_to(ROOT)} from {len(sections)} section(s): {', '.join(p.name for p in sections)}")
    return OUT


if __name__ == "__main__":
    build()
