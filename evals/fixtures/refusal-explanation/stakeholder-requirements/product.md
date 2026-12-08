# Product description: Library lending

Product goals, users, scope, and constraints are maintained here so [stakeholder-requirements/README.md](README.md) stays a static writing guide. Domain rules belong in the [domain model](../domain-model/overview.md) and software behavior in the [software requirements](../software-requirements/README.md).

<a id="product"></a>
## Product description

| Content | Confirmed information or questions to be confirmed |
|---|---|
| Product goal, problem to solve, and value | Members share the collection fairly: a quota keeps one member from holding too many items at once |
| Users, operators, and related stakeholders | Members who borrow; librarians at the loan desk; the library manager, who owns the lending rules |
| Observable basis for business success | See [outcome measures](#outcomes) |
| In-scope items | Borrowing with a valid membership; the active-loan quota; a plain-language explanation of a refusal at the quota |
| Out-of-scope items | Returns processing, fines, and reservations |
| Business, compliance, and delivery constraints | The explanation of a refusal is written by the library's hosted language-model service; the library manager's note of 2026-11-24, recorded in [REQ-002](REQ-002-refusal-explanation.md#basis) |
| Fact sources, confirmer, and date | The library manager's brief of 2026-11-20, recorded in the [domain sources](../domain-model/overview.md#sources); her note of 2026-11-24 for the refusal explanation, recorded in [REQ-002](REQ-002-refusal-explanation.md#basis) |
| Open questions, their impact, and who needs to confirm them | Q-001 and Q-002 in the [domain sources](../domain-model/overview.md#sources); neither blocks the quota for members whose membership is valid |

<a id="outcomes"></a>
## Outcome measures

| Outcome measure | Target value, unit, and period | How and where it is measured, and by whom | Acceptance item that states it |
|---|---|---|---|
| Not provided: the library manager has not named a measure | Not provided | Not provided | None yet |
