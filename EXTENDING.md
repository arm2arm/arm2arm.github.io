# cv-page — how to extend the site

Data-driven static site. **Never hand-edit the `*.html` files** — they are
generated. Edit the data files, run the builder, push.

## The one command

```bash
cd /home/hermes/projects/cv-page
python3 build.py --check          # validates: tags, local hrefs/srcs, nested <a>,
                                  # gallery/pubs keys — exits 1 on any issue
python3 build.py                  # regenerate all pages (incl. blog/) + feed, sitemap, robots.txt
```

Then deploy (see `DEPLOY.md`): copy into `existing/` and git push.

## Where content lives

| Content                     | File                              | Format            |
|-----------------------------|-----------------------------------|-------------------|
| Identity, nav, contact, hero, **stats** (citations/h-index) | `content/site.json` | JSON |
| Publications (34)           | `content/pubs.json`               | JSON (ORCID works) |
| Gallery figures + page head | `content/gallery.json`            | JSON |
| Projects (incl. deep-dives) | `build.py` → `PROJECTS`           | Python list (raw-HTML values OK) |
| Software repos              | `build.py` → `SW`                 | Python list |
| Benchmark sections          | `content/pages/bench_sections.html` | raw HTML fragment |
| Home prose                  | `content/pages/home_*.html`       | raw HTML (`{{PUBS}}`/`{{CITES}}`/`{{HINDEX}}`/`{{REPOS}}` auto-filled) |
| Project deep-dives          | `content/pages/<id>_deepdive.html`| raw HTML fragment |
| Blog posts (metadata)       | `content/blog.json`               | JSON |
| Blog post bodies            | `content/blog/<slug>.html`        | raw HTML fragment |
| Theme (4 palettes)          | `style.css` variable blocks       | CSS |

**Escaping convention:** free text from JSON (pub titles/years/DOIs, gallery
alt text) is HTML-escaped by the builder. The `PROJECTS`/`SW` lists and the
raw-HTML fragments are the exception — they may contain markup
(`<b>`, `<span>`, `<a>`), and are inlined verbatim.

## Add a gallery figure

1. Drop the image in `img/` (WebP keeps pages light; name it `something.webp`).
2. Add an entry to `content/gallery.json` → `figures`:
   ```json
   { "src": "img/something.webp", "w": 1200, "h": 800,
     "alt": "what the figure shows",
     "caption": "one-line caption — <a href=\"...\">links</a> allowed (caption is raw HTML)" }
   ```
   `w`/`h` are the NATURAL pixel dimensions (the CLS guard) — `width`/`height`
   are accepted too, but `w`/`h` is the convention.
   Optional: `"group"` puts consecutive figures with the same value under a
   heading in two columns, and `"full"` links the image to a larger version,
   and `"wide": true` lets it span both columns. `"video"` shows an MP4
   with `src` as its still.
3. Rebuild + deploy. The gallery auto-flows: 1 figure = centered, 2–3 per row
   on desktop as it grows; the first figure is `fetchpriority="high"` (LCP),
   the rest lazy. If the page context (currently SHBoost 2024) no longer fits,
   update the `head` field in `gallery.json` (raw HTML).

## Add a project

Append a dict to `PROJECTS` in `build.py`:

```python
dict(num='08', title='New Project', lang='Python · Dask',
     href='https://example.com',
     desc='One or two sentences — HTML allowed (<b>, <span>, <a>).',
     meta='optional one-line stat line',            # optional
     details='newproject_deepdive.html'),            # optional, see below
```

`num` is the visible index. Keep the list in display order.

### Give a project its own descriptive area (deep-dive)

1. Create `content/pages/newproject_deepdive.html` — a self-contained HTML
   fragment. Copy the structure of `drp_deepdive.html` (a `<details>` panel
   with `<h4>` sections, `.ladder`, `.roles`, `.statline`).
2. **The fragment must have balanced tags** — it is inlined verbatim. Wrap it
   in one outer `<div style="padding:0 8px"> … </div>` like the DRP one.
3. Add `details='newproject_deepdive.html'` to the project dict.
4. Rebuild + deploy. The panel renders as a collapsible `<details>` directly
   under that project's row — no JS involved.

## Add a publication

Append to `content/pubs.json`:

```json
{ "title": "…", "year": "2026", "doi": "10.xxxx/yyy" }
```

`doi` is optional (works without one just don't get a DOI link).
"IN PRESS" years sort to the top. Both the publications page and the
home-page "Recent Publications" (top 5) update automatically; the work count
in the home overview and page meta update too.

## Add a blog post

1. Write the body as an HTML fragment in `content/blog/<slug>.html`
   (just `<p>`, `<h2>`, `<strong>`, `<em>` … — no page chrome).
2. Add an entry to `content/blog.json` → `posts` (order doesn't matter;
   posts are sorted newest first):
   ```json
   { "slug": "<slug>", "date": "2026-12-01",
     "title": "…", "subtitle": "…",
     "summary": "one or two sentences for the list, link previews and the feed",
     "tags": ["Artificial Intelligence"] }
   ```
3. Rebuild + deploy. This regenerates `blog/index.html`, `blog/<slug>.html`,
   `blog/feed.xml` (Atom), `sitemap.xml`, and the Blog row on the home page.
   Read time is computed from the word count. **Never rename a published
   slug** — it is the post's URL.

### Posts with formulas, plots and movies

- Formulas are rendered to static HTML before the post is written (KaTeX
  0.16.47 in `assets/katex/`; no script runs on the page). A post that
  contains them lists the stylesheet in its `blog.json` entry:
  `"css": ["assets/katex/katex.min.css"]` — `build.py` links each listed
  stylesheet before `style.css`.
- Read time skips rendered formulas wrapped in `<!--math-->…<!--/math-->`
  and appendices wrapped in `<!--reference-->…<!--/reference-->`.
- Post styles: `.post-fig` (figure or movie with caption), `.fig-grid`,
  `.eq`/`.eq-note`, `.toc`, `.post-list`, `.post-table` and collapsed
  `.detail.atlas` groups.
- The OpenMHD-RS overview post (2 December 2026) is **generated** by
  `_tools/openmhd-overview/` (see its README; Jekyll does not publish
  `_tools/`). Change the generator rather than the 850 kB fragment. Its media
  are in `openmhd-rs/figures/` (WebP plots that mirror the repository paths)
  and `openmhd-rs/movies/` (MP4 movies and posters).

## Hosted static apps (not generated)

`openmhd-rs/knowledge-graph/` is the interactive OpenMHD-RS knowledge graph,
copied from `docs/images/knowledge_graph/` of
[openmhd-rs-](https://github.com/arm2arm/openmhd-rs-) (project 08 links to it).
`build.py` does not touch it. The hosted copy differs from the source only in
its `<head>` (title, description, canonical, Open Graph card `card.jpg`,
favicon, and a pre-paint script that follows the saved site theme), a
breadcrumb back to the site, three outbound links, and intrinsic image sizes.
Refresh it only together with a knowledge-graph refresh in openmhd-rs-, and
update the snapshot date in project 08 and `content/pages/openmhd_deepdive.html`.

## Add a software repo / benchmark section

- Software: append `('Name', 'Lang', 'description — HTML allowed', 'https://…', 'meta or ''')`
  to `SW` in `build.py`.
- Benchmarks: edit `content/pages/bench_sections.html` (raw HTML). Plots:
  1200px-wide WebP q80 in `img/`, with exact `width`/`height` to avoid CLS.

## Adding a whole new page

1. Add a `build_<name>()` function in `build.py` using
   `page(active, title, desc, body, …)` — `active` is the **lowercased nav
   label** from `site.json` (e.g. `"team"`), or `None` for no highlight (404).
   The home page passes `'home'`, which matches the `index.html` href.
2. Add `'<name>.html': build_<name>` to `PAGES`.
3. Add the nav link `["Team", "team.html"]` to `content/site.json` → `nav`.
4. Rebuild + deploy.

## Adding a theme (5th palette)

1. Add one variable block (`[data-accent="x"][data-theme="light|dark"]`,
   9 vars, AA-checked) to `style.css`.
2. Add two entries to `THEME_COLORS` in `build.py` (`chrome` + `fav`) and the
   `x` value to the two `if (a !== …)` guard lines in `THEME_JS_PRE`.
3. Rebuild + deploy.

## Invariants the builder enforces

- Email is only ever in the reversed `data-mail` attribute — never plaintext.
- First gallery figure: no `loading="lazy"`, gets `fetchpriority="high"`.
- All external links: `target="_blank" rel="noopener"`.
- Default theme: `data-theme="dark" data-accent="ocean"` on `<html>` (blue).
- 404 page: no nav highlight + `noindex`.
- Every other page: canonical URL, Open Graph/Twitter card tags; home carries
  Person JSON-LD, posts carry BlogPosting JSON-LD. Pages in `blog/` link
  back with `../` (no `<base>` tag — it breaks the skip link).
- `--check` also verifies blog entries (slug/date/title/summary, body file).
- `--check` verifies: tag balance (14 tags), every local `href`/`src` exists,
  no nested `<a>`, gallery figures have `src`/`alt`/`caption`/`w`/`h`, every
  publication has a title.
