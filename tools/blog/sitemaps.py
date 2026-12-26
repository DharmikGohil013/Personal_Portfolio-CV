#!/usr/bin/env python3
"""Write sitemap.xml and image-sitemap.xml from the finished pages. Runs after optimise.py, before seo.py.

Images and captions come from the pages themselves (alt text), so the sitemaps cannot drift.
"""
import html
import os
import re
from urllib.parse import quote

import build
from content import LAST_EDITORIAL_UPDATE, POSTS, SITE, TOPICS
from site_pages import CASE_ORDER

SITE_UPDATED = '2026-12-26'          # bump when the main or project pages change
MAIN = ['index.html', 'portfolio.html', 'services.html', 'about.html', 'Achivemtn.html', 'contact.html', 'blog.html']
PROJECTS = CASE_ORDER + ['mb-the-pack-unites/index.html', 'mb-the-pack-unites/learn-more.html']


def loc(rel):
    return SITE + '/' + re.sub(r'(^|/)index\.html$', r'\1', rel)


def images(rel):
    raw = open(os.path.join(build.ROOT, rel), encoding='utf-8').read()
    main = raw[raw.index('<main'):raw.index('</main>')]
    main = re.sub(r'<a class="post-card".*?</a>', '', main, flags=re.S) if rel not in ('index.html', 'portfolio.html') else main
    seen, out = set(), []
    for tag in re.findall(r'<img\b[^>]*>', main):
        src = re.search(r'data-o="([^"]+)"', tag)
        alt = re.search(r'alt="([^"]*)"', tag)
        if src and alt and alt.group(1) and src.group(1) not in seen:
            seen.add(src.group(1))
            shown = re.search(r'\ssrc="([^"]+)"', tag).group(1).replace('../', '')      # the WebP the page really serves
            out.append((SITE + '/' + quote(html.unescape(shown)), html.unescape(alt.group(1))))
    return out


def entry(rel, updated, limit=None):
    pics = ''.join(f'    <image:image><image:loc>{html.escape(u)}</image:loc></image:image>\n' for u, _ in images(rel)[:limit])
    return f'  <url>\n    <loc>{loc(rel)}</loc>\n    <lastmod>{updated}</lastmod>\n{pics}  </url>\n'


def main():
    topic_date = lambda t: max(POSTS[s].get('modified', max(POSTS[s]['date'], LAST_EDITORIAL_UPDATE)) for s in TOPICS[t]['posts'])
    post_date = lambda s: POSTS[s].get('modified', max(POSTS[s]['date'], LAST_EDITORIAL_UPDATE))
    groups = [('Main pages', [(r, SITE_UPDATED) for r in MAIN]), ('Projects', [(r, SITE_UPDATED) for r in PROJECTS]),
              ('Blog topics', [(f'blog/topics/{t}.html', topic_date(t)) for t in TOPICS]),
              ('Articles', [(f'blog/{s}.html', post_date(s)) for s in sorted(POSTS, key=lambda s: POSTS[s]['date'], reverse=True)]),
              ('Directory', [('sitemap-page.html', SITE_UPDATED)])]
    head = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
    xml = head + ''.join(f'\n  <!-- {name} -->\n' + ''.join(entry(r, d, 12) for r, d in rows) for name, rows in groups) + '</urlset>\n'
    open(os.path.join(build.ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(xml)
    rows = [r for _, g in groups for r, _ in g]
    body = ''
    count = 0
    for r in rows:
        pics = images(r)
        count += len(pics)
        if pics:
            body += f'  <url>\n    <loc>{loc(r)}</loc>\n' + ''.join(f'    <image:image><image:loc>{html.escape(u)}</image:loc></image:image>\n' for u, _ in pics) + '  </url>\n'
    open(os.path.join(build.ROOT, 'image-sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(head + body + '</urlset>\n')
    print(f'sitemap.xml: {len(rows)} pages | image-sitemap.xml: {count} images')


if __name__ == '__main__':
    main()
