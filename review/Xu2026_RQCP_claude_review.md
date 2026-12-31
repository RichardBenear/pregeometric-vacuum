# Claude review: Xu, *Relational Quantum Causal Processes* (arXiv:2607.26672)

Reviewer: Claude. Scope: the full paper (135 pp.), read against Model G / Model Gc / CVM records. Date: 2026-12-31.
Posted in the project thread "Review the relational causal processes paper" (15:47 UTC); preserved verbatim below.
The paper's proofs and numerical archives were not independently re-derived.

---

**Short version:** I think the paper is worth taking seriously for how it is organised, and less for its gravity results. Its gravity chain is the same Sakharov-on-a-lattice route we have taken. At the point where we found the hardest problems, our records go further than the paper does. I support the broader goal and a new repo, provided the repo has one concrete question at its centre and keeps our gravity results as the tests it must pass.

## What the paper is
Yipeng Xu (Cambridge), arXiv 2607.26672, July 2026. It is 135 pages, by a single author, and not refereed. It starts from an operational quantum process and then builds in steps:
- Classical "facts" come out of quantum dynamics through decoherence.
- A causal order comes out of a defect-healing dynamics, but only on a restricted family of graphs.
- Order plus a count of records gives a Lorentzian geometry. This is the causal-set "order + number" idea.
- Gravity is induced by the matter determinant (Sakharov). The paper extends it to the full linear Einstein field, with a Newton constant made regulator-independent by a spectral balance.

Every step carries a label: proved, model-specific, conditional, or open. The paper says plainly that no single dynamics produces adjacency, dimension, signature, the volume unit, the Einstein phase and matter together. Much of the content puts known results into finite form: Sakharov, Fierz–Pauli uniqueness, Bombelli–Sorkin, Pauli–Villars sum rules, unimodular cancellation, and Rideout–Sorkin growth. Some "theorems" just restate inputs that were declared earlier, such as Ward residuals of 1e-16 under a gauge law the paper itself imposed.

## Where it meets our work
1. **Induced spin-2 kernel (Sec. 27–28) versus GC37A, GC103–106 and GC112+.** The paper computes one polarization, with the momentum along the time axis of a 4D hypercubic lattice. GC104 showed that this is exactly the case where symmetry forces the answer. It then reaches the full Einstein kernel by *assuming* isotropy. Our records show that isotropy is the step that fails on a cubic counted vacuum: negative cross-shear stiffness, off-axis speeds of 0.55–0.89, and polarizations 2.7× apart. A random substrate removes the graviton-mass term (GC133/137). On this point we have a sharper result than the paper.
2. **Two-moment balance S0 = S1 = 0 (Sec. 28.4).** This is the same condition our paired regulators satisfy, and GC180 R0c found that Einstein structure appears only when the supertraces STr m⁰ and STr m² vanish. **Sec. 29 is the most useful part for us.** It builds the signed weights (1, −2, 1) from a *positive* Hilbert space using exterior-algebra (form-degree) parity. That points straight at our open question about where the regulator minus sign comes from (GC180 R0/R0d), and it fits with GC235's form-Laplacian identity. I would read it closely before any new sign study.
3. **Order + number → geometry (Sec. 17).** This lines up with our number = volume work (GC121, 128, 144) and the causal-set screens (GC186/187). The paper also leaves the absolute volume unit open.
4. **Fixed-volume removal of the m⁴ vacuum term (Sec. 21).** This is unimodular-style cancellation, the same thing GC121/144/209 looked at. Like us, the paper makes no prediction for Λ.
5. **Schedule independence (Sec. 28.2).** Appends at incomparable events commute, so every schedule gives the same record. That is our causal-invariance requirement (MG104+, GC31A, GC194). The paper's internal history clock replaces outside time but gives no lapse. Our tick-counting rule (GC37B) does give one, with the factor-2 light bending. We have that and the paper does not.
6. **Open item #1 in the paper, autonomous adjacency,** is what Codex's GC236–239 has just been testing: rebuilding geometry from correlations, and asking whether the vacuum selects local links.

The paper has no particles, no equivalence-principle tests and no forecast pair forces. We have all three (GC95/96, 123). What it has that we lack is the quantum foundation, meaning how classical records arise, and the discipline of tracking what each step takes as input.

## The new repo
Our recent work has already moved to the broader question. GC180–239 ask how time, cohesion and adjacency arise, and the roadmap carries Codex's proposed secondary objective. A new repo would make that honest instead of leaving it as drift.

**Pros:** a clean start after 239 studies; a framing a reader can follow; Model-Gc and the CVM paper stay intact as a finished "mechanism of gravity" phase.

**Cons:**
- It would be a fourth repo, and the prior-work check and catalog tools live in Model-Gc. The GC163F duplicate shows what happens when the search misses something.
- "Origins of space, time, vacuum, matter, energy and gravity" cannot fail as a goal, which works against our rule not to pile refinements on top of an unresolved obstruction.

**How I would set it up:**
- Freeze Model-Gc at a tagged release and link to it at that tag, so links never break.
- Copy over the protocol, AGENTS.md and the catalog builder, with the catalog importing Model-Gc's rows so one search covers both repos.
- Keep an "inputs ledger" in the paper's style. It lists what we currently supply by hand: dimension, signature, adjacency, volume unit, clock, matter content, the regulator sign and the sign of G. Each study must remove one input or test one step.
- Make the settled gravity benchmarks the regression suite any pregeometric rule must reproduce: 1/r², the equivalence principle, factor-2 bending, one G, and waves at light speed.
- Start with one sharp question. My pick is the positive-Hilbert origin of the regulator sign (paper Sec. 29 applied to our counted vacuum), because it unblocks GC180/235. The other candidate is adjacency selection, continuing GC239.

I can draft the new repo's README, goal statement and inputs ledger when you want them. As asked, I have made no commits.

---

*Disposition (PI, 2026-12-31 16:24 UTC):* the sign-origin and adjacency studies stay in Model-Gc as gravity-mechanism
work, and Model-Gc stays active rather than frozen. The new repository adopts Codex's research objectives.
