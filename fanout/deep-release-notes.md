# fleet-capstone v1.0, Deep assembly

DRAFT, held until the release is cut.

Adds the Deep assembly check over all 29 batch repos: a dated live
GitHub snapshot (experiments/snapshot-2026-12-29.json), the
assembly checker (src/assembly_check.py), its unit tests, the
snapshot collector (src/collect_snapshot.py), and the method and
failure-modes write-up (docs/deep-assembly-2026-12-29.md). CI now
runs the assembly tests and re-runs the checker, failing if the
committed result differs.

Measured on the 2026-12-29 snapshot: 27 of 29 projects at release
v1.0 or higher, 26 of 29 clean for public claim, 6 of 6 chain
layers covered, 5 of 6 fully clean.

Known limits: records and release chain only, no live end to end
demo. P23 remains at v0.1 pending a fresh R610 capture. P19 is
counted by tag and excluded from the clean count until its
provenance ruling lands; no Deep result from it is quoted. The
snapshot predates this release, so P25 reads v0.5 inside it.
