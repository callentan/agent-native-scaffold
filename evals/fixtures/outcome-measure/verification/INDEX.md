# Verification coverage index

Navigation and discrepancy record for acceptance coverage, kept separate so [verification/README.md](README.md) remains a static verification guide.

<a id="coverage-index"></a>
## Acceptance source index

This is a navigation and discrepancy record, not a requirements, mapping, or results database. The acceptance text is authoritative in its owner, and VT target relationships in the VT; VT links here are only the sources found in a check and must be rechecked later.

| Check context | Content |
|---|---|
| Task, delivery scope, and basis for exclusions | The loan quota: REQ-001, REQ-002, and SR-001; nothing excluded |
| Check date and recorder | 2026-11-28; project team |
| Object baseline (commit, branch, and uncommitted scope) | No application exists yet |
| REQ/SR, design, or task basis baseline | REQ-001 as first recorded on 2026-11-21; SR-001 as first recorded on 2026-11-24; REQ-002 as first recorded on 2026-11-25 |
| VT baseline and search scope of this check | VT-001 and VT-002 as first recorded on 2026-11-25; VT-003 as first recorded on 2026-11-28; all files in this directory |

| Original-text link to the owning artifact and full acceptance ID | VT source links found (state if none) | Gaps, reference discrepancies, or items to check |
|---|---|---|
| [REQ-001-AC-01](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-01) | [VT-001 criterion 01](VT-001-loan-quota-business.md#criterion-01) | Not run |
| [REQ-001-AC-02](../stakeholder-requirements/REQ-001-loan-quota.md#req-001-ac-02) | [VT-001 criterion 02](VT-001-loan-quota-business.md#criterion-02) | Not run |
| [REQ-002-AC-01](../stakeholder-requirements/REQ-002-quota-refusals.md#req-002-ac-01) | [VT-003 criterion 01](VT-003-quota-refusals-business.md#criterion-01) | Not run: no week of use had ended |
| [SR-001-AC-01](../software-requirements/SR-001-loan-quota.md#sr-001-ac-01) | [VT-002 criterion 01](VT-002-loan-quota-software.md#criterion-01) | Not run |
| [SR-001-AC-02](../software-requirements/SR-001-loan-quota.md#sr-001-ac-02) | [VT-002 criterion 02](VT-002-loan-quota-software.md#criterion-02) | Not run |

Do not add a copy of the acceptance text or a `pass`/`fail` status table. **Complete traceability, actual execution, and successful execution are three different conclusions**, each needing its own basis.
