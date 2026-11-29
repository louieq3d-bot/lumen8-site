"""Shared part of every site's help_import.py (copied into each repo so the repo stays self-contained).

Reads help-src/<lang>/<section>/<slug>.md (generated help centre, front matter + Markdown) and gives:
  load(src, langs)            -> {lang: {(section, slug): (fm, body)}}
  publishable(fm)             -> status review and no [CHECK] marker
  md_html(body, link_fn)      -> (h1, html) for the generated Markdown subset
  hidden_md(rows)             -> the HIDDEN.md table
"""
import glob
import html
import json
import os
import re

SECTION_LABEL = {"getting-started": "Getting started", "how-to": "How-to guides", "workspace": "Workspace",
                 "api": "API reference", "troubleshooting": "Troubleshooting", "reference": "Reference"}
SECTION_ORDER = ["getting-started", "how-to", "workspace", "api", "troubleshooting", "reference"]


def front(text):
    m = re.match(r'^---\n(.*?)\n---\n?(.*)$', text.replace('\r\n', '\n'), re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(':')
        v = v.strip()
        if v.startswith('"') and v.endswith('"'):
            v = json.loads(v)
        fm[k.strip()] = v
    return fm, m.group(2)


def load(src, langs):
    out = {}
    for lang in langs:
        pages = {}
        for f in sorted(glob.glob(os.path.join(src, lang, '*', '*.md'))):
            sec, name = f.replace('\\', '/').split('/')[-2:]
            fm, body = front(open(f, encoding='utf-8').read())
            m = re.search(r'^DESCRIPTION:\s*(.+)\n', body, re.M)   # a stray generator line inside the body
            if m:
                body = body[:m.start()] + body[m.end():]
                if not fm.get('description'):
                    fm['description'] = m.group(1).strip()
            pages[(sec, name[:-3])] = (fm, body)
        out[lang] = pages
    return out


def publishable(fm):
    return fm.get('status') == 'review' and str(fm.get('check_markers', '1')) == '0'


LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')


def _inline(s, link_fn):
    codes = []

    def stash(m):
        codes.append('<code>%s</code>' % html.escape(m.group(1)))
        return '\x00%d\x00' % (len(codes) - 1)
    s = re.sub(r'`([^`]+)`', stash, s)
    links = []

    def lk(m):
        text, target = m.group(1), m.group(2)
        t = re.match(r'^\.\./([a-z-]+)/([a-z0-9-]+)\.md(#[\w-]+)?$', target)
        if t:
            href = link_fn(t.group(1), t.group(2))
            if not href:
                return text                       # target hidden: plain text
            target = href + (t.group(3) or '')
        elif not re.match(r'^(https?://|mailto:|#|/)', target):
            return text
        links.append((text, target))
        return '\x01%d\x01' % (len(links) - 1)
    s = LINK.sub(lk, s)
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', s)
    s = re.sub('\x01(\\d+)\x01', lambda m: '<a href="%s">%s</a>' % (html.escape(links[int(m.group(1))][1], quote=True),
                                                                   _inline(links[int(m.group(1))][0], link_fn)), s)
    return re.sub('\x00(\\d+)\x00', lambda m: codes[int(m.group(1))], s)


def slug_id(t):
    t = re.sub(r'<[^>]+>', '', t).lower()
    t = re.sub(r'[^\w\s-]', '', t, flags=re.U)
    return re.sub(r'[\s_]+', '-', t).strip('-')[:60] or 'section'


def md_html(body, link_fn, h_shift=0):
    """Markdown (the generator's subset) -> HTML. Returns (h1_text, html). `# ` is taken as the page H1."""
    lines = body.replace('\r\n', '\n').strip('\n').split('\n')
    out, i, h1, ids = [], 0, '', set()
    para = []

    def flush():
        if para:
            out.append('<p>%s</p>' % _inline(' '.join(x.strip() for x in para), link_fn))
            para.clear()
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            flush()
            j = i + 1
            code = []
            while j < len(lines) and not lines[j].startswith('```'):
                code.append(lines[j]); j += 1
            out.append('<pre><code>%s</code></pre>' % html.escape('\n'.join(code)))
            i = j + 1
            continue
        m = re.match(r'^(#{1,6}) (.+)$', ln)
        if m:
            flush()
            lvl, text = len(m.group(1)), m.group(2).strip()
            if lvl == 1 and not h1:
                h1 = text; i += 1; continue
            lvl = min(4, max(2, lvl + h_shift))
            hid = slug_id(text)
            while hid in ids:
                hid += '-x'
            ids.add(hid)
            out.append('<h%d id="%s">%s</h%d>' % (lvl, hid, _inline(text, link_fn), lvl))
            i += 1
            continue
        if re.match(r'^\s*\|.*\|\s*$', ln) and i + 1 < len(lines) and re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i + 1]):
            flush()
            cells = lambda r: [c.strip() for c in r.strip().strip('|').split('|')]
            head = cells(ln)
            rows = []
            j = i + 2
            while j < len(lines) and re.match(r'^\s*\|.*\|\s*$', lines[j]):
                rows.append(cells(lines[j])); j += 1
            out.append('<div class="table-wrap"><table class="t"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                ''.join('<th>%s</th>' % _inline(c, link_fn) for c in head),
                ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % _inline(c, link_fn) for c in r) for r in rows)))
            i = j
            continue
        m = re.match(r'^\s*([-*]|\d+\.) (.*)$', ln)
        if m:
            flush()
            ordered = m.group(1)[0].isdigit()
            items = []
            j = i
            while j < len(lines):
                mm = re.match(r'^\s*([-*]|\d+\.) (.*)$', lines[j])
                if mm and (mm.group(1)[0].isdigit()) == ordered:
                    items.append(mm.group(2)); j += 1
                elif lines[j].startswith('   ') and lines[j].strip() and items:
                    items[-1] += ' ' + lines[j].strip(); j += 1
                else:
                    break
            conv = []
            for x in items:
                h = _inline(x, link_fn)
                if re.match(r'^\[[^\]]+\]\([^)]+\)', x.strip()) and '<a ' not in h:
                    continue                      # a link-only item (e.g. under Related) whose page is hidden
                if h.strip():
                    conv.append(h)
            items = conv
            if items:
                tag = 'ol' if ordered else 'ul'
                out.append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % x for x in items), tag))
            i = j
            continue
        if ln.startswith('> '):
            flush()
            q = []
            while i < len(lines) and lines[i].startswith('>'):
                q.append(lines[i][1:].strip()); i += 1
            out.append('<p class="note">%s</p>' % _inline(' '.join(q), link_fn))
            continue
        if not ln.strip():
            flush(); i += 1; continue
        para.append(ln)
        i += 1
    flush()
    keep = []
    for k, blk in enumerate(out):                 # a heading with nothing under it (all Related targets hidden)
        hm = re.match(r'^<h(\d)', blk)
        if hm:
            nxt = out[k + 1] if k + 1 < len(out) else ''
            nm = re.match(r'^<h(\d)', nxt)
            if not nxt or (nm and int(nm.group(1)) <= int(hm.group(1))):
                continue
        keep.append(blk)
    return h1, '\n'.join(keep) + '\n'


def hidden_md(rows, note):
    head = ('# Help pages hidden from the public site\n\n%s\n\n| Lang | Section | Page | Status | [CHECK] |\n'
            '|---|---|---|---|---:|\n' % note)
    return head + ''.join('| %s | %s | %s | %s | %s |\n' % r for r in rows)
