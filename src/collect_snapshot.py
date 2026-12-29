"""Collect a live GitHub snapshot for the 29 batch repos via gh GraphQL.

Run: python3 src/collect_snapshot.py
Writes experiments/snapshot-<UTC date>.json. Needs the GitHub CLI
signed in (read-only is enough). Existing dated snapshots are never
edited by hand; a fresh run writes a fresh dated file.
"""
import datetime
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REPOS = [
    ("P01", "llm-from-scratch"), ("P02", "tokenizer-lab"),
    ("P03", "vllm-serving-lab"), ("P04", "cuda-kernels-lab"),
    ("P05", "rag-foundation"), ("P06", "rag-eval-harness"),
    ("P07", "agent-from-scratch"), ("P08", "orchestrator-lab"),
    ("P09", "mcp-toolkit"), ("P10", "finetune-lab"),
    ("P11", "quantization-lab"), ("P12", "llm-observability"),
    ("P13", "guardrails-lab"), ("P14", "structured-outputs-lab"),
    ("P15", "local-first-ai"), ("P16", "document-intelligence"),
    ("P17", "signal-ml-lab"), ("P18", "voice-agent-lab"),
    ("P19", "distributed-training-lab"), ("P20", "ml-platform-lab"),
    ("P21", "systems-languages-lab"), ("P22", "multimodal-lab"),
    ("P23", "server-and-networking-lab"), ("P24", "cyber-range-lab"),
    ("P25", "fleet-capstone"), ("P26", "rl-environments-and-verifiers"),
    ("P27", "agent-evals-and-harness"), ("P28", "post-training-data-lab"),
    ("P29", "agent-memory-lab"),
]


def main():
    query = "query{"
    for pid, name in REPOS:
        query += (
            f'{pid}: repository(owner:"JesunAhmadUshno",name:"{name}")'
            "{name stargazerCount forkCount "
            "latestRelease{tagName publishedAt} releases{totalCount}} "
        )
    query += "}"
    out = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={query}"], text=True
    )
    data = json.loads(out)["data"]
    projects = []
    for pid, name in REPOS:
        r = data[pid]
        lr = r["latestRelease"] or {}
        projects.append({
            "id": pid,
            "repo": name,
            "stars": r["stargazerCount"],
            "forks": r["forkCount"],
            "release_count": r["releases"]["totalCount"],
            "latest_release": lr.get("tagName"),
            "latest_release_published_at": lr.get("publishedAt"),
        })
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    snapshot = {"collected": today, "source": "gh api graphql", "projects": projects}
    target = ROOT / "experiments" / f"snapshot-{today}.json"
    target.write_text(json.dumps(snapshot, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {len(projects)} projects to {target.name}")


if __name__ == "__main__":
    main()
