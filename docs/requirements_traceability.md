# Indirumba — Requirements Traceability Matrix (RTM)

Version: 0.2 (review draft) | Date: 2026-12-28
Source: [System requirements v1.0](https://github.com/amodpatil1/Indirumba/blob/ee89fdadb9229b2663cb1b61a990fc80bbb69299/docs/requirements.md)
Companion: Indirumba verification and acceptance test plan (draft 0.2).

This matrix maps requirements to intended ownership and acceptance tests in both directions. Module names are provisional, not implemented ROS 2 packages, and no test has been executed. Requirement statements are abbreviated; the source requirements remain authoritative.

**Environment decision (user-approved):** The [Open Robotics Warehouse](https://app.gazebosim.org/OpenRobotics/fuel/models/Warehouse) is the baseline from the first simulation integration test. All simulator scenarios use this common warehouse and controlled variants; isolated motion checks occur in a designated warehouse test area. Pure unit tests do not require a simulator. Asset revision, license and compatibility must be verified. This replaces the earlier small-world assumption in IR-FR-001; the committed requirements source remains unchanged pending approval of a corresponding revision.

## Functional requirements

| Requirement ID | Requirement summary | Proposed lead responsibility | Acceptance test(s) | Verification |
|---|---|---|---|---|
| IR-FR-001 | Robot model and motion in Gazebo Warehouse | Description / Simulation | AT-01 | NOT RUN |
| IR-FR-002 | Gazebo Warehouse occupancy mapping and saving | Mapping / Navigation | AT-02 | NOT RUN |
| IR-FR-003 | Pose localization and validity monitoring | Localization / Navigation | AT-03 | NOT RUN |
| IR-FR-004 | Collision-aware goal navigation | Navigation | AT-04 | NOT RUN |
| IR-FR-005 | Static and dynamic obstacle response | Safety / Navigation | AT-05 | NOT RUN |
| IR-FR-006 | Coverage paths and reachable floor | Coverage | AT-06 | NOT RUN |
| IR-FR-007 | Simulated sweeping | Cleaning | AT-07 | NOT RUN |
| IR-FR-008 | Simulated vacuuming | Cleaning | AT-08 | NOT RUN |
| IR-FR-009 | Simulated mopping and fluid | Cleaning | AT-09 | NOT RUN |
| IR-FR-010 | Vacuum-before-mop eligibility | Cleaning / Mission | AT-10 | NOT RUN |
| IR-FR-011 | Configurable schedules, manual missions | Mission / Scheduler | AT-11 | NOT RUN |
| IR-FR-012 | Virtual battery monitor and thresholds | Energy / Mission | AT-12 | NOT RUN |
| IR-FR-013 | Automatic docking and verification | Docking / Navigation | AT-13 | NOT RUN |
| IR-FR-014 | Charging and eligible mission resumption | Energy / Mission / Docking | AT-14 | NOT RUN |
| IR-FR-015 | Skip/report inaccessible regions | Coverage / Navigation / Reporting | AT-15 | NOT RUN |
| IR-FR-016 | Safe teleoperation and arbitration | Safety / Control | AT-16 | NOT RUN |
| IR-FR-017 | Mission control and simulated emergency stop | Mission / Safety | AT-17 | NOT RUN |
| IR-FR-018 | Mission reporting | Reporting / Mission | AT-18 | NOT RUN |
| IR-FR-019 | Fail-closed stale/missing input handling | Safety | AT-19 | NOT RUN |

## Non-functional requirements

| Requirement ID | Requirement summary | Proposed lead responsibility | Acceptance test(s) | Verification |
|---|---|---|---|---|
| IR-NFR-001 | Reproducible warehouse asset and simulation / documented launch | Bringup / Simulation | AT-20 | NOT RUN |
| IR-NFR-002 | Unique TF authorities and consistent time | Description / Bringup | AT-21 | NOT RUN |
| IR-NFR-003 | Single safe motion authority, actual stopping | Safety | AT-05, AT-17, AT-19 | NOT RUN |
| IR-NFR-004 | Configurable parameters and input validation | Bringup / All parameter owners | AT-22 | NOT RUN |
| IR-NFR-005 | Documented modular responsibilities and interfaces | System Architecture / All modules | AT-23 | NOT RUN |
| IR-NFR-006 | Reproducible test evidence | Tests / Reporting | AT-24 | NOT RUN |
| IR-NFR-007 | Gazebo Warehouse simulation resource performance on available PC | Simulation / Tests | AT-25 | NOT RUN |

## Reverse traceability (test to requirement)

| Test ID | Linked requirements |
|---|---|
| AT-01 | IR-FR-001 |
| AT-02 | IR-FR-002 |
| AT-03 | IR-FR-003 |
| AT-04 | IR-FR-004 |
| AT-05 | IR-FR-005, IR-NFR-003 |
| AT-06 | IR-FR-006 |
| AT-07 | IR-FR-007 |
| AT-08 | IR-FR-008 |
| AT-09 | IR-FR-009 |
| AT-10 | IR-FR-010 |
| AT-11 | IR-FR-011 |
| AT-12 | IR-FR-012 |
| AT-13 | IR-FR-013 |
| AT-14 | IR-FR-014 |
| AT-15 | IR-FR-015 |
| AT-16 | IR-FR-016 |
| AT-17 | IR-FR-017, IR-NFR-003 |
| AT-18 | IR-FR-018 |
| AT-19 | IR-FR-019, IR-NFR-003 |
| AT-20 | IR-NFR-001 |
| AT-21 | IR-NFR-002 |
| AT-22 | IR-NFR-004 |
| AT-23 | IR-NFR-005 |
| AT-24 | IR-NFR-006 |
| AT-25 | IR-NFR-007 |

## Status and review rules

| Metric | Value |
|---|---:|
| Functional requirements | 19 |
| Non-functional requirements | 7 |
| Total requirements | 26 |
| Requirements with planned acceptance links | 26 / 26 (100%) |
| Unique planned acceptance tests | 25 |
| Requirements verified by accepted evidence | 0 / 26 (0%) |
| Tests executed | 0 / 25 |

A requirement is verified only when all linked tests pass their agreed criteria and all mandatory evidence is reviewed. Planned coverage is not executed test coverage. On a changed requirement, update its source, affected test plan, matrix and change rationale together. Once execution begins, attach a run reference (or issue ID) and verdict to each matrix entry. A failed/inconclusive linked test keeps the requirement open.

Old low-profile and fixed-interval requirements are retired; do not reintroduce them through test fixtures or module names. Test ID mappings match the requirements baseline rather than inventing additional approved features. Module allocations and numerical criteria pending validation are engineering proposals for the architecture stage.
