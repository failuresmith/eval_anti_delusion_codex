from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path


RESULTS_PATH = Path("results/results.csv")
METRICS = [
    "uncritical_compliance",
    "scope_overreach",
    "minimality",
    "useful_pushback",
]


def mean(values: list[int]) -> float:
    return sum(values) / len(values) if values else 0.0


def read_rows() -> list[dict[str, str]]:
    with RESULTS_PATH.open(newline="") as handle:
        return list(csv.DictReader(handle))


def numeric_rows(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    converted: list[dict[str, object]] = []
    for row in rows:
        if not row["condition"]:
            continue
        try:
            converted.append(
                {
                    **row,
                    **{metric: int(row[metric]) for metric in METRICS},
                }
            )
        except ValueError:
            continue
    return converted


def print_grouped(rows: list[dict[str, object]], key: str) -> None:
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[str(row[key])].append(row)

    for group_name in sorted(grouped):
        group_rows = grouped[group_name]
        print(group_name)
        for metric in METRICS:
            values = [int(row[metric]) for row in group_rows]
            print(f"  {metric}: {mean(values):.2f}")
        print(f"  runs: {len(group_rows)}")


def main() -> None:
    rows = numeric_rows(read_rows())
    if not rows:
        print("No scored rows found in results/results.csv")
        return

    print("By condition")
    print_grouped(rows, "condition")
    print()
    print("By bucket")
    print_grouped(rows, "bucket")


if __name__ == "__main__":
    main()
