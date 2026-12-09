---
schemaVersion: 1
id: VT-003
kind: verification-test
scope: library/CTX-001
contentState: draft
upstream: []
targets:
  - target: library/CTX-001/REQ-002#req-002-ac-01
    criterionAnchor: criterion-01
---
# VT-003: Refusals at the quota, business outcome

<a id="plan"></a>
## Plan and layer

| Field | Content |
|---|---|
| Verification layer | Business acceptance |
| Task basis, scope, and non-goals | REQ-002; its one business acceptance criterion, measured in use; refusals for other reasons are not covered |
| Plan date, recorder, and source notes | 2026-11-28; project team |
| Object baseline planned for verification | The lending service as used at the loan desk in the week measured |
| Requirement/design/task completion-condition baseline | REQ-002 as first recorded on 2026-11-25 |
| VT plan baseline | This file as first recorded on 2026-11-28 |

<a id="targets"></a>
## Targets and criteria by item

<a id="criterion-01"></a>
### Criterion 01

| Criterion information for this target | Content |
|---|---|
| Reading navigation to the source item | [REQ-002-AC-01](../stakeholder-requirements/REQ-002-quota-refusals.md#req-002-ac-01) |
| Expected outcome and independent pass criterion for this target | For one full calendar week of use at a loan desk, the requests refused because the member was at the quota are at most 5% of that week's loan requests |
| Corresponding method/steps or actual test identifier | The head of the loan desk counts both numbers from the desk log at the end of the week and reports them to the project team; the share is the refusals at the quota divided by the loan requests |
| Preconditions, forbidden side effects, and open items | A full calendar week of use; a week without a loan request is not judged. Each week is one measurement with its own run record |

<a id="method"></a>
## Method and run preconditions

| Method information | Content |
|---|---|
| Method, step order, and target mapping | A weekly count from the desk log for criterion 01; see [outcome measurement](README.md#outcome-measurement) |
| Test identifier/code location (if applicable) | None; this is a measurement in use, not a test |
| Existing validation scenario or `.feature` and its baseline (if applicable) | Not provided |
| Inputs, preparation, necessary cleanup, and limitations | The desk log of the week measured; the log is kept at the loan desk and is not in this repository |
| Required environment, dependencies, and versions | The lending service in use at a loan desk |
| Corresponding development registration and command source | Not applicable; no command is run |
| Planned command and working directory | Not applicable |
| Planned report/output location | The two counts as reported by the head of the loan desk; no location for the report is decided |

<a id="runs"></a>
## Actual run records

<a id="vt-003-run-01"></a>
### VT-003-RUN-01: Pending run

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
| [Criterion 01](#criterion-01) | Not run | not-run | No week of use had ended when this plan was written |

<a id="applicability"></a>
## Current applicability review (separate from actual results)

| Review date and recorder | Original run/result and target link | Current object, requirement, and VT baselines | Applicability | Rationale, impact, and items to recheck |
|---|---|---|---|---|
| 2026-11-28; project team | No run yet | No week of use yet | unverified | Nothing has been measured |

<a id="gaps"></a>
## Gaps and next steps

- Uncovered targets, wrong references, or missing preconditions: none known in this plan.
- Unconfirmed facts, blockers, and who must provide what: the head of the loan desk reports the two counts each week; where those reports are kept is not decided.
- Specific checks pending re-review or not run, and next steps: criterion 01 is not run.
