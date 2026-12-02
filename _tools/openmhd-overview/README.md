# OpenMHD-RS overview post generator

Builds `content/blog/openmhd-rs-in-equations-plots-and-movies-02-12-2026.html`
and the media under `openmhd-rs/figures/` and `openmhd-rs/movies/` from a clone
of [openmhd-rs-](https://github.com/arm2arm/openmhd-rs-). Jekyll does not
publish this folder (its name starts with `_`).

| File | Role |
| --- | --- |
| `media.py` | Converts every unique PNG plot at a git ref to WebP (full size and thumbnail) and the movies to H.264 MP4 with poster frames; writes a manifest of sizes. |
| `figures.py` | Alt text, caption and source document for each plot and movie. |
| `post.py` | Writes the post: narrative, equation atlas and collapsed plot atlas. Equations are copied verbatim from the `$$ … $$` blocks of the repository Markdown. Fails unless every equation, plot and movie is used exactly once and every local reference exists. |
| `render_math.js` | Renders the TeX to static KaTeX HTML + MathML (no script on the page); each formula is wrapped in `<!--math-->` so `build.py` leaves it out of the reading time. |

Requirements: Python 3 with Pillow (`media.py` only), ffmpeg/ffprobe, and
Node with `npm install` run in this folder (KaTeX 0.16.47, matching
`assets/katex/`).

```sh
# OPENMHD = clone of openmhd-rs- that contains the ref; c7b21ff has the same tree as d1f5b14
uv run --with pillow python -I media.py "$OPENMHD" c7b21ff ../.. /tmp/manifest.json
python3 -I post.py /tmp/manifest.json ../.. . "$OPENMHD" c7b21ff
cd ../.. && python3 build.py --check && python3 build.py
```

`post.py` pins source links to commit d1f5b14. To describe a newer state, update
`COMMIT`, the numbers in the narrative and the captions in `figures.py`, and
publish it as a new post rather than renaming this one.
