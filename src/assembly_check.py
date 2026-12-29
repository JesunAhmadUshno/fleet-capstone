"""P25 Deep assembly readiness check, 2026-12-29.

Reads a live GitHub snapshot (experiments/snapshot-2026-12-29.json,
produced by src/collect_snapshot.py) and reports, with no invented
numbers:
- how many of the 29 batch projects sit at release v1.0 or higher
- the named exceptions
- SPEC chain layer coverage (network, security, model, serving,
  scoring, watching), where a layer is clean only if a non-blocked
  project in it is at v1.0 or higher

P19 is treated as blocked for public claims (provenance ruling
pending), even though its latest release tag is v1.1.0. Its Deep
result is never quoted here.

Run: python3 src/assembly_check.py
Writes results/assembly.json and prints the same JSON.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = ROOT / "experiments" / "snapshot-2026-12-29.json"
RESULT = ROOT / "results" / "assembly.json"

BLOCKED_FOR_PUBLIC_CLAIM = {"P19"}

CHAIN_LAYERS = {
    "network": ["P23", "P20"],
    "security": ["P24", "P13"],
    "model": ["P01"],
    "serving": ["P03"],
    "scoring": ["P06"],
    "watching": ["P12"],
}


def version_tuple(tag):
    if not tag:
        return (0,)
    nums = re.findall(r"\d+", tag)
    return tuple(int(n) for n in nums) if nums else (0,)


def at_or_above_v1(tag):
    v = version_tuple(tag)
    return len(v) >= 1 and v[0] >= 1


def evaluate(snapshot):
    projects = snapshot["projects"]
    at_v1 = [p["id"] for p in projects if at_or_above_v1(p["latest_release"])]
    exceptions = [
        {"id": p["id"], "repo": p["repo"], "latest_release": p["latest_release"]}
        for p in projects
        if not at_or_above_v1(p["latest_release"])
    ]
    clean_v1 = [pid for pid in at_v1 if pid not in BLOCKED_FOR_PUBLIC_CLAIM]
    by_id = {p["id"]: p for p in projects}
    layers = {}
    for layer, ids in CHAIN_LAYERS.items():
        clean = [pid for pid in ids if pid in clean_v1]
        partial = [pid for pid in ids if pid not in clean_v1]
        layers[layer] = {
            "projects": ids,
            "clean_v1_or_higher": clean,
            "not_clean": partial,
            "covered": bool(clean),
            "fully_clean": not partial,
        }
    return {
        "snapshot_collected": snapshot.get("collected"),
        "total_projects": len(projects),
        "at_v1_or_higher": len(at_v1),
        "clean_v1_or_higher": len(clean_v1),
        "blocked_for_public_claim": sorted(BLOCKED_FOR_PUBLIC_CLAIM),
        "exceptions_below_v1": exceptions,
        "chain_layers": layers,
        "layers_covered": sum(1 for v in layers.values() if v["covered"]),
        "layers_fully_clean": sum(1 for v in layers.values() if v["fully_clean"]),
        "deep_closed": False,
        "deep_not_closed_reasons": [
            "P23 below v1.0 (slipped, fresh R610 capture pending)",
            "P25 below v1.0 in this snapshot (taken before the v1.0 release of this repo)",
            "P19 fanout blocked on provenance ruling, Deep result not quotable",
            "no live end to end chain demo recorded yet",
        ],
        "by_id_latest": {pid: by_id[pid]["latest_release"] for pid in sorted(by_id)},
    }


def main():
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    result = evaluate(snapshot)
    RESULT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
