# Twinny Robot Field Validation Lab

Autonomous robot field validation and issue triage portfolio created for an entry-level / junior robot system engineer role.

This project uses **synthetic robot operations data**. It does not contain any real Twinny, customer, or robot telemetry data.

## What it demonstrates

- Field validation test scenario design
- Robot operations issue triage
- SLA breach and blocker classification
- Root-cause grouping from logs/metrics
- Jira-style bug report writing
- Runbook / weekly operations report structure
- Python + pytest based validation checks

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
pytest -q
python src/generate_report.py
```

## Test result

Validated locally: `9 passed`.
