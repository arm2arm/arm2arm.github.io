"""Alt text, captions and source documents for every OpenMHD-RS plot used in the post.

Each entry: repository path -> (alt text, caption HTML, source document, anchor).
Captions summarise the cited document; numbers are copied from it.
"""

M1C = 'docs/images/m1_completion/'


def _f(alt, cap, doc, anchor=''):
    return (alt, cap, doc, anchor)


FIGURES = {
    # ------------------------------------------------------------ the method
    'docs/images/vector_potential/curl_convergence.png': _f(
        'Initial three-component curl L1 and L2 errors against resolution on regular and jittered meshes, with a second-order guide',
        'The fitted curl converges at second order: initial three-component L1 and L2 errors on regular and 15% jittered meshes at N = 8, 16 and 32, with a dotted second-order guide.',
        'docs/VECTOR_POTENTIAL_RESULTS.md', 'curl-convergence'),
    'docs/images/m1_standing_limiter/controls.png': _f(
        'Observed convergence order per refinement step of the standing Alfvén wave with and without the potential limiter, and the N256 distortion profile',
        'Why the accepted profile changed the limiter. The default limiter (blue) clips the smooth extrema of \\(A\\) that the \\(b\\cdot\\nabla A\\) transport carries through a fixed mesh and caps the standing wave’s order near 1.66. With the limiter off (orange) or with the smooth-extrema candidate (green diamonds, coinciding with “off”) the order recovers. Right: column-averaged \\(B_y\\) without its mean and fundamental at N = 256.',
        'docs/M1_STANDING_WAVE_PLAN.md'),
    # ------------------------------------------------------------ M1 headline
    'docs/images/overview/alfven_ladders.png': _f(
        'Alfvén-wave magnetic-field errors against resolution on regular and jittered meshes, all at second order',
        'All eight Alfvén ladders of the accepted candidate meet the registered order threshold of 1.8; the fitted orders are 1.883–1.959 (campaign A, t = 1).',
        'docs/OVERVIEW.md', 'validation'),
    'docs/images/overview/brio_wu.png': _f(
        'Brio–Wu density, pressure, x velocity and B_y profiles from OpenMHD-RS against the Athena++ reference',
        'Brio–Wu shock tube at t = 0.1 on a regular 1024 × 4 Voronoi mesh (blue) against the pinned 8192-cell Athena++ reference (dashed).',
        'docs/OVERVIEW.md', 'validation'),
    'docs/images/overview/orszag_tang.png': _f(
        'Orszag–Tang density at t = 0.5 from OpenMHD-RS beside the Athena++ reference',
        'Orszag–Tang vortex at t = 0.5: campaign A on a 256² Voronoi mesh (left) beside a 512² Athena++ calculation archived as 64² bin averages (right).',
        'docs/OVERVIEW.md', 'validation'),
    # ------------------------------------------------------------ M2a / M2b headline
    'docs/images/geometry3_actual_20261123/case0156/mesh3d.png': _f(
        'Three camera views of the Rust-exported nonuniform periodic 64-cell Voronoi mesh',
        'Actual geometry, not a sketch: polygon edges and generators of a nonuniform periodic 64-cell mesh exported by the Rust <span class="nw">geometry3-case</span> executable, in three views that keep the periodic owner and image charts.',
        'docs/galaxy/STATIC_GEOMETRY_VISUALIZATION.md'),
    'docs/images/m2b_operators/irregular_divergence_v2.png': _f(
        'Volume-weighted RMS of the magnetic divergence against resolution for three irregular mesh families',
        'Magnetic divergence on irregular 3D meshes (revision 2): volume-weighted RMS of \\(\\nabla\\cdot\\mathbf B\\) for raw linear, quadratic and curvature-corrected fits with arithmetic or face-centroid sampling, on three jittered mesh families. All 24 required sequences decrease from 8³ to 32³.',
        'docs/galaxy/M2B_STATIC_OPERATORS.md', 'revision-2-measurements'),
    'docs/images/m2b_operators/fourier_field.png': _f(
        'Magnetic field recovered from its vector potential on 32,768 jittered 3D Voronoi cells, shown as arrows coloured by B_z',
        'The periodic Fourier field recovered on a 32³ jittered mesh: 125 sampled cell directions (arrows of equal length) coloured by the signed \\(B_z\\). The production quadratic curl reached at most 3.81% relative field error on the three jittered 32³ meshes.',
        'docs/galaxy/M2B_STATIC_OPERATORS.md'),
    # ------------------------------------------------------------ M2c headline
    'docs/images/m2c_centroid/rates.png': _f(
        'Oblique rotating face shared by two generators and the convergence of the volume and centroid rates',
        'How fast does a Voronoi cell move? For a rotating face shared by two cells, halving the time offset \\(h\\) reduces both the volume-rate and the centroid-velocity error fourfold (minimum observed orders 1.999952 and 2.000001). The 42 oblique cases covered six axis permutations.',
        'docs/galaxy/M2C_CENTROID_RATES.md', 'measured-reana-results'),
    'tests/reference/m2_transient_face_area/face-area.png': _f(
        'A transient triangular face at three instants and its time-integrated area against perturbation depth',
        'A face shared by two of 69 generators appears and disappears inside one outer timestep. The exact reference enclosed its time-integrated area on all 108 paths, and all six axis permutations gave identical rational bounds.',
        'benchmarks/m2/events/AREA.md', 'measured-exposure'),
    'tests/reference/m2_kinetic_circuits/afda062c3f/clock-coverage.png': _f(
        'The narrowest contact intervals between time samples, and the number of paths with an interior sample at seven grid resolutions',
        'A short-lived face between timestep samples: on the 36 narrowest paths even 4,096 uniform subdivisions of the step missed the contact, while 8,192 caught it. The native event calculation located both ends of the contact on every path.',
        'benchmarks/m2/events/CIRCUITS.md', 'measured-contact-times'),
    'tests/reference/m2_kinetic_planes/ff2b0abfd6/planes.png': _f(
        'Periodic images of a generator seen from one cell, and counts of retained and excluded image planes',
        'Which neighbours can reach a moving cell? Across 54 periodic paths the box test ruled out 93.89% of other-generator image planes for the whole timestep, while the pair that briefly shared a face survived in both orientations on every path.',
        'benchmarks/m2/events/PLANES.md', 'measured-plane-choices'),
    'docs/images/m2c_moving/shared-face-field.png': _f(
        'Normalised periodic magnetic mean and relative field error of the shared-face curl on 3D meshes',
        'The experimental shared-face curl preserves the periodic magnetic mean to a normalised error of \\(1.77\\times10^{-17}\\), and its cell-average field converges with orders 2.48–2.50 on six irregular mesh families.',
        'docs/galaxy/M2C_MOVING_CURL_RESULTS.md', 'cell-average-field-and-divergence'),
    'docs/galaxy/results/m2c_spatial/04013e0b2e/field.png': _f(
        'Evolved vertical magnetic field, analytic cell averages and signed error on a moving 32³ Voronoi mesh',
        'A force-free magnetic helix on a moving 32³ mesh, with gas and potential evolved together to t = 1/32. The relative L1 error of the full magnetic vector falls from 7.66% at 8³ to 1.03% at 16³ and 0.216% at 32³. The difference panel has its own colour scale.',
        'docs/galaxy/M2C_SPATIAL_REFINEMENT.md', 'spatial-convergence'),
    'docs/galaxy/results/m2c_stationary/9a77e38fee/comparison.png': _f(
        'Spatial error and timestep sensitivity for the translating and stationary helices on identical moving meshes',
        'With the fluid initially at rest, the stationary helix reaches 0.522% error at 32³. Comparing it with a reference shifted by the other run’s fluid velocity gives 19.6% instead, so the measurement resolves the laboratory-frame phase. Right: the change when the timestep is halved.',
        'docs/galaxy/M2C_STATIONARY_HELIX.md', 'measured-laboratory-frame-field'),
    'docs/galaxy/results/m2c_temporal/9d1c92a4f8/temporal-6.png': _f(
        'Predictor and final magnetic errors against timestep for two integrators on 216 deforming cells',
        'Time accuracy on a deforming mesh: halving the timestep cuts the final magnetic error about fourfold with the covariant Heun update (measured orders 2.00–2.01 on 6³ cells). The older finite-endpoint update reached final orders of only 1.00–1.19. The dotted line is the RK4 reference floor.',
        'docs/galaxy/M2C_TEMPORAL_REFERENCE.md', 'measured-temporal-convergence'),
    'docs/images/m2c_moving/f01-deforming-n8.png': _f(
        'Native and analytic magnetic field and the vector error on three sections of a deforming 8³ Voronoi mesh after one box crossing',
        'F01 with the original transport after one box crossing of an 8³ jittered, deforming mesh: the field is visibly damped after 121 steps. The whole-volume relative error is 0.796, and 0.230 at 16³.',
        'benchmarks/m2/advection/EVOLUTION.md', 'measured-full-crossing-fields'),
    'docs/images/m2c_moving/f01-low-diss-n32.png': _f(
        'Native and analytic magnetic field and the vector error on three sections of a deforming 32³ mesh with low-dissipation transport',
        'The same crossing on a 32³ deforming mesh with the opt-in <span class="nw">low-dissipation-point-v1</span> transport after 534 Heun steps: the whole-volume relative magnetic L1 error is 0.004.',
        'benchmarks/m2/advection/LOW_DISSIPATION_POINT.md', 'first-complete-deforming-ladder'),
    # ------------------------------------------------------------ M3 / M4 headline
    'docs/images/m3_parallel/scaling.png': _f(
        'Rayon strong scaling of the 3D mesh and direct gravity, and equal-CPU MPI layouts on REANA',
        'Building the 64-cell 3D mesh took 1.072 s on one Rayon thread and 0.174 s on 16. Direct gravity for 2,048 particles was fastest on one thread (3.216 s, against 3.914 s on 16). Every thread count reproduced the single-thread scientific files.',
        'docs/M3_PARALLEL_RESULTS.md', 'hybrid-parallel-validation'),
    'docs/images/m3_parallel/weak-scaling.png': _f(
        'Elapsed time on one, two and four MPI ranks for growing 3D mesh, Alfvén-wave and gravity problems',
        'MPI weak scaling: with 64 cells per rank the 2.5D Alfvén wave takes 0.251 s on one rank and 0.275 s on four. The 3D mesh, at 27 cells per rank, goes from 1.182 s to 4.434 s, because each rank still holds a full copy of the geometry.',
        'docs/M3_PARALLEL_RESULTS.md', 'mpi-weak-scaling'),
    'docs/images/nbody_merger_100/evolution.png': _f(
        'Three stages of a collisionless merger of two 100-particle galaxies in 3D: approach, core overlap and final state',
        'Approach (t = 0), core overlap (t = 7.5) and final state (t = 40), with the same camera and scale in each panel; crosses mark the core of each progenitor.',
        'docs/galaxy/NBODY_MERGER_100.md', 'recorded-outcome'),
    'docs/images/knowledge_graph/knowledge_graph.png': _f(
        'Radial knowledge graph with OpenMHD-RS at the centre and 56 works in seven research areas',
        'The 56 works behind the code in seven research areas. A work sits closer to the centre, and is drawn larger, when more repository files cite it. Hollow circles are classic methods the code names without citing; a dark ring marks works also cited in Rust source.',
        'docs/KNOWLEDGE_GRAPH.md'),
    'docs/images/knowledge_graph/development_timeline.png': _f(
        'Development timeline with milestones, lines of Rust by subsystem, commits per day, an implementation map and the first appearance of each work',
        'One time axis from 3 to 30 November 2026: milestones, lines of Rust by subsystem, commits per day, an implementation map of 27 algorithm and physics components, and the first appearance of each cited work.',
        'docs/KNOWLEDGE_GRAPH.md', 'what-the-record-shows'),
    # The movie poster is a plot in its own right; the movie entry carries the caption.
    'docs/images/nbody_merger_100/particles-density-voronoi.png': _f(
        'One frame of the merger movie with 3D particle positions, projected density and a cutaway of the Voronoi cells',
        '', 'docs/galaxy/NBODY_MERGER_100.md'),

    # ======================================================== atlas: M1 solver
    'docs/images/vector_potential/deforming_convergence.png': _f(
        'Accumulated physical-state error and single-step volume residual against timestep on a deforming mesh',
        'Deforming-mesh time refinement: the accumulated physical error converges roughly as Δt², the largest single-step geometric-conservation residual roughly as Δt³, as expected of a second-order integrator. Limited and unlimited reconstructions nearly overlap.',
        'docs/VECTOR_POTENTIAL_RESULTS.md', 'deforming-geometry'),
    'docs/images/vector_potential/gauge_cleaning.png': _f(
        'Gauge cleaning errors on a regular mesh and A_x and B_z snapshots on a jittered mesh',
        'Gauge cleaning: first-order temporal errors of \\(\\mathbf A\\) and \\(\\phi\\) for a longitudinal gauge mode (limited and unlimited overlap), \\(A_x\\) samples on a jittered mesh, its nonzero initial discrete \\(B_z\\) and the later change of \\(B_z\\), on separate colour scales.',
        'docs/VECTOR_POTENTIAL_RESULTS.md', 'longitudinal-gauge-mode'),
    'docs/images/vector_potential/mean_field_boost.png': _f(
        'B_z centroid samples on a fixed and a boosted mesh and their difference',
        'An observed limitation, not a passed invariance test: \\(B_z\\) on a fixed and on a boosted mesh after removing the translation, and their difference, which reaches \\(3.94\\times10^{-5}\\).',
        'docs/VECTOR_POTENTIAL_RESULTS.md', 'observed-limitation-and-next-gate'),
    'docs/images/coupled_2d/brio_comparison.png': _f(
        'Brio–Wu profiles at three resolutions of the early 2D A_z solver against a 1D induction calculation',
        'The early coupled 2D \\(A_z\\) solver on the Brio–Wu shock tube at t = 0.1 with 32, 64 and 128 × 4 cells, against a separate 2048-cell 1D calculation that evolves \\(B_y\\) directly.',
        'docs/COUPLED_2D_RESULTS.md', 'briowu-shock-tube'),
    'docs/images/coupled_2d/vortex_density.png': _f(
        'Early-time Orszag–Tang density on 12², 24² and 48² meshes with a common colour scale',
        'Early-time Orszag–Tang density (t = 0.1) on 12², 24² and 48² fixed periodic meshes with one colour scale (0.14–0.40).',
        'docs/COUPLED_2D_RESULTS.md', 'orszagtang-vortex'),

    # ======================================================== atlas: Alfvén waves and loops
    'docs/images/m1_wave_loop/alfven_subset.png': _f(
        'First bounded subset of the Alfvén ladders for the original profile at N = 32 and 64',
        'The first bounded subset of the Alfvén ladders for the original <span class="nw">paper-global-v2</span> profile at N = 32 and 64: travelling and standing waves, regular and jittered, fixed and comoving.',
        'docs/M1_WAVE_LOOP_RESULTS.md', 'coupled-alfvén-and-loop-subset'),
    'docs/images/m1_wave_loop/alfven_boost_profiles.png': _f(
        'Boosted-minus-base magnetic error for two profiles on regular and jittered meshes',
        'Alfvén boost comparison at N = 32 and 64 for <span class="nw">paper-global-v2</span> and <span class="nw">bulk-frame-v1</span> against the \\(10^{-8}\\) threshold. For the original profile 7 of 16 pairs passed.',
        'docs/M1_WAVE_LOOP_RESULTS.md', 'coupled-alfvén-and-loop-subset'),
    'docs/images/m1_wave_loop/mean_field_boost.png': _f(
        'Spatial and timestep ladders of the boost error for a nonuniform flow with a mean field',
        'Nonuniform flow with mean field (0.3, 0.2, 0.1) under a joint (2, −1, 0) boost: the original profile keeps its boost discrepancy on both ladders, while <span class="nw">bulk-frame-v1</span> stays near roundoff.',
        'docs/M1_WAVE_LOOP_RESULTS.md', 'mean-field-mechanism-and-refinement'),
    'docs/images/m1_wave_loop/loop_subset.png': _f(
        'Weak field loop in coupled MHD: initial potential and after one crossing on fixed and comoving meshes',
        'A weak field loop in coupled MHD on a regular N64 mesh: initial \\(A_z\\) and after one domain crossing on a fixed and on a comoving mesh. Passive translation is a diagnostic reference, not an exact coupled solution.',
        'docs/M1_WAVE_LOOP_RESULTS.md', 'coupled-alfvén-and-loop-subset'),
    'docs/images/m1_wave_loop/loop_diagnostics.png': _f(
        'Loop magnetic energy and three divergence operators at t = 1',
        'Loop magnetic energy and the three divergence operators at t = 1. On the regular N64 loop the least-squares and arithmetic-face RMS stay between \\(10^{-19}\\) and \\(10^{-17}\\); the separately limited face is about \\(10^{-4}\\). Energy retention is 0.937 fixed and 0.99997 comoving.',
        'docs/M1_WAVE_LOOP_RESULTS.md', 'coupled-alfvén-and-loop-subset'),
    M1C + 'alfven_convergence.png': _f(
        'Historical Alfvén spatial packet for two profiles on regular and jittered meshes',
        'Historical spatial packet: magnetic error of travelling and standing waves at t = 1 for <span class="nw">paper-global-v2</span> and <span class="nw">bulk-frame-signal-v1</span>, fixed and comoving, with orders fitted on N = 64/128/256 against the target \\(p\\ge1.8\\). Failures are retained.',
        'docs/M1_COMPLETION_RESULTS.md', 'wave-results'),
    M1C + 'alfven_snapshot.png': _f(
        'Standing Alfvén wave shape at t = 1 on the regular N64 mesh and its numerical residual',
        'Standing Alfvén wave on the regular N64 mesh at t = 1 and its residual on an expanded scale. Joint-boost agreement (largest cell difference \\(9.92\\times10^{-13}\\)) does not remove this discretisation error.',
        'docs/M1_COMPLETION_RESULTS.md', 'wave-results'),
    M1C + 'reviewed_wave_convergence.png': _f(
        'Complete reviewed Alfvén spatial matrix for two profiles',
        'The complete reviewed Alfvén spatial matrix for the original and the signal-completion profile, N = 32–256. Gate: fitted order at least 1.8 on N64/128/256 and N256 relative error at most 0.02; each profile passes 3 of 8 ladders.',
        'docs/M1_COMPLETION_RESULTS.md', 'wave-results'),
    M1C + 'reviewed_wave_boost.png': _f(
        'Heat map of the complete Alfvén boost matrix for two profiles',
        'The complete Alfvén boost matrix (joint boost (2, −1, 0), t = 1): 13 of 32 full-field pairs pass on both scales for the original profile and 31 of 32 for signal completion. Red boxes exceed the \\(10^{-8}\\) relative-L1 gate.',
        'docs/M1_COMPLETION_RESULTS.md', 'wave-results'),
    M1C + 'boost_comparison.png': _f(
        'Magnetic boost differences for Alfvén waves and loops, both profiles',
        'Full coupled boost comparisons, N = 32–256: the magnetic part of the boost difference for Alfvén waves and loops, both profiles, regular and jittered, with a display floor of \\(10^{-17}\\).',
        'docs/M1_COMPLETION_RESULTS.md', 'coupled-loop-results'),
    M1C + 'quick_boost_comparison.png': _f(
        'Partial packet of the magnetic boost comparison at N = 32 and 64',
        'An earlier, partial spatial packet of the same boost comparison with N = 32 and 64 only.',
        'docs/M1_COMPLETION_RESULTS.md', 'coupled-loop-results'),
    M1C + 'temporal.png': _f(
        'Temporal errors of B and the cleaning scalar against timestep on a fixed N64 grid',
        'The N64 fixed-grid temporal packet at t = 1: errors of the physical \\(\\mathbf B\\) and of the cleaning scalar \\(\\phi\\) against a same-grid reference with dt = 0.000025, for both profiles.',
        'docs/M1_COMPLETION_RESULTS.md', 'temporal-observations'),
    M1C + 'heun_temporal.png': _f(
        'Magnetic time errors of the historical endpoint update and a re-evaluated Heun update',
        'Alfvén time comparison (N = 32, t = 0.04): the historical endpoint coupling against a Heun update that re-evaluates every rate. The re-evaluated update has much smaller magnetic time errors, but this alone does not establish uniform second order.',
        'docs/M1_HEUN_RESULTS.md', 'reana-measurement'),
    M1C + 'auxiliary_temporal.png': _f(
        'Magnetic time errors for bin and cubic auxiliary projections, limited and unlimited',
        'Auxiliary-velocity projection and limiting (N = 32, t = 0.04): bin against cubic projection, limited against unlimited. The unlimited jittered standing case keeps sub-second-order magnetic slopes (1.704/1.668 with cubic weights).',
        'docs/M1_AUXILIARY_RESULTS.md', 'completed-reana-measurement'),
    M1C + 'prescribed_loop.png': _f(
        'Prescribed-flow loop potential error and magnetic energy against resolution',
        'Prescribed-flow field loop, kept separate from coupled MHD: potential error and final-to-initial magnetic energy against N on fixed and comoving, regular and jittered meshes.',
        'docs/M1_COMPLETION_RESULTS.md', 'prescribed-flow-loop'),
    M1C + 'loop_snapshots.png': _f(
        'Field-loop snapshots for prescribed flow and coupled MHD on fixed and comoving meshes',
        'Field-loop snapshots on the regular N64 mesh after one crossing: prescribed flow (top) and coupled MHD (bottom). Fixed-grid transport smooths the loop and overshoots locally (largest \\(|B|/B_0\\) 1.1748 and 1.1653); the comoving mesh keeps its shape.',
        'docs/M1_COMPLETION_RESULTS.md', 'prescribed-flow-loop'),
    M1C + 'projected/standing_boost_controls.png': _f(
        'Standing-wave boost error for two limiters at N = 32 and 64',
        'Fixed-cap boost controls of the standing wave at N = 32 and 64: the projected limiter stays below the registered boost limit, the common-factor limiter exceeds it.',
        'docs/M1_PROJECTED_CONTROLS.md', 'measured-improvement'),
    M1C + 'medium_wave_error_components.png': _f(
        'Alfvén error decomposed into amplitude deficit, phase drift and error shares',
        'Measured Alfvén error components at N = 64 for the screened quadratic candidate: wave-mode amplitude deficit, final phase drift and shares of the final squared error (32 medium waves, three snapshots each). The decomposition is diagnostic.',
        'tests/reference/m1_reana_bounded/wave_modes/README.md'),
    M1C + 'probes/irregular_wave_experiments.png': _f(
        'Initial and evolved error of four reconstruction variants for an irregular travelling wave',
        'Irregular travelling wave on a fixed mesh: initial curl error and evolved error at t = 1 for four reconstruction variants. The quadratic fit improves the initial curl, but not necessarily the evolved accuracy.',
        'docs/M1_WAVE_DIAGNOSTICS.md'),
    M1C + 'probes/irregular_wave_error_maps.png': _f(
        'N128 magnetic error maps of four variants on one colour scale',
        'N128 magnetic error maps of the same four variants on one colour scale. The darker matched-cleaning panel improves only at this resolution; its full ladder still fails.',
        'docs/M1_WAVE_DIAGNOSTICS.md'),
    M1C + 'compact/irregular_wave_experiments.png': _f(
        'Initial and evolved error including the compact-derivative experiment',
        'The same comparison with the separately registered compact-derivative experiment added (purple).',
        'docs/M1_COMPACT_RESULTS.md', 'complete-irregular-travelling-wave-ladder'),
    M1C + 'compact/irregular_wave_error_maps.png': _f(
        'N128 error maps including the compact-derivative variant',
        'N128 error maps including the compact variant. The shared scale is set by earlier failed mixed-cleaning experiments, so a darker compact panel is not a full-ladder pass.',
        'docs/M1_COMPACT_RESULTS.md', 'complete-irregular-travelling-wave-ladder'),

    # ======================================================== atlas: Brio–Wu investigation
    M1C + 'shock_energy_failure.png': _f(
        'Thermal energy of the failing cell in three trials, and its fluid and curl energy rates',
        'Jittered Brio–Wu, 256 × 4 cells: cell 253, near the periodic seam, loses all its thermal energy in all three trials, and its fluid and curl energy rates disagree.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'prospective-shared-face-normal-field-experiment'),
    M1C + 'shock_error_mechanism.png': _f(
        'Stencil samples across a kink, the leak into the transverse slope, and a second cell losing pressure',
        'Root cause from archived measurements: five potential samples across a kink, the kink leaking into the transverse slope of \\(\\mathbf B\\), and a separate cell that loses pressure. Two separate errors.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'root-cause-interpretation-two-separate-errors'),
    M1C + 'shock_projected_rate.png': _f(
        'Initial operator compatibility and short projected-rate shock profiles',
        'Projected-rate trial: initial operator compatibility and a short shock at t = 0.01 that keeps positive pressure (jittered minimum 0.06755). The jittered \\(B_x\\) gate still fails (0.113 against \\(10^{-8}\\)).',
        'docs/M1_SHOCK_INVESTIGATION.md', 'prospective-projected-rate-evolution-trial'),
    M1C + 'shock_quadratic.png': _f(
        'Quadratic-curl trial: initial field, B_x error and pressure endpoints',
        'Quadratic-curl trial on the 256 × 4 shock: a smoother initial field and positive pressure endpoints, with the \\(B_x\\) gate still failing. An improvement with trade-offs, not M1 acceptance.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'prospective-quadratic-curl-trial'),
    M1C + 'paper_coupling_audit.png': _f(
        'Minimum pressure for three transverse resolutions and decomposed energy rates of one cell',
        'Paper-formalism audit (jittered Brio–Wu, nx = 256): pressure stability changes with transverse resolution, and in cell 253 the total energy falls much faster than the curl-derived magnetic energy.',
        'docs/M1_SHOCK_INVESTIGATION.md'),
    M1C + 'paper_dissipation.png': _f(
        'Pressure histories, quadratic mode growth and B_x failures for two dissipation trials',
        'Optional paper dissipation, rejected as an M1 repair: pressure histories of two jittered shocks, the growth of quadratic Laplacian modes and the still-failing \\(B_x\\) gate. Both trial profiles were removed.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'measured-dissipation-result-both-candidates-rejected-2026-11-09'),
    M1C + 'paper_pattern_controls.png': _f(
        'Pressure histories for repeated and compressed mesh patterns and the local Voronoi geometry',
        'Repeated-pattern controls: repeating the stretched Voronoi pattern keeps the pressure failure, while compressing it stabilises the short run. Below, the local geometry of cell 253 before and after compression.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'measured-repeated-pattern-result'),
    M1C + 'reconstruction_inputs.png': _f(
        'Bar charts of reconstruction inputs and the initial pressure rate of one cell',
        'Frozen reconstruction controls: a smeared neighbouring \\(B_y\\) drives most of the initial pressure deficit in cell 253. Blue bars are counterfactual Riemann inputs, with no field overwrite or evolution.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'measured-reconstruction-input-result'),
    M1C + 'projection_retry.png': _f(
        'Pressure, convergence, speed-up and remaining B_x failure of the projection retry',
        'Projection retry: a working short-time candidate with a faster projection solve. All 40 bounded runs completed and the cached solve was about ten times faster, but the finer-shock \\(B_x\\) gate still failed.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'measured-projection-retry-2026-11-09'),
    M1C + 'ct_comparator.png': _f(
        'Constrained-transport comparator: pressure failure, B_x departure and wave orders',
        'A full Voronoi constrained-transport comparator, kept as a diagnostic rather than an accepted fix: the jittered shock still loses pressure, cell \\(B_x\\) is not repaired, and jittered-wave orders are shown for comparison.',
        'docs/M1_CT_COMPARATOR.md', 'measured-results-2026-11-09'),
    M1C + 'ct_positivity.png': _f(
        'Coupled conservative limiter for the constrained-transport comparator',
        'A coupled conservative limiter for the comparator: the jittered shock survives to t = 0.04 and a lower-order update restores admissibility, but a smaller timestep still approaches zero pressure.',
        'docs/M1_CT_POSITIVITY.md', 'short-shocks-and-timestep-sensitivity'),
    M1C + 'column_mode_growth.png': _f(
        'Growth of the transverse alternating row mode in v_x, B_y and B_z for the finest shock',
        'The finest Brio–Wu shock (nx = 1024, ny = 4): growth of the transverse alternating row mode in \\(v_x\\), \\(B_y\\) and \\(B_z\\) on regular and column-jittered meshes, base and boosted (issue #24).',
        'docs/M1_SHOCK_INVESTIGATION.md', 'finest-column-boost-failure-24'),
    M1C + 'column_mode_rate_groups.png': _f(
        'Instantaneous growth rates of the transverse mode from x-normal and y-normal faces',
        'Frozen fluid-face contributions to the transverse \\(v_x\\) mode: instantaneous growth rates from x-normal and y-normal faces, regular and column-jittered, base and boosted.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'finest-column-boost-failure-24'),
    M1C + 'hll_shock_comparison.png': _f(
        'Row-mode amplitude and slow-shock profiles for HLLD and HLL',
        'Controlled HLLD/HLL comparison at nx = 1024 × 4: the row mode stays small with HLL, and the slow-shock \\(v_x\\) and \\(B_y\\) profiles at t = 0.1 follow the pinned 1D reference.',
        'tests/reference/m1_column_boost/hll_comparator/README.md'),
    M1C + 'shock_sensor_comparison.png': _f(
        'Shock-only HLLD correction: vortex divergence and column-shock boost errors',
        'A shock-only HLLD correction: the vortex passes its divergence gate, but the column-shock boost still fails.',
        'tests/reference/m1_column_boost/shock_sensor/README.md'),
    M1C + 'pressure_blend_comparison.png': _f(
        'Pressure-weighted HLLD/HLL blend: shock row ranges, profiles, boost errors and vortex divergence',
        'The pressure-weighted HLLD/HLL blend that the accepted profile uses: column-shock row ranges, profiles and boost errors, and the N32 vortex divergence gate. A focused pass at the time; full M1 was still pending.',
        'tests/reference/m1_column_boost/pressure_blend/README.md'),

    # ======================================================== atlas: Orszag–Tang
    M1C + 'hll_vortex_diagnostic.png': _f(
        'Orszag–Tang divergence diagnostics for HLLD and HLL at N = 32',
        'Orszag–Tang, regular N32, t = 0.5: HLL fails the unchanged normalised divergence gate (0.385 against 0.1) where HLLD passes (0.068); two weak-field cells carry 98.35% of HLL’s squared error.',
        'tests/reference/m1_hll_campaign/bounded_failure/README.md'),
    M1C + 'vortex_calibration_gas.png': _f(
        'Orszag–Tang density and pressure from the candidate and Athena++ with normalised differences',
        'Orszag–Tang calibration at t = 0.5 (jitter 0.15, screened quadratic candidate): density and pressure at N128 against Athena++ at N512, both projected onto the registered 64 × 64 bins.',
        'tests/reference/m1_reana_calibration/README.md', 'vortex-calibration'),
    M1C + 'vortex_calibration_magnetic.png': _f(
        'Orszag–Tang B_x and B_y from the candidate and Athena++ with normalised differences',
        'The same calibration for \\(B_x\\) and \\(B_y\\).',
        'tests/reference/m1_reana_calibration/README.md', 'vortex-calibration'),
    M1C + 'pressure_calibration/vortex_calibration_gas.png': _f(
        'Repeated Orszag–Tang gas calibration for the pressure-blend candidate',
        'The N128 calibration repeated for the pressure-blend candidate: density and pressure.',
        'tests/reference/m1_pressure_campaign/reuse_calibration/README.md'),
    M1C + 'pressure_calibration/vortex_calibration_magnetic.png': _f(
        'Repeated Orszag–Tang magnetic calibration for the pressure-blend candidate',
        'The repeated calibration for \\(B_x\\) and \\(B_y\\).',
        'tests/reference/m1_pressure_campaign/reuse_calibration/README.md'),
    M1C + 'pressure_vortex_refinement_gas.png': _f(
        'Orszag–Tang density and pressure at N64 and N128 against Athena++',
        'Pressure-blend candidate on the regular mesh: N64 and N128 against Athena++ N512 for density and pressure, integrated from raw face-plane rectangles into the 64 × 64 bins. A partial record; the N256 gates were pending then.',
        'tests/reference/m1_pressure_campaign/reuse_vortex_reference/README.md'),
    M1C + 'pressure_vortex_refinement_magnetic.png': _f(
        'Orszag–Tang B_x and B_y at N64 and N128 against Athena++',
        'The same partial refinement record for \\(B_x\\) and \\(B_y\\).',
        'tests/reference/m1_pressure_campaign/reuse_vortex_reference/README.md'),

    # ======================================================== atlas: campaign gates
    M1C + 'bounded_screened_gate.png': _f(
        'Short-check orders, vortex diagnostics and shock B_x departure of the screened candidate',
        'Screened quadratic candidate, short checks only: magnetic orders 1.92–1.95 and velocity orders 1.91–2.04 at t = 0.02, jittered vortex diagnostics at t = 0.5 and the shock \\(B_x\\) departure.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'bounded-m1-gate-for-the-screened-candidate-2026-11-09-issue-21'),
    M1C + 'medium_screened_gate.png': _f(
        'Medium-suite magnetic errors, coarse orders and boost residuals of the screened candidate',
        'All 48 medium evolutions of the screened candidate complete at t = 1. Coarse N32→N64 orders are 1.565–1.769, a diagnostic only since the gate fits N64/128/256; boost residuals are far below their limits.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'full-bounded-gate-and-mean-field-results-2026-11-10'),
    M1C + 'pressure_short_gate.png': _f(
        'Short-stage orders and diagnostics of the pressure-blend candidate',
        'The pressure-blend candidate passes all four short stages (magnetic orders 1.92–1.95 at t = 0.02).',
        'tests/reference/m1_pressure_campaign/short/README.md'),
    M1C + 'pressure_medium_gate.png': _f(
        'Medium-suite results of the pressure-blend candidate',
        'Pressure blend: all 48 medium evolutions complete at t = 1, with magnetic errors, coarse orders and the largest boost residuals.',
        'tests/reference/m1_pressure_campaign/README.md', 'complete-bounded-gate-and-medium-measurements'),
    M1C + 'pressure_loop_followup.png': _f(
        'Loop boost residual over time and the final cell-centre magnetic difference',
        'N64 jittered fixed-mesh loop: the boost comparison passes, although the accepted step counts differ (5481 and 5482). Right: the final cell-centre magnetic difference.',
        'tests/reference/m1_pressure_campaign/loop_followup/README.md'),
    M1C + 'pressure_shock_reference.png': _f(
        'Brio–Wu profiles and scaled reference error ladders for the pressure blend',
        'Pressure-blend Brio–Wu at t = 0.1: primary reference and refinement checks pass for density, pressure, \\(v_x\\) and \\(B_y\\) on regular and column meshes.',
        'tests/reference/m1_pressure_campaign/reuse_shock_reference/README.md'),

    # ======================================================== atlas: comparator profiles
    M1C + 'hll/alfven_convergence.png': _f(
        'HLL wave ladders including a failed irregular order and incomplete families',
        'Historical HLL wave ladders: the finest-three order fails on the irregular mesh and some families are incomplete. Of 184 planned cases, 119 completed, 8 were stopped externally and 57 were not executed.',
        'docs/M1_HLL_RESULTS.md', 'wave-convergence-a-retained-failure'),
    M1C + 'hll/alfven_boost_temporal.png': _f(
        'HLL boost comparisons and an unexecuted temporal ladder',
        'HLL physical boost comparisons and the explicitly unexecuted temporal ladder.',
        'docs/M1_HLL_RESULTS.md', 'wave-convergence-a-retained-failure'),
    M1C + 'hll/passive_loop.png': _f(
        'Prescribed-flow loop error and magnetic energy retention for the HLL transport',
        'Prescribed-flow loop with isolated potential transport: error and magnetic-energy retention.',
        'docs/M1_HLL_RESULTS.md', 'prescribed-flow-loop-and-briowu'),
    M1C + 'hll/brio_profiles.png': _f(
        'Brio–Wu row-mean profiles of the HLL profile against the Athena reference',
        'Brio–Wu (γ = 2, t = 0.1) at nx = 256, 512 and 1024 against the Athena 8192 reference; curves are row means.',
        'docs/M1_HLL_RESULTS.md', 'prescribed-flow-loop-and-briowu'),
    M1C + 'hll/vortex_density.png': _f(
        'Orszag–Tang density of Athena and three Rust resolutions on identical bins',
        'Orszag–Tang at t = 0.5: Athena 512 and Rust N64, N128 and N256 on identical 64² bins and colour limits.',
        'docs/M1_HLL_RESULTS.md', 'orszagtang-at-t5'),
    M1C + 'hll/vortex_errors.png': _f(
        'Orszag–Tang reference errors against unchanged finest-grid limits',
        'Orszag–Tang reference errors at t = 0.5 for density, pressure, \\(B_x\\) and \\(B_y\\), regular and jittered, against unchanged finest-grid limits.',
        'docs/M1_HLL_RESULTS.md', 'orszagtang-at-t5'),
    M1C + 'matched/alfven_convergence.png': _f(
        'Matched-profile wave convergence',
        'Wave convergence of the matched profile. The interrupted study preserves 189 completed, 8 externally stopped and 59 unexecuted cases of 256 planned.',
        'docs/M1_MATCHED_RESULTS.md', 'waves'),
    M1C + 'matched/alfven_boost_temporal.png': _f(
        'Matched-profile boost comparisons and an unexecuted temporal packet',
        'Matched profile: completed boost comparisons and the unexecuted temporal packet.',
        'docs/M1_MATCHED_RESULTS.md', 'waves'),
    M1C + 'matched/passive_loop.png': _f(
        'Matched-profile prescribed-loop errors and energy',
        'Matched profile: prescribed-loop error and magnetic energy.',
        'docs/M1_MATCHED_RESULTS.md', 'prescribed-loop-and-shock'),
    M1C + 'matched/brio_profiles.png': _f(
        'Matched-profile Brio–Wu profiles against the independent reference',
        'Matched profile on Brio–Wu against the independent Athena 8192 reference.',
        'docs/M1_MATCHED_RESULTS.md', 'prescribed-loop-and-shock'),
    M1C + 'matched/vortex_density.png': _f(
        'Matched-profile Orszag–Tang density on identical bins',
        'Matched profile: Orszag–Tang density on identical bins and colour limits.',
        'docs/M1_MATCHED_RESULTS.md', 'orszagtang'),
    M1C + 'matched/vortex_errors.png': _f(
        'Matched-profile vortex reference errors',
        'Matched profile: vortex reference errors against unchanged limits.',
        'docs/M1_MATCHED_RESULTS.md', 'orszagtang'),

    # ======================================================== atlas: M1 performance
    M1C + 'projection_cache.png': _f(
        'Projection cache timings, thread scaling and CPU utilisation on REANA',
        'Projection cache and threading on REANA: with 12 threads the N128 standing wave took 73.55 s instead of 147.03 s, and the scientific outputs were identical in all seven comparisons.',
        'docs/M1_SHOCK_INVESTIGATION.md', 'verified-projection-cache-and-threading-results'),
    M1C + 'threading_scaling.png': _f(
        'Speed-up of mesh construction, time evolution and total runtime against thread count',
        'Thread scaling on shared REANA nodes (N64 and N128): mesh construction scales well, and twelve threads give the best total time.',
        'docs/THREADING_RESULTS.md', 'measured-scaling-and-completed-n256-run'),

    # ======================================================== atlas: static 3D
    'docs/images/geometry3_actual_20261123/case0048/mesh3d.png': _f(
        'Three views of a recorded 8-cell periodic 3D Voronoi geometry',
        'A recorded 8-cell periodic 3D geometry from the same executable, in all unwrapped periodic owner charts.',
        'docs/galaxy/STATIC_GEOMETRY_VISUALIZATION.md'),
    'docs/images/geometry3_actual_20261123/case0228/mesh3d.png': _f(
        'Three views of a bounded oblique two-cell partition',
        'A bounded oblique partition with two cells and their shared face.',
        'docs/galaxy/STATIC_GEOMETRY_VISUALIZATION.md'),
    'docs/images/m2b_operators/fourier_convergence.png': _f(
        'Quadratic curl accuracy and face-mean divergence on regular and jittered 3D meshes',
        'Original O02 measurements: quadratic-curl accuracy (order 1.93 regular, 1.63 with 15% jitter) and face-mean divergence at 8³–32³.',
        'docs/galaxy/M2B_STATIC_OPERATORS.md', 'original-o02-measurements'),
    'docs/images/m2b_operators/o01_stencil.png': _f(
        'A 3D stencil reconstructing the field of a quadratic potential',
        'Polynomial reproduction: for \\(\\mathbf A=(0,0,xy)\\) on a bounded Cartesian stencil, the field reconstructed at the central centroid is (0.625, −0.625, 0) with a largest component error of \\(2.22\\times10^{-16}\\).',
        'docs/galaxy/M2B_STATIC_OPERATORS.md', 'polynomial-reproduction'),

    # ======================================================== atlas: M2c
    'docs/images/mesh_motion/rigid_sequence.png': _f(
        'Four times of a rigidly translating 2D mesh with comoving tracers',
        'Rigid translation at four times: mesh and fluid move together, with gas velocity (0.4, −0.2, 0.3) and in-plane mesh velocity (0.4, −0.2).',
        'docs/MESH_MOTION_VISUALIZATION.md'),
    'docs/images/mesh_motion/deform_sequence.png': _f(
        'Four times of a deforming 2D mesh with stationary tracers, coloured by cell area',
        'A mesh deforming around gas at rest: generators follow a prescribed velocity while the tracers stay put; colour gives each cell’s area relative to its initial value.',
        'docs/MESH_MOTION_VISUALIZATION.md'),
    'docs/images/mesh_motion_3d_preview/moving_mesh_3d.png': _f(
        'Three stages of prescribed 3D Voronoi mesh motion with a highlighted cell',
        'Three stages of the prescribed 3D motion of 27 generators, with one cell highlighted; no fluid or magnetic evolution.',
        'docs/MESH_MOTION_3D_PREVIEW.md'),
    'docs/images/m2c_moving/tessellation-face-birth.png': _f(
        'Three sections through a bisector showing separation, point contact and a new triangular face',
        'Birth of a shared face in a five-generator mesh: separation at t = 0, point contact at t = 1/2, and a triangular face of area 1/192 at t = 1, whose two polygon loops wind in opposite directions.',
        'docs/galaxy/DYNAMIC_TESSELLATION_3D.md', 'measured-results'),
    'tests/reference/m2_transient_face_mass/790d0cab73/mass.png': _f(
        'Absolute mass through a transient face against perturbation depth, and signed mass for six axis orders',
        'Mass through the transient face: absolute transported mass against perturbation depth (line: one orientation; band: all shifts and axis orders) and signed mass per integrated area for six axis orders.',
        'benchmarks/m2/events/MASS.md', 'measured-mass-transport'),
    'docs/images/m2c_moving/oblique-wave-initial-fields.png': _f(
        'Oblique Alfvén wave on three regular grids at time zero',
        'The oblique Alfvén wave at initialisation on 8³, 16³ and 32³ regular meshes: shared-face curl against analytic cell averages along one periodic line (full-mesh L1 per amplitude 0.639, 0.132 and 0.011).',
        'benchmarks/m2/alfven/README.md', 'measured-fixed-mesh-initial-states'),
    'docs/images/m2c_moving/transport-fourier-response.png': _f(
        'Complex amplitude ratios of six potential modes for four transport schemes',
        'One crossing changes amplitude and phase: complex amplitude ratios of six potential modes on fixed jittered 8³ and 16³ grids for four transport schemes. Radius is retained amplitude, angle is phase error, and (1, 0) is exact.',
        'benchmarks/m2/advection/COMPACT_UPWIND_POINT.md', 'measured-fixed-pair'),
    'docs/images/m2c_moving/f01-deforming-n16.png': _f(
        'Native and analytic field and vector error on three sections of a deforming 16³ mesh',
        'The original-transport crossing at 16³: whole-volume relative error 0.2296 after 246 Heun steps.',
        'benchmarks/m2/advection/EVOLUTION.md', 'measured-full-crossing-fields'),
    'docs/galaxy/results/m2c_smooth_step/advection.png': _f(
        'Computed against analytic cell-average field for a helix on 27 and 64 cells, and timestep refinement',
        'An advected helix on 27 and 64 moving cells: computed against analytic cell-average field components, and timestep refinement on 27 cells at a second-order slope.',
        'docs/galaxy/M2C_SMOOTH_STEP.md', 'time-refinement-and-spatial-error'),
    'docs/galaxy/results/m2c_spatial/04013e0b2e/convergence.png': _f(
        'Spatial magnetic error and the effect of halving the timestep for the translating helix',
        'Spatial convergence of the translating helix and the RMS field change when the timestep is halved: \\(4.45\\times10^{-7}\\), \\(1.90\\times10^{-7}\\) and \\(7.88\\times10^{-8}\\) at 8³, 16³ and 32³.',
        'docs/galaxy/M2C_SPATIAL_REFINEMENT.md', 'spatial-convergence'),
    'docs/galaxy/results/m2c_stationary/9a77e38fee/field.png': _f(
        'Evolved B_z, stationary analytic cell averages and signed difference on a moving 32³ mesh',
        'The stationary helix on the moving 32³ mesh: evolved \\(B_z\\), analytic cell averages and their signed difference on its own scale.',
        'docs/galaxy/M2C_STATIONARY_HELIX.md', 'measured-laboratory-frame-field'),
    'docs/galaxy/results/m2c_temporal/9d1c92a4f8/temporal-4.png': _f(
        'Predictor and final magnetic errors for two integrators on 4³ deforming cells',
        'The temporal comparison repeated on 4³ deforming cells (measured Heun orders 2.00–2.04).',
        'docs/galaxy/M2C_TEMPORAL_REFERENCE.md', 'measured-temporal-convergence'),
    'docs/galaxy/results/lloyd3_shear/centering.png': _f(
        'Generators and centroids after five Lloyd passes, and centroid offsets with and without regularisation',
        'Predictive Lloyd regularisation on a sheared 3D mesh: generators and centroids after five passes, and each cell’s centroid offset with plain fluid advection and with five Lloyd passes.',
        'docs/galaxy/LLOYD_REGULARISATION.md', 'measured-shear-step-on-reana'),

    # ======================================================== atlas: M3
    'docs/images/m3_parallel/eight-cpus.png': _f(
        'Relative speed of 21 solver families for three eight-CPU MPI and thread layouts',
        'Eight CPUs on one REANA node: speed of 21 solver families for 2 × 4, 4 × 2 and 8 × 1 ranks × threads, relative to one rank with eight Rayon threads. All layouts produced identical scientific files.',
        'docs/M3_SINGLE_NODE_EXTENSION.md', 'production-solver'),
    'docs/images/m3_parallel/gravity-threading.png': _f(
        'Direct-gravity force-stage time against threads and for four eight-CPU layouts',
        'Direct gravity with MPI, OpenMP and Rayon: for 2,048 particles the Rayon force stage takes 74.6 ms on one thread and 9.9 ms on eight.',
        'docs/M3_SINGLE_NODE_EXTENSION.md', 'direct-gravity-kernel-with-openmp-and-rayon'),
    'docs/images/m3_parallel/sparse-halos.png': _f(
        'Remote payload saved by sparse halos and median wall time for five eight-rank cases',
        'Sparse halo exchange on eight MPI ranks saves 66.9–93.3% of the remote payload in five mesh and field cases.',
        'docs/M3_SPARSE_HALOS.md', 'reana-results-on-november-28-2026'),

    # ======================================================== atlas: gravity and refinement
    'docs/galaxy/results/g1_gradient_20261126/gradient-ladder-full.png': _f(
        'Relative force error against successively halved energy-difference spacings for five separations',
        'Gravity from the change in potential energy: relative force error as the energy-difference spacing is halved, for five pair separations. Roundoff takes over after the minimum; the independently bounded difference before rounding still meets the registered limit.',
        'docs/galaxy/G1_FORCE_GRADIENT.md', 'measured-reana-results'),
    'docs/galaxy/results/g1_gradient_20261126/gradient-ladder.png': _f(
        'The same force-error ladder on a wider error axis',
        'The first published rendering of the same ladder (commit 6712d6f); the full-range figure followed in 556c10d.',
        'docs/galaxy/G1_FORCE_GRADIENT.md'),
    'docs/images/orszag_tang_mesh/refinement-snapshots.png': _f(
        'Four snapshots of the adaptively refined mesh in the periodic unit square',
        'One orbit of local refinement in four stills (t = 0.128, 0.256, 0.768 and 1.372); the blue circle requests finer cells, the red circle coarser ones.',
        'docs/galaxy/ORSZAG_TANG_MESH_MOVIE.md'),
}

MOVIES = {
    'mesh-motion': (
        'Animation of a periodic Voronoi mesh translating with the flow beside one deforming around tracers at rest',
        'The moving mesh during integration: 64 periodic Voronoi cells translating with a uniform flow (left) and deforming around a fluid at rest (right). Orange triangles are massless tracers added in post-processing.',
        'docs/MESH_MOTION_VISUALIZATION.md', True),
    'moving-mesh-3d': (
        'Animated cutaway of a 3D Voronoi mesh whose 27 generators move on prescribed periodic paths, with one cell highlighted',
        'A kinematic 3D preview: 27 generators follow prescribed periodic paths, and a cutaway follows one highlighted cell through a full cycle. No fluid or magnetic field is evolved.',
        'docs/MESH_MOTION_3D_PREVIEW.md', True),
    'orszag-tang-refinement': (
        'Two moving Voronoi meshes side by side in the Orszag–Tang velocity field; the right one refines inside a blue circle and coarsens inside a red one',
        'Local refinement following the Orszag–Tang vortex. Both meshes start from the same 1,152 generators and follow velocities recorded from one 64 × 64 planar MHD run. The left mesh keeps its cells; the right one splits and removes generators as the blue (finer) and red (coarser) circles orbit. At t = 0.768 the median cell area in the red circle is 11.45 times that in the blue one. The polygons replay the flow; gas and magnetic fluxes were evolved on the fixed grid.',
        'docs/galaxy/ORSZAG_TANG_MESH_MOVIE.md', False),
    'merger-particles-density-voronoi': (
        'Three synchronised panels of a galaxy merger: 3D particle positions, projected surface density and a cutaway of the Voronoi cells',
        'Two equal-mass galaxies of 100 particles each merge under direct gravity: particles, projected density and the 3D Voronoi cells reconstructed from their positions, all from the same 321 snapshots. At the end the innermost 100 particles include 49 from one progenitor and 51 from the other, and a run with half the timestep reproduced the sustained core overlap.',
        'docs/galaxy/NBODY_MERGER_100.md', False),
    'merger-particles': (
        'Particle positions, projected mass density and core separation of two merging 100-particle galaxies',
        'The same run with particle positions, projected mass density and the separation of the two cores (equal masses, fixed Plummer softening).',
        'docs/galaxy/NBODY_MERGER_100.md', False),
    'knowledge-graph-evolution': (
        'Animation of the knowledge graph and the code growing together from 3 to 30 November 2026',
        'The literature and the code growing together, one frame per six hours from 3 to 30 November 2026.',
        'docs/KNOWLEDGE_GRAPH.md', False),
}
