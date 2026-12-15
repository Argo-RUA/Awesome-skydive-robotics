"""Check the catalog and local links without network access."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

root = Path(__file__).resolve().parent
items = json.loads((root / "data/resources.json").read_text(encoding="utf8"))
seen = set()
for item in items:
    url = item["url"]
    assert urlsplit(url).scheme == "https" and urlsplit(url).hostname, url
    assert url not in seen, url
    seen.add(url)
    assert item["category"] in {"simulation", "hardware", "research", "guide", "building"}
    for file, lang in [("README.md", "en"), ("README.zh-CN.md", "zh")]:
        page = (root / file).read_text(encoding="utf8")
        assert f"[{item['name']}]({url})" in page, (file, url)
        assert item[lang].strip() and item[lang] in page, (file, item["name"])

for path in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf8")):
        parts = urlsplit(link)
        if not parts.scheme and parts.path:
            assert (path.parent / parts.path).is_file(), (path, link)
ElementTree.parse(root / "assets/cover.svg")
print(f"OK: {len(seen)} resources, bilingual descriptions, local links and SVG")
