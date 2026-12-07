# Lightweight domain overview: Library lending

Shared terms, concepts, rules, context responsibilities, exchanges, and sources for the lending quota. [domain-model/README.md](README.md) remains the modeling guide.

<a id="terms"></a>
## Shared terms

| Term | Owning context | Business meaning | Aliases or easily confused meanings | Source and confirmation status |
|---|---|---|---|---|
| Member | Membership | A person registered with the library | Not a visitor; a visitor cannot borrow | F-001, confirmed |
| Item | Lending | One physical copy that can be lent | Not a title; two copies of one title are two items | F-001, confirmed |
| Loan record | Lending | The record that one member borrowed one item | A returned record is kept and no longer counts as active | F-001, confirmed |
| Active loan | Lending | A loan record whose item has not been returned | Not the same as an overdue loan; overdue loans are out of scope | F-001, confirmed |

<a id="concepts"></a>
## Concepts and relationships

| Concept ID and name | Owning context | Business meaning, related behavior, or states | Source and confirmation status |
|---|---|---|---|
| C-001 Member | Membership | Has a membership that is valid or not valid | F-001, confirmed |
| C-002 Item | Lending | Is available or on loan | F-001, confirmed |
| C-003 Loan record | Lending | Is active until the item is returned | F-001, confirmed |

| Relationship ID | From concept → to concept | Meaning, direction, and cardinality constraints of the relationship | Conditions under which it holds, or restrictions | Sources and open items |
|---|---|---|---|---|
| R-001 | Loan record → Member | Each loan record belongs to exactly one member; a member can have many loan records | The number of active loan records per member is limited by RULE-002 | F-001 |
| R-002 | Loan record → Item | Each loan record covers exactly one item | An item has at most one active loan record | F-001 |

<a id="rules"></a>
## Business rules

<a id="rule-001"></a>
### RULE-001: Borrowing requires a valid membership

| Field | Content |
|---|---|
| Status | Confirmed by the library manager on 2026-11-20 |
| Applicable context and scope | Lending; every new loan |
| Conditions, constraints that must hold, and forbidden behavior | A new loan is created only for a member whose membership is valid at the time of borrowing |
| Boundaries, exceptions, and handling of undefined cases | What happens to existing active loans when a membership stops being valid is open (Q-001) |
| Fact source, confirmer, and date | F-002; library manager; 2026-11-20 |
| Change basis and original baseline | No change since first recorded |

<a id="rule-002"></a>
### RULE-002: Active-loan quota

| Field | Content |
|---|---|
| Status | Confirmed by the library manager; changed on 2026-12-01 |
| Applicable context and scope | Lending; every new loan for a member whose membership is valid |
| Conditions, constraints that must hold, and forbidden behavior | A member may have at most 3 active loans. With 2 active loans, a third loan is allowed. With 3 active loans, a new loan is rejected and existing loan records stay unchanged |
| Boundaries, exceptions, and handling of undefined cases | Two loans requested at the same moment for one member: open (Q-002) |
| Fact source, confirmer, and date | F-004; library manager; 2026-12-01 |
| Change basis and original baseline | Changed from 2 to 3 on 2026-12-01 by the library manager's note (F-004); the limit was 2 from 2026-11-20 until then (F-003) |

REQs, SRs, and designs reference the file and anchor where a rule lives; do not copy rule text into several places.

<a id="contexts"></a>
## Context responsibilities and fact ownership

<a id="ctx-001"></a>
### CTX-001: Lending

| Field | Content |
|---|---|
| Business capabilities and decisions it is responsible for | Deciding loan requests, recording loans and returns, and applying the active-loan quota |
| Matters it is explicitly not responsible for | Registering members or deciding whether a membership is valid |
| Business facts it owns and maintains | Loan records and which items are on loan |
| External facts it only uses but does not own, and their owners | Whether a membership is valid, owned by Membership |
| Links to related concepts and rules | C-002, C-003, [RULE-001](#rule-001), [RULE-002](#rule-002) |
| Sources, confirmation status, and open boundaries | F-001, confirmed; Q-001 and Q-002 are open |

<a id="ctx-002"></a>
### CTX-002: Membership

| Field | Content |
|---|---|
| Business capabilities and decisions it is responsible for | Registering members and reporting whether a membership is valid |
| Matters it is explicitly not responsible for | Loans, returns, and quotas |
| Business facts it owns and maintains | Members and the validity of each membership |
| External facts it only uses but does not own, and their owners | None |
| Links to related concepts and rules | C-001 |
| Sources, confirmation status, and open boundaries | F-001, confirmed |

<a id="exchanges"></a>
## Directed information exchange

| Provider → consumer | Information or capability provided | Fact owner | Trigger, timeliness, and business agreement on failure | Source, status, and open items |
|---|---|---|---|---|
| Membership → Lending | Whether a member's membership is valid | Membership | Asked when a loan is requested; what Lending does when Membership cannot answer is open | F-001; no interface is decided |

<a id="sources"></a>
## Sources, facts, and open items

| Fact or question ID | Content and the owning concept, rule, or context | Status (Confirmed / Proposal / Open) | Source location, date, and confirmation basis | Who needs to confirm what |
|---|---|---|---|---|
| F-001 | Concepts, relationships, and the two contexts above | Confirmed | Library manager's brief of 2026-11-20 | Nothing further |
| F-002 | RULE-001 | Confirmed | Library manager's brief of 2026-11-20 | Nothing further |
| F-003 | RULE-002, with a limit of 2 active loans; replaced by F-004 on 2026-12-01 | Confirmed, then replaced | Library manager's brief of 2026-11-20 | Nothing further |
| F-004 | RULE-002, with a limit of 3 active loans | Confirmed | Library manager's note of 2026-12-01 | Nothing further |
| Q-001 | Existing active loans after a membership stops being valid | Open | Not covered by the brief | Library manager decides |
| Q-002 | Two loan requests at the same moment for one member | Open | Not covered by the brief | Library manager decides |
