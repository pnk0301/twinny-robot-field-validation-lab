from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from triage import load_incidents, build_triage_table, summarize, make_review_queue  # noqa: E402


def test_dataset_loads_with_expected_size():
    df = load_incidents()
    assert len(df) >= 20


def test_required_columns_present():
    df = load_incidents()
    assert {"incident_id", "robot_id", "log_signature", "task_status"}.issubset(df.columns)


def test_blocker_events_are_classified_p0():
    df = build_triage_table(load_incidents())
    p0 = df[df["log_signature"].isin(["e_stop_triggered", "low_battery_docking_fail", "localization_confidence_drop"])]
    assert not p0.empty
    assert set(p0["priority"]).issubset({"P0_BLOCKER"})


def test_weak_network_is_not_monitored_only():
    df = build_triage_table(load_incidents())
    weak = df[df["wifi_rssi"] <= -78]
    assert not weak.empty
    assert not (weak["priority"] == "P3_MONITOR").any()


def test_root_cause_groups_have_no_nulls():
    df = build_triage_table(load_incidents())
    assert df["root_cause_group"].isna().sum() == 0


def test_review_queue_contains_only_high_priority_items():
    q = make_review_queue(load_incidents())
    assert not q.empty
    assert set(q["priority"]).issubset({"P0_BLOCKER", "P1_HIGH"})


def test_summary_has_expected_keys():
    s = summarize(load_incidents())
    assert {"total", "p0_blockers", "sla_breach_risk", "top_root_cause"}.issubset(s.keys())


def test_sla_breach_risk_positive():
    s = summarize(load_incidents())
    assert s["sla_breach_risk"] > 0


def test_each_incident_gets_priority():
    df = build_triage_table(load_incidents())
    assert df["priority"].str.startswith("P").all()
