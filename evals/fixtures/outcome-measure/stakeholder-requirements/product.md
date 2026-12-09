# Product description: Library lending

Product goals, users, scope, and constraints are maintained here so [stakeholder-requirements/README.md](README.md) stays a static writing guide. Domain rules belong in the [domain model](../domain-model/overview.md) and software behavior in the [software requirements](../software-requirements/README.md).

<a id="product"></a>
## Product description

| Content | Confirmed information or questions to be confirmed |
|---|---|
| Product goal, problem to solve, and value | Members share the collection fairly: a quota keeps one member from holding too many items at once |
| Users, operators, and related stakeholders | Members who borrow; librarians at the loan desk; the library manager, who owns the lending rules |
| Observable basis for business success | See [outcome measures](#outcomes) |
| In-scope items | Borrowing with a valid membership; the active-loan quota |
| Out-of-scope items | Returns processing, fines, and reservations |
| Business, compliance, and delivery constraints | None provided |
| Fact sources, confirmer, and date | The library manager's brief of 2026-11-20, recorded in the [domain sources](../domain-model/overview.md#sources); her note of 2026-11-24 for the outcome measure, recorded in [REQ-002](REQ-002-quota-refusals.md#basis) |
| Open questions, their impact, and who needs to confirm them | Q-001 and Q-002 in the [domain sources](../domain-model/overview.md#sources); neither blocks the quota for members whose membership is valid |

<a id="outcomes"></a>
## Outcome measures

| Outcome measure | Target value, unit, and period | How and where it is measured, and by whom | Acceptance item that states it |
|---|---|---|---|
| Loan requests refused because the member is at the quota | At most 5% of the loan requests of a calendar week | Counted from the desk log at the end of each week by the head of the loan desk, who reports the two counts to the project team | [REQ-002-AC-01](REQ-002-quota-refusals.md#req-002-ac-01) |
