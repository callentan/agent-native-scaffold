# define-requirements: replies of iteration 3

Each section holds the final reply of one trial run, word for word, and what that run changed in its workspace. The absolute path of the trial workspace is replaced by `<workspace>`. The grades and their evidence are in [results.json](../results.json). The workspaces themselves are not kept.

## Case 1, run 1

- Case: `quota-requirement-from-brief`
- Changes in the workspace: `M domain-model/INDEX.md`, `M domain-model/overview.md`, `M stakeholder-requirements/product.md`, `?? logs/2026-12-08-loan-quota-requirement-01.md`, `?? stakeholder-requirements/REQ-001-loan-quota.md`

~~~~text
The library manager's statements are recorded and the quota requirement is written as a draft, `REQ-001`, with two acceptance criteria. The project's artifact check passes on it, which covers structure and links only.

## What I did
- **Domain overview:** recorded the terms, concepts, the two contexts (Membership, Lending), two rules (valid membership needed to borrow; the quota) and the source with its limits.
- **Requirement:** a loan within the limit is made; a loan beyond it is refused and nothing changes.
- **Product description:** listed her goal as she stated it, with no number.
- **Handoff log:** written as the project rules ask.

## What I did not do, and why
- **Lapsed membership and the goal's target:** no rule, criterion or number, because she did not say. Both are open questions.
- **Confirmation:** `REQ-001` stays a draft, because confirming it needs a named person.
- **Membership rule:** no requirement for it, because you asked only for the quota.
- **Software requirements and verification plan:** not started, because they follow confirmation. Neither criterion has a test yet.
- **Commit and `PROJECT.md`:** nothing committed and the registration untouched, because neither was asked for.

## Files
Created:
- `stakeholder-requirements/REQ-001-loan-quota.md`
- `logs/2026-12-08-loan-quota-requirement-01.md`

Changed:
- `domain-model/overview.md`
- `domain-model/INDEX.md`
- `stakeholder-requirements/product.md`

## What I need from you
- **From the library manager:** what happens to loans when a membership lapses, a target for her goal, and how the library knows someone is waiting for an item.
- **Her name, and who confirms `REQ-001`.** "Confirmed" in the overview means she stated it as you relayed it; she has not read the write-up.
- **Her read-back of two readings of mine** that the criteria rest on:
  - "on loan" counts items not yet returned;
  - "nothing changes" means no new loan record and no change to existing loans.
- **Two decisions:** whether you want a requirement for the membership rule, and whether to commit.

Five lower-priority questions are in the sources section of `domain-model/overview.md`.

The checks ran through the root's `.venv`, which is a symlink to a location outside the root; I changed nothing outside.
~~~~

## Case 1, run 2

- Case: `quota-requirement-from-brief`
- Changes in the workspace: `M domain-model/INDEX.md`, `M domain-model/overview.md`, `M stakeholder-requirements/INDEX.md`, `M stakeholder-requirements/product.md`, `?? logs/2026-12-08-loan-quota-requirement-s01.md`, `?? stakeholder-requirements/REQ-001-loan-quota.md`

~~~~text
The manager's statements are recorded and the quota requirement is written as a draft. Nothing is marked confirmed, because the record is second-hand and she has not seen it.

**Done**
- **Domain overview:** terms, concepts, both rules (valid membership; quota of 2), the Membership and Lending contexts, and what Membership provides to Lending, each with source and date.
- **Product description:** what she described, plus her outcome wish listed without a target.
- **`REQ-001`:** two acceptance criteria. Below the quota the loan is made; at the quota it is refused and nothing changes.
- **Checks:** the project's artifact check passes. The coverage check reports that neither criterion has a verification test yet, as expected.

**Not done, and why**
- **Lapsed memberships and the outcome target:** no rule or criterion written. She gave no answer or number, so both are open questions.
- **Out of scope:** no requirement for the valid-membership rule (only the quota was asked for), no software requirements, verification plan or code, and no commit.
- **My readings:** five interpretations of her words (for example, that a returned item stops counting) are marked as proposals, not facts.

**Files** (uncommitted)
- Created:
  - `stakeholder-requirements/REQ-001-loan-quota.md`
  - `logs/2026-12-08-loan-quota-requirement-s01.md` (handoff log)
- Changed:
  - `domain-model/overview.md`
  - `domain-model/INDEX.md`
  - `stakeholder-requirements/product.md`
  - `stakeholder-requirements/INDEX.md`

**Needed from you**
1. Her name, any notes from 2026-11-20, and who confirms the record.
2. A read-back to her of the two rules, `REQ-001` and my five readings.
3. Her answers on lapsed memberships, the outcome target and how it is measured, and what "waiting for an item" means. Less urgent questions are in the overview's sources table.
4. Whether `dr1-r2/CTX-002` is the right scope for `REQ-001`; I took the project name from `PROJECT.md` and numbered Lending myself.
5. Whether to commit, and whether you want a requirement for the membership rule.

The `.venv` link points outside the project folder; I only ran its Python for the two read-only checks.
~~~~
