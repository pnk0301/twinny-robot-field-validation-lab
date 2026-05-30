from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "robot_incidents.csv"

BLOCKER_SIGNATURES = {"e_stop_triggered", "low_battery_docking_fail", "localization_confidence_drop"}
CONNECTIVITY_SIGNATURES = {"websocket_reconnect_loop", "ssh_diag_packet_loss", "server_sync_timeout"}

@dataclass(frozen=True)
class TriageThresholds:
    weak_wifi_rssi: int = -78
    min_localization_score: float = 0.60
    max_path_deviation_m: float = 0.60
    low_battery_pct: int = 15
    high_latency_ms: int = 600


def load_incidents(path: Path | str = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = {
        "incident_id", "site", "robot_id", "scenario", "category", "wifi_rssi",
        "localization_score", "path_deviation_m", "battery_pct", "docking_attempts",
        "latency_ms", "task_status", "repeated_24h", "customer_impact", "log_signature"
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df


def classify_priority(row: pd.Series, t: TriageThresholds = TriageThresholds()) -> str:
    if row["log_signature"] in BLOCKER_SIGNATURES or row["task_status"] in {"stopped", "failed"} and row["customer_impact"] == "customer_waiting":
        return "P0_BLOCKER"
    if row["wifi_rssi"] <= t.weak_wifi_rssi or row["localization_score"] < t.min_localization_score or row["path_deviation_m"] >= t.max_path_deviation_m:
        return "P1_HIGH"
    if row["battery_pct"] <= t.low_battery_pct or row["latency_ms"] >= t.high_latency_ms or row["repeated_24h"] == 1:
        return "P2_REVIEW"
    return "P3_MONITOR"


def root_cause_group(row: pd.Series) -> str:
    sig = row["log_signature"]
    cat = row["category"]
    if sig in CONNECTIVITY_SIGNATURES or cat == "connectivity":
        return "network_or_server_sync"
    if cat == "power_charging":
        return "battery_or_docking"
    if cat == "perception_navigation":
        return "localization_or_path_planning"
    if cat == "safety":
        return "safety_stop_review"
    return "service_workflow_or_app_integration"


def build_triage_table(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["priority"] = out.apply(classify_priority, axis=1)
    out["root_cause_group"] = out.apply(root_cause_group, axis=1)
    out["needs_field_visit"] = ((out["priority"] == "P0_BLOCKER") | (out["repeated_24h"] == 1))
    out["sla_breach_risk"] = out["priority"].isin(["P0_BLOCKER", "P1_HIGH"])
    return out


def summarize(df: pd.DataFrame) -> dict:
    triaged = build_triage_table(df)
    return {
        "total": int(len(triaged)),
        "p0_blockers": int((triaged["priority"] == "P0_BLOCKER").sum()),
        "sla_breach_risk": int(triaged["sla_breach_risk"].sum()),
        "field_visit_candidates": int(triaged["needs_field_visit"].sum()),
        "top_root_cause": str(triaged["root_cause_group"].value_counts().idxmax()),
    }


def make_review_queue(df: pd.DataFrame) -> pd.DataFrame:
    triaged = build_triage_table(df)
    cols = ["incident_id", "site", "robot_id", "scenario", "priority", "root_cause_group", "log_signature", "task_status"]
    return triaged[triaged["priority"].isin(["P0_BLOCKER", "P1_HIGH"])][cols].sort_values(["priority", "site"])
