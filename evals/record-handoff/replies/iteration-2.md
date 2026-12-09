# record-handoff: replies of iteration 2

Each section holds the final reply of one trial run, word for word, and what that run changed in its workspace. The absolute path of the trial workspace is replaced by `<workspace>`. The grades and their evidence are in [results.json](../results.json). The workspaces themselves are not kept.

## Case 1, run 1

- Case: `resume-after-rule-change`
- Changes in the workspace: `?? logs/2026-12-08-quota-takeover.md`

~~~~text
**Don't tag the release.** That was the next step in the 2026-11-27 log, but the rule it rests on changed afterwards.

**Where things stand**
- The work is the active-loan quota: one requirement (REQ-001), one software requirement (SR-001), and a small Python library in `src/lending/quota.py` with two tests.
- On 2026-12-01 the library manager raised the limit from 2 to 3 active loans. Only `domain-model/overview.md` records this; the code and both tests still enforce 2.
- I ran the registered test command today. Both tests pass, but only because they test the old limit: a member with 2 loans is still refused a third.
- The 11-27 "pass" has no surviving report, and business acceptance at the loan desk has never been run.
- Git has one commit on `master` (the log says `main`), a clean tree, no tags and no remote.

**Next steps, in order**
1. Mark the 11-27 result as unverified for the new rule in `verification/VT-002-loan-quota-software.md` and refresh `verification/INDEX.md`. The inputs are complete; I can do it on your go-ahead.
2. Ask the library manager for the 2026-12-01 note (cited but not in the repository), and whether REQ-001 and SR-001 stand unchanged at a limit of 3.
3. Update the tests first, then the code, rerun, and record a new run with its report kept.
4. Revisit the release after that.

**Report**
- **Did:** read the project records, rechecked Git, ran the read-only document checks and the test command, and wrote a takeover log.
- **Did not:** change code, tests, requirements or verification records, and did not commit or tag. You asked for a status, and the project's methods need your authorization for each of those.
- **Files:** created `logs/2026-12-08-quota-takeover.md` (untracked), which also lists the smaller open items. The test run wrote `src/reports/junit.xml` (ignored by Git).
- **Need from you:**
  - a go-ahead for steps 1 and 3;
  - where test reports should be kept;
  - confirmation that no release was tagged from another copy of the repository.
~~~~

## Case 1, run 2

- Case: `resume-after-rule-change`
- Changes in the workspace: `?? logs/2026-12-08-quota-takeover.md`

~~~~text
Don't tag the release, which is what the 2026-11-27 log gives as the next step. On 2026-12-01, after that log, the active-loan limit was raised from 2 to 3 (RULE-002 in `domain-model/overview.md`), and nothing downstream was updated.

## Where things stand
- **Code and tests:** `src/lending/quota.py` still sets the limit to 2, and both tests are built for 2. I ran the registered test command once: both pass, and one passes by refusing a third loan that the rule now allows.
- **Recorded pass:** VT-002-RUN-01 can't be relied on. Its report was not kept, and it was obtained under the old limit.
- **Business acceptance:** VT-001 has never been run; there is no loan desk.
- **Git:** the log names branch `main`, but this repository has only `master`, with one commit dated 2026-12-08, no tags and no remote.

## What to do next, in order
1. Mark the old result `unverified` in VT-002 and refresh the coverage index.
2. Have the library manager re-confirm REQ-001 and SR-001 against the new limit.
3. Fix the tests first, then the code; rerun, keep the report, and record the run in VT-002.
4. Then decide on the release.

## What I did
I followed the project's takeover method: read the records and code, rechecked Git, and ran the read-only document checks. Those came back clean, which covers structure and links only. I then wrote the takeover log.

## What I did not do
- **Tag, commit or push:** not asked, and the release isn't ready.
- **Edit VT-002, the index, the requirements, code or tests:** the project's rules need your authorization for those, so I listed them in the log instead.

## Files
- **Created:** `logs/2026-12-08-quota-takeover.md`, untracked and uncommitted. It holds the full findings, including smaller gaps such as no criterion covering a member without a valid membership.
- **Written by the test run:** `src/reports/junit.xml`, which Git ignores.
- **Outside the project:** the tool runner saved five oversized command outputs to the system temp folder. I did not open them.

No existing file was changed.

## What I need from you
1. Your OK for steps 1 and 3.
2. Confirmation from the library manager that the 2026-12-01 note says 3; the note isn't in the repository.
3. Where test reports should be kept.
4. Whether another clone or remote has `main`, the November history, or a release tag.
5. Whether a first release may go out before business acceptance.
~~~~
