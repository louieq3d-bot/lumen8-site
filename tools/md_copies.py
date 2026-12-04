#!/usr/bin/env python3
"""Markdown copies of every public page, for AI search and LLM readers (L8-SEO-06, the llms.txt convention).

For each tracked public page, writes the page's main content as clean Markdown next to it, at the same URL plus ".md":
    /index.html                 -> /index.html.md
    /modules.html               -> /modules.html.md
    /guides/mini-grid-sizing/   -> /guides/mini-grid-sizing/index.html.md
and writes /llms-full.txt, the most important pages concatenated as one Markdown file.

Only the <main> element (or the first <article>) is converted: headings, paragraphs, lists, tables, quotes, code and
links (made absolute on https://lumen8.ai). Navigation, footers, scripts, forms, buttons, SVG/canvas and hidden
elements are dropped. Animated counters (data-count) are written with their final value.

Skipped: 404.html, investors*, anything under marketing/, help-src/, .claude/, and any page with a noindex robots meta.
Re-runnable: output is deterministic, and *.html.md files whose page is gone or no longer public are removed.
Standard library only. Run from anywhere: python tools/md_copies.py
"""
from __future__ import annotations

import re
import subprocess
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://lumen8.ai"
SKIP_PREFIXES = ("marketing/", "help-src/", ".claude/", "investors")
SKIP_FILES = {"404.html"}
FULL_PAGES = ["index.html", "studies.html", "utility-scale.html", "rural-electrification.html", "modules.html",
              "mini-grids.html", "guides/index.html"]

DROP = {"script", "style", "noscript", "template", "nav", "footer", "form", "button", "select", "option", "textarea",
        "input", "label", "svg", "canvas", "iframe", "video", "audio", "picture", "img", "dialog", "head", "object"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"p", "div", "section", "article", "header", "main", "aside", "figure", "figcaption", "details", "summary",
         "dl", "dt", "dd", "address", "hgroup", "center"}
OPEN = "\x05"  # marks an opening **, * or ` so whitespace can be moved outside the emphasis
SOFT = "\x03"  # a space that survives only before a word or a link (glued spans, counters, cards)
HEAD = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}


def page_url(rel: str) -> str:
    if rel == "index.html":
        return SITE + "/"
    if rel.endswith("/index.html"):
        return f"{SITE}/{rel[:-len('index.html')]}"
    return f"{SITE}/{rel}"


def fmt_count(el_attrs: dict) -> str:
    try:
        v = float(el_attrs["data-count"])
    except (KeyError, ValueError):
        return ""
    dec = int(el_attrs.get("data-dec") or 0)
    return f"{v:,.{dec}f}" + (el_attrs.get("data-suffix") or "")


class MD(HTMLParser):
    """HTML fragment -> Markdown blocks. Keeps a stack so dropped subtrees and inline wrappers close correctly."""

    def __init__(self, base: str):
        super().__init__(convert_charrefs=True)
        self.base = base
        self.blocks: list[str] = []
        self.buf: list[str] = []          # current inline run
        self.stack: list[tuple[str, dict]] = []
        self.drop = 0                     # depth inside a dropped subtree
        self.lists: list[list] = []       # [kind, counter]
        self.pre = 0
        self.quote = 0
        self.links: list[tuple[str | None, int]] = []
        self.table: list[list[str]] | None = None
        self.row: list[str] | None = None
        self.cell: list[str] | None = None
        self.head_rows = 0
        self.counter = 0                  # inside a data-count element: text replaced by the final value

    # ---- output helpers
    def text_out(self, s: str) -> None:
        (self.cell if self.cell is not None else self.buf).append(s)

    def flush(self, prefix: str = "") -> None:
        txt = "".join(self.buf)
        self.buf = []
        if self.pre:
            return
        txt = re.sub(r"[ \t\r\f\v]*\n[ \t\r\f\v]*", "\n", re.sub(r"[ \t\r\f\v]+", " ", txt)).strip()
        txt = re.sub(r"\n{2,}", "\n", txt)
        if not txt or not txt.replace("\x01", "").replace(SOFT, "").strip():
            if "\x01" in txt:
                self.buf = [txt]          # keep an open link marker for the next block
            return
        if prefix.startswith("#"):        # headings: one line, no emphasis (per-word animated spans)
            txt = re.sub(r"\s*\n\s*", " ", txt)
            txt = re.sub(r"(?<!\*)\*{1,2}(?!\*)", "", txt).replace("***", "")
        if self.lists:
            depth = len(self.lists) - 1
            kind = self.lists[-1]
            mark = (f"{kind[1]}." if kind[0] == "ol" else "-") + " "
            if kind[2]:                   # a second block inside the same item: continuation, no new marker
                mark = "   "
            ind = "   " * depth
            lines = txt.split("\n")
            txt = ind + prefix + mark + lines[0] + "".join("\n" + ind + "   " + ln for ln in lines[1:])
            prefix = ""
            kind[2] = True
        else:
            txt = prefix + txt
        if self.quote:
            txt = "\n".join("> " + ln if ln else ">" for ln in txt.split("\n"))
        self.blocks.append(txt)

    # ---- parser callbacks
    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag in VOID:
            if self.drop or tag in DROP:
                return
            if tag == "br":
                self.text_out("\n" if self.cell is None else " ")
            elif tag == "hr" and self.cell is None:
                self.flush(); self.blocks.append("---")
            return
        hidden = "hidden" in a or a.get("aria-hidden") == "true" or "sr-skip" in a.get("class", "")
        self.stack.append((tag, a))
        if self.drop or tag in DROP or hidden:
            self.drop += 1
            return
        if "data-count" in a:
            self.text_out(fmt_count(a)); self.counter += 1
            return
        if self.counter:
            return
        if tag in HEAD or tag in BLOCK or tag == "blockquote" or tag == "pre":
            if self.cell is None and not (self.lists and tag in BLOCK and not self.buf):
                self.flush()
            if tag == "blockquote":
                self.quote += 1
            if tag == "pre":
                self.pre += 1
                self.buf.append("\x00PRE")
        elif tag in ("ul", "ol"):
            self.flush()
            self.lists.append(["ol" if tag == "ol" else "ul", int(a.get("start") or 1) - 1, False])
        elif tag == "li":
            self.flush()
            if self.lists:
                self.lists[-1][1] += 1
                self.lists[-1][2] = False
        elif tag == "table":
            self.flush(); self.table = []; self.head_rows = 0
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []
            if tag == "th" and not self.table:
                self.head_rows = 1
        elif tag in ("strong", "b"):
            self.text_out(OPEN + "**")
        elif tag in ("em", "i"):
            self.text_out(OPEN + "*")
        elif tag == "code" and not self.pre:
            self.text_out(OPEN + "`")
        elif tag == "a":
            href = a.get("href", "").strip()
            if not href or href.startswith(("#", "javascript:")):
                self.links.append((None, -1))
            else:
                if href.startswith("/") and not href.startswith("//"):
                    href = SITE + href
                elif not re.match(r"^[a-z][a-z0-9+.-]*:", href, re.I) and not href.startswith("//"):
                    href = urljoin(self.base, href)
                self.text_out("\x01")     # "[" once we know the link stays inline
                self.links.append((href, len(self.blocks)))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # pop to the matching open tag (tolerates unclosed <p>, <li> and friends)
        idx = next((i for i in range(len(self.stack) - 1, -1, -1) if self.stack[i][0] == tag), None)
        if idx is None:
            return
        while len(self.stack) > idx:
            t, a = self.stack.pop()
            self.close_tag(t, a)

    def close_tag(self, tag, a):
        hidden = "hidden" in a or a.get("aria-hidden") == "true" or "sr-skip" in a.get("class", "")
        if self.drop:
            self.drop -= 1
            return
        if tag in DROP or hidden:
            return
        if "data-count" in a:
            self.counter -= 1
            self.text_out(SOFT)
            return
        if self.counter:
            return
        if tag == "span":                 # sibling spans (labels, tickers) read as separate words
            self.text_out(SOFT)
        elif tag in HEAD:
            if self.cell is None:
                self.flush("#" * HEAD[tag] + " ")
        elif tag == "pre":
            raw = "".join(self.buf)
            self.buf = []
            self.pre -= 1
            code = raw.split("\x00PRE", 1)[-1].strip("\n")
            code = code.replace("`", "")  # inline code marks inside <pre><code>
            self.blocks.append("```\n" + code + "\n```")
        elif tag == "blockquote":
            self.flush(); self.quote -= 1
        elif tag in BLOCK:
            if self.cell is None:
                self.flush()
            else:
                self.cell.append(" ")
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists:
                self.lists.pop()
        elif tag == "li":
            self.flush()
        elif tag in ("td", "th") and self.cell is not None and self.row is not None:
            c = re.sub(r"\s+", " ", "".join(self.cell)).strip().replace("|", "\\|")
            self.row.append(c)
            self.cell = None
        elif tag == "tr" and self.row is not None and self.table is not None:
            if any(self.row):
                self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            rows, self.table = self.table, None
            if rows:
                n = max(len(r) for r in rows)
                rows = [r + [""] * (n - len(r)) for r in rows]
                out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * n]
                out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
                self.blocks.append("\n".join(out))
        elif tag in ("strong", "b"):
            self.inline_mark("**")
            self.text_out(SOFT)
        elif tag in ("em", "i"):
            self.inline_mark("*")
        elif tag == "code" and not self.pre:
            self.inline_mark("`")
        elif tag == "a" and self.links:
            href, start = self.links.pop()
            if start < 0:
                return
            if start == len(self.blocks) and "\x01" in "".join(self.cell if self.cell is not None else self.buf):
                self.text_out(f"\x02({href})")
                self.text_out(SOFT)
                return
            # the link wrapped whole blocks (a card): link its first heading, or its last block, instead
            self.flush()
            self.buf = [x.replace("\x01", "") for x in self.buf]
            for i in range(max(start - 1, 0), len(self.blocks)):
                self.blocks[i] = self.blocks[i].replace("\x01", "")
            new = self.blocks[start:]
            if not new:
                return
            k = next((i for i, b in enumerate(new) if b.startswith("#")), len(new) - 1)
            m = re.match(r"^(#+ |> |\s*(?:-|\d+\.) )?(.*)$", new[k], re.S)
            self.blocks[start + k] = (m.group(1) or "") + f"[{m.group(2).strip()}]({href})"

    def inline_mark(self, mark: str) -> None:
        tgt = self.cell if self.cell is not None else self.buf
        trail = ""
        while tgt and (tgt[-1] == SOFT or not tgt[-1].strip() or tgt[-1] != tgt[-1].rstrip()):
            t = tgt.pop()
            if t != SOFT and t.strip():   # text ending in a space: keep the text, move the space outside
                tgt.append(t.rstrip())
                trail = " "
                break
            trail = trail or (" " if t != SOFT and t else "")
        if tgt and tgt[-1] == OPEN + mark:  # nothing inside (<i></i> icons): drop the pair
            tgt.pop()
        else:
            tgt.append(mark)
        if trail:
            tgt.append(trail)

    def handle_data(self, data):
        if self.drop or self.counter:
            return
        if not self.pre:                  # source line breaks are just spaces; only <br> breaks a line
            data = re.sub(r"\s+", " ", data)
        tgt = self.cell if self.cell is not None else self.buf
        if tgt and tgt[-1].startswith(OPEN) and data[:1].isspace():   # "** word" -> " **word"
            tgt.insert(len(tgt) - 1, " ")
            data = data.lstrip()
        if data:
            self.text_out(data)

    def markdown(self) -> str:
        while self.stack:
            t, a = self.stack.pop()
            self.close_tag(t, a)
        self.flush()
        out = []
        for b in self.blocks:
            b = re.sub(r"\x03+(?=[\w\x01\x05(])", " ", b).replace(SOFT, "").replace(OPEN, "")    # soft space only before a word or link
            b = re.sub(r"\x01([^\x02]*)\x02", lambda m: "[" + re.sub(r"\s*\n\s*", " ", m.group(1)) + "]", b)
            b = b.replace("\x01", "[").replace("\x02", "]")
            b = re.sub(r"(?<![*\w])\*(\s+)\*(?![*\w])", r"\1", b)   # "*word* *word*" -> one emphasis run
            b = re.sub(r"\*\*\s*\*\*", "", b)                       # empty bold
            b = re.sub(r"\[\s*\]\([^)]*\)", "", b)                   # links with no text
            b = re.sub(r"\[\s+", "[", re.sub(r"\s+\]\(", "](", b))
            b = b.strip("\n").rstrip()
            if not re.match(r"\s+(?:-|\d+\.) ", b):   # only nested list items keep their indent
                b = b.lstrip()
            if b.strip(" -#>*[]"):
                out.append(b)
        md = "\n\n".join(out)
        # list items of the same list stay together
        md = re.sub(r"\n\n(?=(?:   )*(?:-|\d+\.) )", "\n", md)
        return md.strip() + "\n"


def extract(html: str) -> str | None:
    m = re.search(r"(?is)<main\b[^>]*>(.*)</main>", html) or re.search(r"(?is)<article\b[^>]*>(.*?)</article>", html)
    return m.group(1) if m else None


def meta(html: str, name: str) -> str:
    m = re.search(rf'(?is)<meta\s+name="{name}"\s+content="([^"]*)"', html)
    return unescape(m.group(1)).strip() if m else ""


def title(html: str) -> str:
    m = re.search(r"(?is)<title>(.*?)</title>", html)
    return unescape(re.sub(r"\s+", " ", m.group(1))).strip() if m else ""


def convert(rel: str, html: str) -> str | None:
    body = extract(html)
    if body is None:
        return None
    url = page_url(rel)
    p = MD(url)
    p.feed(body)
    p.close()
    md = p.markdown()
    head = [f"<!-- Markdown copy of {url} (generated by tools/md_copies.py; edit the page, not this file) -->", ""]
    if not re.search(r"(?m)^# ", md):    # no h1 in the content: use the page title
        head += [f"# {title(html)}", ""]
    desc = meta(html, "description")
    head += ([f"> {desc}", ">"] if desc else []) + [f"> Page: {url}", ""]
    return "\n".join(head) + "\n" + md


def public_pages() -> list[str]:
    files = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    out = []
    for rel in sorted(files.split()):
        if rel in SKIP_FILES or rel.startswith(SKIP_PREFIXES):
            continue
        html = (ROOT / rel).read_text(encoding="utf-8")
        if re.search(r'(?is)<meta\s+name="robots"\s+content="[^"]*noindex', html):
            continue
        out.append(rel)
    return out


def write(path: Path, text: str) -> bool:
    old = path.read_bytes().replace(b"\r\n", b"\n") if path.is_file() else None
    new = text.encode("utf-8")
    if old == new:
        return False
    path.write_bytes(new)
    return True


def main() -> int:
    made: dict[str, str] = {}
    for rel in public_pages():
        md = convert(rel, (ROOT / rel).read_text(encoding="utf-8"))
        if md is not None:
            made[rel] = md
    changed = sum(write(ROOT / (rel + ".md"), md) for rel, md in made.items())
    keep = {(ROOT / (rel + ".md")).resolve() for rel in made}
    removed = 0
    for p in ROOT.rglob("*.html.md"):
        rp = p.relative_to(ROOT).as_posix()
        if rp.startswith((".claude/", ".git/")) or p.resolve() in keep:
            continue
        p.unlink(); removed += 1

    parts = ["# Lumen8: full text of the main pages",
             "",
             "> The most important lumen8.ai pages as Markdown, in one file. Every public page also has its own "
             "Markdown copy at the same URL plus `.md` (for example https://lumen8.ai/modules.html.md). "
             "Generated by tools/md_copies.py.",
             ""]
    for rel in FULL_PAGES:
        if rel in made:
            body = re.sub(r"^<!--.*?-->\n\n", "", made[rel])
            parts += ["---", "", body.rstrip(), ""]
    changed += write(ROOT / "llms-full.txt", "\n".join(parts).rstrip() + "\n")
    print(f"md_copies: {len(made)} Markdown copies, {changed} file(s) written, {removed} stale removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
