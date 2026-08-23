#!/usr/bin/env python3
"""Final cleanup pass for migrated WordPress posts (idempotent).

Fixes artifacts left by WP's "image wrapped in link" export pattern
after fix-images.py had already localized/removed dead image targets:

1. Re-wrapped pairs:
       [
       ![alt](img)
       ](https://www.flickr.com/...)
   -> [![alt](img)](https://www.flickr.com/...)
   (image kept as a link to the Flickr photo page)

2. Removed orphan opening "[" lines whose closing "]()" fragment was
   already removed (the link pointed at the image itself — a WP artifact).

Run:  python3 migration/fix-orphans.py
Safe to re-run: no-ops on already-clean files.
"""
import glob
import re

def fix(text: str) -> tuple[str, int]:
    changes = 0
    lines = text.split("\n")

    # Pass 1: re-wrap  [ / image / ](url)  triples into single-line linked images
    out: list[str] = []
    i = 0
    while i < len(lines):
        if lines[i].strip() == "[":
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j < len(lines) and lines[j].strip().startswith("!["):
                img = lines[j].strip()
                k = j + 1
                while k < len(lines) and lines[k].strip() == "":
                    k += 1
                m = re.fullmatch(r"\]\((https?://[^\s)]+)\)", lines[k].strip()) if k < len(lines) else None
                if m and not lines[k].strip().startswith("](blog.aryulianto.com"):
                    out.append(f"[{img}]({m.group(1)})")
                    changes += 1
                    i = k + 1
                    continue
        out.append(lines[i])
        i += 1
    text = "\n".join(out)

    # Pass 2: drop leftover standalone "[" lines (not part of any real link)
    lines = text.split("\n")
    out = []
    for idx, line in enumerate(lines):
        if line.strip() == "[":
            j = idx + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            nxt = lines[j].strip() if j < len(lines) else ""
            if not (nxt.startswith("](") or nxt.startswith("![") or nxt.startswith("]")):
                changes += 1
                continue
        out.append(line)
    text = "\n".join(out)

    # Pass 3: repair paren malformation [![alt](img)(url) -> [![alt](img)](url)
    text2 = re.sub(
        r"^(\[\!\[[^\]]*\]\([^)]*\))(?!\]\()\( (https?://[^\s)]*)\)\s*$",
        lambda m: m.group(1) + ")](" + m.group(2) + ")",
        text, flags=re.M)
    text2 = text2.replace("))](https://www.flickr.com", ")](https://www.flickr.com")
    if text2 != text:
        changes += 1
        text = text2

    # Tidy excess blank lines
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text, changes

total = 0
for path in glob.glob("src/content/blog/*.md"):
    original = open(path, encoding="utf-8").read()
    fixed, n = fix(original)
    if fixed != original:
        open(path, "w", encoding="utf-8").write(fixed)
        print(f"fixed ({n} change(s)): {path}")
        total += 1
print(f"done — {total} file(s) changed")
