#!/usr/bin/env python3
"""Build a local static preview of the site's Jekyll HTML includes.

GitHub Pages renders these includes automatically. This script provides a
Python-only preview for this site's simple templates without editing sources.

Usage:
    python3 scripts/render_includes.py
    python3 -m http.server --directory _site
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "_site"
FRONT_MATTER = "---\n---\n"
INCLUDE = re.compile(r"{%\s*include\s+([\w.-]+)\s*%}")


def main():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)

    shutil.copytree(
        ROOT,
        OUTPUT,
        ignore=shutil.ignore_patterns(".*", "_*", "README.md", "scripts"),
    )

    rendered = 0
    for page in OUTPUT.rglob("*.html"):
        content = page.read_text(encoding="utf-8")
        if not content.startswith(FRONT_MATTER):
            continue

        def include(match):
            partial = ROOT / "_includes" / match.group(1)
            return partial.read_text(encoding="utf-8").rstrip("\n")

        content = INCLUDE.sub(include, content[len(FRONT_MATTER):])
        if "{%" in content or "{{" in content:
            raise ValueError(f"Unsupported Liquid template syntax in {page}")

        page.write_text(content, encoding="utf-8")
        rendered += 1

    print(f"Rendered {rendered} pages to {OUTPUT}")


if __name__ == "__main__":
    main()
