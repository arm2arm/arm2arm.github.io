"""Assemble the OpenMHD-RS overview post for arm2arm.github.io.

Usage:
    python3 -I post.py MANIFEST.json SITE_REPO NODE_DIR OPENMHD_REPO GIT_REF

Writes SITE_REPO/content/blog/<slug>.html. Equations are taken verbatim from the
displayed ($$ ... $$) blocks of the repository's Markdown at GIT_REF and rendered
to static HTML by NODE_DIR/render_math.js (KaTeX). The script fails unless every
displayed equation, every converted plot and every movie is used exactly once
and every local file the page references exists.
"""
import html
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figures import FIGURES, MOVIES  # noqa: E402

manifest_path, SITE, NODE, REPO_DIR, REF = sys.argv[1:6]
M = json.load(open(manifest_path))
SLUG = 'openmhd-rs-in-equations-plots-and-movies-02-12-2026'
COMMIT = 'd1f5b143b88d2319ae89fb449f123b464f847c26'   # merge of PR #72; same tree as GIT_REF
REPO = 'https://github.com/arm2arm/openmhd-rs-'
PIN = REPO + '/blob/' + COMMIT + '/'
POSTER_PLOT = 'docs/images/nbody_merger_100/particles-density-voronoi.png'


def git(*args):
    return subprocess.run(['git', '-C', REPO_DIR, *args], capture_output=True, text=True, check=True).stdout


def gh_anchor(heading):
    """GitHub's heading anchor: link targets and punctuation dropped, spaces become hyphens."""
    s = re.sub(r'\]\([^)]*\)', ']', heading).strip().lower()
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')


# ---------------------------------------------------------------- equations --
BLOCKS = {}          # doc -> [(tex, anchor of the enclosing section)]
for doc in git('ls-tree', '-r', '--name-only', REF).split():
    if not doc.endswith('.md'):
        continue
    text = git('show', '%s:%s' % (REF, doc))
    found = []
    for m in re.finditer(r'\$\$([\s\S]+?)\$\$', text):
        heads = re.findall(r'^(#{1,6}) (.+)$', text[:m.start()], re.M)
        anchor = gh_anchor(heads[-1][1]) if heads and len(heads[-1][0]) > 1 else ''
        found.append((m.group(1).strip(), anchor))
    if found:
        BLOCKS[doc] = found
TOTAL_EQ = sum(len(v) for v in BLOCKS.values())

used_eq, used_fig, used_mov = [], [], []


def esc(s):
    return html.escape(s, quote=True)


def src(doc, anchor=''):
    return PIN + doc + ('#' + anchor if anchor else '')


def E(doc, i, note=''):
    tex, anchor = BLOCKS[doc][i]
    used_eq.append((doc, i))
    n = len(used_eq)
    note = (' ' + note) if note else ''
    return ('<div class="eq" id="eq-%d">$$%s$$<div class="eq-note"><span class="eq-num">(%d)</span>%s '
            '<span class="eq-src"><a href="%s">%s</a></span></div></div>'
            % (n, tex, n, note, src(doc, anchor), doc.rsplit('/', 1)[-1]))


SIZES_ONE = '(min-width: 760px) 640px, calc(100vw - 40px)'
SIZES_GRID = '(min-width: 760px) 308px, (min-width: 600px) calc(50vw - 32px), calc(100vw - 40px)'


def F(path, grid=False):
    m = M['figures'][path]
    alt, cap, doc, anchor = FIGURES[path]
    used_fig.append(path)
    full, thumb = '../' + m['full'], '../' + m['thumb']
    return ('<figure class="post-fig"><a class="fig-link" href="%s"><img src="%s" srcset="%s %dw, %s %dw" '
            'sizes="%s" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"></a>'
            '<figcaption>%s <a href="%s">Source</a></figcaption></figure>'
            % (full, thumb, thumb, m['tw'], full, m['w'], SIZES_GRID if grid else SIZES_ONE,
               m['tw'], m['th'], esc(alt), cap, src(doc, anchor)))


def V(key):
    m = M['movies'][key]
    alt, cap, doc, loop = MOVIES[key]
    used_mov.append(key)
    if m['source'] == 'docs/images/nbody_merger_100/particles-density-voronoi.mp4':
        used_fig.append(POSTER_PLOT)          # the repository's still is this movie's poster
    return ('<figure class="post-fig post-movie"><video controls playsinline muted%s preload="none" poster="../%s" '
            'width="%d" height="%d" aria-label="%s"><source src="../%s" type="video/mp4">'
            '<a href="../%s">Download the movie (MP4)</a></video>'
            '<figcaption>%s <span class="nw">%.0f s</span> · <a href="../%s">MP4, %.1f MB</a> · '
            '<a href="%s">Source</a></figcaption></figure>'
            % (' loop' if loop else '', m['poster'], m['w'], m['h'], esc(alt), m['src'], m['src'],
               cap, m['duration'], m['src'], m['bytes'] / 1e6, src(doc)))


def P(s):
    return '<p>' + s + '</p>'


def UL(*items):
    return '<ul class="post-list">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'


def TABLE(head, rows):
    return ('<table class="bench-table post-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
            % (''.join('<th>%s</th>' % c for c in head),
               ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)))


def GROUP(title, sub, paths):
    return ('<details class="detail atlas"><summary><span class="dmark">▸</span><span class="dtitle">%s</span>'
            '<span class="dsub">%s · %d plots</span></summary><div class="dbody"><div class="fig-grid">%s</div>'
            '</div></details>' % (title, sub, len(paths), ''.join(F(p, grid=True) for p in paths)))


def L(doc, text, anchor=''):
    return '<a href="%s">%s</a>' % (src(doc, anchor), text)


OV = 'docs/OVERVIEW.md'
RD = 'README.md'
C = 'docs/images/m1_completion/'
CAND = ('<code>bulk-frame-heun-quadratic-v1 --projection-screening 1 --riemann hlld-pressure '
        '--potential-limiter smooth-extrema</code>')

# -------------------------------------------------------------- narrative --
out = []
add = out.append

add(P('<em>The equations, plots and movies of OpenMHD-RS, an independent Rust implementation of '
      'magnetohydrodynamics on moving Voronoi meshes, gathered on one page: from Alfvén waves on a 2.5D '
      'mesh to moving 3D cells and a collisionless galaxy merger.</em>'))
add(P('Magnetic fields thread the gas of galaxies. Simulating them means solving the equations of '
      'magnetohydrodynamics (MHD) without letting the numerical field acquire a divergence that nature '
      'forbids. Springel, Mayer &amp; Pakmor (2026, <a href="https://arxiv.org/abs/2609.35989">arXiv:2609.35989</a>) '
      'describe a way to do this on a moving Voronoi mesh: the code evolves a vector potential \\(\\mathbf A\\) '
      'and takes the magnetic field \\(\\mathbf B\\) as its curl. OpenMHD-RS implements that method '
      'independently in Rust, parallelised with MPI and Rayon. It is not a fork of AREPO and claims no '
      'numerical equivalence with it.'))
add(P('In the continuum the curl of a potential has no divergence. On a discrete, irregular and moving '
      'mesh, how small the measured divergence stays depends on the operators, and many of the plots below '
      'measure exactly that. The project advances by gates. Every case, grid, threshold and acceptance rule '
      'is registered before the runs, each case runs as its own workflow on a REANA cluster, and the inputs, '
      'outputs and independent reviews are archived in the repository.'))
add(P('This post collects all %d displayed equations of the project documentation, all 117 plots in the '
      'repository and six movies, as of commit <a href="%s/commit/%s">d1f5b14</a> (1 December 2026). The '
      'first nine sections tell the story with 22 equations, 23 plots and the movies. The '
      '<a href="#equation-atlas">equation atlas</a> and the <a href="#plot-atlas">plot atlas</a> at the end '
      'hold the remaining 36 equations and 93 plots. Every caption links to the document that reports the '
      'measurement, and every plot opens at full size when clicked.' % (TOTAL_EQ, REPO, COMMIT)))

TOC = [('status', 'Where the project stands'), ('method', 'The method'),
       ('m1', 'M1: the 2.5D reference solver'), ('m2a', 'M2a: static 3D Voronoi geometry'),
       ('m2b', 'M2b: static 3D operators'), ('m2c', 'M2c: MHD on moving 3D meshes'),
       ('m3', 'M3: MPI ranks and Rayon threads'), ('m4', 'M4: refinement and gravity'),
       ('literature', 'The literature behind the code'), ('equation-atlas', 'Equation atlas'),
       ('plot-atlas', 'Plot atlas')]
add('<div class="toc"><div class="toc-title">Contents</div><ol>%s</ol></div>'
    % ''.join('<li><a href="#%s">%s</a></li>' % t for t in TOC))
H2 = dict(TOC)


def h2(key):
    return '<h2 id="%s">%s</h2>' % (key, H2[key])


# 1 -------------------------------------------------------------------------
add(h2('status'))
add(P('Each milestone opens only after the previous gates pass, and each acceptance is scoped to what was '
      'measured. On 1 December 2026 the record reads:'))
STATUS = [
    ('M0 · accepted', 'Paper-to-code specification, reference data and acceptance thresholds.'),
    ('M1 · accepted', 'Periodic fixed or rigidly translating 2.5D MHD in one process, for the named iterative '
                      'profile: 214 fresh cases passed 58 registered checks.'),
    ('M2a · accepted', 'Static bounded and periodic 3D Voronoi geometry.'),
    ('M2b · accepted', 'Static 3D spatial operators, including the quadratic curl, under revision 2.'),
    ('M2c · in progress', 'Coupled MHD on moving 3D meshes. Translating and stationary magnetic helices '
                          'converge at spatial orders 2.57 and 3.04 on deforming meshes, and kinematic field '
                          'transport received a scoped qualification on 1 December. Coupled evolution through '
                          'face topology changes and the 3D blast and vortex benchmarks remain open.'),
    ('M3 · in progress', 'MPI ranks and Rayon threads. All 21 measured problem families match serial output '
                         'on one, two and four ranks, and checkpoints resume on a different rank count.'),
    ('M4 · in progress', 'Refinement, local time steps and gravity. Direct collisionless gravity and a '
                         'mesh-refinement visualisation exist; coupled adaptive MHD and local stepping remain '
                         'open.'),
    ('M5 · open', 'Validation and release report. Scoped milestone reports exist; the full release remains '
                  'open.'),
]
add('<ul class="roles status">%s</ul>' % ''.join(
    '<li><span class="rk">%s</span><span class="rv">%s</span></li>' % s for s in STATUS))

# 2 -------------------------------------------------------------------------
add(h2('method'))
add(P('The repository restates the paper\'s equations in an %s that cites the paper\'s equation and page for '
      'every formula and labels each one as stated in the paper, derived, an engineering choice or left '
      'unspecified. In brief:' % L('docs/PAPER_IMPLEMENTATION_SPEC.md', 'M0 specification')))
add('<h3>Ideal MHD with a vector potential</h3>')
add(P('The gas obeys ideal MHD in Lorentz–Heaviside units (\\(\\mu_0=1\\)), with an ideal gas of adiabatic '
      'index \\(\\gamma\\):'))
add(E(OV, 0))
add(P('The magnetic field is a fixed periodic mean field plus the curl of the potential. The potential and a '
      'cleaning scalar \\(\\phi\\) are carried with the mesh velocity \\(\\mathbf w\\):'))
add(E(OV, 1))
add(E(OV, 2))
add(E(OV, 3))
add(UL('\\(\\mathbf u\\) is a smooth auxiliary velocity that sets the gauge \\(\\psi=\\mathbf u\\cdot\\mathbf A\\), '
       'and \\(\\mathsf H_{ab}=\\partial_b u_a\\);',
       '\\(\\phi\\) damps \\(\\nabla\\cdot\\mathbf A\\) with \\(\\alpha=1\\) and \\(\\beta=0.15\\), and '
       '\\(\\mathbf J=\\nabla\\times\\mathbf B\\);',
       'the resistivity \\(\\eta\\) is zero in every run.'))
add(P('The repository README writes the same system in Eulerian form, with the mean field as '
      '\\(\\overline{\\mathbf B}\\). Gas mass, momentum and total energy are cell integrals, while the potential '
      'is a point value at each cell centre. Fluxes through each shared face enter its two cells with opposite '
      'signs, so the conserved quantities change only by exchange:'))
add(E(RD, 0))
add(E(RD, 1))
add(E(RD, 2))
add(P('In 2.5D all quantities depend on \\((x,y)\\) but keep three vector components: \\(A_z\\) carries the '
      'in-plane field, and \\(A_x, A_y\\) carry \\(B_z\\).'))
add('<h3>A curl from least squares</h3>')
add(P('Each component of \\(\\mathbf A\\) is fitted over the face neighbours \\(j\\) of cell \\(i\\), weighted by '
      'the face areas \\(a_{ij}\\), with a free intercept:'))
add(E(OV, 4))
add(P('The fitted, unlimited gradients give \\(\\mathbf B_i\\) and \\(\\nabla\\cdot\\mathbf A\\). A separately '
      'limited copy reconstructs \\(\\mathbf A\\) at the faces for upwind transport. The curl converges at '
      'second order on regular and irregular meshes:'))
add(F('docs/images/vector_potential/curl_convergence.png'))
add(P('A cell-centred least-squares curl is not constrained transport: nothing forces its discrete divergence '
      'to machine zero. The solver therefore reports three independent measures of \\(\\nabla\\cdot\\mathbf B\\), '
      'from the least-squares fit, the shared-face sum and the limited-face sum, instead of claiming that it '
      'vanishes.'))
add('<h3>Gas on a moving mesh</h3>')
add(P('Each face moves with velocity \\(\\mathbf w_f\\). An HLLD Riemann problem is solved in the face\'s rest '
      'frame, and its flux \\(f\'\\) is transformed to the laboratory frame:'))
add(E(OV, 5))
add(P('Each shared face adds \\(-\\Delta t\\,a_f f^{\\rm lab}\\) to one cell and \\(+\\Delta t\\,a_f f^{\\rm lab}\\) '
      'to the other, so mass, momentum and energy are conserved to roundoff; periodic budgets stay within '
      '\\(10^{-10}\\) in every validation run. The auxiliary velocity \\(\\mathbf u\\) is a C¹ bicubic Hermite '
      'field on a periodic Cartesian grid, a 2D reduction of the paper\'s adaptive tricubic construction. By '
      'default the solver advances with the paper\'s globally synchronised two-stage endpoint sequence and '
      'rebuilds the mesh when its generators move.'))
add(V('mesh-motion'))
add('<h3>Two configurations</h3>')
add(P('The default profile, <code>paper-global-v2</code>, is the paper\'s method as specified in M0. The '
      'profile accepted for M1 is %s. Each of its elements is a named engineering choice beyond the paper\'s '
      'text:' % CAND))
add(TABLE(['', 'Default <code>paper-global-v2</code>', 'Accepted M1 profile'], [
    ['Gauge', '\\(\\psi=\\mathbf u\\cdot\\mathbf A\\)',
     'Bulk frame: \\(\\mathbf A=\\mathbf a+\\mathbf C\\), \\(\\dot{\\mathbf C}=\\mathbf V_{\\rm ref}\\times\\mathbf B_0\\)'],
    ['Time integration', 'Two-stage endpoint sequence', 'Method-of-lines Heun, every rate re-evaluated'],
    ['Rate of \\(\\mathbf A\\)', 'As in the paper',
     'Least-squares projection of the comoving induction rate, damping κ = 1, Jacobi-preconditioned CG'],
    ['Derivatives of \\(\\mathbf A\\) and \\(\\phi\\)', 'Direct-neighbour linear fit', 'Double-neighbour quadratic fit'],
    ['Flux', 'HLLD with HLL fallback', 'HLLD/HLL blend weighted by a pressure sensor'],
    ['Limiter on \\(\\mathbf A\\)', 'Neighbour extrema', 'Bounds widened where two cells confirm a curvature'],
    ['Mesh motion', 'Fixed, rigid, fluid-following or prescribed', 'Fixed or rigid only'],
]))
add(P('Its most consequential element, the limiter, came from a measured diagnosis. The default limiter clips '
      'the smooth extrema of \\(A\\) that the \\(b\\cdot\\nabla A\\) transport carries through a fixed mesh, and '
      'that caps the standing wave\'s convergence order near 1.66:'))
add(F('docs/images/m1_standing_limiter/controls.png'))

# 3 -------------------------------------------------------------------------
add(h2('m1'))
add(P('M1 tests the method in its simplest setting: periodic 2.5D MHD on a fixed or rigidly translating mesh, '
      'in one process. Every case, grid, time, gate and threshold was declared in a %s before running. After '
      'short bounded stages the final matrix had 214 evolutions, each its own REANA workflow:'
      % L('docs/M1_FULL_VALIDATION_PLAN.md', 'registered plan')))
add(UL('Alfvén waves at N = 32–256 on regular and jittered meshes, fixed and comoving, each also run with a '
       'joint Galilean boost;',
       'coupled and prescribed-flow field loops, a mean-field ladder and temporal ladders;',
       'the Brio–Wu shock tube at nx = 256–1024 and the Orszag–Tang vortex at N = 64–256, against a pinned '
       'Athena++ reference.'))
add(P('A convergence order \\(p\\) means that the error falls roughly as \\(N^{-p}\\); at second order it drops '
      'fourfold when the resolution doubles. A boost pair compares a run with its Galilean-boosted twin, which '
      'should agree once the shift is removed.'))
add(TABLE(['Registered check', 'Default', 'Accepted profile'], [
    ['Alfvén spatial order (8 ladders, order ≥ 1.8)', '3/8 pass', '<strong>8/8 pass</strong> (1.88–1.96)'],
    ['Alfvén boost pairs', '13/32 pass', '<strong>32/32 pass</strong>'],
    ['Field-loop boost pairs', '16/16 pass', '<strong>16/16 pass</strong>'],
    ['Brio–Wu and Orszag–Tang reference and boost gates',
     'Jittered Brio–Wu loses positive pressure (<a href="%s/issues/20">#20</a>)' % REPO,
     '<strong>All pass</strong>, 15/15 boost pairs'],
]))
add(F('docs/images/overview/alfven_ladders.png'))
add(F('docs/images/overview/brio_wu.png'))
add(F('docs/images/overview/orszag_tang.png'))
add(P('The final review accepted the profile for fixed and rigid 2.5D meshes after all 214 fresh cases passed '
      'the 58 registered checks. The price was measured too: the smooth-extrema limiter raised fixed-mesh '
      'passive-loop transport errors by 3–10%%. The historical default keeps its recorded failures, and general '
      'Galilean invariance is not claimed. Seven groups of the <a href="#plot-atlas">plot atlas</a> keep the '
      'whole M1 record, including the failures: the Brio–Wu pressure investigation, the comparator profiles '
      'that were tried and set aside, and the performance work. %s'
      % L('tests/reference/m1_final_acceptance/README.md', 'Acceptance record')))

# 4 -------------------------------------------------------------------------
A2 = 'docs/galaxy/M2A_GENERAL_CAMPAIGN.md'
add(h2('m2a'))
add(P('Before anything moves in 3D, the static cells must be right: volumes, centroids and face moments of '
      'bounded and periodic Voronoi meshes. The reference is exact and independent of the Rust code. All input '
      'coordinates are dyadic rationals, so with a common power-of-two denominator and integer generator '
      'coordinates \\(P\\), every neighbour image gives an exact constraint in owner-local integer coordinates '
      '\\(u\\):'))
add(E(A2, 0))
add(P('Tetrahedra with vertices \\(0, a, b, c\\) are integrated independently:'))
add(E(A2, 1))
add(E(A2, 2))
add(P('Rational results receive outward 160-bit dyadic enclosures, so the reference uncertainty does not depend '
      'on agreement with the candidate. The repaired Rust build exported all 252 registered meshes and passed '
      'every independent comparison. Of 240 reproducibility pairs, 231 passed strictly and nine were certified '
      'zero-area contacts.'))
add(F('docs/images/geometry3_actual_20261123/case0156/mesh3d.png'))

# 5 -------------------------------------------------------------------------
B2 = 'docs/galaxy/M2B_STATIC_OPERATORS.md'
add(h2('m2b'))
add(P('In 3D the field again comes from fitted derivatives. With \\(J_{ka}=\\partial_a A_k\\), field component '
      'first and coordinate second, it is'))
add(E(B2, 0))
add(P('Each fit is evaluated at the geometric centroid. The linear basis has a free intercept and three first '
      'derivatives, the quadratic basis adds six second-derivative terms, and a column-pivoted Householder QR '
      'solves the weighted system. The test potential is a periodic Fourier mode sampled at the actual '
      'centroids of \\(N^3\\) cells, for \\(N = 8, 16, 32\\), on a Cartesian grid and on one jittered by up to 15% '
      'of the spacing:'))
add(E(B2, 1))
add(P('Revision 2 added a curvature-corrected one-ring gradient and a shared field value at the physical face '
      'centroid, where \\(J\\) is now the independent linear fit to neighbouring recovered field samples:'))
add(E('docs/galaxy/M2B_CLOSURE_PROTOCOL.md', 0))
add(P('This face value reproduces affine fields at the face centroid and enters both cells as one flux with '
      'opposite signs. The curvature-corrected curl reached orders 1.963–1.967 on the irregular meshes, with '
      'finest relative errors below 0.86%.'))
add(F('docs/images/m2b_operators/irregular_divergence_v2.png'))
add(F('docs/images/m2b_operators/fourier_field.png'))

# 6 -------------------------------------------------------------------------
add(h2('m2c'))
add(P('M2c is where the method meets its real difficulty: cells that move, deform, and gain or lose faces '
      'within a time step. The 3D preview below is kinematic only; the tests that follow measure each '
      'ingredient separately before they are combined.'))
add(V('moving-mesh-3d'))
add('<h3>How fast does a cell move?</h3>')
add(P('Take a shared face of area \\(A_f\\) with normal \\(\\boldsymbol n\\) from the left generator to the right '
      'one, generator separation \\(d\\), midpoint \\(\\boldsymbol m\\) and area centroid \\(\\boldsymbol f\\). With '
      'generator velocities \\(\\boldsymbol w_L,\\boldsymbol w_R\\) the normal speed is affine across the face. '
      'Its value at the centroid and its tangential gradient are'))
add(E('docs/galaxy/M2C_CENTROID_RATES.md', 0))
add(P('Integrating the face motion with incidence signs \\(s_{if}\\) and the face covariance \\(M_f\\) gives each '
      'cell\'s volume rate and centroid velocity:'))
add(E('docs/galaxy/M2C_CENTROID_RATES.md', 1))
add(F('docs/images/m2c_centroid/rates.png'))
add('<h3>Faces that live for a fraction of a step</h3>')
add(P('On a moving mesh a face can appear and vanish inside one time step and still carry mass, so its lifetime '
      'is decided exactly. With normalised time \\(s\\in[0,1]\\), step \\(h\\), integer image offsets \\(n_j\\) '
      'and box width \\(L\\), five sites lie on a common sphere when \\(P(s)=0\\):'))
add(E('benchmarks/m2/events/CIRCUITS.md', 0))
add(P('Three determinant columns are linear in \\(s\\) and one is quadratic, so \\(P\\) has degree at most five. '
      'All binary64 inputs are treated as exact dyadic numbers.'))
add(F('tests/reference/m2_transient_face_area/face-area.png'))
add(F('tests/reference/m2_kinetic_circuits/afda062c3f/clock-coverage.png'))
add(F('tests/reference/m2_kinetic_planes/ff2b0abfd6/planes.png'))
add('<h3>Differentiating the curl</h3>')
add(P('For the cell-average field perturbation \\(\\mathbf b\\), canonical oriented face area vectors '
      '\\(\\mathbf S\\) and incidence signs \\(\\sigma\\), the moving shared-face curl differentiates each face '
      'exchange once:'))
add(E('docs/galaxy/M2C_MOVING_CURL_RESULTS.md', 0))
add(F('docs/images/m2c_moving/shared-face-field.png'))
add('<h3>A magnetic helix on a moving mesh</h3>')
add(P('A force-free helix provides an exact solution for the coupled gas and potential evolution. With '
      '\\(\\boldsymbol k=(1,1,2)\\), \\(\\boldsymbol e=(1,-1,0)/\\sqrt2\\), \\(\\boldsymbol f=(1,1,-1)/\\sqrt3\\) and '
      'amplitude \\(b=0.05\\):'))
add(E('docs/galaxy/M2C_STATIONARY_HELIX.md', 0))
add(P('The curl of \\(\\boldsymbol B\\) is \\(-2\\pi|\\boldsymbol k|\\boldsymbol B\\), so the Lorentz force '
      'vanishes, and constant pressure with zero velocity solves the ideal equations. A translating version '
      'carries a helix with the flow.'))
add(F('docs/galaxy/results/m2c_spatial/04013e0b2e/field.png'))
add(F('docs/galaxy/results/m2c_stationary/9a77e38fee/comparison.png'))
add(F('docs/galaxy/results/m2c_temporal/9d1c92a4f8/temporal-6.png'))
add('<h3>One box crossing: magnetic transport (F01)</h3>')
add(P('The F01 benchmark carries a periodic potential once across the box. For cyclic \\((i,j,k)\\), '
      '\\(y=x-vt\\), \\(s_i=\\sin(2\\pi y_i)\\) and \\(c_i=\\cos(2\\pi y_i)\\):'))
add(E('benchmarks/m2/advection/README.md', 0))
add(P('The comparison uses the point potential at the volume centroid and the volume-averaged field from the '
      'shared-face curl. The original transport visibly damped the field on coarse deforming meshes:'))
add(F('docs/images/m2c_moving/f01-deforming-n8.png'))
add(P('Five transport pilots followed; their equations are in the <a href="#atlas-transport">equation atlas</a>. '
      'The last, <code>low-dissipation-point-v1</code>, keeps an upwind dissipation fraction of 1/32:'))
add(F('docs/images/m2c_moving/f01-low-diss-n32.png'))
LD = 'benchmarks/m2/advection/LOW_DISSIPATION_POINT.md'
add(P('On 1 December 2026 this profile received a scoped qualification, '
      '<code>openmhd-f01-periodic-kinematic-low-dissipation-v1</code>, covering 24 families and 72 endpoints '
      'at 8³, 16³ and 32³ cells:'))
add(TABLE(['Motion', 'Strict ladders passed', 'Finest-three field order', '32³ field L1'], [
    ['Fixed', '6 of 6 irregular', '2.63–2.64', '0.559–0.563%'],
    ['Rigid comoving', '6 of 6 irregular', '2.48–2.49', '0.544–0.545%'],
    ['Deforming', '8 of 8', '2.85–2.97', '0.286–0.400%'],
]))
add(P('On the four Cartesian families two divergence estimators reduce to a centred difference that vanishes in '
      'exact arithmetic, so they measure only roundoff; those families enter through a separate roundoff '
      'diagnostic. The registered strict F01 gate stays open, and the qualification makes no claim for gas, '
      'coupled moving MHD or M2c as a whole. %s' % L(LD, 'Qualification record', 'scoped-f01-qualification')))

# 7 -------------------------------------------------------------------------
add(h2('m3'))
add(P('The parallel layer must not change the science. All 21 measured problem families matched serial output '
      'on one, two and four MPI ranks, Alfvén-wave and gravity checkpoints resumed on a different rank count, '
      'and every thread count reproduced the single-thread scientific files.'))
add(F('docs/images/m3_parallel/scaling.png'))
add(F('docs/images/m3_parallel/weak-scaling.png'))

# 8 -------------------------------------------------------------------------
add(h2('m4'))
add(P('Two pieces of the eventual galaxy simulation already exist as separate, checked components. The first is '
      'local refinement of the moving mesh, shown here replaying the flow of the Orszag–Tang vortex:'))
add(V('orszag-tang-refinement'))
add(P('The second is direct collisionless gravity. Two equal-mass galaxies of 100 particles each merge in 3D. '
      'The projected density in the movies integrates the softened particle kernels along \\(z\\):'))
add(E('docs/galaxy/NBODY_MERGER_100.md', 0))
add(V('merger-particles-density-voronoi'))
add(V('merger-particles'))
add(F('docs/images/nbody_merger_100/evolution.png'))
add(P('Coupled adaptive MHD, local time steps and the full magnetised merger remain open.'))

# 9 -------------------------------------------------------------------------
add(h2('literature'))
add(P('The repository also records where its ideas come from. A knowledge graph places the code at the centre '
      'of the 56 works it cites, and a timeline lines up the milestones, the growth of the code and the first '
      'appearance of each work. Both can be explored in the <a href="../openmhd-rs/knowledge-graph/">interactive '
      'knowledge graph</a>.'))
add(F('docs/images/knowledge_graph/knowledge_graph.png'))
add(F('docs/images/knowledge_graph/development_timeline.png'))
add(V('knowledge-graph-evolution'))
assert len(used_eq) == 22 and len(used_fig) == 24 and len(used_mov) == 6, (len(used_eq), len(used_fig))

# 10 ------------------------------------------------------------------------
add('<!--reference-->')
add(h2('equation-atlas'))
add(P('The remaining 36 displayed equations of the documentation, grouped by purpose. Most belong to M2c, '
      'where each ingredient of the moving 3D method was specified before it was measured.'))
EV, AL, CF = 'benchmarks/m2/events/', 'benchmarks/m2/alfven/README.md', 'benchmarks/m2/advection/COMPACT_FIELDS.md'
AD = 'benchmarks/m2/advection/'
ATLAS_EQ = [
    ('atlas-geometry', 'Geometry and exact predicates', [
        ('docs/galaxy/M2A_IMPLEMENTATION.md', 0,
         'Exact triangle weights of a static 3D cell. With vertex coordinates \\(X_i=N_i/D_i\\), a determinant '
         '\\(K\\) and \\(D=D_0D_1D_2\\), area and volume weights are formed in exact dyadic arithmetic and '
         'converted to binary64 only after cancellation.'),
        ('docs/galaxy/DYNAMIC_TESSELLATION_3D.md', 0,
         'Exact pruning for a moving rebuild. From the six closest axis-aligned bisector distances '
         '\\(b_{k,\\pm}\\), a bisector at separation \\(d\\) with \\(|d|^2/2>2R^2\\) cannot reach the cell and is '
         'removed; equality is kept, so contacts at a box corner remain eligible.'),
        ('docs/galaxy/M2C_CENTROID_PROTOCOL.md', 0,
         'Independent reference for the centroid-rate test. A planar bisector '
         '\\(x=a-P(y-\\tfrac12)-Q(z-\\tfrac12)\\) splits a unit cube; integrating columns gives the left cell\'s '
         'volume and first moment, and the quotient rule gives both centroid velocities without the candidate '
         'operator.'),
        ('docs/galaxy/LLOYD_REGULARISATION.md', 0,
         'Predictive Lloyd regularisation. Each generator velocity is corrected towards the centroid '
         '\\(\\mathbf c_i^{(k)}\\) of a freshly built predicted mesh, limited to a fraction \\(f\\) of the local '
         'sound speed; the opt-in default takes up to five iterations with \\(f=0.1\\).'),
        (EV + 'VERTICES.md', 0,
         'Exact vertex test on a moving mesh. For three planes with \\(\\Delta=\\det A\\) and Cramer numerators '
         '\\(N_k\\), the slack of the vertex \\(N/\\Delta\\) against another plane is a polynomial in time of '
         'degree at most five, stored with exact dyadic coefficients.'),
        (EV + 'COUPLED.md', 0,
         'Small new faces. Each vertex displacement from the first vertex is computed from homogeneous '
         'coordinates \\(N_i/D_i\\) before rounding to binary64, so a tiny polygon far from its generators keeps '
         'its shape.'),
    ]),
    ('atlas-fluxes', 'Fluxes through moving faces', [
        (EV + 'COUPLED.md', 2,
         'Analytic face rates per unit area in the oblique two-cell exchange control, with '
         '\\(v_n=\\mathbf v\\cdot\\mathbf n\\), \\(w_n=\\mathbf w\\cdot\\mathbf n\\), '
         '\\(B_n=\\mathbf B\\cdot\\mathbf n\\) and \\(p_t=p+|\\mathbf B|^2/2\\). Measured rates must match within '
         '\\(10^{-10}\\max(1,|F|)\\), and one replayed face must give its two owners exactly opposite values in '
         'all eight channels.'),
        (EV + 'EXCHANGE.md', 0,
         'The same fluxes sampled at the actual polygon centroid while a Voronoi face appears and disappears. '
         'The last line includes the prescribed frame completion with \\(V_{\\rm ref}=v\\).'),
        (EV + 'FACE_FLUX.md', 0,
         'Prescribed density and magnetic field translated with velocity \\(v\\), with \\(u=x-vt\\), '
         '\\(s_i=\\sin(2\\pi u_i)\\), \\(c_i=\\cos(2\\pi u_i)\\) and cyclic indices, for the transient-triangle '
         'flux test.'),
        (EV + 'FACE_FLUX.md', 1,
         'The eight flux components multiplied by \\(|d|\\), with \\(d=E-D\\) between the two sites, '
         '\\(L=v\\cdot d-S\\) and \\(S=|d|w_n\\) from differentiating the bisector equation.'),
        (EV + 'MASS.md', 0,
         'Bound on the difference between the mean of \\(g=\\rho L\\) over a triangle and its value at the '
         'centroid \\(c\\). With directed rounding it encloses the mass carried through a transient face.'),
        ('docs/galaxy/M2C_PHYSICAL_FACE_LEDGER.md', 0,
         'Absolute exchange in a comparison bin of width \\(\\Delta\\) when the interpolated endpoint rates '
         '\\(u, v\\) have opposite signs: the two triangular areas under the linear rate.'),
        (EV + 'COUPLED.md', 1,
         'Auxiliary origin on moving cells. The volume-weighted gas velocity \\(\\mathbf u_V\\) advances the '
         'origin with the same two-stage Heun weights as the solver.'),
    ]),
    ('atlas-transport', 'F01 transport pilots', [
        (AD + 'QUADRATIC_FACE_TRANSPORT.md', 0,
         'Quadratic face transport. The increment from a centroid to a face displaced by \\(d\\) uses the '
         'gradient \\(g_i\\) and Hessian \\(H_i\\) of the periodic quadratic fit; one smooth-extrema multiplier '
         '\\(\\theta_i\\) scales both terms.'),
        (AD + 'QUADRATIC_FACE_TRANSPORT.md', 1,
         'The receiver\'s face-fit input: the donor increment minus the receiver\'s own curvature term, so that a '
         'linear face fit recovers the exact gradient of quadratic data on unequal cells.'),
        (AD + 'COMPACT_DONOR.md', 0,
         'Compact donor slope. Neighbour values with the broad-stencil curvature removed are fitted by an affine '
         'function on the first ring; for quadratic data the fitted gradient recovers the centroid derivative.'),
        (AD + 'COMPACT_UPWIND_POINT.md', 0,
         'Compact upwind point increment from the donor \\(j\\) to the face, with the centroid chord '
         '\\(r=c_p-c_j\\); the smooth-extrema scale \\(\\theta_j\\) applies to the whole increment.'),
        (AD + 'COMPACT_UPWIND_POINT.md', 1,
         'The receiver\'s linear-fit input. For an exact quadratic with inactive limiting both curvature terms '
         'cancel and leave \\(g_i\\cdot d_i\\): quadratic consistency on skew faces.'),
        (AD + 'BLENDED_UPWIND_POINT.md', 0,
         'Blended upwind point. A downstream weight of 7/16 gives a centred sample with one eighth of the original '
         'upwind dissipation; an active limiter shifts the weight back upwind.'),
        (AD + 'BLENDED_UPWIND_POINT.md', 1,
         'Heun amplification on the uniform orthogonal lattice for \\(z=-x+iy\\). With the face-weight limit '
         '\\(C\\le0.15\\) the bound holds, which proves the unrestricted uniform operator stable; irregular '
         'geometry and active limiting are checked numerically.'),
        (AD + 'LOW_DISSIPATION_POINT.md', 0,
         'Low-dissipation point transport, the profile qualified for F01. A downstream weight of 31/64 leaves an '
         'upwind dissipation fraction \\(\\sigma=1/32\\), a quarter of the blend above.'),
        (AD + 'LOW_DISSIPATION_POINT.md', 1,
         'The same Heun bound at \\(\\sigma=1/32\\) and \\(C\\le0.15\\): both positive terms of the squared '
         'amplification stay below \\(2x\\), so the existing timestep limit suffices.'),
    ]),
    ('atlas-diagnostics', 'Diagnostics', [
        (AD + 'CUBIC_DIVERGENCE.md', 0,
         'On the Cartesian F01 meshes both the face-adjacency least-squares and the arithmetic-face divergence '
         'reduce to this centred difference, which vanishes in exact arithmetic for the registered equal-wave '
         'modes. What remains is roundoff.'),
        ('docs/galaxy/M2C_CUBIC_ROUNDOFF_V2.md', 0,
         'The binary64 roundoff budget for that divergence RMS, with cell width \\(h\\) and mean field '
         '\\(\\overline{\\mathbf B}\\). Over the twelve qualified Cartesian endpoints the largest RMS was 0.527% '
         'of it.'),
        (AD + 'EVOLUTION.md', 0,
         'Splitting the F01 field error into the transport error of the centroid potential, seen through the '
         'released curl \\(C_g\\), and the curl\'s own error on the analytic potential. For the 16³ deforming '
         'crossing the total relative error 0.22955 has a transport term of 0.21844 and a curl term of 0.01989.'),
        ('docs/M1_PROJECTED_DIAGNOSTICS_AI_REVIEW.md', 0,
         'Physical perturbation norm used to review the projected M1 profile: velocity perturbations weighted by '
         'the background density plus magnetic perturbations. Potential and \\(\\phi\\) norms are reported '
         'separately because they depend on the gauge.'),
    ]),
    ('atlas-references', 'Reference solutions', [
        (AL, 0,
         'Oblique Alfvén wave in the periodic cube, with \\(\\boldsymbol k=(1,2,3)\\), '
         '\\(\\boldsymbol n=\\boldsymbol k/\\sqrt{14}\\), \\(\\boldsymbol e_1=(2,-1,0)/\\sqrt5\\), '
         '\\(\\boldsymbol e_2=\\boldsymbol n\\times\\boldsymbol e_1\\) and amplitude \\(a=0.1\\). Parallel velocity '
         '\\(u=0\\) gives the travelling wave and \\(u=1\\) the standing wave.'),
        (AL, 1,
         'The full state. In this periodic gauge \\(\\nabla\\times\\boldsymbol A=\\boldsymbol b\\), and the common '
         'endpoint is \\(T=1/\\sqrt{14}\\).'),
        (AL, 2, 'Uniform total energy density of both waves, with \\(\\rho=1\\), \\(p=0.1\\) and \\(\\gamma=5/3\\).'),
        (AL, 3,
         'Exact mean of the phase factor over a tetrahedron with barycentric phases \\(z_j\\); \\(h_m\\) is the '
         'complete homogeneous polynomial of degree \\(m\\). The truncated series is bounded and rounded outward '
         'to 128 fractional bits to give reference cell averages.'),
        (AL, 4,
         'Energy density stored by the coupled solver, with \\(v_\\parallel\\) the parallel velocity. Pressure is '
         'then recovered with the field of the shared-face curl, which preserves the analytic total energy.'),
        (AL, 5,
         'The M02 prescribed shear: the constant velocity of a generator that starts at \\((x_0,y_0,z_0)\\), used '
         'for the deforming meshes.'),
        (CF, 0,
         'F02 compact fields: a sphere of radius \\(R=1/5\\) with \\(\\mathbf e=(1,2,3)/\\sqrt{14}\\) and '
         '\\(q=|\\mathbf d|^2/R^2\\). Both fields vanish on and outside the sphere.'),
        (CF, 1,
         'Axial tubes of radius \\(R=3/10\\) with \\(r=|\\mathbf d_\\perp|\\). The point curl is undefined on the '
         'axis and the surface, but cell averages remain defined because the potential is continuous.'),
        (CF, 2,
         'Cell-average reference from the boundary integral, evaluated exactly or with certified bounds on each '
         'triangulated face.'),
        (CF, 3,
         'Continuum magnetic energy of the sphere, an independent normalisation for the evolved energy; each '
         'unit-length tube has \\(\\pi A_0^2R^2/2\\).'),
    ]),
]
for aid, title, items in ATLAS_EQ:
    add('<h3 id="%s">%s</h3>' % (aid, title))
    for doc, i, note in items:
        add(E(doc, i, note))

# 11 ------------------------------------------------------------------------
add(h2('plot-atlas'))
add(P('The remaining 93 plots in eleven groups, ordered by milestone. Open a group to see its plots, and click any '
      'plot for the full-size image.'))
add(GROUP('The early 2.5D solver', 'M1 · deforming meshes, gauge cleaning, first coupled tests', [
    'docs/images/vector_potential/deforming_convergence.png', 'docs/images/vector_potential/gauge_cleaning.png',
    'docs/images/vector_potential/mean_field_boost.png', 'docs/images/coupled_2d/brio_comparison.png',
    'docs/images/coupled_2d/vortex_density.png']))
add(GROUP('Alfvén waves and field loops', 'M1 · convergence, boosts and time accuracy', [
    'docs/images/m1_wave_loop/alfven_subset.png', 'docs/images/m1_wave_loop/alfven_boost_profiles.png',
    'docs/images/m1_wave_loop/mean_field_boost.png', 'docs/images/m1_wave_loop/loop_subset.png',
    'docs/images/m1_wave_loop/loop_diagnostics.png', C + 'alfven_convergence.png', C + 'alfven_snapshot.png',
    C + 'reviewed_wave_convergence.png', C + 'reviewed_wave_boost.png', C + 'boost_comparison.png',
    C + 'quick_boost_comparison.png', C + 'temporal.png', C + 'heun_temporal.png', C + 'auxiliary_temporal.png',
    C + 'prescribed_loop.png', C + 'loop_snapshots.png', C + 'projected/standing_boost_controls.png',
    C + 'medium_wave_error_components.png', C + 'probes/irregular_wave_experiments.png',
    C + 'probes/irregular_wave_error_maps.png', C + 'compact/irregular_wave_experiments.png',
    C + 'compact/irregular_wave_error_maps.png']))
add(GROUP('The Brio–Wu investigation', 'M1 · why a jittered shock tube lost its pressure', [
    C + p + '.png' for p in (
        'shock_energy_failure', 'shock_error_mechanism', 'shock_projected_rate', 'shock_quadratic',
        'paper_coupling_audit', 'paper_dissipation', 'paper_pattern_controls', 'reconstruction_inputs',
        'projection_retry', 'ct_comparator', 'ct_positivity', 'column_mode_growth', 'column_mode_rate_groups',
        'hll_shock_comparison', 'shock_sensor_comparison', 'pressure_blend_comparison')]))
add(GROUP('The Orszag–Tang vortex', 'M1 · divergence diagnostics and Athena++ calibration', [
    C + p + '.png' for p in (
        'hll_vortex_diagnostic', 'vortex_calibration_gas', 'vortex_calibration_magnetic',
        'pressure_calibration/vortex_calibration_gas', 'pressure_calibration/vortex_calibration_magnetic',
        'pressure_vortex_refinement_gas', 'pressure_vortex_refinement_magnetic')]))
add(GROUP('Campaign gates', 'M1 · bounded and medium stages of the candidates', [
    C + p + '.png' for p in (
        'bounded_screened_gate', 'medium_screened_gate', 'pressure_short_gate', 'pressure_medium_gate',
        'pressure_loop_followup', 'pressure_shock_reference')]))
add(GROUP('Comparator profiles', 'M1 · HLL and matched profiles, retained with their failures', [
    C + '%s/%s.png' % (d, p) for d in ('hll', 'matched') for p in (
        'alfven_convergence', 'alfven_boost_temporal', 'passive_loop', 'brio_profiles', 'vortex_density',
        'vortex_errors')]))
add(GROUP('Performance', 'M1 · projection cache and threading', [
    C + 'projection_cache.png', C + 'threading_scaling.png']))
add(GROUP('Static 3D geometry and operators', 'M2a and M2b', [
    'docs/images/geometry3_actual_20261123/case0048/mesh3d.png',
    'docs/images/geometry3_actual_20261123/case0228/mesh3d.png',
    'docs/images/m2b_operators/fourier_convergence.png', 'docs/images/m2b_operators/o01_stencil.png']))
add(GROUP('Moving 3D meshes', 'M2c · motion, transient faces, transport and helices', [
    'docs/images/mesh_motion/rigid_sequence.png', 'docs/images/mesh_motion/deform_sequence.png',
    'docs/images/mesh_motion_3d_preview/moving_mesh_3d.png', 'docs/images/m2c_moving/tessellation-face-birth.png',
    'tests/reference/m2_transient_face_mass/790d0cab73/mass.png',
    'docs/images/m2c_moving/oblique-wave-initial-fields.png', 'docs/images/m2c_moving/transport-fourier-response.png',
    'docs/images/m2c_moving/f01-deforming-n16.png', 'docs/galaxy/results/m2c_smooth_step/advection.png',
    'docs/galaxy/results/m2c_spatial/04013e0b2e/convergence.png',
    'docs/galaxy/results/m2c_stationary/9a77e38fee/field.png',
    'docs/galaxy/results/m2c_temporal/9d1c92a4f8/temporal-4.png', 'docs/galaxy/results/lloyd3_shear/centering.png']))
add(GROUP('Parallel runs', 'M3 · layouts, gravity threading and sparse halos', [
    'docs/images/m3_parallel/eight-cpus.png', 'docs/images/m3_parallel/gravity-threading.png',
    'docs/images/m3_parallel/sparse-halos.png']))
add(GROUP('Gravity and refinement', 'M4 · force gradient and refinement stills', [
    'docs/galaxy/results/g1_gradient_20261126/gradient-ladder-full.png',
    'docs/galaxy/results/g1_gradient_20261126/gradient-ladder.png',
    'docs/images/orszag_tang_mesh/refinement-snapshots.png']))
add('<!--/reference-->')

add(P('<em>All numbers, plots and movies come from the OpenMHD-RS repository at commit d1f5b14 (1 December '
      '2026), and each caption links to the document that reports the measurement. The plots were converted to '
      'WebP and the movies re-encoded as H.264 without re-plotting; the still of the three-panel merger movie '
      'serves as that movie\'s poster. The formulas were rendered with KaTeX 0.16.47 when the page was built, so '
      'no script runs to display them.</em>'))
add(P('<em>Preparation note: This overview was assembled with the help of an AI agent (Claude Code), which '
      'selected and converted the media and drafted the text from the project documentation. The code and its '
      'complete validation record are in the <a href="%s">OpenMHD-RS repository</a>.</em>' % REPO))

# ------------------------------------------------------------------ checks --
all_eq = {(d, i) for d, v in BLOCKS.items() for i in range(len(v))}
assert len(used_eq) == len(set(used_eq)) == TOTAL_EQ == 58 and set(used_eq) == all_eq, (
    TOTAL_EQ, sorted(all_eq - set(used_eq)))
unique = {p for p, v in M['figures'].items() if 'full' in v}
assert len(used_fig) == len(set(used_fig)) == 117 and set(used_fig) == unique, sorted(unique ^ set(used_fig))
assert sorted(used_mov) == sorted(M['movies']) and len(used_mov) == 6

page = '\n\n'.join(out) + '\n'
# site convention (EXTENDING.md): external links open in a new tab
page = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', page)
r = subprocess.run(['node', os.path.join(NODE, 'render_math.js')], input=page, capture_output=True,
                   text=True, cwd=NODE)
if r.returncode:
    sys.exit(r.stderr)
sys.stderr.write(r.stderr)
page = r.stdout
display = len(re.findall(r'class="katex-display[ "]', page))
assert display == 58, display

refs = set()
for attr in ('href', 'src', 'poster'):
    refs |= {u for u in re.findall(r'\b%s="([^"]+)"' % attr, page)
             if not u.startswith(('http', '#', 'mailto:'))}
for s in re.findall(r'srcset="([^"]+)"', page):
    refs |= {part.split()[0] for part in s.split(',')}
blog = os.path.join(SITE, 'blog')
missing = [u for u in sorted(refs) if not os.path.exists(os.path.normpath(os.path.join(blog, u.split('#')[0])))]
assert not missing, missing
media = set()
for sub in ('openmhd-rs/figures', 'openmhd-rs/movies'):
    for root, _, files in os.walk(os.path.join(SITE, sub)):
        media |= {os.path.relpath(os.path.join(root, f), SITE) for f in files}
used_media = {os.path.normpath(os.path.join('blog', u)) for u in refs}
unused = sorted(media - used_media)

dest = os.path.join(SITE, 'content', 'blog', SLUG + '.html')
open(dest, 'w').write(page)
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<!--(math|reference)-->.*?<!--/\1-->', ' ', page, flags=re.S)).split())
print('wrote %s: %d bytes, %d equations, %d plots, %d movies, %d local references, ~%d words outside the '
      'atlases' % (dest, len(page), len(used_eq), len(used_fig), len(used_mov), len(refs), words))
print('media files not referenced by the page:', unused)
