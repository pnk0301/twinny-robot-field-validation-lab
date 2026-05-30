# Field Validation Test Scenarios

| ID | Scenario | Expected validation |
| --- | --- | --- |
| TS-01 | Robot route execution | Robot completes assigned task without excessive path deviation. |
| TS-02 | Network degradation | Robot/server reconnect behavior is captured and classified. |
| TS-03 | Docking and charging | Low-battery robot finds charger and reports retry/failure states. |
| TS-04 | Localization confidence drop | Low confidence and large path deviation trigger high-priority review. |
| TS-05 | Emergency stop | E-stop event is classified as P0 blocker and documented for engineering review. |
| TS-06 | App/server sync | Order status mismatch and delayed updates are triaged with logs. |
