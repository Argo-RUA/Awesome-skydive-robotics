"""Validate a contribution, refresh the three views, or audit a published checkout."""
import argparse
import html
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

from scripts.catalog import ROOT, load
from scripts.generate import outputs


def check_links(rendered):
    docs = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
            for folder in (ROOT, ROOT / "docs", ROOT / ".github")
            for p in folder.glob("*.md") if p.name not in rendered}
    docs.update({p: text for p, text in rendered.items() if p.endswith(".md")})
    for name, text in docs.items():
        urls = re.findall(r"(?<!\\)\]\(([^)]+)\)", text)
        urls.extend(html.unescape(x) for x in re.findall(r'(?:src|srcset|href)="([^"]+)"', text))
        for url in urls:
            parts = urlsplit(url)
            if parts.scheme:
                continue
            target = (ROOT / Path(name).parent / parts.path).resolve() if parts.path else ROOT / name
            if not target.is_relative_to(ROOT) or (
                not target.is_file() and target.relative_to(ROOT).as_posix() not in rendered
            ):
                raise ValueError(f"{name}: missing local link {url}")
            if parts.fragment:
                page = docs.get(target.relative_to(ROOT).as_posix())
                if page is not None:
                    ids = {h.rstrip("?？").lower().replace(" ", "-")
                           for h in re.findall(r"^#+ (.+)$", page, re.M)}
                    if parts.fragment not in ids:
                        raise ValueError(f"{name}: missing heading {url}")
    for diagram in (ROOT / "assets").rglob("*.svg"):
        ElementTree.parse(diagram)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="rebuild generated files")
    mode.add_argument("--strict", action="store_true", help="fail if generated files are stale")
    args = parser.parse_args()
    items = load()
    rendered = outputs(items)
    check_links(rendered)
    changed = []
    for name, content in rendered.items():
        path = ROOT / name
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError(f"unexpected symlink: {name}")
        if not path.exists() or path.read_bytes() != content.encode("utf-8"):
            changed.append(name)
            if args.write:
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
    if changed:
        if args.strict:
            raise ValueError("stale views, run python3 check.py --write: " + ", ".join(changed))
        print("Rebuilt:" if args.write else "Regenerated after merge:", ", ".join(changed))
    print(f"OK: {len(items)} entries, references, bilingual views and local links")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, ElementTree.ParseError) as exc:
        sys.exit(str(exc))
