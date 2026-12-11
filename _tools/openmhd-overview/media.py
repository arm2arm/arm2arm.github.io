"""Convert the OpenMHD-RS plots and movies for the arm2arm.github.io overview post.

Usage (Pillow with WebP, ffmpeg and ffprobe on PATH):
    uv run --with pillow python -I media.py OPENMHD_REPO GIT_REF SITE_REPO MANIFEST.json

Reads every unique PNG plot and the six movies at GIT_REF and writes
    SITE_REPO/openmhd-rs/figures/<path>.webp        (at most 1600 px wide; 2400 for very wide plots)
    SITE_REPO/openmhd-rs/figures/<path>.thumb.webp  (at most 720 px wide; 1000 for very wide plots)
    SITE_REPO/openmhd-rs/movies/<name>.mp4 and <name>.poster.webp
<path> mirrors the repository: docs/images/X -> X, docs/galaxy/results/X -> galaxy/X,
tests/reference/X -> reference/X. Transparent pixels are flattened onto white, the
plots' own background. MANIFEST.json records sizes and dimensions for the page builder.
"""
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

repo, ref, site, manifest_path = sys.argv[1], sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
FIG = site / 'openmhd-rs' / 'figures'
MOV = site / 'openmhd-rs' / 'movies'
EVIDENCE = 'tests/reference/m1_final_acceptance/evidence/'


def git_bytes(path):
    return subprocess.run(['git', '-C', repo, 'show', f'{ref}:{path}'], capture_output=True, check=True).stdout


def site_name(path):
    for prefix, repl in (('docs/images/', ''), ('docs/galaxy/results/', 'galaxy/'), ('tests/reference/', 'reference/')):
        if path.startswith(prefix):
            return repl + path[len(prefix):]
    raise ValueError(path)


def flat_rgb(im):
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        rgba = im.convert('RGBA')
        bg = Image.new('RGB', rgba.size, 'white')
        bg.paste(rgba, mask=rgba.getchannel('A'))
        return bg
    return im.convert('RGB')


def save_webp(im, out, max_w, quality=86):
    out.parent.mkdir(parents=True, exist_ok=True)
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    im.save(out, 'WEBP', quality=quality, method=6)
    return im.width, im.height, out.stat().st_size


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                          'stream=width,height:format=duration', '-of', 'json', str(path)],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    return j['streams'][0]['width'], j['streams'][0]['height'], float(j['format']['duration'])


names = subprocess.run(['git', '-C', repo, 'ls-tree', '-r', '--name-only', ref],
                       capture_output=True, text=True, check=True).stdout.split()
seen, figures = {}, {}
for path in names:
    if not path.endswith('.png') or path.startswith(EVIDENCE):
        continue
    blob = git_bytes(path)
    if blob in seen:            # exact byte copies under tests/reference/ are dropped
        figures[path] = {'duplicate_of': seen[blob]}
        continue
    seen[blob] = path
    src = Image.open(io.BytesIO(blob))
    im = flat_rgb(src)
    wide = im.width / im.height >= 3
    stem = FIG / site_name(path)[:-4]
    fw, fh, fb = save_webp(im, stem.with_name(stem.name + '.webp'), 2400 if wide else 1600)
    tw, th, tb = save_webp(im, stem.with_name(stem.name + '.thumb.webp'), 1000 if wide else 720, quality=82)
    figures[path] = {'full': f'openmhd-rs/figures/{site_name(path)[:-4]}.webp', 'w': fw, 'h': fh, 'bytes': fb,
                     'thumb': f'openmhd-rs/figures/{site_name(path)[:-4]}.thumb.webp', 'tw': tw, 'th': th,
                     'thumb_bytes': tb, 'source_px': [src.width, src.height], 'source_bytes': len(blob)}
    print(f'{fb:>8} {tb:>7} {path}', flush=True)

# Movies: (key, repository source, how to encode it, poster source)
MOVIES = [
    ('mesh-motion', 'docs/images/mesh_motion/mesh_motion.gif', 'gif', 'first'),
    ('moving-mesh-3d', 'docs/images/mesh_motion_3d_preview/moving_mesh_3d.gif', 'gif', 'first'),
    ('orszag-tang-refinement', 'docs/images/orszag_tang_mesh/refinement-comparison.mp4', 'line-art',
     'docs/images/orszag_tang_mesh/refinement-preview.jpg'),
    ('merger-particles-density-voronoi', 'docs/images/nbody_merger_100/particles-density-voronoi.mp4', 'reencode',
     'docs/images/nbody_merger_100/particles-density-voronoi.png'),
    ('merger-particles', 'docs/images/nbody_merger_100/merger.mp4', 'copy', 'middle'),
    # Already hosted beside the interactive knowledge graph; only a poster is made here.
    ('knowledge-graph-evolution', 'docs/images/knowledge_graph/knowledge_graph_evolution.mp4', 'hosted', 'last'),
]
movies = {}
MOV.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    for key, path, mode, poster in MOVIES:
        src = Path(tmp) / Path(path).name
        src.write_bytes(git_bytes(path))
        if mode == 'hosted':
            out = site / 'openmhd-rs' / 'knowledge-graph' / Path(path).name
            if out.read_bytes() != src.read_bytes():
                raise SystemExit(f'hosted copy of {path} differs from {ref}')
        else:
            out = MOV / f'{key}.mp4'
            common = ['-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-preset', 'slow']
            if mode == 'gif':
                ffmpeg('-i', str(src), '-vf', 'fps=25,pad=ceil(iw/2)*2:ceil(ih/2)*2:color=white',
                       '-crf', '20', *common, str(out))
            elif mode == 'reencode':
                ffmpeg('-i', str(src), '-vf', "scale='min(1440,iw)':-2:flags=lanczos", '-crf', '27', *common, str(out))
            elif mode == 'line-art':
                # 1,152 thin polygon edges per frame: 24 MB at 1440 px; ~5 MB at 1152 px, still legible.
                ffmpeg('-i', str(src), '-vf', 'scale=1152:-2:flags=lanczos', '-tune', 'animation', '-crf', '33',
                       *common, str(out))
            else:
                ffmpeg('-i', str(src), '-an', '-c', 'copy', '-movflags', '+faststart', str(out))
        w, h, dur = probe(out)
        frame = Path(tmp) / f'{key}.png'
        if poster == 'first':
            ffmpeg('-i', str(out), '-frames:v', '1', str(frame))
        elif poster == 'middle':
            ffmpeg('-ss', f'{dur / 2:.3f}', '-i', str(out), '-frames:v', '1', str(frame))
        elif poster == 'last':
            ffmpeg('-sseof', '-0.2', '-i', str(out), '-frames:v', '1', '-update', '1', str(frame))
        else:
            frame.write_bytes(git_bytes(poster))
        pw, ph, pb = save_webp(flat_rgb(Image.open(frame)), MOV / f'{key}.poster.webp', 1440, quality=84)
        movies[key] = {'src': str(out.relative_to(site)), 'source': path, 'w': w, 'h': h,
                       'duration': round(dur, 2), 'bytes': out.stat().st_size, 'source_bytes': src.stat().st_size,
                       'poster': f'openmhd-rs/movies/{key}.poster.webp', 'poster_bytes': pb}
        print(f'{out.stat().st_size:>9} {key} {w}x{h} {dur:.2f}s (source {src.stat().st_size})', flush=True)

manifest_path.write_text(json.dumps({'ref': ref, 'figures': figures, 'movies': movies}, indent=1))
total = sum(f.get('bytes', 0) + f.get('thumb_bytes', 0) for f in figures.values())
total += sum(m['bytes'] + m['poster_bytes'] for k, m in movies.items() if k != 'knowledge-graph-evolution')
print(f'{sum(1 for f in figures.values() if "full" in f)} figures, {len(movies)} movies, {total / 1e6:.1f} MB written')
