"""Check the production output and, when requested, references to the public ImageBed."""
import argparse
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import sys
import urllib.parse
import urllib.request
import json

BASE = "https://ryuchen.github.io/"
IMAGEBED = re.compile(r'https://cdn\.jsdelivr\.net/gh/Ryuchen/ImageBed@([a-zA-Z0-9_-]+)/([^\s"<>\x27)]+)')
COMMENT_SECRET = re.compile(r'\bclient[_-]?secret\s*[:=]\s*["\x27][^"\x27\s]+', re.I)

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = None
        self.assets = set()
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "link" and values.get("rel") == "canonical":
            self.canonical = values.get("href")
        if tag == "script" and values.get("src"):
            self.assets.add(values["src"])
        if tag == "link" and values.get("rel") == "stylesheet" and values.get("href"):
            self.assets.add(values["href"])

def check(root, imagebed):
    issues, refs, pages = [], set(), 0
    for must in ["index.html", "posts/index.html", "sitemap.xml", "index.xml"]:
        if not (root / must).is_file():
            issues.append("missing " + must)
    for file in sorted(root.rglob("*.html")):
        rel = file.relative_to(root)
        raw = file.read_text(encoding="utf-8")
        pages += 1
        if COMMENT_SECRET.search(raw):
            issues.append(f"{rel}: legacy comment credential")
        refs.update((branch, urllib.parse.unquote(path)) for branch, path in IMAGEBED.findall(raw))
        page = Page()
        page.feed(raw)
        url = urllib.parse.urljoin(BASE, rel.parent.as_posix().rstrip("/") + "/") if rel.parent != Path(".") else BASE
        if rel == Path("index.html") and page.canonical != BASE:
            issues.append(f"{rel}: canonical is not {BASE}")
        for asset in page.assets:
            parsed = urllib.parse.urlsplit(urllib.parse.urljoin(url, asset))
            if parsed.netloc == "ryuchen.github.io" and not (root / urllib.parse.unquote(parsed.path).lstrip("/")).is_file():
                issues.append(f"{rel}: missing stylesheet/script {parsed.path}")
    if imagebed:
        for branch in sorted({branch for branch, _ in refs}):
            url = "https://api.github.com/repos/Ryuchen/ImageBed/git/trees/" + urllib.parse.quote(branch, safe="") + "?recursive=1"
            headers = {"Accept":"application/vnd.github+json","User-Agent":"Ryuchen-Hugo-media-check"}
            token = os.environ.get("GH_TOKEN")
            if token:
                headers["Authorization"] = "Bearer " + token
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=15) as result:
                tree = json.load(result)
            if tree.get("truncated"):
                raise RuntimeError(f"ImageBed {branch}: incomplete Git tree")
            files = {f["path"] for f in tree["tree"] if f["type"] == "blob"}
            issues.extend(f"ImageBed {branch}/{file}: missing" for ref,file in sorted(refs) if ref == branch and file not in files)
    print(f"{pages} HTML files; {len(refs)} unique ImageBed paths; {len(issues)} issues.")
    for issue in dict.fromkeys(issues):
        print(issue, file=sys.stderr)
    return bool(issues)

if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("site", type=Path)
    args.add_argument("--imagebed", action="store_true")
    parsed = args.parse_args()
    sys.exit(check(parsed.site.resolve(), parsed.imagebed))
