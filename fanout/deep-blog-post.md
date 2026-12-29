# Twenty-nine projects, one chain, honest exceptions

DRAFT, held for release. Measured basis: GitHub snapshot collected
2026-12-29, committed in this repo as
experiments/snapshot-2026-12-29.json.

I set out to build the full stack in public, one project per layer:
networking, security, models, serving, scoring, watching, and the
agent layers above them. Twenty-nine projects later, the honest
question is not "did I build a lot". It is "does the set form a
chain, and where does it not".

So the capstone project does one thing: it recomputes the answer
from live data. One script collects the latest release of all 29
repos from the GitHub API. A second script checks the counts and
the six chain layers, and names every exception. Anyone can re-run
both in five minutes; the tutorial in this repo walks through it.

The measured answer on 2026-12-29: 27 of 29 projects sit at release
v1.0 or higher, and 26 of 29 are clean for public claim. All six
chain layers are covered, five of them fully. The exceptions are
named, not buried. One project waits on a provenance ruling before
its results can be quoted. One waits on a fresh capture from my
home server. One is this capstone itself, which read v0.5 in the
snapshot because the snapshot predates its own v1.0 release.

Two limits matter. First, a release tag proves a release was cut,
not that a system is deployed or that two systems talk to each
other. This chain is a records and release chain, and it says so.
Second, counts are a point in time. Every number here carries its
snapshot date, and the scripts exist so the number can be checked
instead of trusted.

A portfolio that names its gaps is worth more than one that hides
them. The gaps are the 2027 work list: a live end to end drill, the
server capture, and the provenance ruling. Receipts over claims.

References:
- GitHub GraphQL API documentation: https://docs.github.com/en/graphql
- GitHub releases documentation: https://docs.github.com/en/rest/releases/releases
