# Pregeometric Vacuum Project — standing instructions for Claude

Read automatically at the start of every Claude Code session here. **First read [`AGENTS.md`](AGENTS.md)**, the rule
set shared with Codex/ChatGPT (start-of-session reading, which repository a study belongs in, the prior-work check
across all four research histories, the inputs ledger and status labels). Current state and next steps are in
`RESEARCH_ROADMAP.md`.

## What the project is
A research programme on whether space, time, the vacuum, matter and gravity emerge from one system of microscopic
interacting processes that exist without a prior spacetime (objectives in `README.md`). It follows Model G
(RichardBenear/ModelG), Model Gc and the Counted-Vacuum Model (RichardBenear/Model-Gc, still active for the mechanism
of gravity) and the CVM paper (RichardBenear/cvm-induced-gravity). Models here are our construction unless a source
is cited; say "our construction" once, not in every commit.

## Roles and protocol
- **PI: Richard Benear.** Direction, registration, budgets, closure sign-off.
- **AI collaborators:** Claude and ChatGPT / Codex take any role the PI assigns. AIs never sign off closures or
  approve compute.
- Follow `RESEARCH_PROTOCOL.md` (version 2, as used in Model-Gc). Study numbers: PV001, PV002, ...
- A registered result is never re-scored after the data are seen. Deviations are recorded, not smoothed over.

## Working conventions
- Commit and push regularly with study-prefixed messages (e.g. `PV001: ...`). **Pull before you push.** The PI also
  commits from VS Code.
- Every number in a record must be reproducible from committed files.
- All PNG figures go in `paper/figures/`.
- Spell out acronyms on first use in replies.
