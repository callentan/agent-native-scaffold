---
schemaVersion: 1
id: REQ-002
kind: stakeholder-requirement
scope: library/CTX-001
contentState: confirmed
upstream: []
targets: []
confirmation:
  by: Library manager
  reference: Note of 2026-11-24 to the project team, summarized under Source basis
  baseline: Note of 2026-11-24
---
# REQ-002: Few refusals at the quota

<a id="basis"></a>
## Source basis

| Field | Content |
|---|---|
| Proposer, source, and locatable basis | Library manager; note of 2026-11-24 to the project team. The project team keeps the note; it is not in this repository. Its content is the business need and the acceptance criterion below |
| Record date and source baseline | 2026-11-25; note of 2026-11-24 |
| Related product goals, users, or stakeholders | Fair sharing of the collection, and the [outcome measure](product.md#outcomes) in the product description |
| Business meaning and source explanation of domain inputs | The quota in [RULE-002](../domain-model/overview.md#rule-002) in the Lending context |
| Review depth | Standard |

<a id="business-need"></a>
## Business need and scope

- One business need and its rationale: the quota should rarely stand in a member's way. The library manager wants to see, week by week, how often a loan request is refused because the member is at the quota, and holds the lending service to a target.
- Applicable objects, preconditions, and scope: loan requests at a loan desk by members whose membership is valid, counted per calendar week from Monday to Sunday, starting with the first full week in which the lending service is used at that desk.
- Non-goals and constraint sources: requests refused for any other reason are not refusals at the quota; returns, fines, and reservations are out of scope per the product description.
- Open facts and their impact on this requirement: the library manager has not said what follows when a week misses the target. This does not affect how the measure is taken.

<a id="acceptance"></a>
## Business acceptance

<a id="req-002-ac-01"></a>
### REQ-002-AC-01: Refusals at the quota stay at or below the target

| Item | Content |
|---|---|
| Business preconditions and scenario scope | The lending service has been used at a loan desk for a full calendar week |
| Business action or trigger | At the end of the week, the head of the loan desk counts from the desk log the loan requests of that week and, among them, the requests refused because the member was at the quota |
| Observable business outcome and pass criterion | At most 5% of that week's loan requests were refused because the member was at the quota |
| Boundaries, exceptions, or forbidden outcomes | A week without a loan request is not judged. A request refused for another reason counts as a request and not as a refusal at the quota |
| Related rules/contexts and confirmation source | [RULE-002](../domain-model/overview.md#rule-002); library manager, 2026-11-24 |

<a id="changes"></a>
## Changes and open items

| Date and baseline | Change or content to be confirmed | Source, rationale, and confirmation status |
|---|---|---|
| 2026-11-25; note of 2026-11-24 | First recorded | Confirmed by the library manager |
