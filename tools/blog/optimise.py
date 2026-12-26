#!/usr/bin/env python3
"""Serve every local photo/screenshot as responsive WebP. Runs last in make.py.

For each <img> with a local raster source it writes 480/960/1600px WebP copies to
assets/img/opt/ and rewrites the tag with srcset, sizes, width, height and lazy-loading.
The original path is kept in data-o, so re-running always starts from the source file.
Lightbox links to heavy originals are pointed at the 1600px copy. Originals are never touched.
"""
import glob
import hashlib
import html
import os
import re
import sys
from urllib.parse import unquote

from PIL import Image, ImageFile, ImageOps

Image.MAX_IMAGE_PIXELS = None
ImageFile.LOAD_TRUNCATED_IMAGES = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = 'assets/img/opt'
WIDTHS = (480, 960, 1600)
RASTER = ('.jpg', '.jpeg', '.png', '.webp')
cache, made, failed = {}, [0], []

def variants(rel):
    """Return (natural_w, natural_h, [(width, path), ...]) for a source image, creating files as needed."""
    if rel in cache:
        return cache[rel]
    src = os.path.join(ROOT, rel)
    try:
        with Image.open(src) as im:
            if getattr(im, 'is_animated', False):
                raise ValueError('animated')
            w, h = im.size
            if im.getexif().get(274) in (5, 6, 7, 8):
                w, h = h, w
            sizes = [x for x in WIDTHS if x < w] + ([w] if w <= WIDTHS[-1] else [])
            stem = re.sub(r'[^a-z0-9]+', '-', os.path.splitext(os.path.basename(rel))[0].lower()).strip('-')[:48]
            key = hashlib.md5(f'{rel}|{os.path.getsize(src)}'.encode()).hexdigest()[:6]
            files = [(x, f'{OUT}/{stem}-{key}-{x}.webp') for x in sizes]
            todo = [f for f in files if not os.path.exists(os.path.join(ROOT, f[1]))]
            if todo:
                im.draft('RGB', (todo[-1][0], 10 ** 6))
                pic = ImageOps.exif_transpose(im)
                pic = pic.convert('RGBA' if 'A' in pic.getbands() or 'transparency' in pic.info else 'RGB')
                for x, path in reversed(todo):
                    pic = pic.resize((x, max(1, round(h * x / w))), Image.LANCZOS) if pic.width != x else pic
                    pic.save(os.path.join(ROOT, path), 'WEBP', quality=78, method=4)
                    made[0] += 1
        cache[rel] = (w, h, files)
    except Exception as e:                                    # keep the original if a file cannot be read
        failed.append(f'{rel}: {e}')
        cache[rel] = None
    return cache[rel]

def local(src, base):
    src = html.unescape(unquote(src.split('?')[0].split('#')[0]))
    if re.match(r'(?:[a-z]+:|//)', src, re.I) or not src.lower().endswith(RASTER):
        return None
    rel = src.lstrip('/') if src.startswith('/') else os.path.normpath(os.path.join(base, src)).replace('\\', '/')
    return rel if not rel.startswith('..') and os.path.isfile(os.path.join(ROOT, rel)) else None

def attr(tag, name):
    m = re.search(rf'\s{name}\s*=\s*"([^"]*)"', tag)
    return m.group(1) if m else None

def setattr_(tag, name, value):
    if re.search(rf'\s{name}\s*=\s*"', tag):
        return re.sub(rf'(\s{name}\s*=\s*")[^"]*"', lambda m: m.group(1) + value + '"', tag, count=1)
    return re.sub(r'\s*/?>$', lambda m: f' {name}="{value}">', tag)

def process(path):
    rel_page = os.path.relpath(path, ROOT).replace('\\', '/')
    base = os.path.dirname(rel_page)
    prefix = '../' * rel_page.count('/')
    raw = open(path, encoding='utf-8', newline='').read()

    def do_img(m):
        tag = m.group(0)
        origin = html.unescape(attr(tag, 'data-o') or '')
        rel = origin if origin and os.path.isfile(os.path.join(ROOT, origin)) else local(attr(tag, 'src') or '', base)
        if not rel or rel.startswith(OUT) or (attr(tag, 'srcset') and not origin):
            return tag
        v = variants(rel)
        if not v:
            return tag
        w, h, files = v
        fallback = next((f for f in files if f[0] >= 960), files[-1])
        tag = setattr_(tag, 'data-o', html.escape(rel))
        tag = setattr_(tag, 'src', prefix + fallback[1])
        if len(files) > 1:

            limit = 'min(1200px, 100vw)' if 'fetchpriority="high"' in tag else '640px'
            tag = setattr_(tag, 'srcset', ', '.join(f'{prefix}{p} {x}w' for x, p in files))
            tag = setattr_(tag, 'sizes', f'(max-width: 700px) 92vw, {limit}')
        tag = setattr_(setattr_(tag, 'width', str(w)), 'height', str(h))
        if 'fetchpriority="high"' not in tag and ' loading=' not in tag:
            tag = setattr_(tag, 'loading', 'lazy')
        return setattr_(tag, 'decoding', 'async')

    def do_link(m):
        tag = m.group(0)
        rel = local(attr(tag, 'href') or '', base)
        if 'glightbox' not in tag or not rel or rel.startswith(OUT):
            return tag
        v = variants(rel)
        return setattr_(tag, 'href', prefix + v[2][-1][1]) if v else tag

    out = re.sub(r'<img\b[^>]*>', do_img, raw)
    out = re.sub(r'<a\b[^>]*>', do_link, out)

    def do_poster(m):
        rel = local(m.group(2), base)
        v = variants(rel) if rel and not rel.startswith(OUT) else None
        return m.group(1) + (prefix + next((f for f in v[2] if f[0] >= 960), v[2][-1])[1] if v else m.group(2)) + '"'

    out = re.sub(r'(<video\b[^>]*?\sposter=")([^"]*)"', do_poster, out)
    if out != raw:
        open(path, 'w', encoding='utf-8', newline='').write(out)

def icons():
    """Small favicons from the 285 KB logo file."""
    folder = os.path.join(ROOT, 'assets/img/icons')
    os.makedirs(folder, exist_ok=True)
    with Image.open(os.path.join(ROOT, 'assets/img/dlogo.png')) as im:
        im = im.convert('RGBA')
        for s in (32, 180, 192, 512):
            p = os.path.join(folder, f'icon-{s}.png')
            if not os.path.exists(p):
                im.resize((s, s), Image.LANCZOS).save(p, optimize=True)
        ico = os.path.join(ROOT, 'favicon.ico')
        if not os.path.exists(ico):
            im.save(ico, sizes=[(16, 16), (32, 32), (48, 48)])

def main():
    os.makedirs(os.path.join(ROOT, OUT), exist_ok=True)
    icons()
    pages = [p for pat in ('*.html', 'blog/*.html', 'blog/topics/*.html', 'mb-the-pack-unites/*.html') for p in sorted(glob.glob(os.path.join(ROOT, pat))) if 'googlee' not in p]
    for p in pages:
        process(p)
        sys.stdout.flush()
    size = sum(os.path.getsize(f) for f in glob.glob(os.path.join(ROOT, OUT, '*'))) // 2 ** 20
    print(f'optimise: {len(cache)} source images, {made[0]} new files, {size} MB in {OUT}')
    for f in failed:
        print('  [skip]', f)

if __name__ == '__main__':
    main()
