# Inputs ledger

What our constructions still **supply by hand**. The aim of the programme is to shrink this list (README guiding
principle: do not put in what we are trying to explain). Every plan names the inputs it assumes and the one it tries
to remove or test; a study that removes an input updates its row in its record PR.

Starting state, 2026-12-31, from Model G, Model Gc and the CVM (studies are Model-Gc EX-GC numbers unless marked).
Status: **supplied** (put in by hand), **partly derived** (derived in a restricted model or under a stated
identification), **derived** (follows from more basic rules here, with the conditions stated).

| # | Input | How earlier work supplied it | Main records | Goal | Status |
|---|---|---|---|---|---|
| 1 | Number of dimensions (3+1) | Chosen: cubic lattices, 4D Poisson-Delaunay networks | GC104-106, GC133, GC137 | 2 | supplied |
| 2 | Signature and a time direction | Mostly Euclidean with continuation; real time via assumed tick rule | GC135, GC180 R0b, GC197, GC208 | 3 | supplied (GC208: link laws need a time direction to decide) |
| 3 | Adjacency (who neighbours whom) | Lattice or Delaunay rule; first selection screens | GC161-162, GC236-239 | 2, 9 | supplied; GC239 rules pick short links but lose locality over time |
| 4 | Point statistics of the substrate | Poisson sprinkling (also min-distance variants) | GC128, GC133, GC147-153 | 1, 2 | supplied |
| 5 | Volume unit (one event = one unit of proper 4-volume) | "Number = volume" assumed | GC121, GC128, GC144, GC209 | 3, 4 | supplied |
| 6 | Clock rate / lapse = event (tick) rate | Assumed counting rule | GC35, GC37B, GC180 R0b | 3 | supplied (gives redshift and factor-2 bending) |
| 7 | Causal order of events | Lattice time slices; any-order ticking imposed as a rule | MG104+, GC31A, GC194, GC198 | 3 | supplied (GC194 derives a constraint and the −3 ratio conditional on order independence) |
| 8 | Classical records (what counts as an observed event) | A readout was specified in the models | none | 1, 8 | supplied (Xu 2026 Sec. 5 gives exact-model mechanisms) |
| 9 | Fixed microscopic population | Fixed in the phase model. Regrouping is one proposal. A definite constituent count may itself be emergent | GC209-226 | 1 | supplied |
| 10 | Vacuum state (which ground state, how energy is zeroed) | Local normal ordering, then fixed-count cancellation | GC85-86, GC121 | 4 | partly derived (at fixed count a constant per event cancels in configuration comparisons. The volume identification and fluctuation amplitude remain open) |
| 11 | Matter content (species, spins, counts) | Chosen per study. The six-scalar comparison concerns the original curved-cell Wilson prescription only | GC203, GC206, GC207, GC227–230, GC235 | 4, 5 | supplied; net sign of G depends on the mix |
| 12 | Regulator (Pauli-Villars partners, Wilson strength) | Signed partner fields; Wilson r chosen | GC118-126, GC152-153, GC231-233 | 7 | supplied (GC231-233: r not fixed by positivity or by partners) |
| 13 | Sign of G | Depends on field content and curvature coupling | GC180, GC194, GC205–208, GC227–230 | 6 | partly derived for specified operators. A universal sign remains open. |
| 14 | Coupling (counting) rule for matter and light | Counting rule U, then geometric weights | GC97-101, GC128 | 4, 6 | partly derived (one rule fits hops, mass, gauge, light and contacts on the labelled lattice) |
| 15 | Local frame for spinors (vierbein, spin connection) | Supplied per cell | GC116, GC130-131, GC139 | 2, 5 | supplied |
| 16 | Particles (localized massive bodies) | Skyrme knots and defects put in; vacuum-made bags fragile | GC75-96, GC164-171 | 5 | supplied (no spontaneous gap in the signed CVM vacuum) |
| 17 | Evolution parameter | External step order, simulation time or update schedule | GC216–239 | 3 | supplied. Separate computational sequencing from measured duration. |
| 18 | Interaction mechanism | Hopping, exchanges and allowed link changes | GC159, GC238–239 | 1, 9 | supplied. Explain why these processes are allowed. |
| 19 | Quantum structure | Hilbert space, complex amplitudes, measurement and evolution laws in quantum models | GC32A, GC210 | 1, 4 | supplied when used. Its origin is open. |
| 20 | Information and distinguishability | Chosen states, partitions, sampling and readout precision | GC222–224, GC236 | 1, 8 | supplied. Identify which differences are physically readable. |
| 21 | Initial and boundary conditions | Prepared order, source profiles and box boundaries | GC216–219 | 1, 3 | supplied. Vary them to test dependence. |
| 22 | Fundamental scales and constants | Unit spacing, clock calibration, mass and conversion scales | GC123, GC159-P25, GC231–233 | 6, 7 | supplied. Separate unit conventions from dimensionless predictions. |
| 23 | Observable degrees of freedom | Chosen probes and accessible sectors | GC210, GC236–237 | 2, 9 | supplied. Identify a measurement available to an internal observer. |
| 24 | Symmetries and conservation laws | Imposed symmetry groups, conserved norms and degree budgets | GC194, GC211–215, GC238 | 1, 7 | supplied unless derived for the stated model. |

## How to use this ledger
- A plan quotes the row numbers it assumes and the row it attacks.
- "Removing" an input means deriving it without replacing it by an equivalent calibration, projection or geometric
  input (the convention of Xu 2026, Sec. 2).
- Add a row when a study discovers that something was being supplied silently.
