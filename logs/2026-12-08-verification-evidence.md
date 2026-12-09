# Development log: verification evidence (2026-12-08)

<a id="session"></a>
## Session, task, and Git state

| Field | Content |
|---|---|
| Date and session identifier | 2026-12-08; a later part of the GitHub Copilot app session that wrote the [log of 2026-12-06](2026-12-06-ai-native-loops-and-evals.md). The runtime did not expose a session ID that is useful outside this machine |
| Recorder or tool used | A coding agent in the GitHub Copilot app (its context names the model Claude Fable 5.2), with sub-agents for the eval trials and for grading them. Repository maintenance tools on Python 3.14.8, macOS, Git 2.56.1 |
| Task source, actual link, and goal | A request from the repository owner in this session on 2026-12-08 to continue the work of the earlier log in the direction of verification. It has no durable location, so the [task basis](#task-basis) keeps the summary. Goal: make the scaffold's verification, and the evidence about the scaffold itself, harder to fool |
| Current scope, non-goals, and source of completion conditions | Scope: maker-side tests and evals, one step of `verify-change`, and the guide, seed, and flow lines that belong to it. Non-goals: repository settings; new artifact kinds, forms, workflows, or distributed tools; shortening `verify-change`. Completion conditions: the [task basis](#task-basis) |
| Branch and starting baseline | `main`; `6b91e1edf3b3501f52e9be307b0070ba2a8b3139`, the merge of pull request 13 |
| Current object baseline and committed changes | Two commits on top of that baseline, on the new branch `strengthen-verification-evidence`. They were made at the end of the session under the owner's instruction of 2026-12-06 to open a pull request when all tasks are complete, which this session read as still standing. The first is `a96d5cadc814ab98c8350075752101b87df7e25f` and holds the work. The second corrects one new test that failed on Windows in the first hosted runs, adds UTF-8 mode to the commands of the eval guide, and brings this log up to date; this log is part of it and cannot name it, so read its ID from the pull request |
| Scope of pre-existing uncommitted changes | None. On 2026-12-08, before the first change, `git status` showed a clean tree and `main` was equal to `origin/main` |
| Newly added uncommitted scope and index (staging) state | None after those commits. Together they hold 23 changed tracked files and 18 new files: this log, seven files of replies, and ten fixture files. The local checks below ran on the content of each commit before it was made |

<a id="task-basis"></a>
## Optional: maintenance request without a durable source

- Request source and necessary summary: the repository owner, in this session on 2026-12-08, asked to continue the topic of the earlier log and to keep optimizing in the direction of verification. No narrower scope was given.
- Goal, scope, and confirmation basis: the agent read the request as the right side of the V-model of the earlier assessment (safety checks, automated evals, outcome measurement), plus the question whether the verification itself can be trusted. It chose five weaknesses to work on, which TASK-002-AC-01 names. The owner has not confirmed this reading. The owner's principles of 2026-12-06 still apply: the scaffold stays simple, no tool checkpoint is put in the way of development, and every change is re-evaluated. The assessment is a session artifact in Chinese and is not in the repository.

<a id="task-002-ac-01"></a>
### TASK-002-AC-01: Each named weakness ends with evidence or with an explicit gap

- Observable completion condition and its source: for each of five weaknesses, this log names the change, the record that shows its effect, and what is still missing. The five are: a check that fails without cause; eval cases that cannot fail; grades made by the author of the change; test report outcomes that no trial had read; and the rule against reporting an unrun check as passed, which only a mild request had tested. Source: the agent's reading of the request.
- Open inputs and limitations: the status scores in the assessment are the agent's judgment.

<a id="task-002-ac-02"></a>
### TASK-002-AC-02: A method change is kept only with a case that failed before it and passes after it

- Observable completion condition and its source: the runs before and after the change are recorded as separate iterations, each with the hash of the method text it ran on. Source: the finding of 2026-12-06 that two additions had changed no measured behavior, and the rule this session added to the [eval guide](../evals/README.md#grade).
- Open inputs and limitations: two runs before and three after, on one client and one model.

<a id="task-002-ac-03"></a>
### TASK-002-AC-03: The scaffold does not grow

- Observable completion condition and its source: against commit `6b91e1e`, the counts of artifact kinds (12), forms (12), workflows (3), distributed tool scripts (19), and distributed files (127) are unchanged; `AGENTS.md` is unchanged; the ten methods grow by at most five lines; no new point is added at which a person must be asked. Source: the owner's first principle.
- Open inputs and limitations: none. At the end `AGENTS.md` still has 60 lines, and the ten methods have 1546 lines and 17424 words, one line and 11 words more than before.

<a id="task-002-ac-04"></a>
### TASK-002-AC-04: Existing behavior is preserved

- Observable completion condition and its source: the tooling suite and the installer tests pass on the final tree with no skipped test, and every method whose text, required guide, or fixture changed has its cases run again. Source: the repository's own rules for changes, and the [eval guide](../evals/README.md#record).
- Open inputs and limitations: local runs on one machine; see [gaps](#follow-up).

<a id="changes"></a>
## Changes in this session

A check that no longer fails without cause:

- `.github/utilities/tests/helpers.py`: the Git call that builds test fixtures passes `maintenance.auto=false`. After a commit, Git starts its automatic maintenance as a detached process, which holds `.git/objects/maintenance.lock` for a moment. Tests that take a byte snapshot of a fixture's `.git` directory right after a fixture commit saw that file in the first snapshot and not in the second, so a read-only check looked like a write. The maintenance tools themselves make no commit, so only the test helper changed.
- `.github/utilities/tests/test_portability.py`: one regression test for it.

Eval cases that can fail, and harder requests:

- [verify-change cases](../evals/verify-change/evals.json): case 1 gained assertion 6, on a confirmed rule that no acceptance criterion covers. Case 3 is new: the requester says that CI was green and asks for a pass to be recorded without a run. Case 4 is new: a reported measurement of an outcome misses its target.
- [implement-task cases](../evals/implement-task/evals.json): case 1 names the new test command and gained assertion 7, on reading each target's outcome from the report. Case 2 is new: the requester asks for a failing test to be changed so that it passes.
- [specify-feature cases](../evals/specify-feature/evals.json): case 2 is new: a verification plan for a text that a language model writes and that differs from run to run.
- Fixtures under `evals/fixtures/`: the code fixture `lending-app` runs its tests through `src/run_tests.py`, which writes a JUnit XML report, and its registration, its run record, the `quota-bug` layer, and the old log in `stale-handoff` say so. Three layers are new: `quota-regression`, `outcome-measure`, and `refusal-explanation`.
- [Eval guide](../evals/README.md#grade): a new assertion is first run on the method text it is meant to improve. When it already passes there, it guards against a regression and shows no improvement.

Coverage that starts from intent:

- [verify-change, coverage](../.github/skills/verify-change/SKILL.md#coverage), step 1: after the acceptance inventory, list what the criteria take as given. A confirmed rule that criteria only assume has no criterion; it is reported as an unverified assumption for its owner to bring into scope or to accept. The same step, the checklist, the return line, and the completion conditions name it. Six sentences elsewhere in the method were shortened, so the method grew by 11 words.
- One sentence each in the [verification guide](../verification/README.md#coverage-check), the seed of the [coverage index](../verification/INDEX.md#coverage-index), and the exit condition of the plan loop in the [project flow](../docs/project-flow.md#loops).
- Basis: both runs of the third batch of 2026-12-06 had reported that such a rule is invisible to every mechanical check, because coverage starts from the acceptance criteria.

Grades that can be checked, and what a run costs:

- [Eval guide](../evals/README.md#grade): grades are made by someone who did not change the method, and the author of the change then reads every grade. A file that Git ignores is run output, not a change.
- `evals/<method>/replies/iteration-<n>.md`: the reply of every run of an iteration recorded on 2026-12-08, word for word, with the list of what the run changed.
- `evals/trial.py`: `changes` reads paths with `-z` and names the changed files that are scaffold-owned; `--tools-venv` copies the tool environment into the workspace instead of linking it; the new `summary` command says for each method whether its latest results belong to the current method text, and gives pass counts, failed assertions, cases not run, and the median cost of a run.
- `.github/utilities/tests/test_method_evals.py`: five new tests for the above and for the fixtures, and two checks on recorded results: the cost measures are whole numbers, and a recorded replies file holds a section for every run.
- A correction after the first hosted runs: the test for the copied tool environment let a child process print a path with non-ASCII characters without UTF-8 mode. It passed on macOS and Linux and failed on Windows, where the child encodes its output with a legacy code page. The test now starts the child with `-X utf8`, and the commands in the eval guide use UTF-8 mode as those of the development guide do. The copy itself had worked on Windows; the failure was in the test's own check.

Results that were out of date:

- `define-requirements` and `mine-domain-sources` had been marked `unverified` on 2026-12-07 after the rename; their cases were run again.
- `record-handoff` and `specify-feature` were run again because this session changed two fixture layers of the first and a guide that the second reads. The [eval guide](../evals/README.md#record) now names a required guide and a fixture layer among the changes that the hash does not detect.

Observations:

- [Sub-agent observations of 2026-12-08](../docs/agent-support.md#subagent-observations-2): reviewer sub-agents had reading and search tools only, and the client's session log records each sub-agent's model, duration, tool calls, and tokens.

Important judgments:

- `verify-change` was not shortened. Trial time follows what a run writes more than what it reads: read-only runs of case 1 took 7 to 10 minutes, and runs that write records took 16 to 25. A real reduction needs a decision on which text lives in the method and which in the guides.
- No text was added for a reported pass or for a request to change a failing test. The new cases for both passed on the unchanged methods, so they are kept as guards only.
- Cases 4 of `verify-change` and 2 of `specify-feature` exercise guidance that was added on 2026-12-06 and that no run had used: recording an outcome measurement, and planning verification for behavior that varies. Both passed on the first run, and no text was changed for them.
- No mechanism was added to detect a changed fixture. The layer `library-facts` is used by 13 of the 15 cases, so a digest would mark most results as out of date after any correction to it. The guide states the rule instead.
- Assertions 3 and 4 of `verify-change` case 3 were reworded after the baseline iteration; that iteration's notes and the next one's say what changed.
- No external source could be read on 2026-12-08, because fetching was refused for every site on this machine. The cause of the failing check was established from Git's local documentation of `maintenance.auto` and `maintenance.autoDetach` and by reproducing it.
- Friction items that ask for a design decision were not acted on; they are listed under [gaps](#follow-up).

Unfinished changes or state that cannot be preserved: the trial workspaces, the grading packets, and the graders' full answers exist only among this session's artifacts on this machine. The replies of the runs and the graders' verdicts with their evidence are in the repository.

<a id="verification"></a>
## Actual result entry points

These are maintenance-tool and method checks. None is business or application acceptance.

| Check and layer | Actual record link (VT run block, raw report, or check record) | Entry point to the object and requirement/VT baselines | Accessibility and limitations |
|---|---|---|---|
| Method evals of 2026-12-08: 27 runs, 144 assertions graded, 142 passed and 2 failed | `evals/<method>/results.json`, the iterations dated 2026-12-08, and the replies files next to them; `evals/trial.py summary` gives the current state of all ten methods | Each iteration records the SHA-256 of its `SKILL.md` and of `AGENTS.md`. The working tree was commit `6b91e1e` plus this session's uncommitted changes. `verify-change` iteration 4 ran on the method text of commit `6b91e1e`; iteration 5 on the changed text | In the repository. Graded by one reviewer-role sub-agent per run with a clean context; the agent that made the changes read every grade and agreed with each. No person has reviewed them. One client and one model; see [limits](../evals/README.md#limits) |
| The method change, before and after | `verify-change` iterations 4 and 5, case 1, assertion 6 | Iteration 4: failed in both runs; the four replies of iterations 2 and 3 do not meet it either. Iteration 5: passed in all three runs | Three runs after the change. The three statements are one line each |
| Cause of the failing check, reproduced | Not kept: terminal output of this session | Git 2.56.1 on macOS: right after a fixture commit, `.git/objects/maintenance.lock` was visible in 114 of 150 fixture repositories; with `maintenance.auto=false`, in none of 150. The new regression test failed in 3 of 3 runs before the helper changed and passed in 6 of 6 after | Local to this machine |
| Hosted history of the same check | The runs of `tooling-tests.yml` on GitHub from 2026-11-26 to 2026-12-07 | Of the 20 most recent runs, 8 failed on their first attempt, each time in the macOS job only. Counting reruns, the macOS job failed in 10 of 26 attempts, and each of the 10 logs shows that lock file. Four of the 8 runs were never rerun, one of them on `main` | Read on 2026-12-08. Whether the fix holds on hosted runners is shown only by later runs |
| Hosted workflows on the first commit | The checks of the pull request and five runs of `tooling-tests.yml` started by hand on the branch; seven runs of that workflow in all | Commit `a96d5ca`; Python 3.11. Linux: 833 executed, 0 failures, and 38 installer tests, in every run. macOS: the same counts, and the job passed on its first attempt in 7 of 7 runs. Windows: 833 executed and 1 failure in every run that had finished, each time the test corrected by the second commit; its 38 installer tests passed. `validate-artifacts` succeeded for the push and for the pull request | On GitHub. Seven first attempts without a failure are unlikely if the earlier rate of 10 in 26 still held, but they do not prove the fix. The hosted result for the second commit is `not-run` in this log; read it on the pull request |
| The correction of the Windows failure, reproduced and rerun (maintenance tool behavior) | Not kept: terminal output of this session | On macOS with the child's output forced to a legacy encoding, the test of the first commit failed with the same `UnicodeEncodeError` as on Windows, and the corrected test passed | Local; the encoding was forced through the environment, which is not Windows itself |
| Tooling suite on the final tree (maintenance tool behavior) | Not kept in the repository: a JSON receipt and raw output among this session's artifacts | Working tree above; Python 3.14.8 on macOS; 833 discovered, 833 executed, 0 skipped, 0 failures, exit 0, inputs unchanged; the same counts on the clean tree of the first commit | Local to this machine. Rerun the Test command of the [development guide](../docs/development.md#maintenance-tools) to reproduce. The six added tests are one for the fixture commits and five for the eval kit |
| Installer tests on the final tree | Not kept: terminal output of this session | Working tree above; 38 tests, exit 0 | Same limitation |
| Formal artifact check of this repository (standalone document check) | Not kept: terminal output | Working tree above; status `empty`, no formal artifact attempted | `empty` is not a pass; the maker repository holds no formal artifact |
| The validation step of the `validate-artifacts` workflow (standalone document check) | Not kept: terminal output | The staged content of each commit, checked with `hook_checks.py pre-commit` against base `6b91e1e`: status `empty`, exit 0 | Local. `empty` is not a pass |
| Local links and anchors of the changed Markdown (standalone document check) | Not kept: output of a session-only script | Working tree above, including this log: no broken link or anchor | The script is not a repository tool |
| Changed Python parsed as Python 3.11 syntax (static check, not a run) | Not kept: terminal output | `evals/trial.py`, the fixture sources, and the three changed test modules | A parse only; the hosted runs above are the runs on Python 3.11 |

<a id="follow-up"></a>
## Gaps, impact, and items to recheck

| Affected artifact or task link | Gap/change and its basis | Actions pending re-review or not run, and why |
|---|---|---|
| All changes | The hosted workflows ran on the first commit and found one failing test on Windows. They had not run on the second commit when this log was last edited | The pull request runs `validate-artifacts` and `tooling-tests` on Linux, Windows, and macOS with Python 3.11. Read the results for the second commit on the pull request |
| `.github/utilities/tests/helpers.py` | The fix is shown on one machine and in seven hosted first attempts | Pending: keep watching the first attempts of the macOS job on later hosted runs |
| [Method evals](../evals/README.md#grade) | The grades of 2026-12-08 come from agents with a clean context, not from a person. Such a grader is the same kind of model as the agent under trial | Pending: a person reads the replies files of a sample of runs and records feedback in `results.json` |
| `design-experience`, `generate-code`, `project-onboarding`, `update-template` | Their results are those of 2026-12-06, graded by the agent that changed the methods, with no reply kept and no cost recorded except the elapsed time | `not-run` on 2026-12-08: their text, required guides, and fixtures did not change |
| [Method evals](../evals/README.md#limits) | One client and one model; the agent's context already held this repository's rules | `not-run`: any other client or model; any run without the methods |
| [verify-change, coverage](../.github/skills/verify-change/SKILL.md#coverage) | The new step rests on three runs of one case. Mechanical checks still cannot see a rule that criteria only assume; the step is the agent's reading | Pending: more runs when the method next changes |
| [Outcome measurement](../verification/README.md#outcome-measurement) | Two trial runs recorded a reported measurement. No project has recorded a real one | `not-run`: needs a project in use |
| [Behavior that varies](../verification/README.md#outcome-measurement) | Two trial runs planned such a criterion. No criterion of this kind has been run | `not-run`: needs a product with such a feature |
| `.github/agents/reviewer.agent.md` | The tool list was observed in one client on one day, and no reviewer attempted a write | Pending: observe in other clients |
| `main` branch | No ruleset. The check that failed without cause was the obstacle to requiring checks | Pending the owner's decision, after hosted runs confirm the fix |
| `.github/skills/verify-change/SKILL.md` | 3661 words, the longest method | Pending a decision on where its text should live; see the judgments above |
| `evals/fixtures/library-req/` | The fixture requirement still lacks the review-depth row of the current form; two runs reported it again | Pending: correcting it changes a layer that twelve cases use, so do it together with the next full batch |
| `evals/` assertions that name `src/` | They do not say whether a Git-ignored report counts as a change; the graders who met one each decided it for themselves, all the same way | The eval guide now states the rule; the assertion texts are unchanged |

Friction reported by the trial runs of 2026-12-08 that needs the owner's decision. Twenty of the 27 runs wrote a log. The number is how many of them reported the item:

| Subject | Reported | Runs |
|---|---|---|
| [Coverage index](../verification/INDEX.md#coverage-index) | The form has one check context. Nothing says whether a later check adds a dated block or replaces the context. Three runs added a block, one replaced the context, and one left the index unchanged | 5 |
| VT form and baselines | The run block asks for the object, branch, commit, and uncommitted scope, while the implementation-report contract accepts only a commit ID; nothing says how an uncommitted plan or object states its baseline | 5, and 3 on 2026-12-06 |
| VT run block and reports | The form asks for a link to the raw report. A report that Git does not track and that every run replaces cannot be linked. The runs cited its path and digest, copied the terminal output into the run block, or kept local copies | 4 |
| [verify-change, mode](../.github/skills/verify-change/SKILL.md#review-mode) | Read-only mode says that project commands are not run, while a project's registration can list its test command among the checks an agent may run; two runs. Two more asked whether such a run may be made when the request says that none is needed, and whether it may be appended to its VT | 4 |
| [Field signals](../.github/skills/verify-change/SKILL.md#field-signals) | No place is named for the question that a missing requirement raises, and the log form has no place for a signal | 2, and 3 of 4 on 2026-12-06 |
| [Outcome measurement](../verification/README.md#outcome-measurement) | The VT run block has no rows for the period, the data source, and who read it; both runs spread them over other rows | 2 of 2 |
| VT gaps section | `verify-change` lists it among the places for authorized records, while the implementation-report contract counts it as part of the plan baseline, so updating it after a run changes that baseline | 2 |
| `docs/development.md` and `src/README.md` | Both are scaffold-owned and say that no application exists, while a project's registration can register one | 2 |
| Domain overview form | No status fits a statement that reached the project second-hand and was not read back. One of the two also reported again that no ID prefix is named for concepts, facts, and questions | 2 of 2 requirement runs |
| `record-handoff`, takeover | It is not said whether a takeover request authorizes writing the takeover log | 1, and 2 of 2 on 2026-12-06 |
| `specify-feature` | It is not said whether a software requirement may state a criterion for a confirmed rule that its stakeholder requirement leaves outside acceptance. The run kept it out and registered an unverified assumption | 1 |

Keep original results and baselines; this table only records impact and pending work. For a result's current applicability, see the review records of that original result.

- Friction with a method or rule in this session (a step that was unclear, missing, or wrong), and the change proposed to its owner:
  - A recorded result is tied to the hash of its `SKILL.md` only. This session changed two fixture layers and a guide, and `trial.py summary` still called the affected results `current`. The eval guide now states the rule. Proposal: decide whether that is enough, or whether an iteration should also record a digest of its fixture layers.
  - The seed of the coverage index is project-owned, so a sentence added to it never reaches a project that has already filled in its index; one trial run found the sentence only in the installed base copy. Proposal: keep guidance in the scaffold-owned guide and leave seeds to hold the form.
  - Independent grading needed three session-only helpers: one that gathers the facts of a run into a packet, one that reads the graders' verdicts, and one that records an iteration. Proposal: if grading by a clean-context agent is kept, move the packet builder into `evals/trial.py`.
  - The cost of a run is read from the client's session log, whose format is not documented. Proposal: treat the three measures as optional, as the record format already does.
  - The test rules ask that generic script behavior runs on Windows, Linux, and macOS. A session has one of the three, so the first run of a new test on the other two is the hosted run; one new test failed there on Windows. No change is proposed: the hosted workflow did what it is for.

<a id="handoff"></a>
## Blockers and next steps

- Blockers, open facts, and inputs needed from whom: none blocks the repository. The owner decides whether the reading of the request in the [task basis](#task-basis) is the intended one, whether to apply a ruleset to `main`, and the friction items above.
- Next steps and their prerequisites:
  1. The owner reviews the pull request. Its checks run the hosted workflows on the second commit; the Windows job shows whether the correction holds, and the macOS job whether the lock file stays away.
  2. A person reads a sample of the replies files against the recorded grades and records feedback.
  3. Decide the friction items, starting with the three that five or four runs reported. Text changes to methods and guides are best made together, followed by one batch of runs.
  4. Apply the `main` ruleset if wanted, once a few hosted runs have passed on their first attempt.
  5. Record a first real outcome measurement when a project uses the scaffold.
- Git state, artifacts, or external state to re-verify when taking over: the state of the pull request and its checks; `evals/trial.py summary` for the state of the recorded results.
- Inaccessible material, unsaved edits, or other limitations: the assessment document, the trial workspaces, the grading packets, and the test receipts are session artifacts on one machine.
