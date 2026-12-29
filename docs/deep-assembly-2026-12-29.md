# Deep assembly, 2026-12-29

Scope, named plainly: this is the December compressed Deep for P25.
The single hardest capability in scope is the assembly proof itself:
one command recomputes, from a live GitHub snapshot, whether the
29-project batch forms a complete chain across the six layers
(network, security, model, serving, scoring, watching), and names
every exception instead of hiding it. It is a records and release
chain. It is not a live end to end demo, and no live chain run is
claimed anywhere in this repo.

## Method

1. `python3 src/collect_snapshot.py` queries the GitHub GraphQL API
   through the `gh` CLI for all 29 batch repos and writes a dated
   snapshot to `experiments/`. The committed snapshot is
   `experiments/snapshot-2026-12-29.json`, collected 2026-12-29.
2. `python3 src/assembly_check.py` reads that snapshot and writes
   `results/assembly.json`. CI re-runs it and fails if the committed
   result differs.
3. `python3 tests/test_assembly_check.py` runs 6 unit tests,
   including the rule that a blocked project never counts as clean
   and that the check never closes Deep by itself.

## Measured results, snapshot of 2026-12-29

| Measure | Value |
| --- | --- |
| Projects in snapshot | 29 |
| At release v1.0 or higher | 27 of 29 |
| Clean for public claim | 26 of 29 |
| Chain layers covered | 6 of 6 |
| Chain layers fully clean | 5 of 6 |
| Assembly check runtime | 0.061 s, local run, Python 3 standard library only |
| Unit tests | 6 of 6 pass |

The snapshot was taken before the v1.0 release of this repo, so P25
itself reads v0.5 in it. A fresh collect after that release is the
way to re-measure; trust the fresh run, not this table.

## Exceptions, named

- P23 server-and-networking-lab at v0.1: slipped. A fresh capture
  from the R610 server is pending, so the network layer is covered
  by P20 ml-platform-lab at v1.0 and is only partial.
- P25 fleet-capstone at v0.5 in the snapshot: this assembly is its
  Deep step.
- P19 distributed-training-lab at v1.1.0 by tag: counted in the 27,
  excluded from the 26 clean. Its fanout is blocked on a provenance
  ruling, and no Deep result from it is quoted here.

## Failure modes

- A release tag proves a release was cut. It does not prove quality,
  deployment, or that two systems talk to each other. Per-project
  evidence lives in each repo.
- The snapshot is a point in time. Counts move as releases land;
  every number quoted from this repo must carry its snapshot date.
- Layer coverage rests on named projects only. If a layer project
  is later found defective, coverage for that layer falls with it;
  the check makes that visible, it cannot prevent it.
- The blocked-project list is a policy input, not a measurement.
  It holds P19 until the provenance ruling lands. Changing it
  changes the clean count, so it is printed in every result.
- No live chain demo was recorded. The 2027 improvement phase owns
  the live drill, the P23 capture, and the P19 ruling follow-up.
