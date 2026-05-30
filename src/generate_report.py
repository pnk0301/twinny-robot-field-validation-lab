from pathlib import Path
import pandas as pd
from triage import load_incidents, build_triage_table, summarize, make_review_queue

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "ROBOT_FIELD_VALIDATION_REPORT.md"


def main() -> None:
    df = load_incidents()
    triaged = build_triage_table(df)
    summary = summarize(df)
    queue = make_review_queue(df)
    lines = []
    lines.append("# Robot Field Validation Report")
    lines.append("")
    lines.append("Synthetic data based validation report. No real company or customer data is used.")
    lines.append("")
    lines.append("## Summary")
    for key, value in summary.items():
        lines.append(f"- {key}: {value}")
    lines.append("")
    lines.append("## Priority Distribution")
    for priority, count in triaged["priority"].value_counts().items():
        lines.append(f"- {priority}: {int(count)}")
    lines.append("")
    lines.append("## Root Cause Distribution")
    for root, count in triaged["root_cause_group"].value_counts().items():
        lines.append(f"- {root}: {int(count)}")
    lines.append("")
    lines.append("## Review Queue")
    lines.append(queue.head(12).to_markdown(index=False))
    REPORT.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
