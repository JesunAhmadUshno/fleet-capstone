# fleet-capstone

**Question.** Can the fleet's six layers (network, security, model,
serving, scoring, watching) run as one chain end to end, recorded, with
a runbook a second person can follow to repeat it?

**Headline.** Deep assembly measured 2026-12-29 from a live GitHub
snapshot of all 29 batch repos: 27 of 29 at release v1.0 or higher,
26 of 29 clean for public claim, 6 of 6 chain layers covered, 5 of 6
fully clean. The exceptions are named: P23 at v0.1 pending a fresh
R610 capture (network covered by P20, only partial), P19 counted by
tag and excluded from the clean count pending a provenance ruling,
and P25 itself at v0.5 in the snapshot taken before this repo's v1.0
release. The end-to-end chain has still never run live; this is a
records and release chain, labelled as such. Method and failure
modes: docs/deep-assembly-2026-12-29.md.

**Field.** Systems and infrastructure, reliability. **Job family.**
Infrastructure and platform engineering (integration).

**Verdict.** December compressed Deep: the assembly proof is built,
tested, and benchmarked in docs/deep-assembly-2026-12-29.md, and CI
re-runs it from the committed snapshot. Not pre-registered, and the
running chain has never run live, so no live demo is claimed. The
live drill, the P23 capture, and the P19 ruling follow-up are the
2027 improvement items.

Live dashboard: https://jesunahmadushno.github.io/fleet-capstone/

## Reproduce

```text
python3 src/run_learn.py
python3 src/run_build.py
python3 src/assembly_check.py
git diff --exit-code results/
python3 tests/test_smoke.py && python3 tests/test_learn_capstone.py && python3 tests/test_build_capstone.py && python3 tests/test_assembly_check.py
```

Python 3 standard library only, no dependencies. The two runners rewrite
results/ from experiments/records-2026-11-05.json; `git diff` proves the
committed results are what the evidence gives. src/verify_links.py
re-checks every release link with the gh CLI (network and a signed-in gh
needed) and writes a new dated file in experiments/.

Evidence honesty: the records are transcribed from a private batch
ledger (node, status, steps) and checked against GitHub releases with gh
on 2026-11-05 and 2026-11-07. A record proves a release exists, not that
a system is deployed or that two systems talk to each other.

## Lifecycle

- Question: DONE 2026-11-04
- Proposal: OPEN (draft, not locked)
- Baseline: DONE 2026-11-07
- Build: DONE 2026-11-06 (records chain, v0.5)
- Deep assembly: DONE 2026-12-29 (compressed scope, records and release chain)
- Evaluate: DONE 2026-12-29 (measured table in docs/deep-assembly-2026-12-29.md)
- Report: DONE (REPORT.md baseline, deep assembly doc)
- Review: OPEN (live chain drill is a 2027 item)
- Release: v1.0 follows this assembly merge if CI and CodeQL pass

## Layout

| Path | What it holds |
| --- | --- |
| PROPOSAL.md | Question, scope, prior work, the draft chain-drill plan (not locked) |
| REPORT.md | Baseline records audit: method, results, misses, threats, open gaps |
| src/ | Validator and chain checker (capstone_learn.py), architecture and handoffs (capstone_build.py), the two runners, the gh link checker, the Deep assembly checker and snapshot collector |
| tests/ | Layout and no-public-grade check, hand-computed tests for both modules |
| experiments/ | Dated evidence: the 2026-11-05 records, the 2026-11-07 link re-check, the 2026-12-29 live snapshot, never edited after capture |
| results/ | learn.json, sensitivity.json, build.json, assembly.json, regenerated from experiments/ by the runners and the assembly checker |
| docs/decisions/ | Records of hard-to-reverse choices |
| site/ | The live dashboard, built from results/, experiments/, README.md and REPORT.md |
| fanout/, PUBLICITY.md | Dated publicity drafts and channel log from 2026-11-06 (not posted; paths in them predate this layout) |

Runbook for the assembly proof: fanout/deep-tutorial.md. The live chain drill runbook remains a 2027 item (PROPOSAL.md).

## License

Code: Apache-2.0 (see LICENSE). Tutorials: CC BY 4.0. Ruled in D-V3-11,
2026-11-04.
