# Site build pipeline

**Every page is generated.** Do not edit the `.html` files by hand; your changes will be overwritten the next time the build runs. Edit the sources below, then run `python tools/blog/make.py`.

| To change | Edit |
| --- | --- |
| Header, menus, mobile menu, search box, footer (all pages) | `chrome.py` |
| Home, Services, Achievements, Contact | `main_pages.py` (achievement data: `achievements.json`) |
| Projects, About, game pages, Ludo UI, logos, The Pack Unites, sitemap page, protected page | `site_pages.py` (game facts and screenshots: `projects.json`) |
| Articles, topic hubs, blog index | `posts/<slug>.html`, `content.py`, `build.py` |
| Look and layout / behaviour | `assets/css/site.css` / `assets/js/site.js` (bump `VERSION` in `chrome.py`) |

## Write or edit an article

1. Article body (HTML fragment, `<h2>` for sections, no `<h1>`): `tools/blog/posts/<slug>.html`
2. SEO + editorial metadata (title, description, date, topic, tags, takeaways, FAQs, related posts, contextual links): `tools/blog/content.py`
3. Rebuild everything: `python tools/blog/make.py`

`make.py` runs, in order:

| Script | What it does |
| --- | --- |
| `build.py` | Posts, topic hubs, blog index, the blog section of `llms.txt`, `feed.xml` |
| `site_pages.py` | Project, about and utility pages, plus the search index `assets/site-index.json` |
| `main_pages.py` | Home, Services, Achievements, Contact |
| `patch_theme.py` | Injects the theme block so light/dark mode is set before first paint |
| `optimise.py` | Makes WebP sizes in `assets/img/opt/` and writes `srcset`, `width`, `height`, `loading` on every image |
| `sitemaps.py` | `sitemap.xml` and `image-sitemap.xml`, read from the finished pages |
| `../seo.py` | Titles, canonical, social tags and JSON-LD |
| `audit.py` | Broken links/assets, duplicate ids, alt text, h1 count, JSON-LD, one shared header and footer per page |

Re-running is safe. `patch_index.py`, `patch_pages.py` and `patch_misc.py` belong to the old pipeline and are no longer used; do not run them.

## Add a new article

Add `posts/<slug>.html`, add an entry to `POSTS` and list the slug under a topic in `TOPICS` (both in `content.py`), add `"<slug>": {"title": ..., "cover": ..., "cover_alt": ...}` to `extracted.json`, then run `make.py`.

## Notes

* `extract.py` was a one-time migration from the legacy pages; it reads them from the pre-migration commit and should not be re-run.
* Missing images referenced by an article are dropped at build time with a `[warn]` line, so the page never ships broken-image icons.
* Motion is progressive: everything is gated behind `html.motion-ok`, which is only set when the visitor has not requested reduced motion.
* Theme: colours are tokens in `index.css` (`:root` = light, `:root[data-theme="dark"]` = dark). Use `var(--ink)`, `var(--paper)`, `var(--crimson)`, `var(--muted)`, `var(--surface)` or `rgb(var(--ink-rgb) / .08)` for tints; never raw hex, or dark mode breaks.
