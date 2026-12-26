#!/usr/bin/env python3
"""Inject the light/dark theme bootstrap into every page that uses index.css.

Adds a fenced <!-- theme:head --> block right after <meta charset> containing:
  * assets/js/theme.js  (synchronous, so data-theme is set before first paint)
  * the Inter webfont used for body copy (non-blocking)

Idempotent: an existing block is replaced, so re-running is safe. Runs after
build.py in make.py because build.py regenerates the blog pages from scratch.
"""
import glob
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FONT = ('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700'
        '&display=swap')

BLOCK_RE = re.compile(r'\s*<!-- theme:head -->.*?<!-- /theme:head -->', re.S)
CHARSET_RE = re.compile(r'<meta\s+charset=[^>]*>', re.I)
HEAD_RE = re.compile(r'<head[^>]*>', re.I)
INDEX_CSS_RE = re.compile(r'href="((?:\.\./)*)index\.css"')


def block(prefix):
    return (
        '\n  <!-- theme:head -->\n'
        f'  <script src="{prefix}assets/js/theme.js?v=20261221.2"></script>\n'
        f'  <link rel="stylesheet" href="{FONT}" media="print" onload="this.media=\'all\'">\n'
        f'  <noscript><link rel="stylesheet" href="{FONT}"></noscript>\n'
        '  <!-- /theme:head -->'
    )


def patch(path):
    with open(path, encoding='utf-8') as f:
        html = f.read()
    m = INDEX_CSS_RE.search(html)
    if not m:
        return None  # page doesn't use the editorial design system
    html = BLOCK_RE.sub('', html)
    anchor = CHARSET_RE.search(html) or HEAD_RE.search(html)
    if not anchor:
        return False
    html = html[:anchor.end()] + block(m.group(1)) + html[anchor.end():]
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(html)
    return True


def main():
    pages = sorted(
        glob.glob(os.path.join(ROOT, '*.html')) +
        glob.glob(os.path.join(ROOT, 'blog', '*.html')) +
        glob.glob(os.path.join(ROOT, 'blog', 'topics', '*.html')) +
        glob.glob(os.path.join(ROOT, 'mb-the-pack-unites', '*.html'))
    )
    done, skipped = 0, []
    for p in pages:
        r = patch(p)
        if r:
            done += 1
        elif r is False:
            skipped.append(os.path.relpath(p, ROOT))
    print(f'theme: patched {done} pages')
    for s in skipped:
        print(f'  [warn] no <head> found in {s}')


if __name__ == '__main__':
    main()
