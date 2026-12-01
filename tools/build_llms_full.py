"""Regenerate static/llms-full.txt from the live Flask routes.

Run from the repo root:  python tools/build_llms_full.py
Renders each page in the core sitemap through the test client and strips it
to plain text, so llms-full.txt always matches what the pages actually say.
"""
import os
import re
import sys
from html import unescape
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as site  # noqa: E402

SKIP = {"script", "style", "svg", "header", "footer", "nav", "noscript"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.depth = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag in SKIP and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.depth and data.strip():
            self.out.append(" ".join(data.split()))


def main():
    c = site.app.test_client()
    xml = c.get("/sitemap-core.xml").get_data(as_text=True)
    paths = [u.split(site.SITE["url"], 1)[1] for u in re.findall(r"<loc>(.*?)</loc>", xml)]
    parts = ["# Agentic AI Automation — full site text\n",
             "Generated from the live templates by tools/build_llms_full.py.\n"]
    for path in paths:
        if path.endswith(".txt") or path in ("/privacy", "/terms"):
            continue
        r = c.get(path)
        if r.status_code != 200:
            continue
        p = Text()
        p.feed(r.get_data(as_text=True))
        parts.append(f"\n\n## {site.SITE['url']}{path}\n\n" + "\n".join(unescape(t) for t in p.out))
    out = os.path.join(site.app.static_folder, "llms-full.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("".join(parts) + "\n")
    print(f"wrote {out}: {len(paths)} paths")


if __name__ == "__main__":
    main()
