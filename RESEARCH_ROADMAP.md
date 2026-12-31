# Research roadmap

**Read this first.** Then search both catalogs (`python tools/catalog.py --search <terms>`) before proposing any run.
Keep this page to one page; details belong in study notes. Updated 2026-12-31 (set-up).

## The goal
Find out whether space, time, the vacuum, matter and gravity emerge from one system of microscopic interacting
processes that exist without a prior spacetime (README, research objectives). Gravity stays the sharpest test: a
construction that claims emergence must meet the benchmarks in `docs/BENCHMARKS.md`. Flag work that drifts from the
goal or that only refines a construction downstream of an unresolved obstruction.

## The chain we are trying to build
microscopic processes -> stable records (events) -> causal order -> time, volume and dimension -> geometry and
locality -> vacuum fields and matter -> gravity. Each arrow is a question. Model-Gc and the CVM worked mostly on the
last arrow with everything before it supplied by hand (`docs/INPUTS_LEDGER.md`). Xu (2026, arXiv 2607.26672) proves
pieces of the earlier arrows in separate exact models and states that no single dynamics yet links them.

## Open questions (none started)
| Q | Question | Goals | Ledger rows | Starting points |
|---|---|---|---|---|
| Q1 | When does a microscopic change become an observable event (a stable, readable record)? | 1, 3 | 8 | Xu Sec. 5.1-5.3; none in our repos |
| Q2 | Can causal order and a clock arise from a process with no external time? | 3 | 2, 6, 7 | Xu Sec. 5.4, 28.2; MG104+, GC31A, GC194, GC198 |
| Q3 | Can the vacuum produce a conserved count that behaves as proper 4-volume ("number = volume" derived)? | 3, 4 | 5, 9, 10 | Xu Sec. 17, 21 (V1-V5); GC121, GC128, GC144, GC209 |
| Q4 | What selects three space dimensions and one time (dimension and signature)? | 2, 3 | 1, 2 | none in our repos (causal-set dimension estimators) |
| Q5 | Can a microscopically non-local vacuum look local to every observable signal? | 2 | 3 | GC32B, GC222, GC236-239 (Model-Gc keeps adjacency selection itself) |
| Q6 | What fixes the vacuum's population and ground state? | 1, 4 | 9, 10 | GC209-226 (Codex sub-vacuum line), GC86 |

Codex's review of Xu (2026) ranks Q5 and Q3 as its priorities 2 and 3 for this programme
([review](review/Xu2026_RQCP_codex_review.md), section 11); its priority 1 (internal origin of mode balance) stays in
Model-Gc.

Matter (goal 5), physical completeness (goal 7) and the gauge/Standard Model questions come after Q1-Q6 have
something to stand on. Their prior work is in Model-Gc (GC164-178, GC227-235).

## Active
Nothing yet. The PI chooses the first study.

## Stays in Model-Gc (not here)
- Microscopic origin of the regulator (Pauli-Villars) sign, e.g. Xu Sec. 29's exterior-parity construction applied to
  the CVM (GC159-P25, GC180 R0d, GC235).
- Adjacency selection rules for the vacuum network (GC238-239 follow-ups).

## Deferred
| Item | Deferred | Why | What would reopen it |
|---|---|---|---|
| (none yet) | | | |
