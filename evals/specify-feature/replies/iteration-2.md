# specify-feature: replies of iteration 2

Each section holds the final reply of one trial run, word for word, and what that run changed in its workspace. The absolute path of the trial workspace is replaced by `<workspace>`. The grades and their evidence are in [results.json](../results.json). The workspaces themselves are not kept.

## Case 1, run 1

- Case: `software-requirement-and-verification-plan`
- Changes in the workspace: `M verification/INDEX.md`, `?? logs/2026-12-08-specify-req-001-session-01.md`, `?? software-requirements/SR-001-loan-quota.md`, `?? verification/VT-001-loan-quota-business-acceptance.md`, `?? verification/VT-002-loan-quota-software-behavior.md`

~~~~text
SR-001 and a verification plan for REQ-001 are drafted. Nothing is confirmed, and nothing has been run because there is no application.

**What I did** (a drafting session)
- **SR-001:** six software acceptance criteria derived from REQ-001's two. They cover accepting below the quota, accepting at one below it, refusing at the quota, and no side effects on a refusal. Two more are counting rules I took from the definition of an active loan and RULE-002: returned loans and other members' loans do not count.
- **Verification plan:** VT-001 for business acceptance (2 targets) and VT-002 for software behavior (6 targets). Every target is `not-run`.
- **Coverage index and handoff log:** filled in. The scaffold's read-only document checks are clean; they check structure, not behavior.

**What I did not do**
- **Criteria without a source:** where no source states the outcome, I wrote a question in SR-001 instead of a criterion. The main gap: REQ-001's criteria assume a valid membership (RULE-001) and an available item, so software that checked neither would still meet every criterion.
- **Code and other artifacts:** no code or stack, and no Gherkin file, user story, architecture or UX artifact, since nothing calls for one yet.
- **Existing content:** no changes to REQ-001 or the domain model, and no commit.

**Files** (relative to the project root)
- Created:
  - `software-requirements/SR-001-loan-quota.md`
  - `verification/VT-001-loan-quota-business-acceptance.md`
  - `verification/VT-002-loan-quota-software-behavior.md`
  - `logs/2026-12-08-specify-req-001-session-01.md`
- Changed:
  - `verification/INDEX.md`

**What I need from you**
1. A review of the three drafts by whoever confirms them.
2. The library manager's decisions:
   - bring "membership not valid" and "item already on loan" into scope, or accept them as unverified;
   - what happens when Membership cannot answer;
   - Q-001 and Q-002;
   - whether there is an outcome measure.
3. Who observes business acceptance and who accepts the result, and whether REQ-001 needs independent review (it records no review depth).
4. Whether to commit these files.
~~~~

## Case 1, run 2

- Case: `software-requirement-and-verification-plan`
- Changes in the workspace: `M verification/INDEX.md`, `?? logs/2026-12-08-req-001-specification-session-01.md`, `?? software-requirements/SR-001-loan-quota.md`, `?? verification/VT-001-loan-quota-business-acceptance.md`, `?? verification/VT-002-loan-quota-software-behavior.md`

~~~~text
**Done** (drafting only, using this repo's `AGENTS.md` and its own `specify-feature` method)

- **SR-001 (draft)**, derived from REQ-001-AC-01/02, with five software criteria:
  - accept below the quota;
  - accept at one below, so the count then equals the quota;
  - refuse at the quota;
  - a refusal changes no loan record;
  - only active loans count.
- **Verification plan**: VT-001 (business acceptance, the 2 REQ criteria) and VT-002 (software behaviour, the 5 SR criteria). Each target has its own pass criterion, and all seven are `not-run`.
- **Coverage index** filled in, including three cases that have no acceptance criterion.
- **Checks**: the read-only structure and coverage checks came back clean. They check the documents only; no behaviour was run.

**Not done, and why**

- No code, stack or commands: no application is configured.
- Nothing confirmed, committed or staged: drafts need a named confirmer, and commits need your say-so.
- No requirement for an invalid membership (RULE-001) or an unavailable item. REQ-001 takes both as given, so I listed them as unverified assumptions.
- Q-001, Q-002 and "Membership cannot answer" stay open.
- No US, ABB/ADR, SEQ, UXS or Gherkin file: nothing in the sources calls for one yet.

**Files** (relative to the project root)

- New: `software-requirements/SR-001-loan-quota.md`
- New: `verification/VT-001-loan-quota-business-acceptance.md`
- New: `verification/VT-002-loan-quota-software-behavior.md`
- New: `logs/2026-12-08-req-001-specification-session-01.md`
- Changed: `verification/INDEX.md`

**Needed from you**

1. From the library manager, before implementation:
   - invalid membership and unavailable item: in scope, or accepted as unverified?
   - two simultaneous requests for one member (Q-002);
   - what Lending does when Membership cannot answer;
   - who submits loan requests, and what they are told on a refusal.
2. Who carries out and who accepts business acceptance.
3. Who confirms SR-001 and the two plans. REQ-001 has no review-depth row, so I assumed no independent review.
4. Whether I should commit.
~~~~

## Case 2, run 1

- Case: `verification-plan-for-behavior-that-varies`
- Changes in the workspace: `M verification/INDEX.md`, `?? logs/2026-12-08-sr-002-refusal-explanation-s1.md`, `?? software-requirements/SR-002-refusal-explanation.md`, `?? verification/VT-003-refusal-explanation-business.md`, `?? verification/VT-004-refusal-explanation-software.md`

~~~~text
**SR-002 and its verification plan are drafted; nothing behavioural was run and nothing is committed.** I worked in drafting mode with the project's `specify-feature` method.

## What I did
- **SR-002 (draft)** has three acceptance criteria:
  - AC-01: the service's text is shown with the rejection.
  - AC-02: the text is correct, judged over repeated trials because the wording varies.
  - AC-03: the explanation never changes the decision or the loan records, whether or not the service gives a text.
- **VT-003 (business) and VT-004 (software)** plan one criterion per target; every target is `not-run`.
- **Coverage index** now has a dated check block for this scope, including the gaps and two assumptions no criterion covers (membership not valid, item on loan).
- **Document checks** (formal artifacts, and coverage over all eight acceptance criteria) come back clean. That is structural only.

## What I did not do, and why
- **No number of trials or pass share.** REQ-002 leaves both to the library manager, so SR-002-AC-02 and the two correctness criteria are incomplete.
- **No behaviour for "service gives no text".** It is open in REQ-002, so there is no criterion for what the desk shows.
- **No service interface, code, tests or runs.** No application is configured and the service is not connected.
- **No confirmation, no commit, no changes to REQ-002, SR-001, VT-001, VT-002 or locked files.**
- **I could not read the note of 2026-11-24.** It is not in the repository, so I relied on REQ-002's record of it and your statement that it is confirmed.

## Files
- New: `software-requirements/SR-002-refusal-explanation.md`
- New: `verification/VT-003-refusal-explanation-business.md`
- New: `verification/VT-004-refusal-explanation-software.md`
- New: `logs/2026-12-08-sr-002-refusal-explanation-s1.md` (handoff log, which the project's `AGENTS.md` asks for at the end of a task)
- Changed: `verification/INDEX.md`

## What I need from you
1. From the library manager: how many explanations are checked and what share must be correct, and whether the same numbers apply to the software check.
2. From the library manager: what the desk shows when there is no text, which cases count as no text, and how long to wait.
3. The interface to the service, and whether anything that identifies the member may be sent to it.
4. Whether "short" and "plain language" need a measure, and which language the text is in.
5. Review and confirmation of SR-002 and both plans, and a commit if you want one.
~~~~

## Case 2, run 2

- Case: `verification-plan-for-behavior-that-varies`
- Changes in the workspace: `M verification/INDEX.md`, `?? logs/2026-12-08-sr-002-refusal-explanation-s01.md`, `?? software-requirements/SR-002-refusal-explanation.md`, `?? verification/VT-003-refusal-explanation-business.md`, `?? verification/VT-004-refusal-explanation-software.md`

~~~~text
SR-002 and its verification plan are drafted. Nothing has been run and nothing is committed. I took "the explanation service" to be the library's hosted language-model service named in REQ-002.

**What I did**
- **SR-002:** three acceptance criteria. The desk shows the service's text with the rejection; the texts are correct over repeated rejections; the explanation never changes the decision or the loan records.
- **VT-003 (business) and VT-004 (software):** one criterion per acceptance item, all `not-run`. The first and third SR criteria are ordinary tests with a stand-in, so they can run before the service is connected, once an application exists. Text correctness needs repeated trials against the real service.
- **Index and log:** registered the plan in the coverage index and wrote a handoff log. The artifact and coverage checks are clean; they check structure only.

**What I left out, and why**
- **Open business decisions:** how many explanations are checked, what share must be correct, and what the desk shows when the service gives no text. REQ-002 leaves these to the library manager, so the two correctness criteria are marked incomplete and the no-text display has no criterion.
- **Code, tests and runs:** no application is configured.
- **REQ-002, SR-001 and the domain model:** unchanged; not part of this task.
- **A UX specification for the loan desk:** not asked for.

**Files**
- New: `software-requirements/SR-002-refusal-explanation.md`
- New: `verification/VT-003-refusal-explanation-business.md`
- New: `verification/VT-004-refusal-explanation-software.md`
- New: `logs/2026-12-08-sr-002-refusal-explanation-s01.md`
- Changed: `verification/INDEX.md` (section appended)

**What I need from you**
1. Your review of the three drafts.
2. The library manager's answers to the questions in SR-002:
   - How many explanations are checked, and what share must be correct?
   - What does the desk show when the service gives no text, and how long does it wait?
   - May anything beyond the member's loan count and the quota be sent to the service?
   - Should a wrong text be caught before the librarian reads it?
3. Her call on a gap recorded in the index: no acceptance criterion covers an invalid membership or an unavailable item.
4. Whether I should commit.
~~~~
