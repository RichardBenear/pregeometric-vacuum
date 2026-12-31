# Pregeometric Vacuum Project (PVP)

**PI:** Richard Benear. **AI collaborators:** Claude, ChatGPT / Codex (roles per [`RESEARCH_PROTOCOL.md`](RESEARCH_PROTOCOL.md)).
Started 2026-12-31 as the successor programme to Model G, Model Gc and the Counted-Vacuum Model (CVM). Every model
here is our construction unless a source is cited.

> Distinguish what exists microscopically from what an observer within the system can measure.
> A microscopic connection need not transmit an observable signal.

## Start here
1. [`RESEARCH_ROADMAP.md`](RESEARCH_ROADMAP.md): one page on the goal, the open questions and what is active.
2. [`docs/INPUTS_LEDGER.md`](docs/INPUTS_LEDGER.md): what our constructions still supply by hand. Each study should
   remove one input or test one step of emergence.
3. [Working hypotheses](docs/HYPOTHESES.md) and [discussion history](discussions/README.md) for evidence and competing interpretations.
4. [Benchmarks](docs/BENCHMARKS.md) for checks appropriate to the particular claim.
5. [Collaboration rules](AGENTS.md) and [four-repository search instructions](docs/LINEAGE.md#searching-the-research-history).

## Research objectives: the emergent vacuum
*(Drafted by Codex, adopted by the PI on 2026-12-31.)*

### Fundamental objective
Investigate whether space, time, matter and the physical vacuum can emerge from a common underlying system of
microscopic interacting processes that exist independently of conventional spacetime.

### Working hypothesis
The observable universe is the macroscopic manifestation of more fundamental microscopic processes whose
relationships, interactions and collective behavior give rise to the physical properties we associate with spacetime,
matter and energy. These processes may possess relationships that appear non-local when interpreted within emergent
spacetime.

### Research goals
1. **Microscopic foundation.** Identify the minimum fundamental constituents, states, interactions and conservation
   principles necessary to support an observable physical universe.
2. **Emergence of space.** Determine how spatial separation, dimensionality, geometry and locality arise from
   microscopic relationships.
3. **Emergence of time.** Determine how temporal ordering, duration, causality and physical clock rates arise from
   microscopic processes.
4. **Emergence of the vacuum.** Investigate whether a common microscopic substrate can produce the observable vacuum
   fields and their interactions.
5. **Emergence of matter and energy.** Determine whether particles, mass, inertia and energy can arise naturally from
   stable or persistent microscopic structures and collective behavior.
6. **Emergence of gravity.** Determine whether gravitational attraction and the geometric relationships described by
   general relativity arise as consequences of the underlying microscopic processes.
7. **Physical completeness.** Seek finite physical predictions from the microscopic structure and its interactions.
   Investigate whether artificial regulators, arbitrary cutoffs and corrective terms can be eliminated. A naturally
   emerging physical scale or finite information capacity is a welcome result. Track this question from the outset.
8. **Experimental and computational verification.** Develop falsifiable predictions, test them independently, and
   evaluate the resulting theory against established physical observations and previous computational findings.
9. **Emergence of observable locality.** Investigate how relationships independent of spatial separation could
   produce causal structure and finite signal speeds. Ask whether the same processes account for quantum
   correlations and apparently non-local behavior.

### Guiding principles
- Assume as little as possible about the underlying physical reality.
- Derive observable physical properties from fundamental interactions wherever possible.
- Avoid introducing the properties we are attempting to explain into the initial assumptions.
- Preserve fundamental conservation principles or establish how they emerge.
- Distinguish physical mechanisms from mathematical conveniences.
- Favor independently verifiable predictions over retrospective agreement.
- Remain open to unexpected discoveries beyond the original research objectives.

## Relationship to previous research
The Model G, Model Gc and CVM investigations provide the historical, mathematical and computational foundation for this
research. Their successful results, failed hypotheses and unresolved questions serve as reference points and
benchmarks. Historical reference states are pinned; see [`docs/LINEAGE.md`](docs/LINEAGE.md).

| Repository | Role from 2026-12-31 |
|---|---|
| [RichardBenear/ModelG](https://github.com/RichardBenear/ModelG) | Model G on lattices and hypergraphs (MG studies). Historical. |
| [RichardBenear/Model-Gc](https://github.com/RichardBenear/Model-Gc) | Model Gc and the CVM: tests gravity on supplied substrates, including specific regulator or network refinements. Studies keep EX-GC numbers there. |
| [RichardBenear/cvm-induced-gravity](https://github.com/RichardBenear/cvm-induced-gravity) | The published CVM paper ("Induced Gravity from a Counted-Vacuum Model", Zenodo). |
| StochasticVacuum | Historical work on stochastic graphs and conserved tokens. |
| this repository | The pregeometric questions: where space, time, the vacuum and matter come from. Studies are PV001, PV002, ... |

**Which repo does a study go in?** If it takes a substrate (dimension, time direction, network or lattice) as given and
asks how gravity works on it, it belongs in Model-Gc. If it asks where one of those inputs comes from, it belongs here.
PVP includes the origins of adjacency, locality and physical finiteness. Cross-reference related work in both
repositories and keep one primary record per study.

## Layout
- `RESEARCH_ROADMAP.md`, `RESEARCH_PROTOCOL.md`, `AGENTS.md`, `CLAUDE.md`, `GATES.md` (confirmatory registrations).
- `explore/LOG.md`: one pre-run row per exploration.
- `spec/`: frozen plans. `results/PV###/`: notes and records. `src/`: code. `review/`: reviews (kept verbatim).
- `docs/`: inputs ledger, hypotheses, benchmarks, lineage, literature. `discussions/` preserves research decisions. `paper/figures/`: all PNG figures.
- `catalog/index.csv`: one hand-written row per study; `tools/catalog.py` also searches Model-Gc and available ModelG and StochasticVacuum archives.

## Status
Set up 2026-12-31. No studies yet.
