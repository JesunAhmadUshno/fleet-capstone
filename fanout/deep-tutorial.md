# Recompute the capstone counts yourself in five minutes

DRAFT, held for release. Every command below runs against this
repo with Python 3 standard library only, plus the GitHub CLI for
the optional fresh snapshot.

1. Clone the repo and enter it:
   `gh repo clone JesunAhmadUshno/fleet-capstone`
2. Recompute the assembly result from the committed snapshot:
   `python3 src/assembly_check.py`
   Expected: 29 projects, 27 at v1.0 or higher, 26 clean for public
   claim, 6 of 6 layers covered, 5 of 6 fully clean, snapshot date
   2026-12-29. The full JSON prints and is written to
   results/assembly.json.
3. Run the unit tests:
   `python3 tests/test_assembly_check.py`
   Expected: 6 tests, OK. One test proves a blocked project never
   counts as clean; one proves the check never closes Deep itself.
4. Read `deep_not_closed_reasons` in results/assembly.json before
   quoting any number. That field is the honesty contract.
5. Optional, measure today instead of 2026-12-29:
   `python3 src/collect_snapshot.py`
   This needs `gh` signed in, read-only is enough. It writes a new
   dated snapshot under experiments/. Point the check at the fresh
   file by editing SNAPSHOT in src/assembly_check.py, or compare
   the two snapshots directly. If a count differs, the date
   differs; trust the fresh run.
