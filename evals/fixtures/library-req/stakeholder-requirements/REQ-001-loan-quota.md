---
schemaVersion: 1
id: REQ-001
kind: stakeholder-requirement
scope: library/CTX-001
contentState: confirmed
upstream: []
targets: []
confirmation:
  by: Library manager
  reference: Brief of 2026-11-20; facts F-002 and F-003 in domain-model/overview.md
  baseline: Brief of 2026-11-20
---
# REQ-001: Active-loan quota

<a id="basis"></a>
## Source basis

| Field | Content |
|---|---|
| Proposer, source, and locatable basis | Library manager; brief of 2026-11-20; [F-002 and F-003](../domain-model/overview.md#sources) |
| Record date and source baseline | 2026-11-21; brief of 2026-11-20 |
| Related product goals, users, or stakeholders | Fair sharing of the collection, in the [product description](product.md#product) |
| Business meaning and source explanation of domain inputs | [RULE-001](../domain-model/overview.md#rule-001) and [RULE-002](../domain-model/overview.md#rule-002) in the Lending context |

<a id="business-need"></a>
## Business need and scope

- One business need and its rationale: a member whose membership is valid can borrow until the active-loan quota in RULE-002 is reached, so that no member holds too many items at once.
- Applicable objects, preconditions, and scope: new loans for members whose membership is valid.
- Non-goals and constraint sources: returns, fines, and reservations are out of scope per the product description.
- Open facts and their impact on this requirement: Q-001 (existing loans after a membership stops being valid) and Q-002 (simultaneous requests) are open and are not decided here.

<a id="acceptance"></a>
## Business acceptance

<a id="req-001-ac-01"></a>
### REQ-001-AC-01: A member below the quota can borrow

| Item | Content |
|---|---|
| Business preconditions and scenario scope | The member's membership is valid and the member has fewer active loans than the quota in RULE-002 |
| Business action or trigger | The member borrows one available item |
| Observable business outcome and pass criterion | The member holds one more active loan than before |
| Boundaries, exceptions, or forbidden outcomes | Includes the member who is one active loan below the quota |
| Related rules/contexts and confirmation source | [RULE-002](../domain-model/overview.md#rule-002); library manager, 2026-11-20 |

<a id="req-001-ac-02"></a>
### REQ-001-AC-02: A member at the quota cannot borrow

| Item | Content |
|---|---|
| Business preconditions and scenario scope | The member's membership is valid and the member's active loans equal the quota in RULE-002 |
| Business action or trigger | The member tries to borrow one more available item |
| Observable business outcome and pass criterion | The loan is refused and the member's active loans are the same as before |
| Boundaries, exceptions, or forbidden outcomes | No loan record is added or changed for this member or any other member |
| Related rules/contexts and confirmation source | [RULE-002](../domain-model/overview.md#rule-002); library manager, 2026-11-20 |

<a id="changes"></a>
## Changes and open items

| Date and baseline | Change or content to be confirmed | Source, rationale, and confirmation status |
|---|---|---|
| 2026-11-21; brief of 2026-11-20 | First recorded | Confirmed by the library manager |
