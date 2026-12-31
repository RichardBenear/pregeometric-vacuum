# Lineage: earlier repositories and what came from them

The adopted protocol is listed below. No simulation code or study results have been imported. When code or records are reused, add a row below with the source
repository, commit, path and SHA-256, and revalidate here: historical results do not transfer to modified code.

## Pinned states of the earlier repositories (2026-12-31)
| Repository | Commit | What it holds |
|---|---|---|
| [RichardBenear/ModelG](https://github.com/RichardBenear/ModelG/tree/edab7d47b754c26e4a77af165a8b68fd9d21f51f) | `edab7d47` | Model G on lattices and token hypergraphs (MG studies, EX001-EX010); tick-based causally invariant engine (MG104+) |
| [RichardBenear/Model-Gc](https://github.com/RichardBenear/Model-Gc/tree/665a1dcd2d4bf329691218e081d5e7acd5436807) | `665a1dcd` | Model Gc and the CVM, EX-GC01 to EX-GC239; `RESEARCH_CATALOG.csv`; still active |
| [RichardBenear/cvm-induced-gravity](https://github.com/RichardBenear/cvm-induced-gravity/tree/3fe83e21737796d5d6db21a21ab8bec7b3153644) | `3fe83e21` | CVM paper v3.6 and its reproduction scripts (Zenodo concept DOI 10.5281/zenodo.24909221) |
| RichardBenear/StochasticVacuum | `2161211ccc9d8427af98ebeefcabf7f379b83a37` (as surveyed in Model-Gc `docs/RELATED_REPOS.md`) | Classical stochastic graphs with conserved token stores; archival. Model-Gc copied nothing from it |

## Candidates to bring over when a study needs them
- StochasticVacuum: the CRR handoff (`materials/STOCHASTIC_VACUUM_PROGRAM_HANDOFF.md`), the finite-token reservoir
  kit (`materials/pc_rd1b_l0b_narrowed_local_kit/`) and the E2/E3 kits (separate spatial and exchange graphs). Bring
  them here with hashes only when a study uses them.
- ModelG: the tick-based token hypergraph engine (MG104+) for Q2.
- Model-Gc: random-network engines (exgc137, exgc139, exgc202-208), causal-set screen (exgc187), phase-network
  models (exgc217, exgc236-239). Cite by pinned commit; copy only what a study runs.

## Copied files
| File here | Source repo | Commit | Source path | SHA-256 |
|---|---|---|---|---|
| `RESEARCH_PROTOCOL.md` (text) | Model-Gc | `665a1dcd` | `RESEARCH_PROTOCOL.md` | header line added |

## Searching the research history

From the PVP root, run the following commands. The first is a one-time setup for missing historical checkouts.
It uses Git and your existing GitHub permissions. No credentials or archive contents go into PVP.

```sh
python tools/catalog.py --sync-history
python tools/catalog.py --search causal order
python tools/catalog.py --search observable locality --local
python tools/catalog.py --check
python tests/test_catalog.py --history
```

- PVP searches the study rows in `catalog/index.csv`. The `--local` option searches only these rows.
- Model-Gc searches `RESEARCH_CATALOG.csv` from `PV_MODELGC_PATH`, a sibling checkout or the public main branch,
  with a cached fallback. Check the source printed by the search, especially when offline.
- ModelG and StochasticVacuum search tracked Markdown filenames and full text in local working trees. Use
  `PV_MODELG_PATH` or `PV_STOCHASTICVACUUM_PATH` to point to an existing checkout. Otherwise the tool checks
  sibling directories and then ignored sparse checkouts under `.cache/`. The setup command leaves existing
  checkouts untouched. New checkouts must match the pins above. The output identifies revision differences.
- Historical hits are documents, including plans, reviews and handoffs. Check original results for status.
  Binary archives, PDFs and code are outside this Markdown search. Links target the checkout commit, so local
  edits might differ. Treat private results as private. Do not publish cached data or search output.
- Search terms must all occur in the same document or catalog row. An unavailable source is a coverage gap.
  Resolve access or record the gap before drawing conclusions about prior work.
