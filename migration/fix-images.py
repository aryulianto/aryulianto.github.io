#!/usr/bin/env python3
"""Second-pass fix for migrated posts:
- unwrap [![alt](local)](dead-wp-url) image links
- remove stray ](dead-wp-url) fragment lines
- remap ![](dead) / [text](dead) to local size-variant when available
- replace the two unrecoverable certificate images with a note
- rewrite self-references to blog.aryulianto.com/<post>/ to relative /<post>/
"""
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOG = ROOT / "src/content/blog"
IMGDIR = ROOT / "public/images"

local_files = {f.name for f in IMGDIR.iterdir() if f.is_file()}
by_base = {}
for n in local_files:
    stem, ext = n.rsplit(".", 1)
    base = re.sub(r"-\d+x\d+$", "", stem) + "." + ext
    by_base.setdefault(base, []).append(n)

post_ids = {f.stem for f in BLOG.glob("*.md")}

CERT_NOTE = "> _The certificate screenshot is no longer available._"
WP = r"http://blog\.aryulianto\.com"

changed = {}

for f in sorted(BLOG.glob("*.md")):
    s = f.read_text()
    orig = s
    count = [0]

    # R1: unwrap [![alt](local)](wp-url {attrs}?)
    def unwrap(m):
        count[0] += 1
        return m.group(1)

    s = re.sub(
        r"\[(!\[[^\]]*\]\(/images/[^)\s]+?\))\]\(" + WP + r"/wp-content/uploads/\S+?(?:\s*\{[^}]*\})?\)",
        unwrap,
        s,
    )

    # R2: stray fragment lines  ](wp-url {attrs}?)
    s2 = re.sub(
        r"^[ \t]*\]\(" + WP + r"/wp-content/uploads/\S+?(?:\s*\{[^}]*\})?\)[ \t]*\r?\n",
        "",
        s,
        flags=re.M,
    )

    # R3a: image refs to wp uploads -> local variant
    def remap_img(m):
        alt, url = m.group(1), m.group(2)
        fname = url.rsplit("/", 1)[-1]
        stem, ext = fname.rsplit(".", 1)
        base = re.sub(r"-\d+x\d+$", "", stem) + "." + ext
        cands = by_base.get(base, [])
        if cands:
            # prefer smallest (archived resized) unless exact name exists
            pick = fname if fname in local_files else sorted(cands)[0]
            count[0] += 1
            return f"![{alt}](/images/{pick})"
        # unrecoverable
        if not alt.strip():
            count[0] += 1
            return CERT_NOTE
        count[0] += 1
        return alt  # keep text only

    s2 = re.sub(
        r"!\[([^\]]*)\]\(" + WP + r"/wp-content/uploads/([^)\s]+)(?:\s*\{[^}]*\})?\)",
        remap_img,
        s2,
    )

    # R3b: plain links to wp uploads (non-image) -> keep text
    def drop_link(m):
        text = m.group(1)
        url = m.group(2)
        if not text and 'Certificate' in url:
            count[0] += 1
            return CERT_NOTE
        count[0] += 1
        return text

    s2 = re.sub(
        r"\[([^\]]*)\]\(" + WP + r"/wp-content/uploads/([^)\s]+)(?:\s*\{[^}]*\})?\)",
        drop_link,
        s2,
    )

    # R4: self-references to old post permalinks -> relative
    def selfref(m):
        text, slug = m.group(1), m.group(2)
        if slug in post_ids:
            count[0] += 1
            return f"[{text}](/{slug}/)"
        return m.group(0)

    s2 = re.sub(
        r"\[([^\]]+)\]\(" + WP + r"/([a-z0-9-]+)/\s*(?:\{[^}]*\})?\)",
        selfref,
        s2,
    )

    if s2 != orig:
        f.write_text(s2)
        changed[f.name] = count[0]
        print(f"fixed {f.name}: {count[0]} refs")

print("\nDone.")
