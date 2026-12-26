"""Maintain static search, AEO, and GEO metadata. Run: python tools/seo.py [--check]. No dependencies."""
import html
import json
import re
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://dharmikgohil.xyz'
NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
LD = re.compile(r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>.*?</script>', re.S | re.I)

PERSON = {
    '@type': 'Person',
    '@id': SITE + '/#person',
    'name': 'Dharmik Gohil',
    'alternateName': ['dharmikgohil', 'gohil dharmik', 'Dharmik Gohil Unity Developer'],
    'url': SITE + '/about.html',
    'jobTitle': 'Unity Game Developer, Multiplayer & XR Engineer',
    'description': (
        'Unity game developer, multiplayer networking engineer, and XR/full-stack developer based in '
        'Surat, Gujarat, India. Builds Unity 2D/3D games, Photon PUN/Fusion multiplayer systems, '
        'OpenXR/AR Foundation apps, and MERN web applications for clients worldwide.'
    ),
    'image': SITE + '/assets/img/dharmik-profile-photo-2026.jpg',
    'email': 'mailto:dharmikgohil.work@gmail.com',
    'telephone': '+91-9624105887',
    'address': {
        '@type': 'PostalAddress',
        'streetAddress': '7, Dharmanandan Bungalows, Katargam',
        'addressLocality': 'Surat',
        'addressRegion': 'Gujarat',
        'postalCode': '395004',
        'addressCountry': 'IN',
    },
    'alumniOf': {
        '@type': 'CollegeOrUniversity',
        'name': 'CHARUSAT University (DEPSTAR College)',
        'sameAs': 'https://www.charusat.ac.in/',
    },
    'worksFor': {
        '@type': 'Organization',
        'name': 'Qevaron Technology',
        'url': 'https://www.qevaron.com/',
    },
    'knowsAbout': [
        'Unity 6',
        'Unity 3D Game Development',
        'Unity 2D Game Development',
        'C# Game Programming',
        'Photon PUN',
        'Photon Fusion',
        'Multiplayer Networking',
        'WebSockets',
        'Unity XR Interaction Toolkit',
        'OpenXR',
        'AR Foundation',
        'Meta Quest SDK',
        'Mobile Game Optimization',
        'Universal Render Pipeline (URP)',
        'Game UI/UX Design (Figma)',
        'React.js',
        'Node.js',
        'MongoDB',
        'WebGL / HTML5 Games',
    ],
    'award': [
        'IIT Bombay Techfest 2025 Winner',
        'Code Raider Clash 1st Rank',
        'Hack-A-Vation Winner',
        'CHARUSAT Expo 3.0 Featured Project (Mavericks Battlegrounds)',
        'Global Game Jam 2026 Participant',
    ],
    'sameAs': [
        'https://github.com/DharmikGohil013',
        'https://www.linkedin.com/in/dharmikgohil086/',
        'https://x.com/Dharmik086',
        'https://dharmikgohil.itch.io/',
        'https://play.google.com/store/apps/details?id=com.dharmikgohilfun.crossout',
    ],
}

PROFESSIONAL_SERVICE = {
    '@type': 'ProfessionalService',
    '@id': SITE + '/#service',
    'name': 'Dharmik Gohil — Unity Game, Multiplayer & XR Development Studio',
    'url': SITE + '/services.html',
    'image': SITE + '/assets/img/dharmik-profile-photo-2026.jpg',
    'description': (
        'Freelance and contract Unity 2D/3D game development, Photon multiplayer engineering, '
        'AR/VR/XR applications, mobile game UI/UX in Figma, and MERN full-stack development from Surat, India for remote clients worldwide.'
    ),
    'provider': {'@id': PERSON['@id']},
    'telephone': '+91-9624105887',
    'email': 'dharmikgohil.work@gmail.com',
    'priceRange': '₹25,000 - ₹5,00,000+ ($300 - $10,000+ USD)',
    'address': PERSON['address'],
    'geo': {'@type': 'GeoCoordinates', 'latitude': 21.1702, 'longitude': 72.8311},
    'areaServed': [
        {'@type': 'City', 'name': 'Surat'},
        {'@type': 'State', 'name': 'Gujarat'},
        {'@type': 'Country', 'name': 'India'},
        {'@type': 'Country', 'name': 'United States'},
        {'@type': 'Country', 'name': 'United Kingdom'},
        {'@type': 'Country', 'name': 'Canada'},
        {'@type': 'Country', 'name': 'Australia'},
        {'@type': 'Country', 'name': 'United Arab Emirates'},
        {'@type': 'Country', 'name': 'Singapore'},
        {'@type': 'Country', 'name': 'Germany'},
        {'@type': 'Place', 'name': 'Worldwide'},
    ],
    'availableLanguage': ['English', 'Hindi', 'Gujarati'],
}

SERVICE_OFFERS = {
    '@type': 'OfferCatalog',
    'name': 'Game, XR & Web Development Services',
    'itemListElement': [
        {
            '@type': 'Offer',
            'itemOffered': {
                '@type': 'Service',
                'name': 'Unity 2D & 3D Mobile / PC Game Development',
                'description': 'Full-cycle Unity C# gameplay architecture, mobile performance optimization (60 FPS, URP, object pooling), and store-ready Android/iOS/PC/WebGL builds.',
            },
            'priceSpecification': {'@type': 'PriceSpecification', 'priceCurrency': 'INR', 'minPrice': 25000},
        },
        {
            '@type': 'Offer',
            'itemOffered': {
                '@type': 'Service',
                'name': 'Multiplayer Game Engineering (Photon PUN, Fusion & WebSockets)',
                'description': 'Real-time multiplayer lobbies, matchmaking, authoritative state sync, interpolation, and low-latency netcode for shooters, battle arenas, and card/board games.',
            },
            'priceSpecification': {'@type': 'PriceSpecification', 'priceCurrency': 'INR', 'minPrice': 150000},
        },
        {
            '@type': 'Offer',
            'itemOffered': {
                '@type': 'Service',
                'name': 'AR, VR & Spatial XR Development (OpenXR & AR Foundation)',
                'description': 'Immersive virtual reality simulations, Meta Quest experiences, and mobile AR applications built with Unity XR Interaction Toolkit.',
            },
            'priceSpecification': {'@type': 'PriceSpecification', 'priceCurrency': 'INR', 'minPrice': 40000},
        },
        {
            '@type': 'Offer',
            'itemOffered': {
                '@type': 'Service',
                'name': 'Mobile Game UI/UX Architecture in Figma',
                'description': 'Interactive game prototypes, 4-player board layouts, HUD systems, and Unity-ready component handoff.',
            },
        },
        {
            '@type': 'Offer',
            'itemOffered': {
                '@type': 'Service',
                'name': 'Full-Stack Web & Real-Time Game Portals (MERN Stack)',
                'description': 'React, Node.js, Express, MongoDB, and WebSocket platforms with player telemetry and responsive UI.',
            },
        },
    ],
}

GAME_META = {
    'game1.html': {
        'name': 'Floppy Ball',
        'genre': ['Arcade', '2D Physics', 'Endless Runner'],
        'platform': ['Android', 'Mobile', 'PC', 'WebGL'],
        'os': 'Android, Windows, Web Browser',
        'image': SITE + '/assets/img/masonry-portfolio/dharmik-gohil-floppy-ball-mobile-game.png',
        'image_alt': 'Floppy Ball Unity 2D mobile arcade physics game by Dharmik Gohil',
        'play_url': 'https://dharmik086.itch.io/floppy-bird-860',
        'repo_url': 'https://github.com/DharmikGohil013/Floppy-Bird-Game',
        'datePublished': '2024-03-01',
    },
    'game2.html': {
        'name': 'Simple Car Game',
        'genre': ['Arcade Racing', 'Driving Prototype', '3D Simulation'],
        'platform': ['PC', 'Windows', 'Unity'],
        'os': 'Windows, macOS',
        'image': SITE + '/assets/img/masonry-portfolio/dharmik-gohil-unity-game-development-project.png',
        'image_alt': 'Simple Car Game Unity 3D driving prototype by Dharmik Gohil',
        'datePublished': '2024-06-01',
    },
    'game3.html': {
        'name': 'MiniMario',
        'genre': ['2D Platformer', 'Retro Arcade', 'Adventure'],
        'platform': ['PC', 'Mobile', 'WebGL'],
        'os': 'Windows, Android, Web Browser',
        'image': SITE + '/assets/img/masonry-portfolio/dharmik-gohil-mario-clone-game-project.png',
        'image_alt': 'MiniMario Unity 2D platformer game built at IIT Bombay workshop',
        'play_url': 'https://dharmikgohil.itch.io/minimario',
        'datePublished': '2024-12-17',
    },
    'game4.html': {
        'name': 'Mavericks Battlegrounds',
        'genre': ['Multiplayer FPS', 'Battle Arena', 'Tactical Shooter'],
        'platform': ['PC', 'Windows'],
        'os': 'Windows',
        'image': SITE + '/assets/img/portfolio/mavericks-battleground-thumbnail.jpg',
        'image_alt': 'Mavericks Battlegrounds Unity 6 Photon PUN multiplayer gameplay screenshot',
        'play_url': 'https://dharmikgohil.itch.io/mavericks-battlegrounds-the-war-zone',
        'datePublished': '2025-06-12',
    },
    'game5.html': {
        'name': 'Animal Hunting Game',
        'genre': ['3D Simulation', 'Action', 'Wildlife Hunting'],
        'platform': ['PC', 'Windows'],
        'os': 'Windows, macOS',
        'image': SITE + '/assets/img/masonry-portfolio/dharmik-gohil-animal-kill-game-project.png',
        'image_alt': 'Animal Hunting Game Unity 3D simulation by Dharmik Gohil',
        'datePublished': '2024-06-15',
    },
    'game6.html': {
        'name': 'Hook Shot',
        'genre': ['Puzzle', 'Timing', 'Mobile Arcade'],
        'platform': ['Android', 'macOS'],
        'os': 'Android, macOS',
        'image': SITE + '/assets/img/portfolio/hookshot-cover.webp',
        'image_alt': 'Hook Shot mobile puzzle game by Dharmik Gohil',
        'play_url': 'https://dharmikgohil.itch.io/hook-shot',
        'datePublished': '2025-02-01',
    },
    'game7.html': {
        'name': 'Bloom Loop',
        'genre': ['Puzzle', 'Colour Matching', 'Casual'],
        'platform': ['Android'],
        'os': 'Android',
        'image': SITE + '/assets/img/portfolio/bloom-loop-cover.webp',
        'image_alt': 'Bloom Loop garden puzzle game for Android by Dharmik Gohil',
        'play_url': 'https://dharmikgohil.itch.io/bloom-loop',
    },
    'game8.html': {
        'name': 'Candy Crown',
        'genre': ['Match-3', 'Puzzle', 'Casual'],
        'platform': ['Mobile'],
        'os': 'Android',
        'image': SITE + '/assets/img/portfolio/candy-crown-cover.webp',
        'image_alt': 'Candy Crown match-3 puzzle game by Dharmik Gohil',
    },
    'game9.html': {
        'name': 'Ludo Boom King',
        'genre': ['Board Game', 'Multiplayer', 'Casual'],
        'platform': ['Android'],
        'os': 'Android',
        'image': SITE + '/assets/img/portfolio/ludo-boom-king-cover.webp',
        'image_alt': 'Ludo Boom King mobile multiplayer Ludo game by Dharmik Gohil',
        'play_url': 'https://play.google.com/store/apps/details?id=com.hewncraftstudio.ludoboomking',
    },
    'mb-the-pack-unites.html': {
        'name': 'Mavericks Battleground 2.0: The Pack Unites',
        'genre': ['Tactical Shooter', '5v5 Multiplayer', 'Sci-Fi Battle Arena'],
        'platform': ['PC', 'Windows', 'macOS', 'Linux'],
        'os': 'Windows, macOS, Linux',
        'image': SITE + '/assets/img/mb-pack-unites.jpg',
        'image_alt': 'Mavericks Battleground 2.0 The Pack Unites key art by Dharmik Gohil',
    },
    'mb-the-pack-unites/index.html': {
        'name': 'Mavericks Battleground 2.0: The Pack Unites',
        'genre': ['Tactical Shooter', '5v5 Multiplayer', 'Sci-Fi Battle Arena'],
        'platform': ['PC', 'Windows', 'macOS', 'Linux'],
        'os': 'Windows, macOS, Linux',
        'image': SITE + '/mb-the-pack-unites/assets/images/intro-banner.jpg',
        'image_alt': 'The Pack Unites futuristic 5v5 tactical game banner',
    },
    'mb-the-pack-unites/learn-more.html': {
        'name': 'Mavericks Battleground 2.0: The Pack Unites — Features & Gameplay',
        'genre': ['Tactical Shooter', '5v5 Multiplayer', 'Aerial Combat'],
        'platform': ['PC', 'Windows', 'macOS', 'Linux'],
        'os': 'Windows, macOS, Linux',
        'image': SITE + '/mb-the-pack-unites/assets/images/flying-car-1.jpg',
        'image_alt': 'Aerial combat vehicles in Mavericks Battleground 2.0 The Pack Unites',
    },
}

PAGE_IMAGES = {
    'ludo-game-ui.html': (
        SITE + '/assets/img/portfolio/ludo-game-ui-cover.webp',
        'Ludo Game UI mobile board game interface design in Figma by Dharmik Gohil',
    ),
    'portfolio.html': (
        SITE + '/assets/img/portfolio/mavericks-battleground-thumbnail.jpg',
        'Unity games, multiplayer FPS, and XR portfolio by Dharmik Gohil',
    ),
    'about.html': (
        SITE + '/assets/img/dharmik-profile-photo-2026.jpg',
        'Dharmik Gohil, Unity game developer and XR engineer in Surat, India',
    ),
    'services.html': (
        SITE + '/assets/img/dharmik-profile-photo-2026.jpg',
        'Unity game, multiplayer, and XR development services by Dharmik Gohil',
    ),
    'logo.html': (
        SITE + '/assets/img/portfolio/ludo-game-ui-cover.webp',
        'Game UI and brand design showcase by Dharmik Gohil',
    ),
}

UTILITY = [
    'loader-test.html',
    'premium-loader-template.html',
    'dome-gallery-demo.html',
    'dome-gallery-diagnostic.html',
    'META-TAGS-TEMPLATES.html',
    'schema-markup-complete.html',
    'protected-access.html',
]

OBSOLETE_META_NAMES = {
    'description', 'robots', 'googlebot', 'bingbot', 'keywords', 'revisit-after',
    'abstract', 'summary', 'classification', 'distribution', 'coverage', 'target',
    'subject', 'url', 'identifier-url', 'category', 'language', 'rating',
    'pinterest:image', 'pinterest:description', 'pinterest-rich-pin',
    'creator', 'publisher', 'designer', 'owner', 'institution', 'college',
    'university', 'profession', 'specialization', 'expertise', 'topic',
    'people', 'person', 'audience', 'country', 'geography', 'target_country',
    'dc.coverage', 'dc.language', 'dc.publisher', 'dc.creator', 'dc.format',
    'dc.type', 'keywords:multilingual', 'linkedin:owner',
}


class Page(HTMLParser):
    def __init__(self, raw):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.feed(raw)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def find(self, tag, **attrs):
        return [a for t, a in self.tags if t == tag and all(a.get(k) == v for k, v in attrs.items())]


def read(p):
    return p.read_text(encoding='utf-8')


def write(p, text):
    if not p.exists() or read(p) != text:
        p.write_text(text, encoding='utf-8', newline='\n')


def pages():
    for loc in ET.parse(ROOT / 'sitemap.xml').findall('s:url/s:loc', NS):
        rel = urlparse(loc.text).path.lstrip('/') or 'index.html'
        if rel.endswith('/'):
            rel += 'index.html'
        yield loc.text, ROOT / rel


def extract_faqs(raw):
    """Extract visible Q&As from .faq <details> or .profile-answers sections for 1:1 FAQPage JSON-LD."""
    faqs = []
    # Pattern 1: <details><summary>Q</summary><div class="answer">...</div></details>
    for sec in re.findall(r'<section\b[^>]*class=["\'][^"\']*\bfaq\b[^"\']*["\'][^>]*>.*?</section>', raw, re.S | re.I):
        for q, a in re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>\s*<div\b[^>]*class=["\'][^"\']*\banswer\b[^"\']*["\'][^>]*>(.*?)</div>\s*</details>', sec, re.S | re.I):
            qt = html.unescape(re.sub(r'<[^>]+>', ' ', q)).strip()
            at = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', a))).strip()
            if qt and at:
                faqs.append((qt, at))
    # Pattern 2: <section class="profile-answers ..."><h3>Q</h3><p>A</p></section>
    for sec in re.findall(r'<section\b[^>]*class=["\'][^"\']*\bprofile-answers\b[^"\']*["\'][^>]*>.*?</section>', raw, re.S | re.I):
        for q, a in re.findall(r'<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>', sec, re.S | re.I):
            qt = html.unescape(re.sub(r'<[^>]+>', ' ', q)).strip()
            at = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', a))).strip()
            if qt and at:
                faqs.append((qt, at))
    return faqs


def build_breadcrumbs(rel, title):
    if rel == 'index.html':
        return None
    trail = [('Home', SITE + '/')]
    if rel in GAME_META or rel in ('ludo-game-ui.html', 'logo.html'):
        trail.append(('Portfolio', SITE + '/portfolio.html'))
        if rel.startswith('mb-the-pack-unites/'):
            trail.append(('The Pack Unites', SITE + '/mb-the-pack-unites/'))
    if rel == 'mb-the-pack-unites/index.html':
        label = 'The Pack Unites'
        trail = [('Home', SITE + '/'), ('Portfolio', SITE + '/portfolio.html'), (label, SITE + '/mb-the-pack-unites/')]
    else:
        label = title.split('|')[0].strip()
        trail.append((label, SITE + '/' + rel))
    return {
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u}
            for i, (n, u) in enumerate(trail)
        ],
    }


def build_graph(rel, url, title, desc, raw):
    kind = (
        'ProfilePage' if url.endswith('/about.html')
        else 'ContactPage' if url.endswith('/contact.html')
        else 'CollectionPage' if url.endswith(('/portfolio.html', '/Achivemtn.html', '/logo.html'))
        else 'WebPage'
    )
    graph = [
        PERSON,
        {
            '@type': 'WebSite',
            '@id': SITE + '/#website',
            'url': SITE + '/',
            'name': 'Dharmik Gohil',
            'inLanguage': 'en',
            'publisher': {'@id': PERSON['@id']},
        },
        {
            '@type': kind,
            '@id': url + '#webpage',
            'url': url,
            'name': title,
            'description': desc,
            'inLanguage': 'en',
            'isPartOf': {'@id': SITE + '/#website'},
            'about': {'@id': PERSON['@id']},
        },
    ]
    if kind == 'ProfilePage':
        graph[-1]['mainEntity'] = {'@id': PERSON['@id']}

    if rel in ('index.html', 'services.html', 'contact.html'):
        svc = dict(PROFESSIONAL_SERVICE)
        if rel == 'services.html':
            svc['hasOfferCatalog'] = SERVICE_OFFERS
            graph[-1]['mainEntity'] = {'@id': PROFESSIONAL_SERVICE['@id']}
        graph.append(svc)

    if rel == 'portfolio.html':
        items = []
        for idx, grel in enumerate(['game4.html', 'game9.html', 'game7.html', 'game8.html', 'ludo-game-ui.html', 'game6.html', 'game3.html', 'game1.html', 'game2.html', 'game5.html', 'mb-the-pack-unites.html'], 1):
            gname = GAME_META[grel]['name'] if grel in GAME_META else 'Ludo Game UI'
            items.append({'@type': 'ListItem', 'position': idx, 'url': SITE + '/' + grel, 'name': gname})
        graph[-1]['mainEntity'] = {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': items}

    if rel in GAME_META:
        gm = GAME_META[rel]
        game_entity = {
            '@type': ['SoftwareApplication', 'VideoGame'],
            '@id': url + '#game',
            'name': gm['name'],
            'url': url,
            'description': desc,
            'image': gm['image'],
            'applicationCategory': 'GameApplication',
            'operatingSystem': gm['os'],
            'gamePlatform': gm['platform'],
            'genre': gm['genre'],
            'author': {'@id': PERSON['@id']},
            'publisher': {'@id': PERSON['@id']},
        }
        if 'datePublished' in gm:
            game_entity['datePublished'] = gm['datePublished']
        if 'play_url' in gm:                       # only released, downloadable games get an offer
            game_entity['offers'] = {
                '@type': 'Offer',
                'price': '0',
                'priceCurrency': 'USD',
                'availability': 'https://schema.org/InStock',
                'url': gm['play_url'],
            }
        graph[-1]['mainEntity'] = {'@id': url + '#game'}
        graph.append(game_entity)
    elif rel == 'ludo-game-ui.html':
        ui_entity = {
            '@type': 'CreativeWork',
            '@id': url + '#work',
            'name': 'Ludo Game UI — Mobile Multiplayer Board Design System',
            'url': url,
            'description': desc,
            'image': PAGE_IMAGES[rel][0],
            'creator': {'@id': PERSON['@id']},
            'keywords': 'Ludo Game UI, Figma Game UI Design, Mobile Game UI/UX, Board Game Design System',
        }
        graph[-1]['mainEntity'] = {'@id': url + '#work'}
        graph.append(ui_entity)

    crumbs = build_breadcrumbs(rel, title)
    if crumbs:
        graph.append(crumbs)

    faqs = extract_faqs(raw)
    if faqs:
        graph.append({
            '@type': 'FAQPage',
            '@id': url + '#faq',
            'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                for q, a in faqs
            ],
        })
    return graph


def normalize(raw, url, rel):
    page = Page(raw)
    title = html.unescape(re.search(r'<title>(.*?)</title>', raw, re.S).group(1)).strip()
    desc_tags = page.find('meta', name='description')
    desc = desc_tags[0]['content'] if desc_tags else ''

    def tag_filter(m):
        parsed = Page(m.group()).tags
        if not parsed:
            return m.group()
        tag = parsed[0]
        a = tag[1]
        name = a.get('name', a.get('property', '')).lower()
        itemprop = a.get('itemprop', '').lower()
        rel_val = a.get('rel', '').lower()
        remove = (
            (tag[0] == 'link' and ('hreflang' in a or rel_val in ('canonical', 'image_src')))
            or (
                tag[0] == 'meta'
                and (
                    name.startswith(('og:', 'twitter:', 'geo.', 'icbm', 'image:', 'profile:'))
                    or name in OBSOLETE_META_NAMES
                    or name == 'image'
                    or itemprop in ('image', 'thumbnailurl')
                )
            )
        )
        return '' if remove else m.group()

    raw = re.sub(r'<(?:meta|link)\b[^>]*>', tag_filter, raw, flags=re.I)

    # Keep only editorial article ItemList (motion:ld-journal); rebuild all other JSON-LD cleanly.
    def ld_filter(m):
        try:
            data = json.loads(re.sub(r'^.*?>|</script>\s*$', '', m.group(), flags=re.S))
        except ValueError:
            return ''
        return m.group() if data.get('@type') == 'ItemList' else ''

    raw = LD.sub(ld_filter, raw)

    if rel in GAME_META:
        image = GAME_META[rel]['image']
        image_alt = GAME_META[rel]['image_alt']
    elif rel in PAGE_IMAGES:
        image, image_alt = PAGE_IMAGES[rel]
    else:
        image = PERSON['image']
        image_alt = 'Dharmik Gohil, Unity game, multiplayer, and XR developer'

    graph = build_graph(rel, url, title, desc, raw)
    metadata = '\n'.join([
        f'<meta name="description" content="{html.escape(desc, quote=True)}">',
        f'<link rel="canonical" href="{url}">',
        '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">',
        '<meta property="og:type" content="website">',
        '<meta property="og:locale" content="en_US">',
        '<meta property="og:site_name" content="Dharmik Gohil">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:title" content="{html.escape(title, quote=True)}">',
        f'<meta property="og:description" content="{html.escape(desc, quote=True)}">',
        f'<meta property="og:image" content="{image}">',
        f'<meta property="og:image:alt" content="{html.escape(image_alt, quote=True)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:site" content="@Dharmik086">',
        '<meta name="twitter:creator" content="@Dharmik086">',
        f'<meta name="twitter:title" content="{html.escape(title, quote=True)}">',
        f'<meta name="twitter:description" content="{html.escape(desc, quote=True)}">',
        f'<meta name="twitter:image" content="{image}">',
        f'<meta name="twitter:image:alt" content="{html.escape(image_alt, quote=True)}">',
        '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>',
    ])
    raw = raw.replace('</head>', metadata + '\n</head>', 1)
    raw = re.sub(
        r'<!--(?:(?!-->).)*(?:SEO|Schema|STRUCTURED DATA|HREFLANG|Language Alternates|GLOBAL GEOGRAPHIC|MULTILINGUAL|Canonical URL|Open Graph|Twitter|Educational Institution|Professional Tags|LinkedIn Meta|Pinterest Rich)(?:(?!-->).)*-->',
        '',
        raw,
        flags=re.S | re.I,
    )
    return re.sub(r'\n[ \t]*\n(?:[ \t]*\n)+', '\n\n', raw)


ROBOTS_TXT = (
    '# Allow search engines and AI search/answer crawlers to index and cite public pages.\n'
    'User-agent: OAI-SearchBot\n'
    'Allow: /\n\n'
    'User-agent: ChatGPT-User\n'
    'Allow: /\n\n'
    'User-agent: PerplexityBot\n'
    'Allow: /\n\n'
    'User-agent: Claude-SearchBot\n'
    'Allow: /\n\n'
    'User-agent: Claude-User\n'
    'Allow: /\n\n'
    'User-agent: ClaudeBot\n'
    'Allow: /\n\n'
    'User-agent: GPTBot\n'
    'Allow: /\n\n'
    'User-agent: Google-Extended\n'
    'Allow: /\n\n'
    'User-agent: Applebot-Extended\n'
    'Allow: /\n\n'
    'User-agent: *\n'
    'Allow: /\n'
    'Disallow: /forms/\n'
    'Disallow: /tools/\n'
    'Disallow: /*.py$\n'
    'Disallow: /*.md$\n'
    'Disallow: /protected-access.html\n\n'
    'Sitemap: ' + SITE + '/sitemap.xml\n'
)


def setup():
    for url, p in pages():
        rel = p.relative_to(ROOT).as_posix()
        if rel == 'blog.html' or rel.startswith('blog/'):
            continue
        if p.exists():
            write(p, normalize(read(p), url, rel))
    for name in UTILITY:
        p = ROOT / name
        if not p.exists():
            continue
        raw = re.sub(r'<meta\b[^>]*name=["\'](?:robots|googlebot|bingbot)["\'][^>]*>', '', read(p), flags=re.I)
        write(p, raw.replace('</head>', '<meta name="robots" content="noindex, follow">\n</head>', 1))
    write(ROOT / 'robots.txt', ROBOTS_TXT)


def check():
    errors = []
    titles = set()
    count = 0
    for url, p in pages():
        count += 1
        if not p.exists():
            errors.append(f'{url}: missing file')
            continue
        raw = read(p)
        page = Page(raw)
        for name, found in [('canonical', page.find('link', rel='canonical')), ('description', page.find('meta', name='description'))]:
            if len(found) != 1:
                errors.append(f'{p.name}: expected one {name}, found {len(found)}')
        canonical = page.find('link', rel='canonical')
        if canonical and canonical[0].get('href') != url:
            errors.append(f'{p.name}: sitemap/canonical mismatch ({canonical[0].get("href")} != {url})')
        if any('noindex' in m.get('content', '') for m in page.find('meta', name='robots')):
            errors.append(f'{p.name}: noindex URL in sitemap')
        if len(page.find('h1')) != 1:
            errors.append(f'{p.name}: expected one h1 (found {len(page.find("h1"))})')
        if any('hreflang' in a and (a['hreflang'] not in ('en', 'x-default') or a.get('href') != url) for _, a in page.tags):
            errors.append(f'{p.name}: untranslated alternate URL')
        title = re.findall(r'<title>(.*?)</title>', raw, re.S)
        if len(title) != 1 or title[0] in titles:
            errors.append(f'{p.name}: missing or duplicate title')
        titles.update(title)
        for m in LD.finditer(raw):
            try:
                json.loads(re.sub(r'^.*?>|</script>\s*$', '', m.group(), flags=re.S))
            except ValueError:
                errors.append(f'{p.name}: invalid JSON-LD')
        for a in page.find('meta', property='og:image'):
            image = urlparse(a.get('content', ''))
            if image.netloc == urlparse(SITE).netloc and not (ROOT / unquote(image.path.lstrip('/'))).is_file():
                errors.append(f'{p.name}: missing social image ({image.path})')
    robots = read(ROOT / 'robots.txt')
    if 'Disallow: /assets/' in robots:
        errors.append('robots.txt blocks rendering assets')
    for required in ('llms.txt', 'llms-full.txt', 'image-sitemap.xml'):
        if not (ROOT / required).is_file():
            errors.append(f'missing {required}')
    print(f'Checked {count} sitemap pages: {len(errors)} SEO errors')
    for error in errors:
        print(' - ' + error)
    return bool(errors)


if __name__ == '__main__':
    if '--check' not in sys.argv:
        setup()
    sys.exit(check())
