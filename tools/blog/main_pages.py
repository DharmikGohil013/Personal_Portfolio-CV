#!/usr/bin/env python3
"""Generate the home, services, achievements and contact pages.

Shares its layout and helpers with site_pages.py. Achievements live in achievements.json;
everything else is written below. Run through tools/blog/make.py.
"""
import json
import os

import build
import chrome
from chrome import esc
from content import POSTS, SITE, TOPICS
from site_pages import WORK, buttons, crumbs, faq, img, inspired_html, page, spec, work_card

ACHIEVEMENTS = json.load(open(os.path.join(build.HERE, 'achievements.json'), encoding='utf-8'))

PACKAGES = [  # name, text, stack, price, timeline, image, anchor
    ('Unity 2D and 3D games', 'Hyper-casual, arcade and platform games for mobile and PC, tuned for 60 FPS, with ads and in-app purchases if you need them.', 'Unity 6, C#, URP', 'From ₹25,000 ($300+)', '4 to 8 weeks', 'assets/img/portfolio/bloom-loop-screens.webp', 'games'),
    ('Real-time multiplayer', 'Lobbies, matchmaking and smooth state sync, from friend rooms to authoritative servers.', 'Photon PUN2, Fusion, WebSockets', 'From ₹1,50,000 ($1,800+)', '8 to 16 weeks', 'assets/img/mavericks-gameplay-9.png', 'multiplayer'),
    ('AR, VR and XR', 'Architectural VR tours, Meta Quest hand tracking and mobile AR apps.', 'XR Interaction Toolkit, OpenXR, AR Foundation', 'From ₹40,000 ($500+)', '6 to 12 weeks', 'assets/img/portfolio/vr-architectural-tour-poster.webp', 'xr'),
    ('Mobile game UI/UX', 'Interactive prototypes and thumb-friendly HUDs, delivered as Unity-ready slices.', 'Figma, Dev Mode, Unity Canvas', 'Custom quote', '2 to 4 weeks', 'assets/img/portfolio/ludo-game-ui-cover.webp', 'ui'),
    ('Web apps and browser games', 'Real-time card and board games, dashboards and APIs that run in any browser.', 'React 19, Node.js, MongoDB', 'Custom quote', '4 to 10 weeks', 'assets/img/blog/lowxena/cover.jpg', 'web'),
]
GH = 'https://github.com/DharmikGohil013'
TOOLS = [
    ('Engines and platforms', [('Unity 2D', 'Physics, UI Canvas, sprite animation', GH + '/Unity-2D-Projects', 'assets/img/Unity.webp'), ('Unity 3D', 'Controllers, light baking, optimisation', GH + '/Unity-3D-Projects', 'assets/img/Unity.webp'), ('Unity AR / VR', 'XR Interaction Toolkit, spatial tracking', GH + '/Unity-ARVR-Projects', 'assets/img/Unity.webp')]),
    ('Backend and data', [('Node.js', 'Express, REST APIs, secure routing', GH + '/NodeJS-Projects', 'assets/img/node.png'), ('C# backend', 'ASP.NET APIs and data models', GH + '/CSharp-Projects', 'assets/img/c-logo-icon-18.png'), ('MySQL', 'Relational queries and schema design', GH, 'assets/img/Mysql_logo.png'), ('MongoDB', 'Document models, indexes, Mongoose', GH, 'assets/img/mongodb.svg')]),
    ('Languages', [('C++', 'Object-oriented systems, data structures', GH + '/CPP-Projects', 'assets/img/C++_logo.png'), ('C', 'Memory, algorithms', GH + '/C-All-Functiona-Methods', 'assets/img/C_Programming_Language.svg.png'), ('Java and Swing', 'Desktop apps with local databases', GH + '/Java-Swing-Projects', 'assets/img/226777.png'), ('JavaScript', 'DOM, async APIs, functional code', GH + '/JavaScript-Projects', 'assets/img/js.png'), ('Python', 'Data pipelines and scripts', GH + '/Python-Projects', 'assets/img/Python-logo-notext.svg.png'), ('HTML and CSS', 'Responsive, semantic layouts', GH + '/HTML-CSS-Projects', 'assets/img/hc.jpg')]),
]
STEPS = [
    ('Discover', 'Scope the platform, the audience and the one mechanic that has to feel great.', ['Scope', 'Platform', 'Core loop']),
    ('Prototype', 'A playable greybox early, so decisions are made on feel instead of slides.', ['Greybox', 'Playtest', 'Iterate']),
    ('Build', 'Unity and C# or the web stack, networked and profiled on real devices.', ['Unity', 'Web', 'Netcode']),
    ('Ship', 'Store builds or web deploys, then monitoring and fixes after launch.', ['Release', 'Monitor', 'Support']),
]
JOBS = [
    ('2026 to now', 'Jr. Game Developer', '<a href="https://www.qevaron.com/">Qevaron Technology</a>, Vadodara', 'Core 2D and 3D mechanics, rendering performance and production-ready builds in Unity and C#.'),
    ('June 2026 to now', 'Unity Game Developer', '<a href="https://evodart.studio/">evoDart Studio</a>', 'Hyper-casual mobile games: core systems, visual assets and physics.'),
    ('From May 2025', 'Game Developer Intern', 'Ahura Technosoft LLP', 'Real-time 3D modules and game mechanics, on site with senior designers and developers.'),
    ('Feb to Mar 2025', 'UI/UX Design Intern', 'TechnoHacks EduTech', 'Layouts, user journeys and interface templates for interactive platforms.'),
    ('Jan to Mar 2025', 'Project Intern', 'Agniva.com Space Community', 'Space technology visualisers and AI-driven data interfaces.'),
    ('2023 to 2027', 'B.Tech, Information Technology', '<a href="https://www.charusat.ac.in/">CHARUSAT University</a> (DEPSTAR)', 'Software architecture, data structures and algorithms.'),
    ('May to Aug 2023', 'Certificate in Game Design &amp; Development', '<a href="https://www.cdmi.in/">Creative Institute (CDMI)</a>', 'Level layout, asset pipelines and graphics basics.'),
]
STUDIES = [('arena-concept', 'A lone sci-fi character enters a monumental arena beneath a crimson sun', 'Arena at the edge'), ('spatial-ar-concept', 'An augmented reality view layers a floating spatial globe over a city plaza', 'The city, reimagined'), ('architectural-vr-concept', 'A visitor explores a dramatic modernist gallery in virtual reality', 'A space to explore'),
           ('puzzle-world-concept', 'A geometric puzzle world of impossible platforms, arches and a bright sphere', 'Gravity, in pieces'), ('multiplayer-network-concept', 'Floating game worlds connected by a glowing multiplayer network', 'Worlds in sync'), ('game-dev-studio-concept', "A game developer's desk with a controller and a glowing wireframe landscape on screen", 'Built from a blank screen')]


def sec_head(i, title, text='', link=None):
    more = f'<a href="{link[1]}">{link[0]} &rarr;</a>' if link else ''
    return f'<div class="sec-head"><div><h2 id="{i}">{title}</h2>{f"<p>{text}</p>" if text else ""}</div>{more}</div>'


def related(title, slugs):
    return f'<section class="pg-section" aria-labelledby="read-h"><h2 class="block-label" id="read-h">{title}</h2><div class="card-grid">{"".join(build.card_html(s, "") for s in slugs)}</div></section>'


def contact_form():
    return '''<form id="contactForm" class="form-card" data-contact-form>
            <div><label for="name">Your name</label><input type="text" id="name" name="name" autocomplete="name" required></div>
            <div><label for="email">Email address</label><input type="email" id="email" name="email" autocomplete="email" required></div>
            <div><label for="message">What are you building?</label><textarea id="message" name="message" rows="6" aria-describedby="message-hint" required></textarea><p id="message-hint">Platform, rough timeline and budget help me reply with a real answer.</p></div>
            <button type="submit" class="cta-btn is-main">Send message</button>
            <p class="form-status" role="status" aria-live="polite"></p>
          </form>'''


def pipeline():
    return '<ol class="pipeline">' + ''.join(f'<li><h3>{t}</h3><p>{d}</p><div class="tools">{"".join(f"<span>{x}</span>" for x in xs)}</div></li>' for t, d, xs in STEPS) + '</ol>'


def package_cards(full=True):
    out = []
    for name, text, stack, price, time, image, anchor in PACKAGES:
        out.append(f'<article class="pack" id="{anchor}">{img(image, name)}<div><h3>{name}</h3><p>{text}</p>'
                   f'<dl><div><dt>Price</dt><dd>{price}</dd></div><div><dt>Timeline</dt><dd>{time}</dd></div>{f"<div><dt>Built with</dt><dd>{esc(stack)}</dd></div>" if full else ""}</dl></div></article>')
    return f'<div class="packs">{"".join(out)}</div>'


# --------------------------------------------------------------- home
def orbit():
    chip = lambda t, h=None, i=None: (f'<a class="orbit-chip" href="{h}">' if h else '<span class="orbit-chip">') + (f'<i class="bi {i}"></i>' if i else '') + t + ('</a>' if h else '</span>')
    ring = lambda cls, off, chips: f'<div class="orbit-ring {cls}">' + ''.join(f'<div class="orbit-node" style="--a:{off + k * 360 // len(chips)}deg">{c}</div>' for k, c in enumerate(chips)) + '</div>'
    r3 = ring('r3', 20, [chip('React', 'blog/react-vs-nextjs-which-to-choose.html', 'bi-code-slash'), chip('Node.js'), chip('MongoDB'), chip('Git &amp; GitHub', 'blog/git-github-essential-commands.html'), chip('ERPNext')])
    r2 = ring('r2', 45, [chip('C#', None, 'bi-braces'), chip('Photon PUN', 'blog/multiplayer-games-photon-unity.html'), chip('AR Foundation', 'blog/getting-started-unity-xr.html'), chip('WebSockets', 'blog/lowxena-game-development-insights.html')])
    r1 = ring('r1', 90, [chip('Unity', 'blog/topics/unity-game-development.html', 'bi-controller'), chip('XR', 'blog/topics/xr-vr-ar-development.html', 'bi-badge-vr'), chip('Multiplayer', 'blog/topics/multiplayer-game-development.html', 'bi-people-fill')])
    links = ''.join(f'<li><a href="{h}"><i class="bi {i}"></i><span>{t}</span><i class="bi bi-arrow-right"></i></a></li>' for t, h, i in [
        ('Unity game development', 'blog/topics/unity-game-development.html', 'bi-controller'), ('AR, VR &amp; XR development', 'blog/topics/xr-vr-ar-development.html', 'bi-badge-vr'),
        ('Multiplayer &amp; networking', 'blog/topics/multiplayer-game-development.html', 'bi-people-fill'), ('Services &amp; pricing', 'services.html', 'bi-briefcase')])
    return f'''<div class="orbit-grid">
        <div class="orbit-copy"><p>Games and web products share a spine: real-time state, fast feedback and strict performance budgets. I work from the engine out to the network layer and up to the web stack.</p><p>Tap a node to read how I use it on real projects.</p><ul>{links}</ul></div>
        <figure class="orbit" aria-label="Diagram of the technologies I use, around a core of XR, games and web"><span class="orbit-pulse"></span><span class="orbit-pulse"></span><span class="orbit-pulse"></span>{r3}{r2}{r1}<div class="orbit-core"><span>XR<br>GAMES<br>WEB</span></div></figure>
      </div>'''


def render_home():
    words = ['Unity 6', 'C#', 'Photon PUN', 'AR Foundation', 'XR Toolkit', 'Meta Quest', 'React', 'Node.js', 'MongoDB', 'WebSockets', 'Figma']
    lis = ''.join(f'<li{" class=alt" if i % 3 == 2 else ""}>{w}</li>' for i, w in enumerate(words))
    by = {w[0]: w for w in WORK}
    featured = work_card(by['Mavericks Battlegrounds'], wide=True) + ''.join(work_card(by[n]) for n in ['Ludo Boom King', 'Bloom Loop', 'LowXena', 'Hook Shot', 'Facade', 'Candy Crown'])
    clients = ''.join(work_card(by[n]) for n in ['Gain Live', 'Ludo Game UI'])
    studies = ''.join(f'<figure class="visual-study">{img(f"assets/img/visual-studies/{f}.png", a)}<figcaption><span class="visual-study-title">{t}</span></figcaption></figure>' for f, a, t in STUDIES)
    jobs = ''.join(f'<li><span class="when">{w}</span><div><h3>{r}</h3><p class="where">{chrome_links(p)}</p><p>{d}</p></div></li>' for w, r, p, d in JOBS)
    newest = sorted(POSTS, key=lambda s: POSTS[s]['date'], reverse=True)[:4]
    topics = ''.join(f'<li><a href="blog/topics/{k}.html"><i class="bi {v["icon"]}"></i> {v["short"]}</a></li>' for k, v in TOPICS.items())
    faqs = [('Who is Dharmik Gohil?', 'Dharmik Gohil is a freelance Unity game developer in Surat, Gujarat, India. He builds Android games, multiplayer systems and AR/VR experiences.'),
            ('What Unity game, XR, and web development services do you offer?', 'Unity 2D and 3D games for mobile and PC, real-time multiplayer with Photon PUN, Photon Fusion and WebSockets, AR/VR apps with AR Foundation, OpenXR and Meta Quest, game UI/UX design in Figma, and full-stack React, Node.js and MongoDB platforms.'),
            ('How much does it cost to hire a Unity game developer in India?', 'Projects start from ₹25,000 ($300+ USD) for simple 2D mobile games (4–8 weeks), ₹40,000 ($500+ USD) for AR/VR/XR (6–12 weeks), and ₹1,50,000 ($1,800+ USD) for real-time Photon multiplayer 3D games (8–16 weeks).'),
            ('Where can I play your games?', 'Mavericks Battlegrounds, Bloom Loop, Hook Shot, MiniMario, Just Divide and Facade are on itch.io, Ludo Boom King is on Google Play, and LowXena runs in the browser. The projects page links to all of them.'),
            ('Do you work with international clients and remote game studios?', 'Yes. Based in India (IST / UTC+5:30), Dharmik works remotely with clients worldwide, including Gain Live in Bangladesh, with milestone billing in INR, USD, EUR, GBP or AED.'),
            ('How can we start a game, XR, or web project?', 'Send your target platforms, core mechanics, timeline and budget range through the contact form or to dharmikgohil.work@gmail.com. You get a free consultation and a reply within 24 hours.')]
    page('index.html', 'Unity Game Developer & Freelancer - Dharmik Gohil', 'Dharmik Gohil is a freelance Unity game developer based in Surat, India. Hire him for C# gameplay, Android games, Photon multiplayer, and AR/VR development.', f'''      <header class="case-hero about-hero home-hero">
        <div>
          <p class="status is-live">Available for work</p>
          <h1><span>Dharmik Gohil, Unity game developer in India</span> Games and XR worlds they can&rsquo;t ignore</h1>
          <p class="post-deck">I design and ship Unity games, online multiplayer and AR / VR experiences for studios and founders worldwide.</p>
          {buttons([['Hire me', 'contact.html'], ['See my work', 'portfolio.html'], ['R&eacute;sum&eacute;', chrome.RESUME]])}
        </div>
        <figure class="post-cover">{img('assets/img/dharmik-profile-photo-2026.jpg', 'Dharmik Gohil at his desk', eager=True)}</figure>
      </header>
      <div class="ticker" role="marquee" aria-label="Technologies I work with"><div class="ticker-track"><ul>{lis}</ul><ul aria-hidden="true">{lis}</ul></div></div>
      <section class="pg-section" id="portfolio" aria-labelledby="work-h">{sec_head('work-h', 'Featured work', 'Play them, or read how they were made.', (f'All {len(WORK)} projects', 'portfolio.html'))}<div class="work-grid">{featured}</div></section>
      <section class="pg-section" id="clients" aria-labelledby="clients-h">{sec_head('clients-h', 'Client work', '', ('Start yours', 'contact.html'))}<div class="work-grid is-pair">{clients}</div></section>
      <section class="pg-section" id="services" aria-labelledby="services-h">{sec_head('services-h', 'What I can build for you', '', ('Services and pricing', 'services.html'))}{package_cards(False)}</section>
      <section class="pg-section" id="stack-orbit" aria-labelledby="orbit-h">{sec_head('orbit-h', 'The stack, in orbit')}{orbit()}</section>
      <section class="pg-section" id="about" aria-labelledby="about-h">{sec_head('about-h', 'About me', '', ('Full story', 'about.html'))}
        <div class="stat-row"><div><b>40+</b><span>projects built</span></div><div><b>10+</b><span>games published</span></div><div><b>8</b><span>hackathons</span></div><div><b>150+</b><span>developers in IDC, the community I co-founded</span></div></div>
        <ol class="timeline" id="resume">{jobs}</ol></section>
      <section class="pg-section" id="process" aria-labelledby="process-h">{sec_head('process-h', 'How a build ships', 'From brief to launch in four moves.')}{pipeline()}</section>
      <section class="pg-section" id="visual-studies" aria-labelledby="studies-h">{sec_head('studies-h', 'Visual studies', 'Concept images for games, spatial computing and creative technology.')}<div class="visual-studies-grid">{studies}</div></section>
      <section class="pg-section" id="journal" aria-labelledby="journal-h">{sec_head('journal-h', 'Field notes', '', (f'All {len(POSTS)} articles', 'blog.html'))}<ul class="topic-nav" aria-label="Blog topics">{topics}</ul><div class="card-grid">{"".join(build.card_html(s, '') for s in newest)}</div></section>
      <section class="pg-section" id="inspired" aria-labelledby="insp-h">{sec_head('insp-h', 'People who inspire me')}{inspired_html(3)}</section>
      <section class="pg-section" id="contact" aria-labelledby="contact-h">{sec_head('contact-h', 'Tell me about your project', '', ('More ways to reach me', 'contact.html'))}{contact_form()}</section>
      {faq(faqs, 'Quick answers')}''')
    # the home page loads ads only once it is usable
    p = os.path.join(build.ROOT, 'index.html')
    s = open(p, encoding='utf-8').read()
    s = s.replace('  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4658801537271443" crossorigin="anonymous"></script>\n', '')
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Latest articles by Dharmik Gohil', 'url': SITE + '/blog.html',
          'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': build.post_url(x), 'name': build.EXTRACTED[x]['title']} for i, x in enumerate(newest)]}
    s = s.replace('</head>', '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>\n</head>', 1)
    s = s.replace('</body>', '  <script src="assets/js/deferred-ads.js" defer></script>\n</body>')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


def chrome_links(fragment):
    return fragment.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')


# --------------------------------------------------------------- services
def render_services():
    faqs = [('How much does it cost to hire Dharmik Gohil for a Unity game?', 'Simple 2D mobile games start from ₹25,000 ($300+ USD) and take 4–8 weeks. AR/VR/XR experiences start from ₹40,000 ($500+ USD) over 6–12 weeks, while multiplayer 3D games with Photon PUN/Fusion start from ₹1,50,000 ($1,800+ USD) over 8–16 weeks depending on scope.'),
            ('Which multiplayer frameworks do you support for Unity and web games?', 'For Unity projects, I build real-time lobbies, matchmaking, and state synchronization using Photon PUN2, Photon Fusion, and Netcode for GameObjects. For browser multiplayer games like LowXena, I engineer authoritative Node.js and WebSocket servers paired with React.'),
            ('Do you optimize Unity games for low-end Android phones and 60 FPS targets?', 'Yes. Every mobile build is profiled on real Android devices using the Unity Profiler and Memory Profiler, applying object pooling, sprite atlases, URP shader optimization, and texture compression to hold stable 60 FPS frame budgets.'),
            ('Do clients receive full source code and IP ownership?', 'Yes. Upon milestone completion, clients receive clean Git repositories, full Unity C# or MERN source code, Figma design files, and 100% intellectual property rights.'),
            ('Can international clients in the US, UK, UAE, Europe, or Singapore hire you remotely?', 'Yes. Operating from Surat, Gujarat, India (IST / UTC+5:30), I collaborate smoothly with global teams via GitHub, Slack, and weekly milestone playable builds, with billing in USD, EUR, GBP, AED, or INR.')]
    tools = ''.join(f'<div><h3>{n}</h3><ul class="tool-list">{"".join(f"""<li><a href="{h}" target="_blank" rel="noopener">{img(i, "")}<span><strong>{esc(t)}</strong>{esc(d)}</span></a></li>""" for t, d, h, i in xs)}</ul></div>' for n, xs in TOOLS)
    by = {w[0]: w for w in WORK}
    page('services.html', 'Unity Game Development Services & Pricing | Dharmik Gohil', 'Hire Dharmik Gohil for Unity 2D/3D games, Photon multiplayer systems, OpenXR/AR Foundation experiences, Figma game UI/UX, or MERN web projects.', f'''      {crumbs('Services & pricing')}
      <header class="hub-hero"><h1 class="post-title">Services &amp; pricing</h1><p class="post-deck">Pick the closest match. Prices are starting points, and the first consultation is free.</p>{buttons([['Get a free estimate', 'contact.html'], ['See past work', 'portfolio.html']])}</header>
      <section id="services-catalog" aria-label="Service packages">{package_cards()}<p class="pg-lead" style="margin:1.5rem 0 0">Billing in INR, USD, EUR, GBP, AED, CAD, AUD or SGD.</p></section>
      <section class="pg-section" aria-labelledby="how-h"><h2 class="block-label" id="how-h">How we work together</h2>{pipeline()}</section>
      <section class="pg-section" aria-labelledby="proof-h"><h2 class="block-label" id="proof-h">Recent proof</h2><div class="work-grid">{"".join(work_card(by[n]) for n in ['Mavericks Battlegrounds', 'Ludo Boom King', 'Ludo Game UI'])}</div></section>
      <section class="pg-section" aria-labelledby="tools-h"><h2 class="block-label" id="tools-h">Tools and code samples</h2><div class="skill-groups">{tools}</div></section>
      {faq(faqs, 'Before you hire me')}
      {related('Guides behind the services', ['getting-started-unity-xr', 'multiplayer-games-photon-unity', 'mobile-game-optimization', 'react-vs-nextjs-which-to-choose'])}''', og='assets/img/portfolio/mavericks-battleground-thumbnail.jpg')


# --------------------------------------------------------------- achievements
GROUP_NAMES = [('award', 'Awards and certificates'), ('learning', 'Courses'), ('community', 'Community events'), ('hackathon', 'Hackathons and workshops'), ('gamejam', 'Game jams'), ('campus', 'Campus life')]
REAL_PHOTOS = {  # event photos instead of generic organiser logos
    'Game Dev Workshop IIT Bombay 2k24': 'assets/img/blog/techfest-main.jpg',
    'Hackron – TEKRON 2025': 'assets/img/blog/hackron/team-3.jpg',
    "Odoo x CHARUSAT Hackathon '25": 'assets/img/memories/events/event-odoo-03.JPG',
    'CodeArena 1.0': 'assets/img/memories/events/event-code-arena-01.jpg',
}


def render_achievements():
    cards, chips, total = [], ['<button type="button" value="all" aria-pressed="true">All</button>'], 0
    order = [3, 0, 4, 2, 1, 5]  # strongest evidence first
    for i in order:
        key, label = GROUP_NAMES[i]
        chips.append(f'<button type="button" value="{key}" aria-pressed="false">{label}</button>')
        for a in ACHIEVEMENTS[i]['items']:
            total += 1
            photo = REAL_PHOTOS.get(a['title'])
            links = ''.join(f'<a href="{esc(h)}" target="_blank" rel="noopener">{esc(t)}</a>' for t, h in a['links'])
            tag = a['pill'] if a['pill'].lower() not in a['title'].lower() else a['badge']
            cards.append(f'<article class="post-card cert" data-tags="{key}"><div class="thumb{"" if photo else " is-fit is-logo"}">{img(photo or a["img"], a["alt"])}</div><div class="body"><span class="tag">{esc(tag)}</span><h2>{esc(a["title"])}</h2><p>{esc(a["desc"])}</p><span class="foot">{esc(a["meta"])}</span><div class="cert-links">{links}</div></div></article>')
    page('Achivemtn.html', 'Game Development Awards | Dharmik Gohil', 'Explore Dharmik Gohil’s game development awards, including IIT Bombay Techfest, Global Game Jam, Code Raider Clash, and technical certifications.', f'''      {crumbs('Achievements')}
      <header class="hub-hero"><h1 class="post-title">Achievements</h1><p class="post-deck">Hackathons, game jams, awards and courses. Each one links to its certificate.</p></header>
      <div class="filters" data-filters role="group" aria-label="Filter achievements">{"".join(chips)}<span data-filter-status role="status"></span></div>
      <div class="work-grid">{"".join(cards)}</div>
      {related('Stories behind the achievements', ['iit-bombay-techfest-2024-experience', 'hackron-hackathon-2025-blinkit-experience', 'daiict-hackathon-ai-meeting-monitor', 'charusat-expo-3-mavericks-battlegrounds-showcase'])}''', og='assets/img/blog/hackron/team-3.jpg')


# --------------------------------------------------------------- contact
def render_contact():
    facts = [('Email', '<a href="mailto:dharmikgohil.work@gmail.com">dharmikgohil.work@gmail.com</a>'), ('Phone', '<a href="tel:+919624105887">+91 96241 05887</a>'), ('Location', 'Katargam, Surat, Gujarat, India'), ('Hours', 'IST (UTC+5:30), with overlap for the US, UK, EU, UAE and Singapore'), ('Reply time', 'Within 24 hours')]
    social = [(n, u) for n, u, _ in chrome.SOCIAL] + [('Google Play', 'https://play.google.com/store/apps/dev?id=6416604344960601595')]
    faqs = [('How quickly do you respond to Unity or XR project inquiries?', 'Every request sent through the form or emailed to dharmikgohil.work@gmail.com receives a detailed technical reply within 24 hours.'),
            ('What details should I include when requesting a quote?', 'Share your target platforms (Android, iOS, PC, WebGL, Meta Quest, or Web), core gameplay or product features, multiplayer requirements, target launch window, and indicative budget.'),
            ('What currencies and timezones do you support for remote clients?', 'Projects can be billed in INR, USD, EUR, GBP, AED, CAD, AUD, or SGD, with flexible remote meeting windows across India (IST), Europe (CET/GMT), Middle East (GST), Singapore (SGT), and North America (EST/PST).')]
    page('contact.html', 'Contact Dharmik Gohil | Hire a Unity Game Developer', 'Contact Dharmik Gohil to hire a Unity 6, Photon multiplayer, XR, or MERN developer in Surat, India. Remote worldwide with free 24h consultations.', f'''      {crumbs('Contact')}
      <header class="hub-hero"><h1 class="post-title">Let&rsquo;s talk</h1><p class="post-deck">Tell me what you want to build. The first consultation is free and you get a reply within 24 hours.</p></header>
      <div class="post-grid">
        <div>{contact_form()}</div>
        <aside class="post-aside" aria-label="Contact details">{spec(facts, title='Contact details')}
          <div class="aside-card"><h2>Profiles</h2><ul class="aside-list">{"".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in social)}</ul></div></aside>
      </div>
      <section class="pg-section" aria-labelledby="map-h"><h2 class="block-label" id="map-h">Where I work from</h2><div class="embed is-map"><iframe src="https://www.google.com/maps?q=Katargam,+Surat,+Gujarat,+India&amp;output=embed" title="Map of Katargam, Surat, Gujarat, India" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div></section>
      {faq(faqs, 'Before you write')}
      {related('Read before we talk', ['getting-started-unity-game-development', 'multiplayer-games-photon-unity', 'react-vs-nextjs-which-to-choose', 'game-developer-career-guide'])}''')


def main():
    render_home()
    render_services()
    render_achievements()
    render_contact()
    print('home, services, achievements and contact built')


if __name__ == '__main__':
    main()
