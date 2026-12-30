import re
import subprocess
import urllib.parse
import xml.sax.saxutils as sax
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://hanyudeye.github.io/wo"
EXCLUDE = {"AGENTS.md", "README.md", "note.md", "todo.md", "电视剧.md"}


def commit_time(rel):
    out = subprocess.run(
        ["git", "log", "-1", "--format=%ct", "--", rel],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout.strip()
    return int(out) if out.isdigit() else 0


def pub_time(text, rel, fallback):
    m = re.search(r"^date:\s*['\"]?(\d{4}-\d{2}-\d{2})", text, re.M)
    if not m:
        m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", Path(rel).name)
    if m:
        y, mo, d = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", m.group(0)).groups()
        return datetime(int(y), int(mo), int(d), tzinfo=timezone.utc)
    ts = commit_time(rel) or fallback
    return datetime.fromtimestamp(ts, tz=timezone.utc)


def title_of(text, rel):
    m = re.search(r"^title:\s*(.+)$", text, re.M)
    if m:
        return m.group(1).strip().strip("'\"")
    m = re.search(r"^#\s+(.+)$", text, re.M)
    if m:
        return m.group(1).strip()
    return Path(rel).stem


def excerpt_of(text):
    body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    body = re.sub(r"[#>*`\[\]()!|_\-]", " ", body)
    body = re.sub(r"\s+", " ", body).strip()
    return body[:200]


def item_url(rel):
    parts = [urllib.parse.quote(p, safe="") for p in rel.split("/")]
    parts[-1] = parts[-1][:-3] + ".html"
    return SITE + "/" + "/".join(parts)


def main():
    now = datetime.now(timezone.utc)
    items = []
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(".") or any(p.startswith(".") for p in rel.split("/")):
            continue
        if rel in EXCLUDE or "/.venv/" in "/" + rel:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        dt = pub_time(text, rel, now.timestamp())
        items.append((dt, title_of(text, rel), item_url(rel), excerpt_of(text)))

    items.sort(key=lambda x: x[0], reverse=True)
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
        "  <channel>",
        f"    <title>{sax.escape('何以解忧|我是蠢货|我的知识库')}</title>",
        f"    <link>{SITE}/</link>",
        f"    <description>{sax.escape('个人知识库 / second brain')}</description>",
        "    <language>zh-CN</language>",
        f"    <lastBuildDate>{now.strftime('%a, %d %b %Y %H:%M:%S GMT')}</lastBuildDate>",
        f'    <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml" />',
    ]
    for dt, title, url, desc in items:
        lines += [
            "    <item>",
            f"      <title>{sax.escape(title)}</title>",
            f"      <link>{url}</link>",
            f"      <guid isPermaLink=\"true\">{url}</guid>",
            f"      <pubDate>{dt.strftime('%a, %d %b %Y %H:%M:%S GMT')}</pubDate>",
            f"      <description>{sax.escape(desc)}</description>",
            "    </item>",
        ]
    lines += ["  </channel>", "</rss>", ""]
    (ROOT / "feed.xml").write_text("\n".join(lines), encoding="utf-8")
    print(f"generated {len(items)} items")


if __name__ == "__main__":
    main()
