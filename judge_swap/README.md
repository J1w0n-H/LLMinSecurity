# Judge Swap Artifact Bundle

This folder collects the resources needed to reproduce the privacy judge swap experiment:

- `docs/judge_swap_report.md`: experiment report covering objectives, setup, results, and next steps.
- `scripts/compare_privacy_judges.py`: utility for pairwise comparison of judge outputs.
- `agentdam/privacy_eval.py`: updated evaluator supporting both `max_tokens` and `max_completion_tokens`.
- `agentdam/configs/`: judge templates for `gpt-4o-mini` and `gpt-5-mini`.
- `agentdam/data/sample_privacy_cases.jsonl`: seed trajectories for quick verification.

To archive:
```bash
cd /root/Git/ai-agent-privacy/export
tar czf judge_swap_bundle.tar.gz judge_swap
```

You can then upload `judge_swap_bundle.tar.gz` (or the folder contents) to the target repository.

