# Indirumba — System Requirements Specification

Version: 1.1  
Date: 2026-12-28  
Status: Scope baseline approved; quantitative simulation targets proposed for validation. No implementation or acceptance tests have yet been completed.

## 1. Purpose

Indirumba is a simulation-only autonomous mobile robot (AMR) for indoor warehouse floor cleaning. It shall systematically clean accessible floor areas, avoid obstacles, manage cleaning missions and automatically return to a simulated charging station.

### User story

As a warehouse cleaner, I want a robot to autonomously sweep, vacuum and mop accessible warehouse floors on configurable schedules, so that repetitive manual effort is reduced and cleaning coverage can be measured consistently.

## 2. Approved scope

- Normal-sized robot; no low-profile chassis or under-pallet traversal requirement.
- Use the existing [Open Robotics Warehouse](https://app.gazebosim.org/OpenRobotics/fuel/models/Warehouse) from Gazebo Fuel as the common simulation environment from the initial integration onward. Perform all simulator-based tests directly in that warehouse using configured starting poses and scenarios; no separate test world or dedicated testing area is required. Add representative obstacles, cleaning zones and a virtual dock as needed. Verify asset provenance, collision geometry and Fortress compatibility; exact asset revision remains TBD.
- Sweeping, vacuuming and mopping as distinct simulated cleaning modes.
- User-configurable mission schedules; no default cleaning intervals and no automatic scheduled mission until a valid schedule is configured.
- Automatic docking, virtual battery charging and resumption of eligible interrupted missions.
- Inaccessible areas skipped and explicitly reported, rather than counted as cleaned.
- Simulation only: no physical prototype, real cleaning-effectiveness or sanitization claim, hardware design, or industrial safety certification.

Development baseline: Ubuntu 22.04.5, ROS 2 Humble, Gazebo Fortress 6.18.0, Python 3.10.12, GCC 11.4.0. CleanerBot2 from Open Robotics Gazebo Fuel is a candidate model, subject to geometry, license, drive and simulator compatibility checks. Use C++17 where C++ is needed. Verify runtime integration separately.

## 3. Actors and use cases

| ID | Actor | Use case | Main outcome |
|---|---|---|---|
| UC-01 | Operator | Configure map, cleaning zones, schedules and modes | Valid configuration accepted; invalid inputs rejected |
| UC-02 | Robot | Map warehouse and localize | A usable map and monitored pose estimate |
| UC-03 | Robot | Execute cleaning mission | Reachable assigned floor swept by active tool |
| UC-04 | Robot | Encounter obstacle or inaccessible region | Safe stop, replan or skip; exclusion recorded |
| UC-05 | Robot | Low simulated battery / charge request | Safely suspend mission and dock automatically |
| UC-06 | Robot | Charge and resume | Battery reaches configured threshold; eligible work resumes without losing progress |
| UC-07 | Operator | Teleoperate, pause, cancel or request stop | Controlled motion or safe stopped state |
| UC-08 | Operator | Review mission report | Per-mode coverage, exclusions, duration and outcome available |

## 4. Functional requirements

Every requirement below applies to the simulated system. All verification statuses are NOT RUN.

| ID | Requirement (shall) | Priority | Acceptance criterion / test ID |
|---|---|---|---|
| IR-FR-001 | Provide a normal-sized simulated robot with valid geometry, motion model, wheel joints, collision bodies and sensor frames. | Must | Model spawns stably, drives and turns in the Gazebo Warehouse at configured initial poses and conditions; independent pose and TF observations agree. AT-01 |
| IR-FR-002 | Build and save an indoor occupancy map from simulated sensor data. | Must | Map a defined warehouse fixture and reload the saved map; report unmapped areas. AT-02 |
| IR-FR-003 | Estimate and monitor robot pose relative to the map. | Must | Localize in known map against independent simulation ground truth; invalidate navigation when pose is unavailable or untrustworthy. AT-03 |
| IR-FR-004 | Navigate autonomously to reachable goals using collision-aware planning and control. | Must | Reach configured goals in open aisles and around fixed obstacles within approved position/time tolerances without forbidden contacts. AT-04 |
| IR-FR-005 | React to static and dynamic obstacles using safe stop or replanning based on available observations. | Must | In defined scenarios with sufficient detection and stopping distance, avoid forbidden contact; classify unrecoverable routes as blocked. Report unavoidable late-intrusion limitations. AT-05 |
| IR-FR-006 | Generate cleaning coverage paths for specified floor zones considering robot and tool footprint, obstacles and exclusions. | Must | Compare traversed active tool area to an independently computed reachable target mask; record uncovered areas and reasons. AT-06 |
| IR-FR-007 | Simulate sweeping of floor debris with a configurable tool footprint. | Must | Only eligible cells swept by active sweeping tool change the sweeping layer; other modes and cells unchanged. AT-07 |
| IR-FR-008 | Simulate vacuuming of floor debris with a configurable tool footprint. | Must | Only eligible cells swept by active vacuum change the vacuum layer; inactive/outside cells unchanged. AT-08 |
| IR-FR-009 | Simulate mopping of floor with a configurable tool footprint and virtual cleaning-fluid availability. | Must | Only eligible cells reached by active mop change mop layer; dry or disabled mop has no effect. AT-09 |
| IR-FR-010 | Enforce vacuum-before-mop eligibility for requested mop cells and invalidate eligibility upon new loose debris. | Must | Reject/defer unvacuumed, re-soiled or fluid-empty areas; accept valid pre-cleaned cells; do not falsely count rejected cells as cleaned. AT-10 |
| IR-FR-011 | Support separately configurable schedules for each cleaning mode, including disabled schedules and manual mission requests. | Must | Unconfigured/disabled schedules trigger no automatic runs; configured events execute once when eligible, with missed or deferred events reported. AT-11 |
| IR-FR-012 | Monitor simulated battery charge and configurable return/charge thresholds. | Must | Battery changes deterministically with modeled use and charging; low battery suspends cleaning and triggers return with reserve; invalid thresholds rejected. AT-12 |
| IR-FR-013 | Automatically navigate to and align with a virtual docking station and verify docking before charging. | Must | Complete docking from defined starting poses; charge only when dock state is verified; handle blocked or failed docking without false success. AT-13 |
| IR-FR-014 | Simulate charging and resume an eligible interrupted mission once the configured resume threshold and prerequisites hold. | Must | Partial cleaning progress retained across recharge; no duplicate mission or skipped uncleaned cells; blocked/cancelled missions do not silently resume. AT-14 |
| IR-FR-015 | Skip unreachable or prohibited regions and report their locations, area and exclusion reasons. | Must | Blocked under-pallet or other inaccessible regions are neither traversed nor marked cleaned; report requested, reachable, cleaned, uncovered and excluded areas separately. AT-15 |
| IR-FR-016 | Provide manual teleoperation with the same motion safety controls as autonomous operation. | Must | Manual commands move the robot only in valid operating conditions; no simultaneous conflicting command source. AT-16 |
| IR-FR-017 | Support mission start, pause, resume, cancel and simulated emergency stop, with tools disabled when stopped or unauthorized. | Must | Stop/invalid-input test shows commanded and actual motion cease within approved bounds; reset requires deliberate action and fresh valid inputs; tools remain off until authorized. AT-17 |
| IR-FR-018 | Report mission status, per-mode coverage, excluded areas, duration, battery history, stop reasons and outcome. | Must | Report reconciles with independent robot trajectory and virtual floor-state observations; success, partial, blocked, failed and cancelled are distinguishable. AT-18 |
| IR-FR-019 | Detect stale/missing command, pose or safety-relevant observations and fail closed. | Must | Freeze or remove inputs, reset clock, or disconnect command source; output stops and tools deactivate; fresh valid input required before motion. AT-19 |

## 5. Non-functional requirements

| ID | Requirement (shall) | Verification |
|---|---|---|
| IR-NFR-001 | Provide a reproducible ROS 2 Humble / Gazebo Fortress simulation with versioned local configuration and documented launch procedure. | A clean supported workspace builds and runs the defined launch/configuration; record dependencies and model provenance. AT-20 |
| IR-NFR-002 | Maintain a connected TF tree with unique transform authorities and consistent simulation timestamps. | Inspect TF, clock, joint states and odometry during representative runs; detect invalid or duplicate sources. AT-21 |
| IR-NFR-003 | Keep all motion commands routed through a single fail-closed safety authority; validate actual stopping rather than just a zero command. | Independently record contacts, velocities and stopping distance in specified scenarios; verify no bypass by navigation or teleoperation. AT-05/17/19 |
| IR-NFR-004 | Expose configurable environment, robot, tool, battery, scheduler, speed and safety parameters without source-code changes. | Run at least two valid configurations and reject invalid parameters with actionable errors. AT-22 |
| IR-NFR-005 | Use separate, documented software responsibilities and interfaces for simulation, navigation, safety, cleaning, coverage and missions. | Architecture review, package build, unit tests and interface documentation. AT-23 |
| IR-NFR-006 | Produce deterministic or seed-controlled test evidence and transparent acceptance results. | Repeat defined scenarios with recorded seeds, configurations, logs, contact observations and assertions; distinguish PASS, FAIL, NOT RUN and INCONCLUSIVE. AT-24 |
| IR-NFR-007 | Run the initial warehouse simulation on the available development computer, targeting an NVIDIA RTX 3050 with 4 GB GPU memory. | Measure real-time factor, CPU RAM and GPU memory on a fixed scenario; report limits and reduce scene complexity if needed rather than making unsupported performance claims. AT-25 |

## 6. Measurement and acceptance assumptions

The following are proposed engineering test targets or policies, not user-specified hardware performance requirements. Confirm feasibility and revise through documented change control before treating them as acceptance thresholds.

- Coverage: target at least 95% of independently determined reachable requested floor area per required tool in a defined static warehouse test. Report total requested, reachable, excluded and uncovered area as well as each mode's coverage. Empty reachable area is N/A, never 100%.
- Keep tool-off travel separate from cleaning coverage. The virtual dirt-state model must be deterministic and checked against independent expected cell changes; it is not proof of physical cleanliness.
- Robot dimensions, turning clearance, tool width and safe speed limits are TBD pending candidate model inspection and measured stopping behavior; do not reuse the previous low-profile dimensions.
- Localization and goal tolerance, command freshness and braking margin, docking alignment tolerance, battery consumption rates, thresholds, fluid use and test timeouts shall be configured and baselined using representative simulation tests before acceptance.
- Simulated time drives missions, schedules and battery/charging. Pause must not advance schedule. Backward clock jumps invalidate current timing state and require explicit recovery; missed due events must not launch an uncontrolled backlog.
- Initial safety tests use configured scenarios directly in the Gazebo Warehouse, including unobstructed motion and known obstacles with sufficient stopping reserve; validate independent contact recording with a deliberate isolated negative-control collision before trusting zero-contact evidence. Real-world collision prevention and certification are outside scope.
- Map and sensor observations must not secretly use ground-truth pose for autonomy claims. Ground truth may be used for independent measurement or explicitly labeled initial test fixtures.
- Proposed reproducibility rule: repeat critical movement and docking scenarios with seeds 1, 2 and 3; no averaging away a failure or claiming pass without required evidence.

## 7. Requirement changes and traceability

Version 1.1 adopts the Gazebo Warehouse as the common simulation environment and replaces the separate small-world / dedicated testing-area assumption. The previous low-profile design and dedicated under-pallet cleaning requirements are retired. Inaccessible areas are handled by IR-FR-015. Previous fixed two-/three-day defaults are retired and replaced by IR-FR-011. The vacuum-before-mop precaution is retained as a derived engineering requirement. Autonomous docking and virtual charging are now in scope, replacing readiness-only flags.

Priorities identify required features, not implementation order: stabilize simulation and safe motion before mapping/navigation, then coverage, virtual cleaning, scheduling and docking integration. Acceptance tests AT-01 through AT-25 are planned, not executed. Maintain a separate detailed test plan and traceability matrix in the next stages.

## 8. Completion condition

The simulation-only project is complete when the approved requirements have passing linked tests under the agreed conditions, exclusions and limitations are documented, and a reproducible end-to-end mission demonstrates autonomous motion, per-mode cleaning, low-battery return, simulated charging, mission resumption and reporting. Unverified or failed requirements remain open. No real-world readiness claim is implied.
