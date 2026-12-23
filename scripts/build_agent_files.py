#!/usr/bin/env python3
"""Write the files agents read: a markdown twin of every report, sitemap.md and tokens.json.

GitHub Pages cannot negotiate on `Accept: text/markdown`, so each report gets a
static twin at the same path with a .md extension, announced in its <head> by
<link rel="alternate" type="text/markdown"> (build_social.py adds it). sitemap.md
lists every report by kind, series and month — the hierarchy a flat XML sitemap
cannot express. tokens.json publishes the design tokens from styles.css so an
agent writing a report gets the system instead of guessing it.

Called by generate_manifest.py. Idempotent: files are only rewritten when they change.
"""
from __future__ import annotations

import json
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"
BASE = "https://luisgonzalezbernal.com/reports"
MONTHS_LONG = ["January", "February", "March", "April", "May", "June", "July", "August",
               "September", "October", "November", "December"]

# Page chrome and anything that is not reading content.
SKIP_TAGS = {"script", "style", "svg", "nav", "button", "audio", "head", "noscript", "canvas"}
SKIP_CLASSES = {"back-link", "field-mark", "footer", "audio-player", "progress-bar", "report-nav",
                "theme-toggle", "player-body", "pager", "page-toc", "topbar", "header-top-actions"}


class Markdown(HTMLParser):
    """A small HTML → markdown converter for the report vocabulary (see AGENTS.md)."""

    def __init__(self, page_url: str):
        super().__init__(convert_charrefs=True)
        self.url = page_url
        self.out: list[str] = []
        self.skip = 0                 # depth inside a skipped subtree
        self.stack: list[tuple[str, set[str]]] = []
        self.links: list[str] = []    # hrefs of open <a>
        self.lists: list[str] = []    # 'ul' / 'ol' nesting
        self.ol_n: list[int] = []
        self.row: list[str] | None = None
        self.table: list[list[str]] = []
        self.cell: list[str] | None = None
        self.pre = 0

    # ---- helpers
    def emit(self, s: str):
        if self.cell is not None:
            self.cell.append(s)
        else:
            self.out.append(s)

    def block(self, prefix: str = ""):
        self.emit("\n\n" + prefix)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        void = tag in {"br", "img", "hr", "input", "meta", "link", "source"}
        if self.skip or tag in SKIP_TAGS or cls & SKIP_CLASSES:
            if not void:
                self.skip += 1
            if tag == "svg" and a.get("aria-label") and not self.skip - 1:
                self.block(f"*[{a['aria-label']}]*")
            return
        if not void:
            self.stack.append((tag, cls))
        if tag in {"h1", "h2", "h3", "h4"}:
            self.block("#" * int(tag[1]) + " ")
        elif "section-label" in cls:
            self.block("## ")
        elif "title" in cls and self._inside("news-item"):
            self.block("### ")
        elif "num" in cls:
            pass   # the story number; its text is dropped in handle_data
        elif cls & {"category", "special-category", "date-line", "special-date", "eyebrow"}:
            self.block("")
        elif cls & {"subtitle", "special-subtitle", "desc", "stat-note"} or tag in {"p", "figcaption"}:
            self.block("*" if tag == "figcaption" else "")
        elif "stat-card" in cls:
            self.block("- ")
        elif "stat-value" in cls or "value" in cls:
            self.emit("**")
        elif "sources" in cls:
            self.block("Sources: ")
        elif "follow-item" in cls:
            self.block("- ")
        elif "bullet" in cls:
            self.skip += 1
        elif tag in {"ul", "ol"}:
            self.lists.append(tag)
            self.ol_n.append(0)
            self.emit("\n")
        elif tag == "li":
            indent = "  " * (len(self.lists) - 1)
            if self.lists and self.lists[-1] == "ol":
                self.ol_n[-1] += 1
                # Sources keep their evidence-pack number (id="source-n"), which can skip:
                # the text cites [n], so the twin must not renumber them 1..k.
                m = re.fullmatch(r"source-(\d+)", a.get("id") or "")
                self.emit(f"\n{indent}{m.group(1) if m else self.ol_n[-1]}. ")
            else:
                self.emit(f"\n{indent}- ")
        elif tag == "blockquote":
            self.block("> ")
        elif tag == "pre":
            self.pre += 1
            self.block("```\n")
        elif tag == "code" and not self.pre:
            self.emit("`")
        elif tag in {"strong", "b"}:
            self.emit("**")
        elif tag in {"em", "i"}:
            self.emit("*")
        elif tag == "a":
            self.links.append(a.get("href") or "")
            if not self._inside("cite"):
                self.emit("[")
        elif tag == "br":
            self.emit("  \n")
        elif tag == "hr":
            self.block("---")
        elif tag == "table":
            self.table = []
        elif tag == "tr":
            self.row = []
        elif tag in {"td", "th"}:
            self.cell = []
        elif tag == "sup" and "cite" in cls:
            self.emit("[")

    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= 1
            return
        if not self.stack:
            return
        open_tag, cls = self.stack.pop()
        while open_tag != tag and self.stack:   # tolerate unclosed tags
            open_tag, cls = self.stack.pop()
        if "stat-value" in cls or "value" in cls and self._inside("stat-card", cls):
            self.emit("** ")
        elif tag in {"strong", "b"}:
            self.emit("**")
        elif tag in {"em", "i"}:
            self.emit("*")
        elif tag == "figcaption":
            self.emit("*")
        elif tag == "code" and not self.pre:
            self.emit("`")
        elif tag == "pre":
            self.pre -= 1
            self.emit("\n```")
        elif tag == "a":
            href = self.links.pop() if self.links else ""
            if href.startswith("#source-"):
                pass   # a citation number: the enclosing [n] is written by the <sup>
            else:
                self.emit(f"]({urljoin(self.url, href)})" if href and not href.startswith("#") else "]")
        elif tag in {"ul", "ol"}:
            self.lists and self.lists.pop()
            self.ol_n and self.ol_n.pop()
            self.emit("\n")
        elif tag in {"td", "th"} and self.cell is not None and self.row is not None:
            self.row.append(" ".join("".join(self.cell).split()).replace("|", "\\|"))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table:
            width = max(len(r) for r in self.table)
            rows = [r + [""] * (width - len(r)) for r in self.table]
            lines = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width]
            lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
            self.block("\n".join(lines))
            self.table = []
        elif tag == "sup" and "cite" in cls:
            self.emit("]")

    def handle_data(self, data):
        if self.skip:
            return
        if self.stack and "num" in self.stack[-1][1]:
            return
        if self.pre:
            self.emit(data)
        else:
            self.emit(re.sub(r"\s+", " ", data))

    def _inside(self, name, extra=None):
        return any(name in c for _, c in self.stack) or (extra is not None and name in extra)

    def markdown(self) -> str:
        text = "".join(self.out)
        text = re.sub(r"\n## Audio Briefing\s*\n", "\n", text)   # the player itself is not text
        text = re.sub(r"Sources: +", "Sources: ", text)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip() + "\n"


# A daily section opens with a .section-label; the 21 May 2026 report uses a bare <h2>.
SECTION_RE = re.compile(r'<div class="section-label"[^>]*>(.*?)</div>|<h2[^>]*>(.*?)</h2>', re.S)
NEWS_ITEM_RE = re.compile(
    r'<div class="title">(.*?)</div>\s*'
    r'(?:<div class="desc">(.*?)</div>\s*)?'
    r'<div class="sources">(.*?)</div>',
    re.S,
)
OPINION_RE = re.compile(r'<div class="follow-item">(.*?)</div>', re.S)
BULLET_RE = re.compile(r'<span class="bullet">.*?</span>', re.S)
LINK_RE = re.compile(r'<a\b[^>]*?\bhref="([^"]+)"[^>]*>(.*?)</a>', re.S)


def _text(fragment: str) -> str:
    return " ".join(unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def _kind(label: str) -> str | None:
    """What a section's items are; None for the sections the metadata leaves out."""
    label = re.sub(r"^\W+", "", _text(label)).lower()   # July 2026 labels open with an emoji
    if label.startswith("headlines"):
        return "headline"
    if label.startswith("papers"):
        return "paper"
    if label.startswith("why it matters"):
        return "opinion"
    return None


def _links(fragment: str) -> list[dict]:
    return [{"label": _text(label), "url": unescape(href).strip()}
            for href, label in LINK_RE.findall(fragment) if href.startswith(("http://", "https://"))]


def _opinion(block: str) -> dict:
    """An opinion has no title on the page: use its bold lead, or its first sentence."""
    block = BULLET_RE.sub("", block).strip()
    text = _text(block)
    lead = re.match(r"(?:<span[^>]*>)?\s*<strong>(.*?)</strong>", block, re.S)
    title = _text(lead.group(1)).rstrip(":.") if lead else re.split(r"(?<=[.!?])\s+(?=[A-Z0-9$\"'“‘])", text)[0]
    return {"title": title, "kind": "opinion", "description": text, "sources": _links(block)}


def headlines(html: str) -> list[dict]:
    """The day's headlines, papers and opinions: title, kind, description and source links.

    Read from the HTML, not from the writer's bundle (which is not kept), so the
    frontmatter, index.json and latest.json say exactly what the page says. `sources`
    is empty when the page links none. `rank` counts within a kind, like the page.
    """
    out: list[dict] = []
    marks = list(SECTION_RE.finditer(html))
    for i, mark in enumerate(marks):
        kind = _kind(mark.group(1) or mark.group(2) or "")
        if not kind:
            continue
        section = html[mark.end():marks[i + 1].start() if i + 1 < len(marks) else len(html)]
        if kind == "opinion":
            items = [_opinion(block) for block in OPINION_RE.findall(section)]
        else:
            items = []
            for block in section.split('<div class="news-item">')[1:]:
                m = NEWS_ITEM_RE.search(block)
                if not m:
                    continue
                item = {"title": _text(m.group(1)), "kind": kind}
                if m.group(2):
                    item["description"] = _text(m.group(2))
                items.append(item | {"sources": _links(m.group(3))})
        out += [{"rank": n, **item} for n, item in enumerate(items, 1)]
    return out


def brief(item: dict) -> dict:
    """The fields the frontmatter and index.json carry; latest.json has the rest."""
    return {k: item[k] for k in ("title", "kind", "sources")}


def with_legacy_links(item: dict) -> dict:
    """latest.json shipped `source` and `hn` before `sources`; keep them for its readers."""
    item = dict(item)
    for link in item["sources"]:
        key = link["label"].lower()
        if key.startswith("hn"):
            item["hn"] = link["url"]
        elif key.startswith("original") or "source" not in item:
            item["source"] = link["url"]
    if "source" not in item and "hn" in item:   # a self post: one link, not two
        item["source"] = item["hn"]
    return item


def report_markdown(entry: dict) -> str:
    path = REPORTS / entry["file"]
    html = path.read_text(encoding="utf-8", errors="replace")
    body = html[html.find("<body"):]
    url = f"{BASE}/reports/{entry['file']}"
    conv = Markdown(url)
    conv.feed(body)
    front = [
        "---",
        f"title: {json.dumps(entry['title'] if entry['type'] == 'special' else 'AI News Daily — ' + entry['date'], ensure_ascii=False)}",
        f"date: {entry['date']}",
        f"type: {entry['type']}",
        f"url: {url}",
        f"markdown: {BASE}/reports/{entry['file'][:-5]}.md",
        f"summary: {json.dumps(entry['summary'], ensure_ascii=False)}",
        f"tags: [{', '.join(entry['tags'])}]",
        f"reading_time_minutes: {entry['readingTime']}",
    ]
    if entry.get("audio"):
        front.append(f"audio: {BASE}/audio/{entry['file'][:-5]}.mp3")
    if entry["type"] == "daily":
        items = headlines(html)
        if items:
            front.append("headlines:")
            for h in items:   # JSON strings and lists are valid YAML
                front += [f"  - title: {json.dumps(h['title'], ensure_ascii=False)}",
                          f"    kind: {h['kind']}",
                          f"    sources: {json.dumps(h['sources'], ensure_ascii=False)}"]
    front += ["---", ""]
    return "\n".join(front) + conv.markdown()


def latest_files(reports: list[dict]) -> tuple[str, str]:
    """The newest daily under fixed URLs: `latest.md` (full text) and `latest.json` (metadata).

    A briefing is dated, so asking for "today's" means guessing the date and the doubled
    `reports/reports/` path or downloading the 33 KB sitemap.md. These two answer at one
    stable URL; the date, the twin and the audio ride inside.
    """
    daily = [r for r in reports if r["type"] == "daily"]
    if not daily:
        return "", ""
    newest = daily[0]
    prev = daily[1]["date"] if len(daily) > 1 else None
    stem = newest["file"][:-5]
    page = f"{BASE}/reports/{newest['file']}"
    twin = f"{BASE}/reports/{stem}.md"
    audio = f"{BASE}/audio/{stem}.mp3" if newest.get("audio") else None

    twin_md = (REPORTS / f"{stem}.md").read_text(encoding="utf-8")
    if twin_md.startswith("---\n"):
        _, front, body = twin_md.split("---\n", 2)
        extra = ["latest: true", f"mirror_of: {twin}"]
        if prev:
            extra.append(f"previous: {prev}")
        md_text = "---\n" + front + "\n".join(extra) + "\n---\n"
        md_text += (
            f"\n> Latest daily briefing — {newest['date']}. This URL always carries the newest one. "
            f"Canonical page: {page} · Markdown twin: {twin}"
            + (f" · Audio: {audio}" if audio else "")
            + f" · Metadata: {BASE}/latest.json · Index: {BASE}/sitemap.md\n"
        ) + body
    else:                                   # the twin was not written yet: ship the twin as is
        md_text = twin_md

    html = (REPORTS / newest["file"]).read_text(encoding="utf-8", errors="replace")
    data = {
        "$description": "Newest AI News Daily briefing. Fixed URL; full markdown text at "
                        f"{BASE}/latest.md. One day: {BASE}/reports/ai-news-YYYY-MM-DD.md",
        "date": newest["date"],
        "title": f"AI News Daily — {newest['date']}",
        "summary": newest["summary"],
        "tags": newest["tags"],
        "reading_time_minutes": newest["readingTime"],
        "urls": {"html": page, "markdown": twin, "latest_markdown": f"{BASE}/latest.md",
                 **({"audio": audio} if audio else {})},
        "headlines": [with_legacy_links(h) for h in headlines(html)],
        "previous": prev,
        "index": {"all_reports": f"{BASE}/sitemap.md", "manifest": f"{BASE}/reports.json",
                  "design_tokens": f"{BASE}/tokens.json"},
    }
    return md_text, json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def index_json(reports: list[dict]) -> str:
    """The machine-readable index of every report: one request, filter by theme.

    Muse asked for the field set: id, date, title, summary, tags, headlines and the
    HTML/Markdown URLs. Headlines are {title, kind, sources}, with kind headline, paper
    or opinion (the Headlines, Papers and Why It Matters sections); a special
    reports its `sections` (the H2s of its twin) instead, which is what makes
    "ontologies" or "MCP" findable across 240 reports.
    """
    out: list[dict] = []
    for e in reports:
        stem = e["file"][:-5]
        is_daily = e["type"] == "daily"
        html = (REPORTS / e["file"]).read_text(encoding="utf-8", errors="replace")
        row: dict = {
            "id": stem,
            "file": e["file"],
            "date": e["date"],
            "type": e["type"],
            "title": f"AI News Daily — {e['date']}" if is_daily else e["title"],
            "summary": " ".join(e["summary"].split()),
            "tags": e["tags"],
            "reading_time_minutes": e["readingTime"],
            "urls": {"html": f"{BASE}/reports/{e['file']}", "markdown": f"{BASE}/reports/{stem}.md"},
        }
        if e.get("audio"):
            row["urls"]["audio"] = f"{BASE}/audio/{stem}.mp3"
        if e.get("series"):
            row["series"] = e["series"]
        if is_daily:
            row["headlines"] = [brief(h) for h in headlines(html)]
        else:
            twin = REPORTS / f"{stem}.md"
            if twin.exists():
                md = twin.read_text(encoding="utf-8")
                row["sections"] = [ln[3:].strip() for ln in md.splitlines() if ln.startswith("## ")]
        out.append(row)
    doc = {
        "$description": "Index of every AI Reports item. One request; filter by tag, date or text. "
                        "A daily's headlines carry kind (headline, paper, opinion) and sources (label, url; "
                        "empty when the report links none). "
                        "Full text of a report: its urls.markdown. Newest daily: urls.latest_markdown.",
        "count": len(out),
        "updated": reports[0]["date"] if reports else None,
        "urls": {"page": f"{BASE}/", "latest_md": f"{BASE}/latest.md", "latest_json": f"{BASE}/latest.json",
                 "sitemap_md": f"{BASE}/sitemap.md", "manifest": f"{BASE}/reports.json",
                 "feed": f"{BASE}/rss.xml", "design_tokens": f"{BASE}/tokens.json"},
        "reports": [],
    }
    # One report per line: indenting the source lists would add half as much again, and a
    # new day still diffs as one line.
    head = json.dumps(doc, ensure_ascii=False, indent=2).removesuffix("[]\n}")
    rows = ",\n".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in out)
    return f"{head}[\n{rows}\n]\n}}\n"


def headline(entry: dict) -> str:
    if entry["type"] == "daily":
        s = entry["summary"]
        return "AI News Daily" if not s or re.search(r"\{\w+\}", s) else s.split(" · ")[0]
    return " ".join(entry["title"].split())


def sitemap_md(reports: list[dict]) -> str:
    daily = [r for r in reports if r["type"] == "daily"]
    special = [r for r in reports if r["type"] == "special"]
    line = lambda r: f"- [{headline(r)}]({BASE}/reports/{r['file'][:-5]}.md) — {r['date']} · {r['readingTime']} min"
    out = ["# AI Reports", "",
           "Daily briefings and long-form special reports on AI, agents, models and AI engineering, "
           "written by Hermes Agent and edited by Luis González.", "",
           f"Every report has an HTML page and a markdown twin at the same path (`.html` / `.md`). "
           f"Index: {BASE}/ · RSS: {BASE}/rss.xml · Design tokens: {BASE}/tokens.json", "",
           f"Newest briefing at a fixed URL: {BASE}/latest.md (full text) · {BASE}/latest.json (metadata).",
           f"Every report in one JSON: {BASE}/index.json (id, date, title, summary, tags, headlines with kind and sources, HTML/markdown URLs).", ""]
    if daily:
        out += ["## Latest briefing", "", line(daily[0]), ""]
    out += ["## Special reports", ""]
    series: dict[str, list[dict]] = {}
    for r in special:
        series.setdefault(r.get("series") or "Other", []).append(r)
    for name in sorted(series):
        out += [f"### {name}", ""] + [line(r) for r in series[name]] + [""]
    out += ["## Daily briefings", ""]
    month = None
    for r in daily:
        y, m, _ = r["date"].split("-")
        label = f"{MONTHS_LONG[int(m) - 1]} {y}"
        if label != month:
            out += ["", f"### {label}", ""]
            month = label
        out.append(line(r))
    return "\n".join(out).replace("\n\n\n", "\n\n").strip() + "\n"


def tokens_json() -> str:
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    block = lambda sel: dict(re.findall(r"(--[\w-]+):\s*([^;]+);", re.search(re.escape(sel) + r"\s*\{(.*?)\n\}", css, re.S).group(1)))
    dark, light = block(":root"), block('[data-theme="light"]')
    pick = lambda prefixes: {k: re.sub(r"\s*/\*.*?\*/", "", v).strip() for k, v in dark.items() if k.startswith(prefixes)}
    tokens = {
        "$description": "AI Reports design tokens, generated from styles.css. Use the custom properties, never raw values. "
                        "Patterns: " + BASE + "/patterns.html · Rules: AGENTS.md in github.com/iamluisgb/reports",
        "color": {"dark": {k: v for k, v in dark.items() if k in light}, "light": light},
        "type": pick(("--f-", "--fs-")),
        "shape": pick(("--r-",)),
        "motion": pick(("--ease", "--spring", "--dur-")),
        "layout": pick(("--measure", "--topbar-h")),
    }
    return json.dumps(tokens, ensure_ascii=False, indent=2) + "\n"


def _write(path: Path, text: str) -> bool:
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def write(reports: list[dict]) -> int:
    changed = 0
    for entry in reports:
        changed += _write(REPORTS / (entry["file"][:-5] + ".md"), report_markdown(entry))
    changed += _write(ROOT / "sitemap.md", sitemap_md(reports))
    changed += _write(ROOT / "tokens.json", tokens_json())
    latest_md, latest_json = latest_files(reports)   # after the twins: latest.md reuses one
    changed += _write(ROOT / "latest.md", latest_md)
    changed += _write(ROOT / "latest.json", latest_json)
    changed += _write(ROOT / "index.json", index_json(reports))
    return changed


if __name__ == "__main__":
    data = json.loads((ROOT / "reports.json").read_text(encoding="utf-8"))
    print(f"agent files updated: {write(data['reports'])}")
