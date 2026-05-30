# Sample Jira-style Bug Report

**Title:** Robot RB-03 blocks in narrow corridor after localization confidence drop

**Priority:** P0_BLOCKER

**Environment:** Site-B, narrow corridor delivery route

**Observed Result:** Robot stopped and could not continue delivery. Localization score dropped below threshold and path deviation exceeded safe tolerance.

**Expected Result:** Robot should either recover localization and continue, or safely reroute/escalate without repeated customer waiting.

**Evidence:** `localization_confidence_drop`, path deviation 0.73m, customer_waiting=true, repeated_24h=true

**Proposed Next Action:** Validate map freshness, reproduce route, inspect localization logs, escalate to navigation team if repeated.
