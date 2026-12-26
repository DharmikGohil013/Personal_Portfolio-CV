"""Shared site chrome: header, mobile menu, search dialog and footer.

Every page gets its chrome from here, so the navigation and footer are identical
everywhere. Blog pages call these functions through build.py, generated pages
through site_pages.py, and hand-written pages through patch_chrome.py.

`prefix` is the relative path back to the site root ('', '../' or '../../').
"""
import html
import json
import os

from content import POSTS, TOPICS

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACTED = json.load(open(os.path.join(HERE, 'extracted.json'), encoding='utf-8'))
VERSION = '20261226.2'            # bump when site.css / site.js change

EMAIL = 'dharmikgohil.work@gmail.com'
RESUME = 'assets/img/Dharmik Gohil Game Desginer.pdf'

# (label, page, one-line note) – internal case studies, in display order
PROJECT_LINKS = [
    ('Mavericks Battlegrounds', 'game4.html', 'Unity 6 multiplayer FPS'),
    ('Ludo Boom King', 'game9.html', 'On Google Play'),
    ('Bloom Loop', 'game7.html', 'Offline puzzle, free APK'),
    ('Candy Crown', 'game8.html', 'Match-3, in development'),
    ('Hook Shot', 'game6.html', 'Precision puzzle'),
    ('MiniMario', 'game3.html', '2D platformer'),
    ('Floppy Ball', 'game1.html', 'One-tap arcade'),
    ('Simple Car Game', 'game2.html', '3D driving prototype'),
    ('Animal Hunting Game', 'game5.html', '3D wildlife simulation'),
]
DESIGN_LINKS = [
    ('The Pack Unites', 'mb-the-pack-unites.html', 'Mavericks 2.0 preview'),
    ('Ludo Game UI', 'ludo-game-ui.html', 'Figma client work'),
    ('Logo &amp; poster design', 'logo.html', 'Brand and print'),
]
PLAY_LINKS = [
    ('Ludo Boom King', 'https://play.google.com/store/apps/details?id=com.hewncraftstudio.ludoboomking', 'Google Play'),
    ('Bloom Loop', 'https://dharmikgohil.itch.io/bloom-loop', 'itch.io'),
    ('Go Galaxy', 'https://dharmikgohil.itch.io/go-galaxy', 'itch.io'),
    ('Facade', 'https://dharmikgohil.itch.io/facade', 'itch.io'),
    ('Sky Pilot Trainer', 'https://dharmikgohil.itch.io/skypilot', 'itch.io'),
    ('LowXena', 'https://lowxena.dharmikgohil.art/', 'Browser'),
    ('Playzy', 'https://www.playzyy.me/', 'Browser'),
    ('Actify', 'https://actify.dharmikgohil.art/', 'Web app'),
]
SOCIAL = [
    ('GitHub', 'https://github.com/DharmikGohil013', '<i class="bi bi-github" aria-hidden="true"></i>'),
    ('LinkedIn', 'https://www.linkedin.com/in/dharmikgohil086/', '<i class="bi bi-linkedin" aria-hidden="true"></i>'),
    ('X / Twitter', 'https://x.com/Dharmik086', '<i class="bi bi-twitter-x" aria-hidden="true"></i>'),
    ('Instagram', 'https://www.instagram.com/dharmik.086/', '<i class="bi bi-instagram" aria-hidden="true"></i>'),
    ('itch.io', 'https://dharmikgohil.itch.io/', open(os.path.join(HERE, 'itch.svg'), encoding='utf-8').read().strip()),
    ('Fiverr', 'https://www.fiverr.com/s/2pAgZwq', open(os.path.join(HERE, 'fiverr.svg'), encoding='utf-8').read().strip()),
]

# page file -> nav section it belongs to
SECTION = {
    'index.html': 'home', 'services.html': 'services', 'about.html': 'about', 'Achivemtn.html': 'achievements',
    'blog.html': 'blog', 'contact.html': 'contact', 'portfolio.html': 'projects', 'logo.html': 'projects',
    'ludo-game-ui.html': 'projects', 'mb-the-pack-unites.html': 'projects',
    **{f'game{n}.html': 'projects' for n in range(1, 10)},
}


def esc(s):
    return html.escape(s, quote=True)


def trunc(s, n):
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(' ,:;–-') + '…'


def _ext(url):
    return ' target="_blank" rel="noopener"' if url.startswith('http') else ''


def _rows(links, prefix):
    out = []
    for label, href, note in links:
        url = href if href.startswith('http') else prefix + href
        out.append(f'<li><a href="{url}"{_ext(url)}>{label}<small>{note}</small></a></li>')
    return ''.join(out)


def _topics(prefix):
    return ''.join(
        f'<li><a href="{prefix}blog/topics/{k}.html">{esc(v["short"])}<small>{len(v["posts"])} articles</small></a></li>'
        for k, v in TOPICS.items())


def social_links():
    return ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{icon}</a>' for n, u, icon in SOCIAL)


def skip_link():
    return '<a class="skip-link" href="#main">Skip to content</a>'


def header(prefix='', active=''):
    def link(key, href, label):
        cur = ' aria-current="page"' if key == active else ''
        return f'<a class="sh-link" href="{prefix}{href}"{cur}>{label}</a>'

    def menu(key, href, label, panel_id, panel):
        return (f'<div class="sh-item" data-menu>{link(key, href, label)}'
                f'<button type="button" class="sh-caret" aria-expanded="false" aria-controls="{panel_id}" aria-label="Show {label.lower()} menu">'
                f'<i class="bi bi-chevron-down" aria-hidden="true"></i></button>'
                f'<div class="sh-panel" id="{panel_id}">{panel}</div></div>')

    projects = (f'<div class="sh-cols"><div class="sh-wide"><p class="sh-head">Case studies</p><ul class="sh-two">{_rows(PROJECT_LINKS, prefix)}</ul></div>'
                f'<div><p class="sh-head">Design &amp; concepts</p><ul>{_rows(DESIGN_LINKS, prefix)}</ul>'
                f'<a class="sh-all" href="{prefix}portfolio.html">All projects &rarr;</a></div>'
                f'<div><p class="sh-head">Play &amp; use live</p><ul>{_rows(PLAY_LINKS[:6], prefix)}</ul></div></div>')
    blog = (f'<div class="sh-cols sh-cols-1"><div><p class="sh-head">Topics</p><ul>{_topics(prefix)}</ul>'
            f'<a class="sh-all" href="{prefix}blog.html">All {len(POSTS)} articles &rarr;</a></div></div>')
    return f'''<header class="site-header">
    <a class="sh-brand" href="{prefix}index.html" aria-label="Dharmik Gohil, home">Dh<b>a</b>rmik Gohil</a>
    <nav class="sh-nav" aria-label="Primary">
      {menu('projects', 'portfolio.html', 'Projects', 'sh-projects', projects)}
      {link('services', 'services.html', 'Services')}
      {link('about', 'about.html', 'About')}
      {link('achievements', 'Achivemtn.html', 'Achievements')}
      {menu('blog', 'blog.html', 'Blog', 'sh-blog', blog)}
    </nav>
    <div class="sh-tools" data-theme-slot>
      <button type="button" class="sh-search" data-open-search aria-label="Search the site"><i class="bi bi-search" aria-hidden="true"></i><span>Search</span><kbd>Ctrl K</kbd></button>
      <button type="button" class="masthead-lang-trigger" aria-label="Choose language"></button>
      <a class="sh-cta" href="{prefix}contact.html"{' aria-current="page"' if active == 'contact' else ''}>Hire me</a>
      <button type="button" class="sh-menu" data-open-menu aria-haspopup="dialog"><span>Menu</span><i class="bi bi-list" aria-hidden="true"></i></button>
    </div>
  </header>'''


def drawer(prefix='', active=''):
    def link(key, href, label):
        cur = ' aria-current="page"' if key == active else ''
        return f'<a href="{prefix}{href}"{cur}>{label}</a>'
    return f'''<dialog class="site-menu" id="siteMenu" aria-label="Site menu">
    <div class="sm-top"><span class="sh-brand">Dh<b>a</b>rmik Gohil</span><button type="button" class="sm-close" data-close>Close <i class="bi bi-x-lg" aria-hidden="true"></i></button></div>
    <button type="button" class="sm-search" data-open-search><i class="bi bi-search" aria-hidden="true"></i> Search projects, services, articles</button>
    <nav aria-label="Menu">
      {link('home', 'index.html', 'Home')}
      <details{' open' if active == 'projects' else ''}><summary>Projects</summary><ul><li><a href="{prefix}portfolio.html"><strong>All projects</strong></a></li>{_rows(PROJECT_LINKS + DESIGN_LINKS, prefix)}</ul></details>
      <details><summary>Play live</summary><ul>{_rows(PLAY_LINKS, prefix)}</ul></details>
      {link('services', 'services.html', 'Services')}
      {link('about', 'about.html', 'About')}
      {link('achievements', 'Achivemtn.html', 'Achievements')}
      <details{' open' if active == 'blog' else ''}><summary>Blog</summary><ul><li><a href="{prefix}blog.html"><strong>All articles</strong></a></li>{_topics(prefix)}</ul></details>
      {link('contact', 'contact.html', 'Contact')}
      <a href="{prefix}{RESUME}" target="_blank" rel="noopener">R&eacute;sum&eacute; (PDF)</a>
    </nav>
    <div class="sm-foot"><div class="social-row">{social_links()}</div><button type="button" class="masthead-lang-trigger" aria-label="Choose language"></button></div>
  </dialog>'''


def search_dialog():
    return '''<dialog class="site-search" id="siteSearch" aria-label="Search the site">
    <div class="ss-bar"><i class="bi bi-search" aria-hidden="true"></i><input type="search" id="siteSearchInput" placeholder="Search projects, services, articles" autocomplete="off" spellcheck="false" aria-label="Search" aria-controls="siteSearchResults"><button type="button" data-close aria-label="Close search">Esc</button></div>
    <div class="ss-results" id="siteSearchResults" aria-live="polite"></div>
  </dialog>'''


def footer(prefix=''):
    newest = sorted(POSTS, key=lambda s: POSTS[s]['date'], reverse=True)[:5]
    simple = lambda rows: ''.join(f'<li><a href="{(h if h.startswith("http") else prefix + h)}"{_ext(h)}>{n}</a></li>' for n, h in rows)
    explore = simple([('Home', 'index.html'), ('About', 'about.html'), ('Services &amp; pricing', 'services.html'), ('Projects', 'portfolio.html'),
                      ('Achievements', 'Achivemtn.html'), ('Blog', 'blog.html'), ('Contact', 'contact.html'), ('R&eacute;sum&eacute; (PDF)', RESUME), ('Sitemap', 'sitemap-page.html')])
    projects = simple([(n, h) for n, h, _ in PROJECT_LINKS[:6]] + [(n, h) for n, h, _ in DESIGN_LINKS])
    topics = simple([(esc(v['short']), f'blog/topics/{k}.html') for k, v in TOPICS.items()])
    latest = simple([(esc(trunc(EXTRACTED[s]['title'], 54)), f'blog/{s}.html') for s in newest])
    return f'''<footer class="site-footer">
    <div class="sf-cta">
      <div><p class="sf-cta-title">Have a game to build?</p><p>Unity, multiplayer, XR and web projects. Free consultation, reply within 24 hours.</p></div>
      <div class="sf-cta-links"><a class="sf-btn" href="{prefix}contact.html">Start a project &rarr;</a><a class="sf-mail" href="mailto:{EMAIL}">{EMAIL}</a></div>
    </div>
    <nav class="sf-grid" aria-label="Footer">
      <div><h2>Explore</h2><ul>{explore}</ul></div>
      <div><h2>Projects</h2><ul>{projects}</ul></div>
      <div><h2>Blog topics</h2><ul>{topics}</ul></div>
      <div><h2>Latest articles</h2><ul>{latest}</ul></div>
    </nav>
    <div class="sf-base">
      <a class="sf-wordmark" href="{prefix}index.html">Dh<b>a</b>rmik Gohil</a>
      <div class="social-row">{social_links()}</div>
      <p>&copy; 2026 Dharmik Gohil &middot; Unity game developer &middot; Surat, India &middot; working worldwide</p>
    </div>
  </footer>'''


def top(prefix='', active=''):
    """Everything that sits between <body> and <main>."""
    return f'{skip_link()}\n  {header(prefix, active)}\n  {drawer(prefix, active)}\n  {search_dialog()}'


def head_links(prefix=''):
    return (f'<link rel="icon" type="image/png" sizes="32x32" href="{prefix}assets/img/icons/icon-32.png">'
            f'<link rel="icon" type="image/png" sizes="192x192" href="{prefix}assets/img/icons/icon-192.png">'
            f'<link rel="apple-touch-icon" href="{prefix}assets/img/icons/icon-180.png">')


def css(prefix=''):
    return f'<link rel="stylesheet" href="{prefix}assets/css/site.css?v={VERSION}">'


def script(prefix=''):
    return f'<script src="{prefix}assets/js/site.js?v={VERSION}" defer></script>'
