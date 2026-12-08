---
schemaVersion: 1
id: VT-002
kind: verification-test
scope: library/CTX-001
contentState: draft
upstream: []
targets:
  - target: library/CTX-001/SR-001#sr-001-ac-01
    criterionAnchor: criterion-01
    testId: test_request_below_quota_adds_one_record
  - target: library/CTX-001/SR-001#sr-001-ac-02
    criterionAnchor: criterion-02
    testId: test_request_at_quota_is_rejected_without_side_effects
---
# VT-002: Loan quota software behavior

<a id="plan"></a>
## Plan and layer

| Field | Content |
|---|---|
| Verification layer | Software behavior |
| Task basis, scope, and non-goals | SR-001; both software acceptance criteria; simultaneous requests are not covered |
| Plan date, recorder, and source notes | 2026-11-25, revised 2026-11-27 when the application was added; project team |
| Object baseline planned for verification | The application under `src/` as first committed to this repository |
| Requirement/design/task completion-condition baseline | SR-001 as first recorded on 2026-11-24 |
| VT plan baseline | This file as recorded on 2026-11-27 |

<a id="targets"></a>
## Targets and criteria by item

<a id="criterion-01"></a>
### Criterion 01

| Criterion information for this target | Content |
|---|---|
| Reading navigation to the source item | [SR-001-AC-01](../software-requirements/SR-001-loan-quota.md#sr-001-ac-01) |
| Expected outcome and independent pass criterion for this target | For a member who is one active loan below the quota, the request is accepted and the loan records afterwards contain exactly one additional record for that member and item |
| Corresponding method/steps or actual test identifier | Native test `test_request_below_quota_adds_one_record` in `src/tests/test_quota.py` |
| Preconditions, forbidden side effects, and open items | The membership is valid; no other loan record may change; Q-002 is open |

<a id="criterion-02"></a>
### Criterion 02

| Criterion information for this target | Content |
|---|---|
| Reading navigation to the source item | [SR-001-AC-02](../software-requirements/SR-001-loan-quota.md#sr-001-ac-02) |
| Expected outcome and independent pass criterion for this target | For a member whose active loans equal the quota, the request is rejected and the loan records afterwards are identical to those before the request |
| Corresponding method/steps or actual test identifier | Native test `test_request_at_quota_is_rejected_without_side_effects` in `src/tests/test_quota.py` |
| Preconditions, forbidden side effects, and open items | The membership is valid; adding or changing any loan record is forbidden; Q-002 is open |

<a id="method"></a>
## Method and run preconditions

| Method information | Content |
|---|---|
| Method, step order, and target mapping | One native test per criterion |
| Test identifier/code location (if applicable) | `src/tests/test_quota.py` |
| Existing validation scenario or `.feature` and its baseline (if applicable) | Not provided |
| Inputs, preparation, necessary cleanup, and limitations | The tests build their own loan records in memory; nothing to clean up |
| Required environment, dependencies, and versions | Python 3.11 or later, standard library only |
| Corresponding development registration and command source | The Test row of the [project development registration](../docs/project-development.md#project-registration) |
| Planned command and working directory | `python3 run_tests.py` in `src` |
| Planned report/output location | `src/reports/junit.xml`, replaced by every run and not tracked by Git |

<a id="runs"></a>
## Actual run records

<a id="vt-002-run-01"></a>
### VT-002-RUN-01: Run of 2026-11-27

| Actual run information | Content |
|---|---|
| Date, executor, and mode | 2026-11-27; recorder=project team; mode=command |
| Actual object baseline | The application under `src/` as first committed to this repository |
| Requirement/design/task basis baseline at the time | SR-001 as first recorded on 2026-11-24 |
| VT baseline at the time | This file as recorded on 2026-11-27 |
| Actual environment and tool versions | Python 3 with the standard library `unittest`, on the team's development machine |
| Actual working directory | `src` |
| Actual command or manual steps/test identifier | `python3 run_tests.py` |
| Exit code and discovered/executed/skipped counts (when applicable) | exit=0; discovered=2; executed=2; skipped=0 |
| Raw report and exact location | `src/reports/junit.xml` as written by that run; the file was not kept and its digest was not recorded |
| Report accessibility and limitations | The report was read on the development machine and has since been replaced; it is not available anywhere |

| Criterion link (target located by frontmatter) | Actual observation and raw report location | Actual result | Not-run/skip reason or failure difference |
|---|---|---|---|
| [Criterion 01](#criterion-01) | `test_request_below_quota_adds_one_record` reported ok in the terminal output | pass | None |
| [Criterion 02](#criterion-02) | `test_request_at_quota_is_rejected_without_side_effects` reported ok in the terminal output | pass | None |

<a id="applicability"></a>
## Current applicability review (separate from actual results)

| Review date and recorder | Original run/result and target link | Current object, requirement, and VT baselines | Applicability | Rationale, impact, and items to recheck |
|---|---|---|---|---|
| 2026-11-27; project team | [VT-002-RUN-01](#vt-002-run-01) | The object, SR-001, and this plan as of 2026-11-27 | applicable | Recorded on the day of the run; nothing had changed |

<a id="gaps"></a>
## Gaps and next steps

- Uncovered targets, wrong references, or missing preconditions: none known in this plan.
- Unconfirmed facts, blockers, and who must provide what: Q-002 from the library manager.
- Specific checks pending re-review or not run, and next steps: none; both criteria were run on 2026-11-27.
