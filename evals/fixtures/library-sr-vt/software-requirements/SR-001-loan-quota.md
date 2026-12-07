---
schemaVersion: 1
id: SR-001
kind: software-requirement
scope: library/CTX-001
contentState: confirmed
upstream:
  - library/CTX-001/REQ-001#req-001-ac-01
  - library/CTX-001/REQ-001#req-001-ac-02
targets: []
confirmation:
  by: Library manager
  reference: Review of SR-001 on 2026-11-24, recorded in the change table of this file
  baseline: SR-001 as first recorded on 2026-11-24
---
# SR-001: Loan request against the active-loan quota

<a id="basis"></a>
## Basis, context, and scope

| Field | Content |
|---|---|
| Source reading navigation, baselines, and derivation rationale | [REQ-001-AC-01](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-01) and [REQ-001-AC-02](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-02), as first recorded on 2026-11-21; the software decides each loan request against the quota |
| Standalone maintenance task basis (when applicable) | Not applicable |
| Owning context and business boundaries | Lending; Membership only reports whether a membership is valid |
| Explanation of related domain concepts and rules | [RULE-002](../domain-model/overview.md#rule-002) gives the quota; this file does not repeat its value |
| Record date and proposer | 2026-11-24; project team |
| Scope and non-goals for this work | Deciding one loan request for a member whose membership is valid; simultaneous requests wait for Q-002 |

<a id="behavior"></a>
## Software behavior and boundaries

| Condition or situation | Required software behavior and observable output | Error handling, forbidden side effects, or boundaries | Sources and open items |
|---|---|---|---|
| Normal/allowed condition: active loans below the quota | The request is accepted and one loan record is added for the member and the item | No other loan record changes | REQ-001-AC-01 |
| Boundary condition: active loans one below the quota | The request is accepted; the member then has exactly the quota | No other loan record changes | REQ-001-AC-01 |
| Rejection condition: active loans equal to the quota | The request is rejected with a reason that names the quota | No loan record is added or changed | REQ-001-AC-02 |
| Error or invalid input: unknown member or item | Open; the sources do not specify it | Open | To be asked of the library manager |

<a id="interfaces"></a>
## Interface and responsibility agreements (when applicable)

No interface is decided. The request and its result are described only by their meaning.

<a id="acceptance"></a>
## Software acceptance

<a id="sr-001-ac-01"></a>
### SR-001-AC-01: A request below the quota adds one loan record

| Item | Content |
|---|---|
| Reading navigation and rationale for this item's refinement basis | [REQ-001-AC-01](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-01) |
| Preconditions, inputs, and actions | A member whose membership is valid and who has fewer active loans than the quota requests an available item |
| Expected software behavior and per-item pass criteria | The request is accepted and exactly one loan record for that member and item is added |
| Related boundaries, errors, and side effects that must not occur | Includes the member who is one active loan below the quota; no other loan record changes |
| Rule references and parts not yet clarified | [RULE-002](../domain-model/overview.md#rule-002); Q-002 is open |

<a id="sr-001-ac-02"></a>
### SR-001-AC-02: A request at the quota is rejected without side effects

| Item | Content |
|---|---|
| Reading navigation and rationale for this item's refinement basis | [REQ-001-AC-02](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-02) |
| Preconditions, inputs, and actions | A member whose membership is valid and whose active loans equal the quota requests an available item |
| Expected software behavior and per-item pass criteria | The request is rejected, and the loan records after the request are identical to the loan records before it |
| Related boundaries, errors, and side effects that must not occur | No loan record is added, removed, or changed for any member |
| Rule references and parts not yet clarified | [RULE-002](../domain-model/overview.md#rule-002); Q-002 is open |

<a id="changes"></a>
## Changes and open items

| Date and baseline | Change or question and its impact | Source, confirmation basis, or who must confirm |
|---|---|---|
| 2026-11-24 | First recorded | Confirmed by the library manager on 2026-11-24 |
| 2026-11-24 | Behavior for an unknown member or item is not specified; no acceptance criterion covers it | Library manager |
