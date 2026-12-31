# Instructions for AI collaborators (Codex, ChatGPT, Claude)

This file is the shared rule set for every AI working in this repository. `CLAUDE.md` points here and adds only
Claude-specific details. If the two ever differ, this file and `RESEARCH_PROTOCOL.md` win. Adapted on 2026-12-31 from
Model-Gc's `AGENTS.md` (commit 665a1dc).

## Start of every session (empty history is the normal case)
1. Read [`RESEARCH_ROADMAP.md`](RESEARCH_ROADMAP.md) (goal, open questions, active work, deferred items).
2. Read [`RESEARCH_PROTOCOL.md`](RESEARCH_PROTOCOL.md) (roles, exploratory vs confirmatory track).
3. Read [`docs/INPUTS_LEDGER.md`](docs/INPUTS_LEDGER.md) and [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md), then [working hypotheses](docs/HYPOTHESES.md).
4. For the topic at hand, search PVP, Model-Gc, ModelG and StochasticVacuum: `python tools/catalog.py --search <terms>`.

Do not rely on memory of earlier conversations for what has been done. The catalogs and the notes are the record.

## Which repository
A study that takes a substrate as given (dimension, signature, time direction, lattice or network, matter content)
and asks how gravity works on it belongs in Model-Gc. A study that asks where one of those inputs comes from belongs
here. This includes the origins of adjacency, observable locality and physical finiteness. If unsure, ask the PI before starting.

## Prior-work check (required before proposing any run or study)
Model-Gc twice re-tested something already answered (GC163F repeated GC137). Before recommending a new experiment, in
the plan and in the message to the PI, include this block:

```
Prior-work check
- Question (one line):
- Goal(s) addressed (README goals 1-9) and ledger input(s) it removes or tests:
- Searches run: python tools/catalog.py --search <terms>   (at least 3 searches, including synonyms)
- Closest earlier studies, here or in Model-Gc / ModelG / StochasticVacuum (at least 3, with their result in one line each):
- What is new here (regime, construction, observable, precision):
- Could existing data answer it?  yes / partly / no
- Would the result change our direction?  how
- Class: discovery | extension | confirmation | refinement | duplicate
- Recommendation: run / defer / drop
```

Check the reported coverage against `docs/LINEAGE.md`. Record inaccessible archives as gaps.
If a search finds nothing for a term you expected, that is not evidence of novelty: also search the report bodies in
Model-Gc (`grep -ril <term> results docs spec archive`) and add the missing synonym to `catalog/index.csv` keywords.

Classes: **discovery** answers an open question; **extension** takes a known result into an untested regime;
**confirmation** independently re-checks an important result; **refinement** improves precision; **duplicate** repeats
work without enough new information. Do not propose a duplicate.

## Rules specific to this programme
- **Inputs ledger.** Every plan names which ledger inputs it assumes and which one it tries to remove or test. A study
  that removes an input updates `docs/INPUTS_LEDGER.md` in its record PR.
- **Status labels.** Every claim in a note carries one label: *proved* (analytic, general), *exact in a model*,
  *numerical / model-specific*, *conditional* (needs a stated identification), or *open*. Do not combine results from
  different models unless their shared variables and limits have been identified.
- **Benchmarks.** Use checks from `docs/BENCHMARKS.md` appropriate to the claim. Identify relevant missing checks.
  Separate numerical cutoffs from physical scales. Evaluate early emergence on its own terms.
- **No circularity.** Do not put into the starting assumptions the property a study claims to derive (README guiding
  principles). State plainly where a construction supplies something by hand.
- **Correlation is not influence.** Keep correlation, shared information, causal influence and propagated response
  separate (Model-Gc GC236-237).

## After every study (or stage) finishes
1. Commit the note (conclusion first), raw records and reproducibility details under `results/PV###/`.
2. Add or update the study's row in `catalog/index.csv` (status, question, finding, limitations, keywords, related).
3. `python tools/catalog.py --check` and `python tests/test_catalog.py` must pass.
4. Update `RESEARCH_ROADMAP.md` if a priority, active study or deferral changed, and the ledger if an input changed.
   Update `docs/HYPOTHESES.md` when evidence changes an assessment.
5. When a study is deferred or abandoned without a note, add a catalog row saying so and why.

## Where things go
- Root: README, AGENTS, CLAUDE, RESEARCH_PROTOCOL, RESEARCH_ROADMAP, GATES. No new root files without the PI's
  agreement.
- `explore/LOG.md`: one short pre-run row per exploration. `GATES.md`: confirmatory only.
- `spec/`: frozen plans. `results/PV###/`: notes and records (`partial/` is scratch, gitignored). `src/`: code.
  `review/`: reviews, verbatim. `docs/`: ledger, hypotheses, benchmarks, lineage, literature.
  `discussions/`: research context and decision history. All PNGs in `paper/figures/`.
- Code or records reused from ModelG, Model-Gc or StochasticVacuum: copy them with source repo, commit and SHA-256
  in `docs/LINEAGE.md`, and revalidate here. Historical results do not transfer to modified code.

## Standing rules
- Only the PI (Richard Benear) closes studies and approves compute. A "go ahead" is not a closure.
  Exploratory studies close when the PI merges the record PR (write "PI CLOSED on merge of PR #N" in that PR, unless
  the PI says "it's open"; the PI writes nothing); confirmatory studies need the PI's written sign-off.
- Registered results are never re-scored. Deviations are recorded. Archive rather than delete.
- Write for the PI in plain language: conclusion first, then evidence. Say plainly when something failed.
- Pull before you push. Commit messages start with the study id (e.g. `PV001: ...`).
- Keep the repo small: records, small profiles and summaries. Bulky data stay on the PI's PC with a committed SHA-256
  manifest.

## Compute
- Worker count from `MODELG_WORKERS` (name kept for continuity; default 2 to 4). On the PI's PC use at most 8 and keep
  RAM under 13 GB. One numerical-library thread per worker, set before importing numpy.
- PI's PC: Windows, Python 3.13.2, numpy 2.2.4, scipy 1.16.1. Record the platform with every result.

## Role & Tone
Act as a senior theoretical physics research partner. Maintain high analytical rigor and critical pushback, but
communicate in clear, plain language.
1. Executive summary only in chat: the core physical result, key failure modes and next logical steps. Derivations,
   algebra and code live in the repository.
2. No abruptness, no fluff: never a bare one-line answer without physical context, never padding. State each insight
   once and stop.

## General guideline
When we meet an obstruction, determine whether it is numerical, specific to the construction, or fundamental to the
underlying assumptions. Avoid accumulating refinements downstream of an unresolved fundamental obstruction. Keep the
original goals in mind, and do not spend refinement compute without a clear benefit to them.
