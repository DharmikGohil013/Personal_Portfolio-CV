#!/usr/bin/env python3
"""Generate the portfolio, project, about, design, sitemap and utility pages + the search index.

All of these share one layout (chrome.py + blog-post.css + site.css). Edit the data here or in
projects.json, then run tools/blog/make.py. Never hand-edit the generated HTML.
"""
import json
import os
import re

import build
import chrome
from chrome import esc
from content import POSTS, SITE, TOPICS

ROOT = build.ROOT
GAMES = json.load(open(os.path.join(build.HERE, 'projects.json'), encoding='utf-8'))
build.prepare_bodies()

SERVICE_LINK = 'https://www.figma.com/design/1riYFqAteXL5Zz4OncxwdS/Ludo-Game-Ui?node-id=0-1&amp;m=dev&amp;t=D2U2XI2rwMpYMC00-1'
P = 'assets/img/portfolio/'
M = 'assets/img/masonry-portfolio/'

# --------------------------------------------------------------- portfolio cards
# name, link, image, one-line text, stack, filter tags, status, extra css for the thumb
WORK = [
    ('Mavericks Battlegrounds', 'game4.html', P + 'mavericks-battleground-thumbnail.jpg', 'A 10-player online shooter with private rooms and bot battles. The only IT Department project selected for CHARUSAT Expo 3.0.', 'Unity 6, C#, Photon PUN', 'games 3d multiplayer pc', 'Playable', ''),
    ('Ludo Boom King', 'game9.html', P + 'ludo-boom-king-cover.webp', 'Mobile Ludo with online matches, friend rooms and a custom game server.', 'Unity 6, Node.js, SQLite', 'games 2d multiplayer mobile', 'On Google Play', ''),
    ('Bloom Loop', 'game7.html', P + 'bloom-loop-cover.webp', 'A calm, offline colour-matching puzzle with bees, flowers and 30 garden levels.', 'Unity 6, C#, level solver', 'games 2d mobile', 'Playable', ''),
    ('LowXena', 'https://lowxena.dharmikgohil.art/', 'assets/img/blog/lowxena/cover.jpg', 'A real-time multiplayer card game where the lowest score wins, played in the browser.', 'React 19, WebSockets, Node.js', 'games multiplayer web', 'Playable', ''),
    ('Candy Crown', 'game8.html', P + 'candy-crown-cover.webp', 'A match-3 adventure with 10,000 generated levels, boosters and star scores.', 'Unity 6, URP, C#', 'games 2d mobile', 'In development', ''),
    ('Ludo Game UI', 'ludo-game-ui.html', P + 'ludo-game-ui-cover.webp', 'A complete mobile game interface designed in Figma for a freelance client.', 'Figma, design system', 'client design mobile', 'Client work', ''),
    ('Gain Live', 'contact.html', 'assets/img/clients/gain-live-logo.png', 'A custom gaming platform for a client in Bangladesh: interface design, real-time play and player telemetry.', 'Web platform, UI/UX', 'client web multiplayer', 'Client work', 'is-fit'),
    ('Hook Shot', 'game6.html', P + 'hookshot-cover.webp', 'Launch the ball at the right moment to break blocks and reach the goal.', 'Unity 2022.3, C#', 'games mobile', 'Playable', ''),
    ('Facade', 'https://dharmikgohil.itch.io/facade', 'assets/img/facade/facade-poster.webp', 'Collect three masks, switch identities and face the Shadow Monarch.', 'Unity 3D, C#', 'games 3d pc', 'Playable', ''),
    ('MiniMario', 'game3.html', M + 'mm (7).png', 'A retro 2D platformer that started at an IIT Bombay TechFest workshop.', 'Unity 2D, Tilemap, C#', 'games 2d pc mobile', 'Playable', ''),
    ('Just Divide', 'https://dharmikgohil.itch.io/just-divide', P + 'just-divide-cover.webp', 'A gentle division puzzle for children aged 7 to 12.', 'Unity 2D, C#', 'games 2d mobile', 'Playable', ''),
    ('Floppy Ball', 'game1.html', 'assets/img/portfolio/floppy-ball-poster.webp', 'A one-tap arcade game tuned to hold 60 FPS on budget phones.', 'Unity 2D, C#', 'games 2d mobile pc', 'Playable', ''),
    ('Hotel H', 'https://dharmikgohil.itch.io/', P + 'dharmik-gohil-industry-game-project.jpg', 'A 3D hotel management simulation.', 'Unity 3D, C#', 'games 3d mobile', 'Prototype', 'is-fit'),
    ('Trash In Pro', 'https://dharmikgohil.itch.io/', P + 'dharmik-gohil-creative-design-portfolio-showcase.jpg', 'A clean-the-city recycling game.', 'Unity 3D, C#', 'games 3d mobile', 'Prototype', 'is-fit'),
    ('Simple Car Game', 'game2.html', M + 'p1 (4).png', 'An arcade driving prototype with obstacles and power-ups.', 'Unity 3D, C#', 'games 3d pc', 'Prototype', ''),
    ('Animal Hunting Game', 'game5.html', M + 'dharmik-gohil-animal-kill-game-project.png', 'A wildlife simulation with animals that roam, listen and flee.', 'Unity 3D, NavMesh AI', 'games 3d pc', 'Prototype', ''),
    ('Space Explorer VR', 'blog/getting-started-unity-xr.html', 'assets/dharmik-gohil-vr-gaming-expertise-showcase.jpg', 'A space adventure in virtual reality.', 'Unity XR', 'games xr 3d', 'Prototype', ''),
    ('Escape Room VR', 'services.html', 'assets/img/visual-studies/architectural-vr-concept.png', 'A VR puzzle room about grabbing, turning and unlocking objects.', 'Unity XR Interaction Toolkit', 'games xr 3d', 'Prototype', ''),
    ('VR Architectural Tour', 'https://dharmikgohil.itch.io/archviz-sugandhi', P + 'vr-architectural-tour-poster.webp', 'Walk through a building before it exists, at human scale.', 'Unity URP, XR', 'xr 3d pc', 'Playable', ''),
    ('AR Spatial Explorer', 'services.html', P + 'ar-spatial-explorer-poster.webp', 'Place and explore 3D content in the room around you.', 'Unity, AR Foundation', 'xr mobile', 'Prototype', ''),
    ('Actify', 'https://actify.dharmikgohil.art/', 'assets/dharmik-gohil-vr-ar-technology-showcase-1.png', 'A daily task tracker with progress stats and friends to follow.', 'Web app', 'web', 'Live', ''),
    ('The Pack Unites', 'mb-the-pack-unites.html', 'assets/img/mb-pack-unites.jpg', 'The planned sequel to Mavericks: 5v5 squads, AI hordes and flying vehicles.', 'Unity 6 concept', 'games 3d multiplayer pc', 'Planned 2028', ''),
    ('Logo &amp; poster design', 'logo.html', 'assets/New folder/1 (1).jpg', 'Logos and posters for games, clubs and events.', 'Brand and print design', 'design', 'Design', 'is-fit'),
]
CLIPS = {'Mavericks Battlegrounds': P + 'mavericks-battleground.mp4', 'Candy Crown': P + 'candy-crown.mp4', 'Hook Shot': P + 'hook-shot.mp4', 'Just Divide': P + 'just-divide.mp4',
         'Facade': 'assets/img/facade/facade.mp4', 'AR Spatial Explorer': P + 'ar-spatial-explorer.mp4', 'VR Architectural Tour': P + 'vr-architectural-tour.mp4'}
FILTERS = [('all', 'All'), ('games', 'Games'), ('multiplayer', 'Multiplayer'), ('mobile', 'Mobile'), ('pc', 'PC'), ('2d', '2D'), ('3d', '3D'), ('xr', 'AR / VR'), ('web', 'Web'), ('design', 'Design'), ('client', 'Client work')]
WORK_BY_HREF = {w[1]: w for w in WORK if w[1].endswith('.html')}
CASE_ORDER = ['game4.html', 'game9.html', 'game7.html', 'game8.html', 'game6.html', 'game3.html', 'game1.html', 'game2.html', 'game5.html', 'ludo-game-ui.html', 'logo.html', 'mb-the-pack-unites.html']


# --------------------------------------------------------------- building blocks
def url_for(href, prefix):
    return href if re.match(r'(https?:|mailto:|#)', href) else prefix + href


def fix_links(fragment, prefix):
    """Page copy is written relative to the site root; add the prefix for nested pages."""
    return re.sub(r'href="(?!https?:|mailto:|#)([^"]+)"', lambda m: f'href="{prefix}{m.group(1)}"', fragment) if prefix else fragment


def external(fragment):
    return re.sub(r'<a href="(https?://(?!dharmikgohil\.xyz)[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', fragment)


def img(src, alt, prefix='', eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{prefix}{esc(src)}" alt="{esc(alt)}" {load} decoding="async">'


def buttons(rows, prefix=''):
    out = []
    for i, (label, href) in enumerate(rows):
        u = url_for(href, prefix)
        extra = ' target="_blank" rel="noopener"' if u.startswith('http') else (' download' if u.endswith('.zip') else '')
        out.append(f'<a class="cta-btn {"is-main" if not i else "is-line"}" href="{u}"{extra}>{label}</a>')
    return f'<div class="btn-row">{"".join(out)}</div>'


def spec(facts, prefix='', title='Project details'):
    rows = ''.join(f'<div><dt>{k}</dt><dd>{external(fix_links(v, prefix))}</dd></div>' for k, v in facts)
    return f'<div class="aside-card"><h2>{title}</h2><dl class="spec">{rows}</dl></div>'


def faq(rows, title='Questions, answered'):
    items = ''.join(f'<details><summary>{esc(q)}</summary><div class="answer"><p>{esc(a)}</p></div></details>' for q, a in rows)
    return f'<section class="faq pg-section" aria-labelledby="faq-h"><h2 class="block-label" id="faq-h">{title}</h2>{items}</section>'


def shots(gallery, prefix='', extra=''):
    odd = ' odd' if len(gallery) % 2 else ''
    return f'<div class="shots{odd}{extra}">' + ''.join(
        f'<a class="glightbox" href="{prefix}{esc(s)}" data-gallery="shots" aria-label="Enlarge: {esc(a)}">{img(s, a, prefix)}</a>' for s, a in gallery) + '</div>'


def work_card(w, prefix='', wide=False, eager=False):
    name, href, image, text, stack, tags, status, fit = w
    u = url_for(href, prefix)
    ext = ' target="_blank" rel="noopener"' if u.startswith('http') else ''
    media = img(image, name.replace('&amp;', '&') + ' by Dharmik Gohil', prefix, eager)
    if name in CLIPS:                                          # poster image stays underneath until the clip plays
        media += f'<video data-clip="{prefix}{CLIPS[name]}" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video>'
    return (f'<a class="post-card{" is-wide" if wide else ""}" href="{u}"{ext} data-tags="{tags}"><div class="thumb {fit}">{media}</div>'
            f'<div class="body"><span class="tag">{status}</span><h3>{name}</h3><p>{text}</p><span class="foot">{esc(stack)}</span></div></a>')


def aside_cta(prefix='', title='Need something like this?', text='I take on Unity, XR, multiplayer and full-stack projects. Free consultation, reply within 24 hours.'):
    return f'<div class="aside-cta"><h3>{title}</h3><p>{text}</p><a href="{prefix}contact.html">Start a project &rarr;</a></div>'


def related_projects(current, prefix=''):
    tags = set(WORK_BY_HREF[current][5].split()) if current in WORK_BY_HREF else set()
    others = [w for w in WORK if w[1] != current and w[1] in CASE_ORDER]
    others.sort(key=lambda w: -len(tags & set(w[5].split())))
    return (f'<section class="pg-section" aria-labelledby="more-h"><h2 class="block-label" id="more-h">More projects</h2>'
            f'<div class="work-grid">{"".join(work_card(w, prefix) for w in others[:3])}</div></section>')


def prev_next(current, prefix=''):
    i = CASE_ORDER.index(current)
    a, b = WORK_BY_HREF[CASE_ORDER[i - 1]], WORK_BY_HREF[CASE_ORDER[(i + 1) % len(CASE_ORDER)]]
    return (f'<nav class="post-nav" aria-label="Projects"><a class="prev" href="{prefix}{a[1]}"><small>&larr; Previous project</small><strong>{a[0]}</strong></a>'
            f'<a class="next" href="{prefix}{b[1]}"><small>Next project &rarr;</small><strong>{b[0]}</strong></a></nav>')


def crumbs(name, prefix='', *mid):
    return build.crumbs_html([('Home', prefix + 'index.html'), *[(n, prefix + h) for n, h in mid], (name, '')])


def page(rel, title, desc, body, og=None, noindex=False):
    depth = rel.count('/')
    prefix = '../' * depth
    active = chrome.SECTION.get(rel, 'projects' if rel.startswith('mb-') else '')
    canonical = SITE + '/' + re.sub(r'index\.html$', '', rel)
    head = build.head_common(prefix, title, desc, canonical, SITE + '/' + (og or 'assets/img/dharmik-profile-photo-2026.jpg'), 'website')
    if noindex:
        head = re.sub(r'\s*<meta name="(?:robots|google-adsense-account)"[^>]*>|\s*<script async src="https://pagead2[^>]*></script>|\s*<link rel="(?:canonical|alternate)" [^>]*>', '', head)
        head = head.replace('</head>', '  <meta name="robots" content="noindex, follow">\n</head>')
    out = f'''{head}
<body class="blog-post-page index-page pg">
  {chrome.top(prefix, active)}
  <main class="main" id="main" tabindex="-1">
    <div class="post-shell">
{body}
    </div>
  </main>
  {chrome.footer(prefix)}
{build.foot_scripts(prefix)}'''
    with open(os.path.join(ROOT, rel), 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)


# --------------------------------------------------------------- project pages
def hero(name, deck, status, ctas, cover, alt, prefix='', video=None, live=False, cls=''):
    if video:
        media = f'<video src="{prefix}{video}" poster="{prefix}{esc(cover)}" autoplay muted loop playsinline controls preload="metadata" aria-label="{esc(alt)}" width="1280" height="720"></video>'
    else:
        media = img(cover, alt, prefix, eager=True)
    return f'''<header class="case-hero {cls}">
        <div>{f'<p class="status{" is-live" if live else ""}">{status}</p>' if status else ''}
          <h1 class="post-title">{name}</h1>
          <p class="post-deck">{deck}</p>
          {buttons(ctas, prefix)}
        </div>
        <figure class="post-cover">{media}</figure>
      </header>'''


def render_games():
    for key, g in GAMES.items():
        rel = key + '.html'
        live = g['status'] == 'Released'
        ctas = [[l, h] for l, h in g['ctas']]
        if not live and ctas[0][1] == 'contact.html':
            ctas[0][0] = 'Ask for a demo'
        if len(ctas) < 2:
            ctas.append(['Hire me for a game', 'contact.html'] if ctas[0][1] != 'contact.html' else ['See all projects', 'portfolio.html'])
        feats = ''.join(f'<li><strong>{k}</strong>{external(v)}</li>' for k, v in g['features'])
        gallery = [x for x in g['gallery']]
        story = ''.join(f'<p>{external(p)}</p>' for p in g['story'])
        shots_html = f'<h2>Screenshots</h2>{shots(gallery)}' if len(gallery) > 1 or g['video'] else ''
        page(rel, g['title'], g['description'], f'''      {crumbs(g['name'], '', ('Projects', 'portfolio.html'))}
      {hero(g['name'], g['deck'], 'Released, free to play' if live else g['status'], ctas, g['cover'], g['name'] + ' gameplay', video=g['video'], live=live)}
      <div class="post-grid">
        <article>
          <div class="article-body" style="max-width:none">
            <h2>{g['story_h']}</h2>{story}
            <h2>{g['eng_h']}</h2><p>{external(g['eng'])}</p><ul class="feature-list">{feats}</ul>
            {shots_html}
          </div>
          {faq(g['faqs'], esc(g['name']) + ' FAQ')}
          {prev_next(rel)}
        </article>
        <aside class="post-aside" aria-label="Project details">{spec(g['facts'])}{aside_cta()}</aside>
      </div>
      {related_projects(rel)}''', og=g['cover'])


def render_ludo():
    old = 'ludo-game-ui.html'
    facts = [('Type', 'Freelance client work'), ('Tools', 'Figma, Dev Mode'), ('Platforms', 'iOS, Android and web'), ('Orientation', 'Portrait'), ('Design file', f'<a href="{SERVICE_LINK}">Open in Figma</a>'), ('Used in', '<a href="game9.html">Ludo Boom King</a>')]
    feats = [('Four-quadrant board', 'High-contrast red, green, yellow and blue bases, clear safe-zone stars and direction tracks.'),
             ('Dice at the centre', 'A large roll trigger with spin framing, value pips and a turn countdown.'),
             ('Player cards', 'Active-turn glow, ping, coin balance, VIP crowns and quick emoji replies.'),
             ('Ready for developers', 'Auto-layout components, tokenised type and export-ready assets for a Unity handoff.')]
    deliver = [('Lobby and matchmaking', 'Coin-stake selection, private room keys and quick 2-player or 4-player matches.'),
               ('In-game feedback', 'Glowing token selection, path previews and a celebration when a token gets home.'),
               ('Settings', 'Sound and music sliders, language, vibration and surrender or quit confirmations.'),
               ('Every screen size', 'Tested against 19.5:9 and 20:9 phones with notches, plus tablet and desktop.')]
    li = lambda rows: '<ul class="feature-list">' + ''.join(f'<li><strong>{a}</strong>{b}</li>' for a, b in rows) + '</ul>'
    faqs = [('What is included in the Ludo Game UI Figma design system?', 'The Figma system includes a high-contrast 4-quadrant Ludo board layout, dice roll HUD, multiplayer player cards, coin-stake matchmaking lobbies, audio and language settings, and Dev Mode assets ready for Unity UI implementation.'),
            ('Is the Ludo Game UI optimized for Unity mobile handoff?', 'Yes. Every screen uses Figma Auto-Layout constraints, 48x48dp touch targets, and export-ready components tailored for Unity Canvas Scaler on 19.5:9 and 20:9 Android and iOS phones.'),
            ('Can I hire Dharmik Gohil for custom mobile game UI/UX or full Ludo game development?', 'Yes. Dharmik Gohil offers standalone Figma mobile game UI/UX design as well as full-cycle Unity C# and Photon or WebSocket multiplayer development for clients worldwide.')]
    page(old, 'Ludo Game UI | Mobile Game UI/UX Design in Figma | Dharmik Gohil', 'Explore Ludo Game UI, a freelance mobile multiplayer board game UI/UX design system and interactive Figma prototype for iOS, Android, and Unity.', f'''      {crumbs('Ludo Game UI', '', ('Projects', 'portfolio.html'))}
      {hero('Ludo Game UI', 'A full mobile game interface for a freelance client: board, dice, lobby, player cards and settings, designed in Figma and ready for Unity.', 'Client work', [['Open in Figma', SERVICE_LINK], ['Hire me for game UI', 'contact.html']], P + 'ludo-game-ui-cover.webp', 'Ludo Game UI board on a phone')}
      <div class="post-grid">
        <article>
          <div class="article-body" style="max-width:none">
            <h2>A board you can read at a glance</h2><p>Ludo is a casual game, but online players expect speed and polish. The interface keeps the board large, puts the dice under the thumb and shows whose turn it is without a word of text.</p>{li(feats)}
            <h2>Browse the prototype</h2><p>Zoom and pan through every screen. On a phone, <a href="{SERVICE_LINK}" target="_blank" rel="noopener">open it in Figma</a> instead.</p>
            <div class="embed"><iframe src="https://embed.figma.com/design/1riYFqAteXL5Zz4OncxwdS/Ludo-Game-Ui?node-id=0-1&amp;embed-host=share" title="Ludo Game UI Figma file" loading="lazy" allowfullscreen></iframe></div>
            <h2>What the client received</h2>{li(deliver)}
          </div>
          {faq(faqs, 'Ludo Game UI FAQ')}
          {prev_next(old)}
        </article>
        <aside class="post-aside" aria-label="Project details">{spec(facts)}{aside_cta(title='Need game UI?', text='Standalone Figma design, or design plus the full Unity build.')}</aside>
      </div>
      {related_projects(old)}''', og=P + 'ludo-game-ui-cover.webp')


LOGO_ALTS = {}
POSTER_ALTS = {}


def render_logo():
    marks = ''.join(f'<a class="glightbox" data-gallery="marks" href="assets/New folder/1 ({n}).jpg">{img(f"assets/New folder/1 ({n}).jpg", LOGO_ALTS.get(n, f"Logo design {n} by Dharmik Gohil"))}</a>' for n in range(1, 36))
    posters = ''.join(f'<a class="glightbox" data-gallery="posters" href="assets/New folder (2)/{n}.jpg">{img(f"assets/New folder (2)/{n}.jpg", POSTER_ALTS.get(n, f"Poster design {n} by Dharmik Gohil"))}</a>' for n in range(1, 13))
    page('logo.html', 'Game UI & Logo Design | Dharmik Gohil Portfolio', 'Explore game interface and logo design work by Dharmik Gohil: 35 logos and brand marks plus 12 posters for games, clubs and events.', f'''      {crumbs('Logo & poster design', '', ('Projects', 'portfolio.html'))}
      <header class="hub-hero">
        <h1 class="post-title">Logo &amp; poster design</h1>
        <p class="post-deck">35 marks and 12 posters made for games, clubs and events. Select any piece to see it large.</p>
        {buttons([['Commission a design', 'contact.html'], ['See the Ludo game UI', 'ludo-game-ui.html']])}
      </header>
      <section aria-labelledby="logos-h"><h2 class="block-label" id="logos-h">Logos</h2><div class="mark-wall">{marks}</div></section>
      <section class="pg-section" aria-labelledby="posters-h"><h2 class="block-label" id="posters-h">Posters</h2><div class="poster-wall">{posters}</div></section>
      {related_projects('logo.html')}''', og=P + 'ludo-game-ui-cover.webp')


# --------------------------------------------------------------- The Pack Unites
MB = 'mb-the-pack-unites/assets/images/'
MB_FACTS = [('Engine', 'Unity 6 (C#)'), ('Mode', '5v5 tactical multiplayer'), ('AI', 'Coordinated hordes and squads'), ('Vehicles', 'Flying combat craft'), ('World', 'Procedural city, weather, day and night'), ('Platforms', 'Windows, macOS, Linux'), ('Target release', '12 June 2028')]


def render_mb():
    gallery = [[MB + 'intro-banner.jpg', 'Futuristic city and squad concept'], [MB + 'flying-car-1.jpg', 'Flying combat vehicle concept'], [MB + 'flying-car-2.jpg', 'Flight chase concept'], [MB + 'city-view.jpg', 'Destructible city arena concept']]
    faqs = [('What is Mavericks Battleground 2.0: The Pack Unites?', 'Mavericks Battleground 2.0: The Pack Unites is a planned Unity 5v5 multiplayer sequel by Dharmik Gohil with AI-coordinated squads, flying combat vehicles, procedural maps and destructible cityscapes.'),
            ('When is Mavericks Battleground 2.0 scheduled to release?', 'The target release date for Mavericks Battleground 2.0: The Pack Unites is June 12, 2028, across Windows, macOS, and Linux.'),
            ('Can I play the first Mavericks Battlegrounds game right now?', 'Yes. The original Mavericks Battlegrounds, a 10-player shooter built with Unity 6 and Photon PUN, is a free download on itch.io.')]
    page('mb-the-pack-unites.html', 'Mavericks Battleground 2.0: The Pack Unites | Tactical AI Game', 'Discover Mavericks Battleground 2.0: The Pack Unites, a Unity tactical 5v5 multiplayer shooter with AI squads, aerial vehicles, and dynamic weather.', f'''      {crumbs('The Pack Unites', '', ('Projects', 'portfolio.html'))}
      {hero('The Pack Unites', 'Mavericks Battleground 2.0. Five against five, with an enemy intelligence that hunts as one.', 'Planned for 12 June 2028', [['Explore the world', 'mb-the-pack-unites/learn-more.html'], ['Play the first game', 'game4.html']], 'assets/img/mb-pack-unites.jpg', 'Mavericks Battleground 2.0 The Pack Unites key art')}
      <div class="post-grid">
        <article>
          <div class="article-body" style="max-width:none">
            <h2>The sequel plan</h2>
            <p>The first <a href="game4.html">Mavericks Battlegrounds</a> put ten players in one arena. The Pack Unites moves the fight to a city: smaller squads, taller maps and AI opponents that coordinate instead of wandering.</p>
            <ul class="feature-list"><li><strong>AI that hunts together</strong>Hordes and squads share what they see and attack as a group.</li><li><strong>Fights in the air</strong>Flying vehicles for chases and dogfights between towers.</li><li><strong>Maps that change</strong>Procedural layouts, destructible cover, weather and a day and night cycle.</li><li><strong>5v5 squads</strong>Short, tactical rounds built on the same Photon networking.</li></ul>
            <h2>Concept art</h2>{shots(gallery)}
          </div>
          {faq(faqs, 'The Pack Unites FAQ')}
          {prev_next('mb-the-pack-unites.html')}
        </article>
        <aside class="post-aside" aria-label="Project details">{spec(MB_FACTS)}{aside_cta(title='Building a shooter?', text='I build multiplayer prototypes with Photon PUN and Fusion.')}</aside>
      </div>
      {related_projects('mb-the-pack-unites.html')}''', og='assets/img/mb-pack-unites.jpg')

    up = '../'
    mid = (('Projects', 'portfolio.html'), ('The Pack Unites', 'mb-the-pack-unites.html'))
    page('mb-the-pack-unites/index.html', 'The Pack Unites | Tactical Multiplayer AI Game | Dharmik Gohil', 'Explore The Pack Unites (Mavericks Battleground 2.0), a Unity tactical 5v5 multiplayer shooter with AI squads, aerial vehicles, procedural maps, and dynamic weather.', f'''      {crumbs('Overview', up, *mid)}
      {hero('Find your pack', 'The battleground is no longer just about survival. A new intelligence commands a horde that fights as one.', 'Coming 12 June 2028', [['Vehicles and world', 'mb-the-pack-unites/learn-more.html'], ['Play the first game', 'game4.html']], MB + 'intro-banner.jpg', 'Squad looking over a futuristic city', up)}
      <div class="post-grid">
        <article><div class="article-body" style="max-width:none">
          <h2>About the game</h2>
          <p><strong>The Pack Unites</strong> is the next step for <a href="../game4.html">Mavericks Battlegrounds</a>, by Unity multiplayer developer <a href="../about.html">Dharmik Gohil</a>. It is designed around 5v5 squads, enemies that adapt together and a city you can fight through on foot or in the air.</p>
          <ul class="feature-list"><li><strong>Engine and networking</strong>Unity 6 with Photon state sync and AI behaviour trees.</li><li><strong>Ways to fight</strong>5v5 team rounds, aerial dogfights and hazards in the environment.</li><li><strong>Where it will run</strong>Planned for Windows, macOS and Linux.</li></ul>
          <h2>First look</h2>{shots(gallery[1:], up)}
        </div></article>
        <aside class="post-aside" aria-label="Project details">{spec(MB_FACTS, up)}{aside_cta(up)}</aside>
      </div>
      {related_projects('mb-the-pack-unites.html', up)}''', og=MB + 'intro-banner.jpg')

    part = lambda n, h, text: f'<h2>{h}</h2><p>{text}</p><div class="shots odd"><a class="glightbox" data-gallery="shots" href="{up}{gallery[n][0]}" aria-label="Enlarge: {gallery[n][1]}">{img(gallery[n][0], gallery[n][1], up)}</a></div>'
    page('mb-the-pack-unites/learn-more.html', 'The Pack Unites | Game Features, AI Squads & Gameplay', 'See the features and gameplay planned for Mavericks Battleground 2.0: The Pack Unites — 5v5 AI-powered combat, aerial vehicles, procedural maps, and dynamic weather.', f'''      {crumbs('Vehicles and world', up, *mid)}
      <header class="hub-hero"><h1 class="post-title">Vehicles and world</h1><p class="post-deck">The city of 2028: what you will fly, where you will fight and how the weather gets a vote.</p>
      {buttons([['Back to the overview', 'mb-the-pack-unites.html'], ['Play the first game', 'game4.html']], up)}</header>
      <div class="post-grid">
        <article><div class="article-body" style="max-width:none">
          {part(1, 'Flying combat vehicles', 'Cross the city at speed, chase a target between towers or turn a street fight into a dogfight. Vehicles bring a kind of movement the first game never had.')}
          {part(2, 'Flight that rewards skill', 'Controls are meant to be easy to pick up and hard to master. Each craft has its own strengths, so attacking from above and striking from below both have a place.')}
          {part(3, 'A city built upwards', 'Megastructures, rooftops and ground-level industrial zones stack into one vertical map. Cover breaks, weather rolls in, and <strong>day and night</strong> change what you can see and how you plan.')}
        </div></article>
        <aside class="post-aside" aria-label="Project details">{spec(MB_FACTS, up)}{aside_cta(up)}</aside>
      </div>
      {related_projects('mb-the-pack-unites.html', up)}''', og=MB + 'flying-car-1.jpg')


# --------------------------------------------------------------- portfolio
def render_portfolio():
    filters = ''.join(f'<button type="button" value="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in FILTERS)
    cards = work_card(WORK[0], wide=True, eager=True) + ''.join(work_card(w) for w in WORK[1:])
    rows = ''.join(f'<tr><td>{w[0]}</td><td>{esc(w[4])}</td><td>{w[6]}</td><td><a href="{w[1]}"{chrome._ext(w[1])}>{"Case study" if w[1] in CASE_ORDER else "Open"}</a></td></tr>' for w in WORK)
    faqs = [('How many playable games has Dharmik Gohil published?', 'Dharmik Gohil has built 40+ projects and published 10+ playable titles on itch.io and Google Play, spanning 2D mobile games, Photon multiplayer shooters, browser card games and Unity XR experiences.'),
            ('Which portfolio project is the flagship multiplayer showcase?', 'Mavericks Battlegrounds, built with Unity 6 and Photon PUN. It was the only IT Department project selected for CHARUSAT Expo 3.0, an event with 5,000+ visitors.'),
            ('Does this portfolio include freelance client projects?', 'Yes. Client work includes Gain Live, a custom gaming platform for a client in Bangladesh, and Ludo Game UI, a mobile board game design system in Figma.')]
    cardset = lambda slugs: ''.join(build.card_html(s, '') for s in slugs)
    page('portfolio.html', 'Unity Game Developer Portfolio | Dharmik Gohil', 'Explore Unity 2D/3D games, Photon multiplayer FPS titles, XR apps, LowXena, and Ludo Game UI by Unity developer Dharmik Gohil in India.', f'''      {crumbs('Projects')}
      <header class="hub-hero"><h1 class="post-title">Projects</h1><p class="post-deck">Games you can download today, client work, XR prototypes and design. Pick a category or start with the flagship.</p></header>
      <div class="filters" data-filters role="group" aria-label="Filter projects">{filters}<span data-filter-status role="status"></span></div>
      <div class="work-grid">{cards}</div>
      <section class="pg-section" aria-labelledby="index-h"><h2 class="block-label" id="index-h">Every project, one list</h2>
        <table class="data-table"><thead><tr><th scope="col">Project</th><th scope="col">Built with</th><th scope="col">Status</th><th scope="col">Link</th></tr></thead><tbody>{rows}</tbody></table>
        {buttons([['All games on itch.io', 'https://dharmikgohil.itch.io/'], ['Google Play', 'https://play.google.com/store/apps/dev?id=6416604344960601595']])}
      </section>
      {faq(faqs, 'Portfolio FAQ')}
      <section class="pg-section" aria-labelledby="write-h"><h2 class="block-label" id="write-h">Project write-ups</h2><div class="card-grid">{cardset(['mavericks-battlegrounds-game-development-journey', 'lowxena-game-development-insights', 'charusat-expo-3-mavericks-battlegrounds-showcase', 'multiplayer-games-photon-unity'])}</div></section>''', og=P + 'mavericks-battleground-thumbnail.jpg')


# --------------------------------------------------------------- about
INSPIRED = [
    ('Vaibhav Chavan', 'Indian game developer and creator of Mukti. Proof that games can tell our own stories.', 'assets/img/testimonials/vaibhav-chavan.png'),
    ('Hayao Miyazaki', 'Animation director. Worlds with room to breathe and detail in every frame.', 'assets/img/testimonials/Miyazaki-Hayao-2008.webp'),
    ('Nintendo', 'The studio that made jumping feel good. MiniMario is my small tribute.', 'assets/img/testimonials/channels4_profile.jpg'),
    ('Markus Persson', 'Creator of Minecraft. One developer, one idea, a world for millions.', 'assets/img/aaaa.jpg'),
]


def inspired_html(n=4):
    return '<div class="inspired">' + ''.join(f'<article>{img(i, a)}<div><h3>{a}</h3><p>{t}</p></div></article>' for a, t, i in INSPIRED[:n]) + '</div>'


def render_about():
    facts = [('Based in', 'Surat, Gujarat, India'), ('Works', 'Remote, worldwide'), ('Current role', 'Jr. Game Developer, <a href="https://www.qevaron.com/">Qevaron Technology</a>'), ('Degree', 'B.Tech Information Technology, CHARUSAT (DEPSTAR), 2023 to 2027'), ('Email', '<a href="mailto:dharmikgohil.work@gmail.com">dharmikgohil.work@gmail.com</a>'), ('Phone', '<a href="tel:+919624105887">+91 96241 05887</a>'), ('Status', 'Available for work')]
    skills = [('Game development', ['Unity 6, 2D and 3D', 'C# gameplay systems', 'URP and mobile optimisation', 'Physics and AI behaviour']),
              ('Multiplayer', ['Photon PUN and Fusion', 'Rooms, lobbies, state sync', 'WebSockets', 'Node.js game servers']),
              ('AR / VR / XR', ['XR Interaction Toolkit', 'OpenXR', 'AR Foundation', 'Meta Quest builds']),
              ('Web and design', ['React and Node.js', 'MongoDB, MySQL, SQLite', 'Java, C and C++', 'Figma game UI'])]
    photos = [('assets/dharmik-gohil-portfolio-photo.webp', 'Dharmik Gohil speaking at a podium', 'Speaking on stage'), ('assets/img/blog/hackron/team-3.jpg', 'Dharmik Gohil with teammates at Hackron 2025', 'With the team at Hackron 2025'),
              ('assets/img/blog/charusat-expo/expo-3.jpg', 'Mavericks Battlegrounds team at the CHARUSAT Expo 3.0 stall', 'Our stall at CHARUSAT Expo 3.0'), ('assets/img/blog/charusat-expo/expo-5.jpg', 'Dharmik Gohil beside the project poster at CHARUSAT Expo 3.0', 'Presenting Mavericks')]
    faqs = [('Where is Dharmik Gohil based and what is his current role?', 'Dharmik Gohil is based in Surat, Gujarat, India, works as a Jr. Game Developer at Qevaron Technology (Vadodara), and is a final-year B.Tech Information Technology student at CHARUSAT University (DEPSTAR College, graduating 2027).'),
            ('What awards and community leadership experience does Dharmik hold?', 'He has won competitions including IIT Bombay Techfest 2025, Hack-A-Vation, and Code Raider Clash (1st Rank), competed in Hackron 2025 and Global Game Jam 2026, and co-founded the Indian Developer Community (IDC) of 150+ developers.'),
            ('What core game engines and programming languages does he specialize in?', 'His primary stack combines Unity 6 (2D, 3D, URP, XR Interaction Toolkit, OpenXR, AR Foundation) and C# with Photon PUN/Fusion multiplayer networking, alongside React, Node.js, MongoDB, WebSockets, and Figma UI/UX.'),
            ('Is Dharmik Gohil available for freelance contracts or game studio roles?', 'Yes. He is open to freelance contracts, game engineering internships, and remote Unity or XR studio roles worldwide, offering a free consultation with a reply within 24 hours via the contact page.')]
    groups = ''.join(f'<div><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for t, xs in skills)
    strip = ''.join(f'<figure>{img(s, a)}<figcaption>{c}</figcaption></figure>' for s, a, c in photos)
    cards = ''.join(build.card_html(s, '') for s in ['charusat-university-experience', 'game-developer-career-guide', 'mavericks-battlegrounds-game-development-journey', 'getting-started-unity-game-development'])
    page('about.html', 'About Dharmik Gohil | Unity Game Developer in India', 'Learn about Dharmik Gohil, a Unity 6, multiplayer, and XR game developer in Surat, India. Education at CHARUSAT, Qevaron role, awards, and projects.', f'''      {crumbs('About')}
      {hero('About Dharmik Gohil', 'I am a Unity game developer from Surat, India. I build multiplayer games, mobile puzzles and AR / VR experiences, then ship them.', 'Available for work', [['Work with me', 'contact.html'], ['Download r&eacute;sum&eacute;', chrome.RESUME]], 'assets/img/dharmik-profile-photo-2026.jpg', 'Dharmik Gohil at his desk', live=True, cls='about-hero')}
      <div class="post-grid">
        <article>
          <div class="article-body" style="max-width:none">
            <h2>What I do</h2>
            <p>I work as a <strong>Jr. Game Developer at <a href="https://www.qevaron.com/" target="_blank" rel="noopener">Qevaron Technology</a></strong> in Vadodara while finishing my B.Tech in Information Technology at CHARUSAT University (DEPSTAR College). Most of my time goes into Unity: gameplay in C#, online play with Photon PUN and immersive work with AR Foundation and the XR Interaction Toolkit.</p>
            <p>I also build full-stack web apps with React, Node.js and MongoDB, which is how projects like <a href="blog/lowxena-game-development-insights.html">LowXena</a> and the server behind <a href="game9.html">Ludo Boom King</a> came about. Client work includes <strong>Gain Live</strong>, a gaming platform for a client in Bangladesh.</p>
            <h2>Along the way</h2>
            <p>I won at IIT Bombay Techfest 2025 and at Hack-A-Vation, competed at Hackron 2025 and joined Global Game Jam 2026. <a href="game4.html">Mavericks Battlegrounds</a> was shown at CHARUSAT Expo 3.0, an event with more than 5,000 visitors. I co-founded the Indian Developer Community (IDC), now 150+ members, and hold certifications from NPTEL and HackerRank. <a href="Achivemtn.html">See every award and certificate</a>.</p>
          </div>
        </article>
        <aside class="post-aside" aria-label="Quick facts">{spec(facts, title='Quick facts')}</aside>
      </div>
      <section class="pg-section" aria-label="In numbers"><div class="stat-row"><div><b>40+</b><span>projects built</span></div><div><b>10+</b><span>games published</span></div><div><b>8</b><span>hackathons</span></div><div><b>150+</b><span>developers in IDC</span></div></div></section>
      <section class="pg-section" aria-labelledby="skills-h"><h2 class="block-label" id="skills-h">What I work with</h2><div class="skill-groups">{groups}</div></section>
      <section class="pg-section" aria-labelledby="photos-h"><h2 class="block-label" id="photos-h">Out in the field</h2><div class="photo-strip">{strip}</div></section>
      <section class="pg-section" aria-labelledby="insp-h"><h2 class="block-label" id="insp-h">People who inspire me</h2>{inspired_html()}</section>
      {faq(faqs, 'About me, answered')}
      <section class="pg-section" aria-labelledby="read-h"><h2 class="block-label" id="read-h">More about how I work</h2><div class="card-grid">{cards}</div></section>''')


# --------------------------------------------------------------- sitemap + search index
MAIN_PAGES = [
    ('Home', 'index.html', 'Overview, featured work and latest articles', 'hero portfolio unity developer'),
    ('Projects', 'portfolio.html', 'Every game, client project and prototype', 'portfolio work games case studies'),
    ('Services & pricing', 'services.html', 'Unity, multiplayer, XR and web development packages', 'hire cost price rates freelance packages'),
    ('About', 'about.html', 'Background, skills and quick facts', 'bio profile skills education qevaron charusat'),
    ('Achievements', 'Achivemtn.html', 'Hackathons, awards and certificates', 'awards certificates hackathon internships nptel'),
    ('Blog', 'blog.html', 'Tutorials and event write-ups', 'articles tutorials'),
    ('Contact', 'contact.html', 'Start a project or ask a question', 'hire email phone message consultation'),
    ('Résumé (PDF)', chrome.RESUME, 'Experience and skills on one page', 'cv resume download'),
]
EXTRA_PAGES = [('The Pack Unites: overview', 'mb-the-pack-unites/', 'Story and first look at the sequel', ''), ('The Pack Unites: vehicles and world', 'mb-the-pack-unites/learn-more.html', 'Flying vehicles, city maps and weather', '')]
RESOURCES = [('XML sitemap', 'sitemap.xml', 'For search engines'), ('Image sitemap', 'image-sitemap.xml', 'Image index for search engines'), ('RSS feed', 'feed.xml', 'Follow new articles'), ('robots.txt', 'robots.txt', 'Crawler rules'), ('llms.txt', 'llms.txt', 'Short site summary for AI assistants'), ('llms-full.txt', 'llms-full.txt', 'Full site summary for AI assistants')]


def render_sitemap():
    grid = lambda rows: '<div class="map-grid">' + ''.join(f'<a href="{u}"{chrome._ext(u)}><strong>{t}</strong><span>{d}</span></a>' for t, u, d in rows) + '</div>'
    sec = lambda i, title, rows, first=False: f'<section class="{"" if first else "pg-section"}" aria-labelledby="s{i}"><h2 class="block-label" id="s{i}">{title}</h2>{grid(rows)}</section>'
    newest = sorted(POSTS, key=lambda s: POSTS[s]['date'], reverse=True)
    body = [sec(1, 'Main pages', [(esc(t), u, d) for t, u, d, _ in MAIN_PAGES], True),
            sec(2, 'Projects', [(w[0], w[1], w[3]) for w in WORK if w[1] in CASE_ORDER] + [(t, u, d) for t, u, d, _ in EXTRA_PAGES]),
            sec(3, 'Play and use live', [(n, u, note) for n, u, note in chrome.PLAY_LINKS]),
            sec(4, 'Blog topics', [(esc(v['name']), f'blog/topics/{k}.html', esc(v['intro'])) for k, v in TOPICS.items()]),
            sec(5, 'Articles', [(esc(build.EXTRACTED[s]['title']), f'blog/{s}.html', esc(POSTS[s]['description'])) for s in newest]),
            sec(6, 'Find me elsewhere', [(n, u, '') for n, u, _ in chrome.SOCIAL]),
            sec(7, 'Feeds and site files', RESOURCES)]
    page('sitemap-page.html', 'Website Sitemap | Dharmik Gohil', 'Browse the website sitemap for Dharmik Gohil’s portfolio, projects, services, and game development articles.', f'''      {crumbs('Sitemap')}
      <header class="hub-hero"><h1 class="post-title">Every page</h1><p class="post-deck">Looking for something specific? It is on this page, or press <strong>Search</strong> at the top.</p></header>
      {"".join(body)}''')


def write_search_index():
    plain = lambda s: re.sub(r'&amp;', '&', s)
    out = [{'t': t, 'u': u, 'c': 'Page', 'd': d, 'k': k, **({'top': 1} if t not in ('Home', 'Blog') else {})} for t, u, d, k in MAIN_PAGES]
    out += [{'t': plain(w[0]), 'u': w[1], 'c': 'Project', 'd': w[3], 'k': f'{w[4]} {w[5]} {w[6]}'} for w in WORK]
    out += [{'t': t, 'u': u, 'c': 'Project', 'd': d} for t, u, d, _ in EXTRA_PAGES]
    out += [{'t': n, 'u': u, 'c': 'Live', 'd': f'Open on {note}', 'k': 'play download demo'} for n, u, note in chrome.PLAY_LINKS]
    out += [{'t': v['name'], 'u': f'blog/topics/{k}.html', 'c': 'Topic', 'd': v['intro']} for k, v in TOPICS.items()]
    out += [{'t': build.EXTRACTED[s]['title'], 'u': f'blog/{s}.html', 'c': 'Article', 'd': p['description'], 'k': ' '.join(p['tags'])} for s, p in POSTS.items()]
    out += [{'t': 'Sitemap', 'u': 'sitemap-page.html', 'c': 'Page', 'd': 'A list of every page'}]
    with open(os.path.join(ROOT, 'assets', 'site-index.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))


# --------------------------------------------------------------- protected access
def render_protected():
    """Re-skin only: the page's own access script is carried over from the existing file."""
    raw = open(os.path.join(ROOT, 'protected-access.html'), encoding='utf-8').read()
    script = next(m.group(0) for m in re.finditer(r'<script>.*?</script>', raw, re.S) if 'accessForm' in m.group(0))
    script = script.replace("? '👁️' : '🙈'", "? 'Show' : 'Hide'")
    page('protected-access.html', 'Protected Access | Dharmik Gohil', 'Private area.', f'''      {crumbs('Protected access')}
      <div class="lock-card">
        <h1 class="post-title">Private files</h1>
        <p>This area is for project partners. Enter the password you were given, or <a href="contact.html">ask for access</a>.</p>
        <form id="accessForm">
          <label for="password">Password</label>
          <div class="lock-row"><input type="password" id="password" name="password" autocomplete="current-password" required><button type="button" id="togglePassword">Show</button></div>
          <button type="submit" class="cta-btn is-main">Open files</button>
          <p id="errorMessage" class="lock-note" role="alert" style="display:none">That password is not right. Access will pause for 15 minutes.</p>
          <p id="successMessage" class="lock-note" role="status" style="display:none">Access granted. Opening your file.</p>
        </form>
        <div id="lockoutMessage" class="lock-note" role="alert" style="display:none">Too many attempts. Try again in <strong id="lockoutTimer">15:00</strong>.</div>
      </div>
  {script}''', noindex=True)


def main():
    render_games()
    render_ludo()
    render_logo()
    render_mb()
    render_portfolio()
    render_about()
    render_sitemap()
    render_protected()
    write_search_index()
    print(f'site pages built: {len(GAMES)} games + 8 pages, {len(WORK)} portfolio cards, search index')


if __name__ == '__main__':
    main()
