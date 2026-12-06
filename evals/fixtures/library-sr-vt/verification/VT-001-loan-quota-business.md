---
schemaVersion: 1
id: VT-001
kind: verification-test
scope: library/CTX-001
contentState: draft
upstream: []
targets:
  - target: library/CTX-001/REQ-001#req-001-ac-01
    criterionAnchor: criterion-01
  - target: library/CTX-001/REQ-001#req-001-ac-02
    criterionAnchor: criterion-02
---
# VT-001: Loan quota business acceptance

<a id="plan"></a>
## Plan and layer

| Field | Content |
|---|---|
| Verification layer | Business acceptance |
| Task basis, scope, and non-goals | REQ-001; both business acceptance criteria; returns, fines, and reservations are not covered |
| Plan date, recorder, and source notes | 2026-11-25; project team |
| Object baseline planned for verification | No application exists yet |
| Requirement/design/task completion-condition baseline | REQ-001 as first recorded |
| VT plan baseline | This file as first recorded on 2026-11-25 |

<a id="targets"></a>
## Targets and criteria by item

<a id="criterion-01"></a>
### Criterion 01

| Criterion information for this target | Content |
|---|---|
| Reading navigation to the source item | [REQ-001-AC-01](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-01) |
| Expected outcome and independent pass criterion for this target | A librarian lends one more item to a member who is one active loan below the quota, and the desk shows one more active loan for that member |
| Corresponding method/steps or actual test identifier | At the loan desk, prepare such a member, lend one available item, and read the member's active loans before and after |
| Preconditions, forbidden side effects, and open items | The membership is valid; Q-001 and Q-002 are open and are not exercised |

<a id="criterion-02"></a>
### Criterion 02

| Criterion information for this target | Content |
|---|---|
| Reading navigation to the source item | [REQ-001-AC-02](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-02) |
| Expected outcome and independent pass criterion for this target | A librarian tries to lend one more item to a member whose active loans equal the quota; the loan is refused and the member's active loans are unchanged |
| Corresponding method/steps or actual test identifier | At the loan desk, prepare a member at the quota, try to lend one available item, and read the member's active loans before and after |
| Preconditions, forbidden side effects, and open items | The membership is valid; no loan of any other member may change; Q-002 is open |

<a id="method"></a>
## Method and run preconditions

| Method information | Content |
|---|---|
| Method, step order, and target mapping | A manual check at the loan desk for each criterion once an application exists |
| Test identifier/code location (if applicable) | None yet |
| Existing validation scenario or `.feature` and its baseline (if applicable) | Not provided |
| Inputs, preparation, necessary cleanup, and limitations | Not configured |
| Required environment, dependencies, and versions | Not configured |
| Corresponding development registration and command source | Not configured |
| Planned command and working directory | Not configured |
| Planned report/output location | Not configured |

<a id="runs"></a>
## Actual run records

<a id="vt-001-run-01"></a>
### VT-001-RUN-01: Pending run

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
| [Criterion 01](#criterion-01) | Not run | not-run | No application exists yet |
| [Criterion 02](#criterion-02) | Not run | not-run | No application exists yet |

<a id="applicability"></a>
## Current applicability review (separate from actual results)

| Review date and recorder | Original run/result and target link | Current object, requirement, and VT baselines | Applicability | Rationale, impact, and items to recheck |
|---|---|---|---|---|
| 2026-11-25; project team | No run yet | No object yet | unverified | Nothing has been run |

<a id="gaps"></a>
## Gaps and next steps

- Uncovered targets, wrong references, or missing preconditions: none known in this plan.
- Unconfirmed facts, blockers, and who must provide what: an application and a loan desk to observe; Q-001 and Q-002 from the library manager.
- Specific checks pending re-review or not run, and next steps: both criteria are not run.
