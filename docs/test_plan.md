# Indirumba — Verification and Acceptance Test Plan

Version: 0.2 (review draft) | Date: 2026-12-28
Source: [System requirements v1.0](https://github.com/amodpatil1/Indirumba/blob/ee89fdadb9229b2663cb1b61a990fc80bbb69299/docs/requirements.md)
Status: All tests NOT RUN. This plan is not evidence that the robot works.

## 1. Scope and strategy

Verify a simulation-only, normal-sized indoor warehouse AMR that sweeps, vacuums and mops, navigates, schedules missions, docks, charges and reports inaccessible regions. Physical cleaning effectiveness and industrial safety certification are out of scope.

Perform unit tests before integration tests and acceptance tests. Use the existing Open Robotics Warehouse model from Gazebo Fuel as the common simulation environment from the first robot spawn onward. Initial integration tests use a designated clear, level-floor area within that same warehouse; no separate empty simulation world is planned. Add scenario fixtures only after base robot and safety checks pass.

**Environment decision (user-approved):** [Open Robotics Warehouse](https://app.gazebosim.org/OpenRobotics/fuel/models/Warehouse) is the baseline environment. Use the warehouse layout with Indirumba, not the Tugbot demo robot. Record the exact asset revision, license and collision geometry; verify Gazebo Fortress compatibility and load performance before formal acceptance. The precise local asset revision and adaptations remain TBD. This supersedes the earlier small-world test assumption in IR-FR-001 of the committed requirements v1.0; the GitHub requirement document remains unchanged pending approval of a corresponding revision.

| Level | Purpose | Proposed mechanism |
|---|---|---|
| Unit | Check individual algorithms, invalid inputs, boundary cases | pytest / C++ unit tests where applicable |
| Integration | Confirm node communications, state transitions and simulator interfaces | ROS 2 launch tests, Gazebo observations |
| System | Confirm end-to-end missions in defined fixtures | Automated scenario harness and independent observers |
| Acceptance | Compare evidence with stated requirements | Linked assertions and reviewer sign-off |

## 2. Test environments and common procedure

- E0: Pure unit/controlled-clock tests; deterministic inputs, no simulator needed.
- E1: Designated clear, level-floor test area inside the Open Robotics Warehouse; robot geometry, spawn, odometry, TF, clock, motion and stopping. Keep original warehouse boundaries and collision assets.
- E2: The same Open Robotics Warehouse baseline, using its aisles, racks, walls and available pallet/support geometry; add a prohibited region, reachable/unreachable targets and a marked virtual dock as needed.
- E3: The same warehouse with controlled moving obstacle and blocked access or dock variants; version the additions.
- E4: The same warehouse with seeded dirty cells, tool footprints, virtual fluid and low-battery scenarios.

Pin both the robot and warehouse asset revisions and licenses, physics configuration, map and world revision, simulator and dependency versions, initial pose, tool dimensions, parameters and random seed for each run. Proposed seeds 1, 2 and 3 for critical motion and docking, each must pass; repeat other scenarios deterministically or document seed policy. Use simulation time for mission clocks; a configurable wall-time test harness timeout detects a stalled run, not a pass.

For motion tests, define allowed wheel/support-floor contact pairs; other robot/environment contacts are forbidden unless an explicitly defined docking interface permits them. Validate the independent contact recorder with an isolated deliberate collision before any acceptance claim. Record ground-truth pose and measured velocities using an independent observer. Never supply that truth to SLAM/localization or navigation for claimed autonomous tests. Known-scene early fixtures must be labeled as such. Note collision geometry vs. visual geometry.

Before entering obstacle tests, demonstrate real stopping on the physics model in E1: measure command/observation delay, braking distance and envelope uncertainty, then set the approach reserve and caps. Zero velocity commands alone do not prove stopping.

## 3. Acceptance test cases

All criteria below must be met in the defined scenario, not merely demonstrated visually. Parameters marked TBD are to be baselined before acceptance, not silently chosen after the run. All statuses: NOT RUN.

| ID / Level | Scenario and procedure | Expected result and independent evidence |
|---|---|---|
| AT-01 / Integration | E1: verify Warehouse model loads and has usable collision geometry; inspect robot candidate license, collision volumes, inertias, frame tree and wheel joints. Spawn within the designated warehouse test area at configured pose, hold stationary, command straight, reverse and turn motions. | Stable spawn; correct motion directions; no unintended contact or instability; true pose vs. odometry within agreed bound; clock/joint/frame logs and model inspection retained. |
| AT-02 / System | E2: start without an existing map of the Gazebo Warehouse; explore with the selected mapping workflow and simulated range data. Save, reload and compare map to independent fixture geometry. | Map is usable and safely represents observed obstacles/free space, reloads successfully; report unknown/unmapped regions, map resolution and observed map accuracy. No ground-truth map substitution. |
| AT-03 / System | E2: load saved map; localize from several valid starting poses; run a defined route; remove or degrade localization data. | Pose error against independent truth stays within approved bounds during valid operation; navigation is inhibited when reliability is invalid; record translational/yaw error and state transitions. |
| AT-04 / System | E2: choose reachable goals in open aisle, turn and around fixed rack; attempt an unreachable goal. | Each reachable goal meets position/yaw/time criteria without forbidden contact; unreachable request returns failure/blocked rather than success. Keep paths, truth and contact logs. |
| AT-05 / System | E1 measure braking; E3: static obstacle, moving obstacle entering beyond validated stopping reserve; separately test very late intrusion. | In bounded scenarios, stop or replan within measured reserve without forbidden contact; blocked routes labeled. Late intrusion outcomes recorded separately, never presented as universally preventable. |
| AT-06 / System | E4: request a known cleaning zone with overlaps, turns, exclusions and independent reachable mask. Test each tool and tool-off transit. | Coverage is computed from union of actual authorized active tool footprints; compare with independent mask. Proposed target >=95% per mode in static fixture. Report residual reachable and excluded regions; tool-off travel is not cleaning. |
| AT-07 / Unit+integration | E0/E4: sweep seeded grid; vary footprint, enable/disable tool, pause and block. | Exact expected sweeping layer changes only at eligible cells inside authorized active footprint; vacuum and mop layers unchanged. Save before/after arrays. |
| AT-08 / Unit+integration | E0/E4: vacuum seeded grid; vary footprint, enable/disable tool, pause and block. | Exact expected vacuum layer changes only at eligible cells inside authorized active footprint; other layers unchanged. Save before/after arrays. |
| AT-09 / Unit+integration | E0/E4: mop eligible vacuumed cells with fluid; repeat disabled, empty-fluid and paused scenarios. | Only eligible authorized cells change mop layer; no mop effect when prerequisites fail. Record fluid and grid state. |
| AT-10 / Unit+integration | E0/E4: request mop on never-vacuumed, partially vacuumed, re-soiled, fluid-empty and fully eligible regions. | Only valid pre-vacuumed and fluid-available cells can be mopped; rejected/deferred areas reported and not credited as cleaned. New debris invalidates affected eligibility. |
| AT-11 / Unit+integration | E0/E4: disabled/unconfigured schedules, independently configured intervals, exact due boundary, manual request, pause, restart, forward/backward time jumps and deferred mission. | No automatic starts without valid schedule; events execute at most once and only when eligible; no catch-up burst, clock reset requires recovery; missed/deferred events and manual requests differentiated. Record event IDs and time. |
| AT-12 / Unit+integration | E0/E4: simulate movement, idle, tools, low battery with reserve, invalid thresholds and charging. | Battery levels follow configured deterministic model and remain within valid range; low charge suspends cleaning and requests docking before reserve exhaustion under bounded scenario. Invalid config rejected; record charge history. |
| AT-13 / System | E2/E3: approach dock from multiple defined poses and headings; test obstructed dock and attempted charge without verified alignment. | Automatic approach and final alignment satisfy configured tolerances; charging starts only after verified dock state; blocked/failed docking returns safe outcome. Independent pose/dock observations retained. |
| AT-14 / System | E4: interrupt partially completed mission at low charge, dock, charge, resume; repeat cancelled/blocked mission and failed prerequisite. | Eligible mission resumes with same mission identity and preserved per-tool progress; remaining reachable area completed subject to coverage criterion; no duplicate mission or credit; ineligible mission does not resume. |
| AT-15 / System | E2/E4: blocked under-pallet region, narrow aisle, explicit no-go zone and disconnected target. | Robot never enters prohibited/inaccessible regions; no cleaning credit for exclusions; area partition reconciles with independent mask and reasons are explicit. |
| AT-16 / Integration | E1/E3: manual command, autonomy-to-manual handover, conflicting requests, unsafe manual motion. | Manual control obeys same speed/stop/safety gate and source arbitration; conflicting or unsafe command rejected. Record requested vs. final velocities and source. |
| AT-17 / System | E1/E4: start, pause, resume, cancel, simulated emergency stop while moving and with tool active; attempt unauthorized restart. | Actual stop within baselined limits, zero tool effect while stopped, correct mission state; emergency stop remains latched until deliberate reset with fresh valid inputs. |
| AT-18 / System | E4: complete, partial, blocked, failed and cancelled mission variants. Compare reports against time, trajectory, tool, battery and floor observations. | Outcomes correctly classified; per-mode requested/reachable/covered/excluded/uncovered areas reconcile; reasons, durations and battery history accurate. No invented clean cells. |
| AT-19 / Integration | E1/E4: remove/stale command, pose, safety observation; drop communication, invalidate TF and reset simulation clock. | Fail-closed stop and tools off within agreed freshness/response and measured braking limits; no automatic motion before fresh valid inputs; reason retained. |
| AT-20 / Integration | Clean supported environment: obtain pinned Warehouse and robot assets, build from documented dependencies, launch the fixed warehouse scenario using documented commands. | Successful repeatable build/launch, model provenance and config recorded, no unlisted mandatory dependency; record software versions and launch logs. |
| AT-21 / Integration | E1/E2: inspect /clock, /odom, /joint_states, /tf and /tf_static over motion and pause/reset. | Connected frame tree, one authority per transform, consistent simulation timestamps; no duplicate odom authority; reset invalidates timing-dependent state. |
| AT-22 / Unit+integration | Run two valid parameter profiles; inject invalid geometry/speed/schedule/battery/tool thresholds and unavailable configuration. | Valid profiles behave according to values without source edits; invalid input rejected or safe disabled state reached with actionable message; configuration saved. |
| AT-23 / Review+integration | Review package responsibility/interface documentation; build packages, exercise module unit tests and representative inter-module calls. | Roles and data contracts clear and testable, no motion safety bypass, agreed interface types and ownership match implementation. |
| AT-24 / System | Repeat critical movement and dock scenarios using proposed seeds 1,2,3; include recorded deliberate negative and interrupted runs. | Every required run passes independently with corresponding evidence; reproducible verdicts and labeled failures/inconclusive results, no averaging away failures. |
| AT-25 / Performance | Fixed Open Robotics Warehouse scenario on the available RTX 3050 4 GB machine; sample simulation time vs wall time, CPU RAM and GPU memory, document physics/render configuration. | Report real-time factor, peak memory and runtime errors. Accept performance against a pre-run measurable target; no unsupported real-time claim or silent reduction of scenario complexity. |

## 4. Measurement definitions and threshold register

Coverage per mode = unique authorized active-tool covered eligible cells / independently computed reachable requested cells × 100%. For each mode, requested = reachable + excluded, and reachable = covered + uncovered. Exclusions have a reason and region. No reachable area gives N/A; produce an explicit blocked/empty outcome. Keep virtual dirt-state effects separate from geometric coverage. The reference mask must not be copied from planner output. Validate grid resolution and footprint assumptions via sensitivity tests.

| Parameter | Proposed baseline / validation |
|---|---|
| Static warehouse per-mode coverage | >=95% of reachable requested area; proposal awaiting sign-off |
| Dimensions, mass, inertia, drive limits, tool widths, map resolution | TBD: inspect robot/model, establish versioned fixture |
| Localization, odometry and goal error; run time limits | TBD: establish test tolerance before trials |
| Maximum speed, command/pose/sensor freshness, stop response and braking reserve | TBD: conservative initial config, measure in E1, baseline before obstacle trials |
| Dock position/yaw and alignment acceptance | TBD: establish from verified simulated dock geometry |
| Battery return/resume thresholds, reserve and charging/consumption rate | TBD: validate in unit model and controlled recharge scenarios |
| Fluid consumption, schedule event timing tolerance, wall harness timeout | TBD: deterministic virtual parameters; agree before testing |
| Critical motion/dock seed count | Proposed 3; 1, 2, 3 |
| Target real-time factor and memory budget | TBD: baseline on target computer; define before acceptance |

Any TBD critical criterion prevents a final PASS for that criterion until it is agreed and versioned. Do not tune a threshold retrospectively to pass a failure.

## 5. Execution order and gates

1. Base model: load the Open Robotics Warehouse first; AT-20 (initial build/launch), AT-01 (static), AT-21; validate contact recorder. Freeze geometry and validate initial motion inside the designated warehouse test area.
2. Safety: AT-19, AT-17, AT-16 in open world; measure stopping reserve; then AT-05. Repeat mission-state portions of AT-17/19 after cleaning integration.
3. Map/localize/navigate: AT-02, AT-03, AT-04 and relevant AT-05 scenarios.
4. Coverage/cleaning: AT-06, AT-07, AT-08, AT-09, AT-10, AT-15.
5. Mission management: AT-11, AT-12, AT-13, AT-14, AT-18 including end-to-end scheduled mission with recharge.
6. Final regression: AT-20 through AT-25 and all affected test scenarios. No gate may bypass an unresolved safety-critical failure. Tests can be developed earlier; the execution order describes the acceptance dependency.

## 6. Evidence and release criteria

Suggested run artifact layout: docs/results/<run-id>/ containing config.yaml, environment.txt, summary.md, assertions.json, logs, contact events, truth/odom samples, tool/battery/event histories and reports where applicable. Keep large bags outside version control with checksum and location in the manifest.

- PASS: all pre-agreed assertions and required evidence present.
- FAIL: at least one assertion violated.
- NOT RUN: scenario not executed.
- INCONCLUSIVE: evidence missing, harness stalled, or criterion not baselined.
- Every test report includes ID, linked requirements, fixture, seed, expected/observed result, status, date, and failure reason or limitation. Partial acceptance does not imply project completion.
- Final acceptance requires the full linked test suite passing under agreed conditions, reviewed exclusions, repeatable launch, and the end-to-end mission defined by the requirements. Simulation safety claims are restricted to tested scenarios.
