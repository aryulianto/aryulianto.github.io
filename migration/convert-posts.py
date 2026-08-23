#!/usr/bin/env python3
"""Convert Jekyll/WordPress-exported _posts/*.md into clean Astro content collection posts.

Transformations:
- <pre> blocks -> fenced code blocks (language guessed)
- wp-spoiler divs -> <details>/<summary>
- <span>/<div>/<article>/<p> wrappers -> unwrapped
- <h3>/<h4>/<h6> -> markdown headings
- <ul>/<li> -> markdown lists
- <img> -> markdown images (WP images remapped to local /images/, dead ones dropped)
- <a> -> markdown links (external get { target="_blank", rel="noopener" })
- <hr> -> ---, <br> -> newline
- entities decoded, WordPress backslash escapes unescaped
- bare telegram-cli tags (<peer> etc.) escaped so they render literally
"""
import os, re, json, html, sys

ROOT = '/Users/ary/Personal/aryulianto.github.io'
POSTS = os.path.join(ROOT, '_posts')
OUT = os.path.join(ROOT, 'src/content/blog')
os.makedirs(OUT, exist_ok=True)
IMGMAP = json.load(open(os.path.join(ROOT, 'migration/image-map.json')))

ENTITY_MAP = {
    '&#8211;': '\u2013', '&#8212;': '\u2014', '&#8216;': '\u2018', '&#8217;': '\u2019',
    '&#8220;': '\u201c', '&#8221;': '\u201d', '&#8230;': '\u2026', '&#8217;': '\u2019',
    '&nbsp;': ' ', '&amp;': '&', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&#39;': "'",
}

def decode_entities(s: str) -> str:
    for k, v in ENTITY_MAP.items():
        s = s.replace(k, v)
    # any remaining numeric entities
    s = re.sub(r'&#(\d+);', lambda m: chr(int(m.group(1))), s)
    return s

def unescape_wp(s: str) -> str:
    # WordPress exports escape markdown-significant chars with backslashes
    return re.sub(r'\\([\\`*_{}\[\]()#+\-.!>~|])', r'\1', s)

def strip_tags(s: str, keep: str = '') -> str:
    """Remove all HTML tags (keep inner text)."""
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'</?(span|div|article|p|center|strong|em|b|i|u|sup|sub|font|small|big)\b[^>]*>', '', s, flags=re.I)
    s = re.sub(r'<hr\s*/?>', '\n\n---\n\n', s, flags=re.I)
    s = re.sub(r'</?pre\b[^>]*>', '\n', s, flags=re.I)
    s = re.sub(r'</?[a-zA-Z][^>]*>', '', s)
    return s

def guess_lang(code: str) -> str:
    c = code.lower()
    shell_pat = r'\b(sudo|apt|zypper|yum|ip link|ip addr|ip route|openstack|cinder|nova |keystone|neutron|rados|ceph |lxc-ls|systemctl|vim|nano|cat |echo |chmod|chown|mkdir|cd |git |docker |kubectl |oc |helm |crictl|curl|wget|mount|umount|fdisk|parted|gparted|screen|journalctl|ssh |scp |rsync|crontab|passwd|useradd|iptables|nft|ethtool|nmcli|zypper|dnf|podman|virsh|ovs-|vnc|tty|login|logout|export|source|bash|bash-|root@)\b'
    if re.search(shell_pat, c):
        return 'bash'
    if re.search(r'\b(def |import |function |const |let var|package |func )', c):
        return 'python'
    return ''

def pre_to_fence(m):
    inner = m.group(1)
    inner = decode_entities(inner)
    inner = strip_tags(inner)
    inner = unescape_wp(inner)
    lines = [l.rstrip() for l in inner.split('\n')]
    while lines and not lines[0].strip(): lines.pop(0)
    while lines and not lines[-1].strip(): lines.pop()
    code = '\n'.join(lines)
    if not code.strip():
        return ''
    lang = guess_lang(code)
    fence = '```'
    if '```' in code:
        fence = '~~~~'
    return f'\n\n{fence}{lang}\n{code}\n{fence}\n\n'

def img_to_md(m):
    tag = m if isinstance(m, str) else m.group(0)
    attrs = dict(re.findall(r'([\w-]+)=["\']([^"\']*)["\']', tag))
    src = attrs.get('src', '')
    alt = attrs.get('alt', '') or attrs.get('title', '')
    if not src:
        return ''
    local = IMGMAP.get(src)
    if local:
        return f'\n\n![{alt}]({local})\n\n'
    if 'blog.aryulianto.com' in src or 'aryulianto.com/wp-content' in src:
        return ''  # dead + not archived -> drop
    return f'\n\n![{alt}]({src})\n\n'

def link_to_md(m):
    tag = m.group(1)
    inner = m.group(2)
    attrs = dict(re.findall(r'([\w-]+)=["\']([^"\']*)["\']', tag))
    href = attrs.get('href', '')
    text = strip_tags(inner)
    text = decode_entities(text).strip()
    if not href or href.startswith('#') or not text:
        return text if text else ''
    text = text.replace(']', r'\]').replace('[', r'\[')
    ext = 'http' in href
    attrs_md = ' { target="_blank", rel="noopener" }' if ext else ''
    if text == href:
        return f'<{href}>'
    return f'[{text}]({href}{attrs_md})'

def spoiler_to_details(m):
    title = m.group(1)
    body = m.group(2)
    title = decode_entities(strip_tags(title)).strip()
    return f'\n\n<details>\n<summary>{title}</summary>\n\n{body}\n\n</details>\n\n'

FENCE_PLACEHOLDER = '\x00F{0}\x00'

def clean_body(body: str) -> str:
    fences = []
    # 1. protect code blocks
    body = re.sub(r'<pre[^>]*>(.*?)</pre>', pre_to_fence, body, flags=re.S | re.I)
    def _protect(m):
        fences.append(m.group(0))
        return FENCE_PLACEHOLDER.format(len(fences) - 1)
    body = re.sub(r'`{3,}[^\n]*\n.*?\n`{3,}', _protect, body, flags=re.S)
    # 2. spoilers -> details/summary
    body = re.sub(
        r'<div[^>]*wp-spoiler[^>]*>\s*<h3[^>]*>(.*?)</h3>\s*<div[^>]*wp-spoiler-content[^>]*>(.*?)</div>\s*</div>',
        spoiler_to_details, body, flags=re.S | re.I)
    # 3. wp-caption divs (image + caption)
    def caption(m):
        inner = m.group(1)
        imgm = re.search(r'<img[^>]*>', inner)
        capm = re.search(r'<(?:p|div)[^>]*class="wp-caption-text[^"]*"[^>]*>(.*?)</(?:p|div)>', inner, re.S)
        out = ''
        if imgm:
            out += img_to_md(imgm.group(0))
        if capm:
            cap = decode_entities(strip_tags(capm.group(1))).strip()
            if cap:
                out += f'\n*{cap}*\n'
        return out
    body = re.sub(r'<div[^>]*wp-caption[^>]*>(.*?)</div>', caption, body, flags=re.S | re.I)
    # 4. headings
    body = re.sub(r'<h([3-6])[^>]*>(.*?)</h\1>', lambda m: '\n\n' + '#'*int(m.group(1)) + ' ' + decode_entities(strip_tags(m.group(2))).strip() + '\n\n', body, flags=re.S | re.I)
    # 5. lists
    body = re.sub(r'<ul[^>]*>\s*', '\n', body, flags=re.I)
    body = re.sub(r'<li[^>]*>', '\n- ', body, flags=re.I)
    body = re.sub(r'</li>', '', body, flags=re.I)
    body = re.sub(r'</ul>', '\n', body, flags=re.I)
    body = re.sub(r'-\s*\n\s+', '- ', body)
    # 6. images
    body = re.sub(r'<img[^>]*>', img_to_md, body, flags=re.I)
    # 7. links
    body = re.sub(r'<a\b([^>]*)>(.*?)</a>', link_to_md, body, flags=re.S | re.I)
    # 8. hr / br
    body = re.sub(r'<hr\s*/?>', '\n\n---\n\n', body, flags=re.I)
    body = re.sub(r'<br\s*/?>', '\n', body, flags=re.I)
    # 9. remove remaining wrapper tags, keep inline emphasis/del
    body = re.sub(r'</?span\b[^>]*>', '', body, flags=re.I)
    body = re.sub(r'<(strong|b)\b[^>]*>', '**', body, flags=re.I)
    body = re.sub(r'</(strong|b)>', '**', body, flags=re.I)
    body = re.sub(r'<(em|i)\b[^>]*>', '_', body, flags=re.I)
    body = re.sub(r'</(em|i)>', '_', body, flags=re.I)
    body = re.sub(r'<del\b[^>]*>', '<del>', body, flags=re.I)
    body = re.sub(r'</?p\b[^>]*>', '\n\n', body, flags=re.I)
    body = re.sub(r'<div\b[^>]*>', '\n', body, flags=re.I)
    body = re.sub(r'</div>', '\n', body, flags=re.I)
    body = re.sub(r'</?article\b[^>]*>', '', body, flags=re.I)
    # 10. decode entities + unescape
    body = decode_entities(body)
    body = unescape_wp(body)
    # 11. strip HTML comments
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    # 12. escape remaining bare lowercase tags (telegram-cli syntax like <peer>)
    body = re.sub(r'<(?=(?!/?(?:details|summary|del)\b)(?!https?:)[a-z][a-z0-9_-]*(?:\s[a-z][a-z0-9_-]*)*>?)', r'\\<', body)
    # 13. **### Heading** -> ### Heading
    body = re.sub(r'^\*\*(###+\s[^*]+?)\*\*\s*$', lambda m: m.group(1).strip(), body, flags=re.M)
    # 14. multiline inline code spans -> fenced blocks
    body = re.sub(r'`([^`\n][^`]*)`', lambda m: '```\n' + m.group(1).strip('\n') + '\n```' if '\n' in m.group(1) else m.group(0), body, flags=re.S)
    # restore protected fences
    body = re.sub(r'\x00F(\d+)\x00', lambda m: fences[int(m.group(1))], body)
    # 12. collapse blank lines
    body = re.sub(r'\n{3,}', '\n\n', body)
    body = re.sub(r'[ \t]+\n', '\n', body)
    return body.strip() + '\n'

def parse_frontmatter(raw: str):
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', raw, re.S)
    fm_text, body = m.group(1), m.group(2)
    fm = {}
    cur_key = None
    for line in fm_text.split('\n'):
        if re.match(r'^\s*-', line) and cur_key:
            fm.setdefault(cur_key, []).append(line.strip().lstrip('- ').strip("'\""))
            continue
        mm = re.match(r'^(\w[\w-]*):\s*(.*)$', line)
        if mm:
            cur_key = mm.group(1)
            val = mm.group(2).strip()
            if val == '':
                fm[cur_key] = []
            else:
                fm[cur_key] = val.strip("'\"")
    return fm, body

def plain_text(md: str) -> str:
    t = strip_tags(md)
    t = decode_entities(t)
    t = re.sub(r'```.*?```', ' ', t, flags=re.S)
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'[#*_`>\-|]', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    return t.strip()

total = 0
for fn in sorted(os.listdir(POSTS)):
    if not fn.endswith('.md'): continue
    raw = open(os.path.join(POSTS, fn), encoding='utf-8').read()
    fm, body = parse_frontmatter(raw)
    slug = fm.get('permalink', '').strip('/')
    if not slug:
        slug = fn.split('-')[0] + '-' + fn.split('-')[1] + '-' + fn.split('-')[2]
        slug = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', fn)
    title = decode_entities(fm.get('title', slug)).strip("'\"")
    date = fm.get('date', '')
    tags = fm.get('tags', [])
    cats = fm.get('categories', [])
    clean = clean_body(body)
    desc = plain_text(clean)[:150].rstrip(' ,;:')
    desc = re.sub(r'^\d+\.\s*', '', desc)

    out_fm = f'---\ntitle: "{title.replace(chr(34), chr(92)+chr(34))}"\n'
    out_fm += f'date: {date}\n'
    if tags:
        out_fm += 'tags:\n' + ''.join(f'  - {t}\n' for t in tags)
    if cats:
        out_fm += 'categories:\n' + ''.join(f'  - {c}\n' for c in cats)
    out_fm += f'description: "{desc.replace(chr(34), chr(92)+chr(34))}"\n---\n'
    open(os.path.join(OUT, f'{slug}.md'), 'w', encoding='utf-8').write(out_fm + '\n' + clean)
    total += 1
    print(f'{fn}  ->  {slug}.md')

print(f'\nConverted {total} posts')
