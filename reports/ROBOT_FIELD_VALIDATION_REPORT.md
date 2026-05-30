# Robot Field Validation Report

Synthetic data based validation report. No real company or customer data is used.

## Summary
- total: 24
- p0_blockers: 9
- sla_breach_risk: 12
- field_visit_candidates: 13
- top_root_cause: network_or_server_sync

## Priority Distribution
- P3_MONITOR: 10
- P0_BLOCKER: 9
- P1_HIGH: 3
- P2_REVIEW: 2

## Root Cause Distribution
- network_or_server_sync: 7
- localization_or_path_planning: 6
- battery_or_docking: 5
- service_workflow_or_app_integration: 4
- safety_stop_review: 2

## Review Queue
| incident_id   | site   | robot_id   | scenario        | priority   | root_cause_group              | log_signature                | task_status   |
|:--------------|:-------|:-----------|:----------------|:-----------|:------------------------------|:-----------------------------|:--------------|
| INC-003       | Site-B | RB-03      | narrow_corridor | P0_BLOCKER | localization_or_path_planning | localization_confidence_drop | blocked       |
| INC-006       | Site-D | RB-06      | e_stop          | P0_BLOCKER | safety_stop_review            | e_stop_triggered             | stopped       |
| INC-007       | Site-D | RB-07      | docking         | P0_BLOCKER | battery_or_docking            | low_battery_docking_fail     | failed        |
| INC-013       | Site-H | RB-13      | delivery_route  | P0_BLOCKER | network_or_server_sync        | websocket_reconnect_loop     | failed        |
| INC-016       | Site-I | RB-16      | e_stop          | P0_BLOCKER | safety_stop_review            | e_stop_triggered             | stopped       |
| INC-017       | Site-J | RB-17      | docking         | P0_BLOCKER | battery_or_docking            | low_battery_docking_fail     | failed        |
| INC-018       | Site-J | RB-18      | narrow_corridor | P0_BLOCKER | localization_or_path_planning | localization_confidence_drop | blocked       |
| INC-022       | Site-L | RB-22      | app_sync        | P0_BLOCKER | network_or_server_sync        | server_sync_timeout          | failed        |
| INC-024       | Site-M | RB-24      | delivery_route  | P0_BLOCKER | network_or_server_sync        | websocket_reconnect_loop     | failed        |
| INC-001       | Site-A | RB-01      | delivery_route  | P1_HIGH    | network_or_server_sync        | websocket_reconnect_loop     | delayed       |
| INC-009       | Site-E | RB-09      | delivery_route  | P1_HIGH    | network_or_server_sync        | ssh_diag_packet_loss         | delayed       |
| INC-010       | Site-F | RB-10      | narrow_corridor | P1_HIGH    | localization_or_path_planning | obstacle_map_stale           | blocked       |