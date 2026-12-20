#!/usr/bin/env python3
"""Builds the site, then fails on broken links/images, bad SEO tags or invalid structured data."""
import json
import re
from pathlib import Path

import build

build.main()  # never check stale pages

ROOT = Path(__file__).parent.parent
pages = [p for p in ROOT.rglob("*.html") if "src" not in p.parts]
errors, titles, descriptions = [], set(), set()


def target(url):
    path = ROOT / url.split("#")[0].split("?")[0].lstrip("/")
    return path / "index.html" if path.is_dir() else path


for page in pages:
    text, name = page.read_text(), str(page.relative_to(ROOT))
    for url in re.findall(r'(?:href|src)="(/[^"]*)"', text):
        if not target(url).is_file():
            errors.append(f"{name}: broken link {url}")
    if len(re.findall(r"<h1[ >]", text)) != 1:
        errors.append(f"{name}: needs exactly one h1")
    title = re.search(r"<title>(.*?)</title>", text)[1]
    description = re.search(r'name="description" content="(.*?)"', text)[1]
    if name != "404.html":
        if len(title) > 60 or len(description) > 160:
            errors.append(f"{name}: title {len(title)}/60 or description {len(description)}/160 too long")
        if title in titles or description in descriptions:
            errors.append(f"{name}: duplicate title or description")
        titles.add(title)
        descriptions.add(description)
    for tag in re.findall(r"<img [^>]*>", text):
        if not all(f" {a}=" in tag for a in ("alt", "width", "height")):
            errors.append(f"{name}: img missing alt/width/height")
    json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])

used = "".join(p.read_text() for p in pages) + (ROOT / "site.webmanifest").read_text() + (ROOT / "src/build.py").read_text()
for f in (ROOT / "assets").rglob("*"):
    if f.is_file() and f.name != ".DS_Store" and f.name not in used:
        errors.append(f"unused file {f.relative_to(ROOT)}")

print("\n".join(errors) or f"ok: {len(pages)} pages")
raise SystemExit(bool(errors))
