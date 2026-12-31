# Benchmarks from the earlier programmes

Results any construction here must reproduce before it claims to give gravity, a light cone or matter. If a check is
not made, the note says which ones were skipped. Links are pinned to Model-Gc commit
`665a1dcd2d4bf329691218e081d5e7acd5436807` (2026-12-30). Strength follows Model-Gc's roadmap.

| # | Benchmark | Value or test | Main records | Strength |
|---|---|---|---|---|
| B1 | Weak-field metric from clock/coincidence counting: light bending twice the Newtonian value, Shapiro delay | bending ratio 2.04 (2.00-2.08) | [GC37B](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC37B) | Strong (rule supplied) |
| B2 | Inverse-square attraction between two bound bodies, direction independent | slope -2.007, direction spread 3e-4 | [GC95](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC95) | Strong (regular lattice) |
| B3 | Equivalence principle: active = passive = inertial mass for relaxed and stressed bodies | gap ~h^2, frozen third-law forecast to 0.017% | [GC96](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC96), [GC123](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC123) | Strong (couplings assumed) |
| B4 | One Newton constant for the scalar (clock) and tensor sectors | ratio 0.2490 vs GR 0.25; 0.996 converged | [GC112](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC112), [GC134](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC134) | Strong (labelled lattice) |
| B5 | Tensor waves at light speed carrying the static G | speed 1.0007 c, G_rad/G_N 1.026 -> 1.004 | [GC132](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC132), [GC135](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC135) | Supported (Euclidean continued) |
| B6 | No ghost below the regulator threshold | positive spectral weight | [GC118](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC118), [GC126](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC126) | Accepted by PI |
| B7 | No graviton mass (uniform-shear term) on random substrates; relabelling invariance | consistent with 0 (0.4% of grid) | [GC133](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC133), [GC137](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC137), [GC141](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC141) | Strong (tested constructions) |
| B8 | Isotropy: a cubic counted vacuum is anisotropic for spin-2 (what any regular substrate must beat) | off-axis speeds 0.55-0.89 | [GC104](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC104)-[GC106](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC106) | Strong (negative) |
| B9 | Homogeneous sector gives Friedmann with Newton's G; Lambda as integration constant under number = volume | scale term -5.94 vs EH -6 | [GC179](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC179), [GC121](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC121) | Conditional |
| B10 | Photon dispersion: no linear-in-energy term on random substrates (Fermi/LHAASO-type bound) | none detected | [GC143](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807/results/EX-GC143) | Supported |

## Known failures to remember (do not rediscover)
- Model G as written: stationary particles have zero net G (no long-range gravity). ModelG EX002-EX007.
- Absorption/drag gravity defines a rest frame (GC17-25). Scalar gravity bends no light (GC26).
- CRR rule catalogue: no order-free persistent particle rule with rejoining branches (GC36A-C).
- Fixed-time CDT does not impose the gravitational constraint (GC122). Everpresent Lambda amplitude ~100x too large (GC144-146).
- One ordinary fermion repels on random 4D networks; the net sign depends on the field mix (GC202-207).
