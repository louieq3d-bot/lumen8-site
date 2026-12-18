#!/usr/bin/env python3
"""Editable Word copy of the annotated mini-grid feasibility study terms of reference (L8-KW-04).

The page /guides/mini-grid-feasibility-study/terms-of-reference/ (content/kw/l8-002.json) promises "an editable Word
file". This script writes it from the same reviewed content, so the page and the file never disagree:
/guides/mini-grid-feasibility-study/terms-of-reference/mini-grid-feasibility-study-terms-of-reference.docx

Ungated: the page links the file directly. The output is byte-stable (fixed document dates and zip timestamps), so
re-running it without a content change leaves git clean. Re-run it after editing content/kw/l8-002.json.

Run from the repo root: python tools/tor_docx.py   (needs python-docx)
"""
from __future__ import annotations

import io
import json
import re
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "kw" / "l8-002.json"
REL = "/guides/mini-grid-feasibility-study/terms-of-reference/mini-grid-feasibility-study-terms-of-reference.docx"
OUT = ROOT / REL.lstrip("/")
PAGE = "https://lumen8.ai/guides/mini-grid-feasibility-study/terms-of-reference/"
STAMP = datetime(2026, 12, 11, tzinfo=timezone.utc)


def _runs(par, text: str) -> None:
    """Markdown inline: **bold**, *italic*, [text](url) as 'text (url)'; everything else plain."""
    text = re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", lambda m: f"{m.group(1)} (https://lumen8.ai{m.group(2)})", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]*)\)", r"\1 (\2)", text)
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            par.add_run(part[2:-2]).bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            par.add_run(part[1:-1]).italic = True
        else:
            par.add_run(part)


def _table(doc, rows: list[str]) -> None:
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows if not re.match(r"^\|?\s*:?-{2,}", r.strip())]
    if not cells:
        return
    t = doc.add_table(rows=len(cells), cols=max(len(r) for r in cells))
    t.style = "Table Grid"
    for i, r in enumerate(cells):
        for j, c in enumerate(r):
            _runs(t.cell(i, j).paragraphs[0], c)
            if i == 0:
                for run in t.cell(i, j).paragraphs[0].runs:
                    run.bold = True


def _markdown(doc, md: str) -> None:
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            _table(doc, block)
            continue
        m = re.match(r"^(#{3,4})\s+(.*)", ln)
        if m:
            doc.add_heading(m.group(2).strip(), level=2 if len(m.group(1)) == 3 else 3)
        elif re.match(r"^\s*[-*]\s+", ln):
            _runs(doc.add_paragraph(style="List Bullet"), re.sub(r"^\s*[-*]\s+", "", ln))
        elif re.match(r"^\s*\d+\.\s+", ln):
            _runs(doc.add_paragraph(style="List Number"), re.sub(r"^\s*\d+\.\s+", "", ln))
        else:
            _runs(doc.add_paragraph(), ln.strip())
        i += 1


def build() -> bytes:
    from docx import Document  # noqa: PLC0415  (only this tool needs python-docx)

    p = json.loads(SRC.read_text(encoding="utf-8"))
    doc = Document()
    cp = doc.core_properties
    cp.title = p["h1"]
    cp.author = cp.last_modified_by = "Lumen8"
    cp.subject = "Annotated terms of reference template, mini-grid feasibility study"
    cp.created = cp.modified = STAMP.replace(tzinfo=None)
    cp.revision = 1
    doc.add_heading(p["h1"], level=0)
    _runs(doc.add_paragraph(), f"Editable template from Lumen8. Source page: {PAGE}")
    _runs(doc.add_paragraph(), "How to use it: keep the headings, replace every *Template* paragraph with your "
                               "project's wording, and delete the *Note* paragraphs before you issue the ToR. "
                               "It is based on public ToR practice, not a copied live tender, and it is not legal "
                               "or procurement advice.")
    _runs(doc.add_paragraph(), p.get("answer_first", ""))
    for s in p["sections"]:
        doc.add_heading(s["h2"], level=1)
        if s.get("answer"):
            _runs(doc.add_paragraph(), s["answer"])
        _markdown(doc, s.get("body_md", ""))
    if p.get("faq"):
        doc.add_heading("Questions", level=1)
        for f in p["faq"]:
            doc.add_paragraph().add_run(f.get("q", "")).bold = True
            _runs(doc.add_paragraph(), f.get("a", ""))
    cited = [c for c in p.get("claims") or [] if str(c.get("source", "")).startswith("http")]
    if cited:  # the same published sources the page lists under "Sources"
        doc.add_heading("Sources", level=1)
        for c in cited:
            _runs(doc.add_paragraph(style="List Bullet"), f"{c['claim']} {c['source']}")
    raw = io.BytesIO()
    doc.save(raw)
    # byte-stable: same member order, fixed timestamps
    out = io.BytesIO()
    with zipfile.ZipFile(raw) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            zi = zipfile.ZipInfo(info.filename, date_time=(2026, 12, 11, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zi, zin.read(info.filename))
    return out.getvalue()


def main() -> None:
    data = build()
    if not OUT.is_file() or OUT.read_bytes() != data:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_bytes(data)
    print(f"tor_docx: {REL} ({len(data):,} bytes)")


if __name__ == "__main__":
    main()
