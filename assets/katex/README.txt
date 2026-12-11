# KaTeX 0.16.47 (MIT)

Stylesheet and fonts for formulas that are rendered to static HTML when a post
is written (no KaTeX JavaScript runs on the site). Copied from the `katex`
npm package, version 0.16.47:

- `katex.min.css` is `dist/katex.min.css` with the `.woff` and `.ttf`
  alternatives removed from each `@font-face`, so it references only the
  `.woff2` files kept here;
- `fonts/*.woff2` are `dist/fonts/*.woff2`, unchanged;
- `LICENSE` is the package licence.

A page that contains rendered formulas lists `assets/katex/katex.min.css` in the
`css` field of its entry in `content/blog.json`.
