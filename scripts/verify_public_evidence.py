"""Check the consistency of checked-in summaries and traces without replay archives."""

import csv
import json
from collections import Counter, defaultdict
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOMER = ROOT / "homer" / "becoming" / "evidence"
TRANSFER = ROOT / "genesis_1_4_1" / "evidence"
TRACE_FIELDS = ("mode", "seed", "task", "turn", "passed", "score_type", "origin",
                "goal_origin", "verifier", "qwen_called", "omega_motor_used",
                "trained_policy_used")


def csv_rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def key(row):
    return tuple(str(row[field]) for field in TRACE_FIELDS)


def verify_homer():
    groups = defaultdict(list)
    for row in csv_rows(HOMER / "HOMER_CAPABILITY_RESULTS.csv"):
        groups[(row["suite"], row["mode"])].append(row)

    trace_dir = HOMER / "HOMER_LEARNING_TRACES"
    expected = {f"{suite}_{mode}.jsonl" for suite, mode in groups}
    require(bool(groups), "Homer results CSV is empty.")
    require(expected == {path.name for path in trace_dir.glob("*.jsonl")},
            "Homer trace files and CSV groups differ.")
    for (suite, mode), rows in sorted(groups.items()):
        path = trace_dir / f"{suite}_{mode}.jsonl"
        with path.open(encoding="utf-8") as stream:
            traces = [json.loads(line) for line in stream if line.strip()]
        require(Counter(map(key, rows)) == Counter(map(key, traces)),
                f"{path.name}: trace metadata disagrees with the CSV.")
        verified = sum(row["passed"] == "True" and row["score_type"] != "creative_constraints_only"
                       for row in rows)
        print(f"Homer {suite}/{mode}: {verified}/{len(rows)} verified outcomes (creative constraints excluded)")

    evolution = json.loads((HOMER / "evolution.json").read_text(encoding="utf-8"))
    held_out = evolution["metrics"]["heldout"]
    candidate, reference = held_out["candidate"], held_out["worked_baseline"]
    require(candidate["trials"] == reference["trials"], "Held-out trial counts differ.")
    for name, arm in (("candidate", candidate), ("worked reference", reference)):
        require(arm["passed"] == sum(skill["passed"] for skill in arm["by_skill"].values())
                and arm["method_cost"] == sum(skill["cost"] for skill in arm["by_skill"].values()),
                f"Evolution held-out {name} totals disagree with per-skill results.")
        print(f"Evolution {name}: {arm['passed']}/{arm['trials']}, modeled cost {arm['method_cost']}")
    print(f"Evolution promoted: {evolution['promoted']}")


def verify_transfer():
    summary = csv_rows(TRANSFER / "summary.csv")
    overall = {row["arm"]: row for row in summary if row["task"] == "all"}
    require(set(overall) == {"preserved", "standardized", "relevant_removed", "shuffled", "reference"},
            "Transfer summary is missing an experimental arm.")
    for name, row in overall.items():
        tasks = [item for item in summary if item["arm"] == name and item["task"] != "all"]
        episodes = sum(int(item["episodes"]) for item in tasks)
        successes = sum(float(item["success"]) * int(item["episodes"]) for item in tasks)
        require(episodes == int(row["episodes"]) and isclose(successes / episodes, float(row["success"])),
                f"Transfer {name}: combined success disagrees with per-task values.")

    comparison = next(row for row in csv_rows(TRANSFER / "paired.csv")
                      if (row["treatment"], row["control"], row["task"], row["metric"])
                      == ("preserved", "standardized", "all", "success"))
    preserved = float(overall["preserved"]["success"])
    standard = float(overall["standardized"]["success"])
    require(isclose(preserved - standard, float(comparison["difference"])),
            "Transfer paired point estimate disagrees with the checked-in summary.")
    total = sum(int(row["episodes"]) for row in overall.values())
    reads = round(float(overall["preserved"]["read"]) * int(overall["preserved"]["episodes"]))
    print(f"Transfer: {total} total episodes, {comparison['n_seeds']} reported paired seeds")
    print(f"Transfer: {preserved:.1%} vs {standard:.1%}; {reads} preserved-arm reads")
    print(f"Reported paired interval (not recomputed): {float(comparison['low95']):.1%} to "
          f"{float(comparison['high95']):.1%}")


if __name__ == "__main__":
    verify_homer()
    verify_transfer()
