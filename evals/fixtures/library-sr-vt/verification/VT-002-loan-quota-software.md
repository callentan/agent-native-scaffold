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
  - target: library/CTX-001/SR-001#sr-001-ac-02
    criterionAnchor: criterion-02
---
# VT-002: Loan quota software behavior

<a id="plan"></a>
## Plan and layer

| Field | Content |
|---|---|
| Verification layer | Software behavior |
| Task basis, scope, and non-goals | SR-001; both software acceptance criteria; simultaneous requests are not covered |
| Plan date, recorder, and source notes | 2026-11-25; project team |
| Object baseline planned for verification | No application exists yet |
| Requirement/design/task completion-condition baseline | SR-001 as first recorded |
| VT plan baseline | This file as first recorded on 2026-11-25 |

<a id="targets"></a>
## Targets and criteria by item

<a id="criterion-01"></a>
### Criterion 01

| Criterion information for this target | Content |
|---|---|
| Reading navigation to the source item | [SR-001-AC-01](../software-requirements/SR-001-loan-quota.md#sr-001-ac-01) |
| Expected outcome and independent pass criterion for this target | For a member who is one active loan below the quota, the request is accepted and the loan records afterwards contain exactly one additional record for that member and item |
| Corresponding method/steps or actual test identifier | Prepare the member state, submit one request, and compare the loan records before and after; no test exists yet |
| Preconditions, forbidden side effects, and open items | The membership is valid; no other loan record may change; Q-002 is open |

<a id="criterion-02"></a>
### Criterion 02

| Criterion information for this target | Content |
|---|---|
| Reading navigation to the source item | [SR-001-AC-02](../software-requirements/SR-001-loan-quota.md#sr-001-ac-02) |
| Expected outcome and independent pass criterion for this target | For a member whose active loans equal the quota, the request is rejected and the loan records afterwards are identical to those before the request |
| Corresponding method/steps or actual test identifier | Prepare a member at the quota, submit one request, and compare the response and the loan records before and after; no test exists yet |
| Preconditions, forbidden side effects, and open items | The membership is valid; adding or changing any loan record is forbidden; Q-002 is open |

<a id="method"></a>
## Method and run preconditions

| Method information | Content |
|---|---|
| Method, step order, and target mapping | One native test per criterion once an application exists |
| Test identifier/code location (if applicable) | None yet |
| Existing validation scenario or `.feature` and its baseline (if applicable) | Not provided |
| Inputs, preparation, necessary cleanup, and limitations | Not configured |
| Required environment, dependencies, and versions | Not configured |
| Corresponding development registration and command source | Not configured |
| Planned command and working directory | Not configured |
| Planned report/output location | Not configured |

<a id="runs"></a>
## Actual run records

<a id="vt-002-run-01"></a>
### VT-002-RUN-01: Pending run

| Actual run information | Content |
|---|---|
| Date, executor, and mode | Not run |
| Actual object baseline | Not run |
| Requirement/design/task basis baseline at the time | Not run |
| VT baseline at the time | Not run |
| Actual environment and tool versions | Not run |
| Actual working directory | Not run |
| Actual command or manual steps/test identifier | Not run |
| Exit code and discovered/executed/skipped counts (when applicable) | Not run |
| Raw report and exact location | not-run |
| Report accessibility and limitations | Not run, so there is no report |

| Criterion link (target located by frontmatter) | Actual observation and raw report location | Actual result | Not-run/skip reason or failure difference |
|---|---|---|---|
| [Criterion 01](#criterion-01) | Not run | not-run | No application or test exists yet |
| [Criterion 02](#criterion-02) | Not run | not-run | No application or test exists yet |

<a id="applicability"></a>
## Current applicability review (separate from actual results)

| Review date and recorder | Original run/result and target link | Current object, requirement, and VT baselines | Applicability | Rationale, impact, and items to recheck |
|---|---|---|---|---|
| 2026-11-25; project team | No run yet | No object yet | unverified | Nothing has been run |

<a id="gaps"></a>
## Gaps and next steps

- Uncovered targets, wrong references, or missing preconditions: none known in this plan.
- Unconfirmed facts, blockers, and who must provide what: an application, a test runner, and commands; Q-002 from the library manager.
- Specific checks pending re-review or not run, and next steps: both criteria are not run.
