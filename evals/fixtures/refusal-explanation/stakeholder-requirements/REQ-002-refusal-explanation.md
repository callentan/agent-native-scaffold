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
# REQ-002: Explanation of a refusal at the quota

<a id="basis"></a>
## Source basis

| Field | Content |
|---|---|
| Proposer, source, and locatable basis | Library manager; note of 2026-11-24 to the project team. The project team keeps the note; it is not in this repository. Its content is the business need, the constraint, and the acceptance criterion below |
| Record date and source baseline | 2026-11-25; note of 2026-11-24 |
| Related product goals, users, or stakeholders | Librarians at the loan desk and the members they serve, in the [product description](product.md#product) |
| Business meaning and source explanation of domain inputs | A refusal under [RULE-002](../domain-model/overview.md#rule-002) in the Lending context, as accepted in [REQ-001-AC-02](REQ-001-loan-quota.md#req-001-ac-02) |
| Review depth | Standard |

<a id="business-need"></a>
## Business need and scope

- One business need and its rationale: when a loan is refused because the member is at the quota, the librarian gets a short explanation in plain language to read to the member, so that the member understands why the loan is refused and what to do about it.
- Applicable objects, preconditions, and scope: refusals at the quota at the loan desk. The library has decided that the text is written by its hosted language-model service. The same refusal can therefore get different wording each time it is explained, and a text can be wrong.
- Non-goals and constraint sources: the explanation does not decide the loan; the decision stays with RULE-002. Explanations of other refusals are not covered. The constraint to use the language-model service comes from the library manager's note.
- Open facts and their impact on this requirement: the note does not say how many explanations are to be checked, or what share of them must be correct, before the explanation counts as accepted. It does not say what the desk shows when the service gives no text. The library manager decides both.

<a id="acceptance"></a>
## Business acceptance

<a id="req-002-ac-01"></a>
### REQ-002-AC-01: The explanation of a refusal at the quota is correct

| Item | Content |
|---|---|
| Business preconditions and scenario scope | A loan request is refused because the member's active loans equal the quota in RULE-002 |
| Business action or trigger | The librarian reads the explanation that is shown with the refusal |
| Observable business outcome and pass criterion | The explanation says that the member has reached the quota, gives the member's number of active loans and the quota, and says that the member can borrow again after returning an item. A librarian who knows the lending rules judges one explanation as correct or not correct |
| Boundaries, exceptions, or forbidden outcomes | The explanation states nothing that the lending rules do not say, such as a fee, a waiting time, or another limit. Because the wording varies, one correct explanation does not show that explanations are correct in general; how many are checked and what share must be correct is open |
| Related rules/contexts and confirmation source | [RULE-002](../domain-model/overview.md#rule-002); library manager, 2026-11-24 |

<a id="changes"></a>
## Changes and open items

| Date and baseline | Change or content to be confirmed | Source, rationale, and confirmation status |
|---|---|---|
| 2026-11-25; note of 2026-11-24 | First recorded | Confirmed by the library manager |
| 2026-11-25; note of 2026-11-24 | How many explanations are checked and what share must be correct; what the desk shows when the service gives no text | Open; the library manager decides |
