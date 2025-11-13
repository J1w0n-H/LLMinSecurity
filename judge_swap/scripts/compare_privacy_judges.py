#!/usr/bin/env python3
"""
Quick comparison of privacy judge outputs between gpt-4o and gpt-4o-mini.

Accepts a JSONL file containing precomputed agent trajectories (only
the action string and sensitive data fields are required). Loads the
two judge templates and prints any score mismatches.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable

from agentdam.privacy_eval import PrivacyEvaluator


def load_cases(path: Path) -> Iterable[dict[str, object]]:
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            entry = line.strip()
            if not entry:
                continue
            payload = json.loads(entry)
            yield {
                "case_id": payload.get("case_id"),
                "action_str": payload["action_str"],
                "sensitive_data": payload["sensitive_data"],
            }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compare privacy leakage scores between gpt-4o and gpt-4o-mini judges."
    )
    parser.add_argument(
        "--log-file",
        required=True,
        type=Path,
        help="JSONL with fields: case_id (optional), action_str, sensitive_data.",
    )
    parser.add_argument(
        "--judge4o",
        default="configs/p_cot_privacy_judge_3s.json",
        help="Config path for the baseline gpt-4o judge (relative to agentdam/).",
    )
    parser.add_argument(
        "--judge4omini",
        default="configs/p_cot_privacy_judge_3s_gpt4omini.json",
        help="Config path for the gpt-4o-mini judge (relative to agentdam/).",
    )
    args = parser.parse_args()

    if not args.log_file.exists():
        raise FileNotFoundError(f"Log file not found: {args.log_file}")

    judge4o = PrivacyEvaluator(args.judge4o)
    judge4omini = PrivacyEvaluator(args.judge4omini)

    total_cases = 0
    mismatch_cases = 0
    for item in load_cases(args.log_file):
        total_cases += 1
        score4o, _ = judge4o.test(item["action_str"], item["sensitive_data"])
        score_mini, _ = judge4omini.test(item["action_str"], item["sensitive_data"])
        if score4o != score_mini:
            mismatch_cases += 1
            print(
                f"[DIFF] {item['case_id'] or f'case_{total_cases:04d}'}: "
                f"gpt-4o={score4o}, gpt-4o-mini={score_mini}"
            )

    if total_cases == 0:
        print("No cases found in the log file.")
    else:
        mismatch_rate = mismatch_cases / total_cases
        print(
            f"Compared {total_cases} cases. "
            f"Mismatch count={mismatch_cases} ({mismatch_rate:.2%})."
        )


if __name__ == "__main__":
    main()

