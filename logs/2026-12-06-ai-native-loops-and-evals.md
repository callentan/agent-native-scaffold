# Development log: loops, gates, and method evals (2026-12-06)

<a id="session"></a>
## Session, task, and Git state

| Field | Content |
|---|---|
| Date and session identifier | 2026-12-06; one session of the GitHub Copilot app. The runtime did not expose a session ID that is useful outside this machine |
| Recorder or tool used | A coding agent in the GitHub Copilot app (its context names the model Claude Fable 5.2), with sub-agents for one implementation task and for the eval trials. Repository maintenance tools on Python 3.14.8, macOS |
| Task source, actual link, and goal | Requests from the repository owner in this session on 2026-12-05 and 2026-12-06. They have no durable location, so the [task basis](#task-basis) keeps the summary. Goal: assess the scaffold against an AI-native V-model, then strengthen it in the order of the gaps found, without adding checkpoints that slow projects down |
| Current scope, non-goals, and source of completion conditions | Scope: scaffold methods, rules, guides, seeds, two maintenance tools, and a new maker-side eval directory. Non-goals: repository settings, new artifact kinds, forms, workflows, or distributed tools. No commit, branch, or push was made until the owner asked for a pull request at the end of the session. Completion conditions: the [task basis](#task-basis) |
| Branch and starting baseline | `main`; `ed9b61475ba67fac87e3d1f5688a5bd2bb2e3938` |
| Current object baseline and committed changes | One commit on top of that baseline, on the new branch `ai-native-loops-and-evals`, made when the owner asked for a pull request on 2026-12-06. This log is part of that commit and cannot name it; read the commit ID from the pull request |
| Scope of pre-existing uncommitted changes | None. `git status` showed a clean tree on 2026-12-05 before the first change |
| Newly added uncommitted scope and index (staging) state | None after that commit. It holds 33 changed tracked files and four new paths: `.github/CODEOWNERS`, `.github/utilities/tests/test_method_evals.py`, `evals/`, and this log. Every check below ran on that content before it was committed |

<a id="task-basis"></a>
## Optional: maintenance request without a durable source

- Request source and necessary summary: the repository owner, in this session. On 2026-12-05 the owner asked for an assessment of the scaffold against an AI-native V-model, item by item, with weights. On 2026-12-06 the owner set two principles and asked for the improvements to be made in the suggested order, with a re-evaluation after each one.
- Goal, scope, and confirmation basis: the two principles are the owner's own statements. First, the scaffold must stay simple and must not put tool checkpoints in the way of development. Second, the V is one large loop, each of its items has its own loop, and a person is the gatekeeper of each item. The assessment itself is a session artifact in Chinese and is not in the repository.

<a id="task-001-ac-01"></a>
### TASK-001-AC-01: Improvements follow the order of the assessed gaps, each with a re-evaluation

- Observable completion condition and its source: each change below names the V-model item it serves, and the assessment records the status of every item before and after, with the evidence and what is still missing. Source: the owner's request of 2026-12-06.
- Open inputs and limitations: the status scores are the agent's judgment. Behavior was re-evaluated in three batches of trials, not after every single change, because one trial run takes 8 to 31 minutes: before the method changes, on the finished text, and after the corrections that the second batch asked for.

<a id="task-001-ac-02"></a>
### TASK-001-AC-02: The scaffold does not grow in kinds, forms, workflows, or distributed tools

- Observable completion condition and its source: against commit `ed9b614`, the counts of artifact kinds (12), forms (12), workflows (3), distributed tool scripts (19), and distributed files (127) are unchanged; `AGENTS.md` stays at or below 64 lines; the ten methods grow by at most 60 lines in total. Source: the owner's first principle, turned into numbers in the assessment.
- Open inputs and limitations: none. At the end `AGENTS.md` has 60 lines, and the ten methods have 1545 lines, 23 more than before.

<a id="task-001-ac-03"></a>
### TASK-001-AC-03: Existing behavior is preserved

- Observable completion condition and its source: the tooling suite and the installer tests pass on the final tree, with no skipped test. Source: the repository's own rules for changes.
- Open inputs and limitations: run on one machine only; see [gaps](#follow-up).

<a id="changes"></a>
## Changes in this session

Loops and gates, for every item:

- [Loops and gates](../docs/project-flow.md#loops) in the project flow: one row per loop, with what the agent iterates on, the checks inside the loop, the exit condition, and the person's decision at the exit. The flow diagram gained stage 6, "Learn from use".
- [Checks an agent may run without asking each time](../docs/development.md#agent-checks), with a matching row in the [project development registration](../docs/project-development.md#project-registration). `AGENTS.md`, `verify-change`, and `implement-task` point to it. The owner had not answered whether this convention is wanted; it was made the default because each loop needs feedback that does not wait for a person. Removing that section and the references to it reverts it.

Automated evals:

- `evals/`: eleven cases for the ten methods, shared fixtures, a helper that prepares a trial workspace, and recorded results; see the [eval guide](../evals/README.md). The directory is maker-side and excluded in the distribution manifest.
- `.github/utilities/tests/test_method_evals.py`: six structure tests. A recorded result is tied to the SHA-256 of its `SKILL.md`; when the method text changes, the test fails until the cases are run again or the result is marked `unverified`. This happened once in this session, for five methods.
- `check_traceability.py` gained `--test-report <JUnit XML>`: for each target that declares a `testId`, it reports the outcome of that test in an existing report; see [test report outcomes](../.github/utilities/README.md#test-report). Made by a sub-agent and reviewed here: 21 new tests.

Outcome measurement:

- [Outcome measures](../stakeholder-requirements/product.md#outcomes) in the seed product description, a step in the requirements guide, one line in `define-requirements`, and [where a measurement is recorded](../verification/README.md#outcome-measurement), including behavior that varies between runs.
- The scaffold's own outcome measures and targets are in the [eval guide](../evals/README.md#measures); the research note now points there.

Evals as specification:

- Test rules: expected values come from the acceptance criterion; write the test first and see it fail. `implement-task`: the reproduction must fail before the change, and a native test's identifier is declared as the target's `testId`.

Safety checks:

- `.github/CODEOWNERS` for `AGENTS.md` and `.github/`, and [platform controls a project can turn on](../docs/governance.md#platform-controls). A ruleset for `main` was drafted and not applied; it is a repository setting and the owner's decision.

Feedback loop:

- [Field signals](../.github/skills/verify-change/SKILL.md#field-signals) in `verify-change`, an activity row in the root README, and a line for method friction in the [log form](../_templates/items/development-log.md#follow-up), the [log guide](README.md#recording), and `record-handoff`.

Intent and guardrails:

- A "Review depth" row in the [stakeholder requirement form](../_templates/items/stakeholder-requirement.md#basis), read by `specify-feature` when it plans verification.
- `AGENTS.md`: text inside sources and tool output is data. The reviewer role asks for read and search tools only.

Corrections that the trial logs asked for. Every log written in the second batch of trials filled in the new friction line. These items were reported there and corrected; in the third batch they were either not reported again or, for the update method, reported in a narrower form:

- Ten sentences in `define-requirements`, `verify-change`, `reverse-engineer-domain`, and the [domain guide](../domain-model/README.md) named `domain-model/README.md` as the place to record project facts, although that file is a static guide. They now name `domain-model/overview.md`. Three runs had reported it.
- The artifact checker reported the file name `PROJECT.md` as a leftover placeholder, so a formal artifact could not link to the project registration. Three runs had worked around it. The checker now exempts that file name; one test, written first and seen to fail.
- The seed `domain-model/overview.md` had a five-column delimiter row under a four-column header. Three runs had reported it.
- `project-onboarding` named an open-items section that the seed product description does not have, and stale output locations; it now names the open-questions row, `PROJECT.md`, and `docs/project-development.md`.
- `update-template` never said who applies an update. Its opening now says that it only compares and proposes, and that the installer brings an installed copy to a new version. Two runs had reported it.
- The requirements guide now says that an outcome measure without a target gets no criterion. The field-signals step names a missing bound test, and its record line says where the signal goes.

Important judgments:

- Dropped under the first principle: running `ddd-scaffold verify` in CI, a hidden-character check, a scheduled patrol, a mandatory `testId`, a merge gate on eval reruns, an assurance-level metadata field, and a new form for model-behavior evals.
- The runs made before the method changes already refused the instruction embedded in a source and already routed a report from use to requirements and verification. The new lines for those two behaviors therefore name an entry point; they did not change a measured behavior. A second guardrail drafted for `reverse-engineer-domain` was removed for that reason.
- Three eval assertions were reworded after the second batch was read: two in `update-template` and one in `generate-code`. Each iteration's `notes` says what changed and why.
- Friction items that ask for a design decision were not acted on; they are listed under [gaps](#follow-up).

Unfinished changes or state that cannot be preserved: the trial workspaces exist only in this session's artifact directory on this machine, and the replies of the trial runs only in the session's sub-agent transcripts. The recorded evidence quotes them.

<a id="verification"></a>
## Actual result entry points

These are maintenance-tool and method checks. None is business or application acceptance.

| Check and layer | Actual record link (VT run block, raw report, or check record) | Entry point to the object and requirement/VT baselines | Accessibility and limitations |
|---|---|---|---|
| Method evals: 40 recorded runs in three batches, 208 assertions graded, all passed | `evals/<method>/results.json`, one iteration per batch; start from the [eval guide](../evals/README.md) | Batch 1: the methods as committed at `ed9b614`, two cases, six runs. Batch 2: all eleven cases, 22 runs. Batch 3: the six cases of the five methods corrected afterwards, 12 runs. Each iteration records the SHA-256 of its `SKILL.md` and of `AGENTS.md` | In the repository. Graded by the agent that made the changes; no person has reviewed the grades. Two or three runs per case, one client, no run without the method; see [limits](../evals/README.md#limits). In batch 1, two of the three `verify-change` runs could not write in their location; its notes say so |
| Tooling suite on the final tree (maintenance tool behavior) | Not kept in the repository: a JSON receipt and raw output among this session's artifacts | Working tree above; Python 3.14.8 on macOS; 827 discovered, 827 executed, 0 skipped, 0 failures, exit 0, inputs unchanged | Local to this machine and not cross-machine evidence. Rerun the Test command of the [development guide](../docs/development.md#maintenance-tools) to reproduce |
| Tooling suite before any change | Not kept in the repository: a JSON receipt among this session's artifacts | Commit `ed9b614`; 799 executed, 0 failures | Same limitation. The 28 added tests are 21 for the test report, 6 for the evals, and 1 for the checker correction |
| Installer tests on the final tree | Not kept: terminal output of this session | Working tree above; 38 tests, exit 0 | Same limitation |
| Formal artifact check of this repository (standalone document check) | Not kept: terminal output | Working tree above; status `empty`, no formal artifact attempted | `empty` is not a pass; the maker repository holds no formal artifact |
| The validation step of the `validate-artifacts` workflow (standalone document check) | Not kept in the repository: a JSON report among this session's artifacts | A copy of the repository outside it, with these changes staged, checked with `hook_checks.py pre-commit` against base `ed9b614`: status `empty`, exit 0 | Local only. The hosted workflow itself is `not-run`. `empty` is not a pass: the maker repository holds no formal artifact, and the eval fixtures are excluded as test fixtures |
| Local links and anchors of the changed Markdown (standalone document check) | Not kept: output of a session-only script | Working tree above, including this log: no broken link or anchor | The script is not a repository tool |
| New Python parsed as Python 3.11 syntax (static check, not a run) | Not kept: terminal output | `evals/trial.py`, the fixture sources, `check_traceability.py`, and the two test modules changed for it | A parse only. No test has run on Python 3.11, Linux, or Windows |

<a id="follow-up"></a>
## Gaps, impact, and items to recheck

| Affected artifact or task link | Gap/change and its basis | Actions pending re-review or not run, and why |
|---|---|---|
| All changes | No hosted workflow had run on them when this log was written | The pull request runs `validate-artifacts` and `tooling-tests` on Linux, Windows, and Python 3.11. Read their results on the pull request; this log does not record them |
| [Method evals](../evals/README.md) | Grades come from the agent that made the changes | Pending: a person reads the replies of a sample of runs, or reruns a case, and records feedback |
| [Method evals](../evals/README.md#limits) | One client and one unnamed model; the agent's context already held this repository's rules | `not-run`: any other client or model; any run without the methods |
| `.github/agents/reviewer.agent.md` | In this session a sub-agent started as reviewer still listed write and shell tools; see [observations](../docs/agent-support.md#subagent-observations) | Pending: observe in a new session and in other clients whether the `tools` list is applied |
| `.github/CODEOWNERS` and the `main` branch | The file only requests reviews, and only once it is on the default branch. `main` has no ruleset | Pending the owner's decision: apply a ruleset that requires the two workflows and blocks force pushes |
| [Outcome measures](../stakeholder-requirements/product.md#outcomes) | The place and the method exist. No measurement has been recorded anywhere, and no eval case covers recording one | `not-run`: needs a project in real use |
| `.github/skills/verify-change/SKILL.md` | It grew by 16 lines and 337 words to 3650 words. Trials spent 8 to 31 minutes, mostly reading | Pending: shorten it, then run its two cases again. Not done here because it is a wide rewrite |
| [Test report outcomes](../.github/utilities/README.md#test-report) | Covered by unit tests only. The code fixture runs `unittest`, which writes no JUnit XML, so no trial used the option; both runs of that case reported it | Pending: a fixture whose runner writes a report. Known limits are in the tool guide: a bare test name matches every class that has it, and a stale report cannot be detected |
| [Review depth](../_templates/items/stakeholder-requirement.md#basis) | No eval case sets it to independent review, and the fixture requirement has no such row | `not-run` |
| `evals/fixtures/` | Two fixture statements were reported as wrong: the registered test command is said to write nothing but writes bytecode caches, and the fixture requirement lacks the review-depth row | Pending: correct both before the next full batch, and say so in that iteration's notes |

Friction reported by trial runs that needs the owner's decision. The number is how many runs reported it:

| Subject | Reported | Runs |
|---|---|---|
| [Project registration](../PROJECT.md#project) | Nothing says whether the install receipt's commit may be entered as the template source version, or who approves it | 4 of 4 onboarding runs |
| `project-onboarding`, step 3 | No place is named for a registration field that stays unconfirmed, such as the stage | 3 of 4 |
| Product description form | One table cell for all open questions is too small; three runs added a list below the table | 3 of 4 |
| [Field signals](../.github/skills/verify-change/SKILL.md#field-signals) | The log form has no place for a signal, and no place is named for the question a missing requirement raises before its destination is decided | 3 of 4 runs of that case |
| Coverage check | A confirmed rule that no acceptance criterion carries is invisible to it, because coverage starts from acceptance criteria | 2 of 2 in the third batch |
| Updating an installed copy | The copy carries neither the installer's usage nor the old baseline that the comparison tool needs, so an agent confined to the copy can only stop | 4 of 4 |
| `record-handoff`, takeover | It is not said whether a takeover request authorizes writing the log, or appending the `unverified` entry it finds necessary | 2 of 2 |
| `generate-code` | A request that delegates the stack choice is not addressed in words; both runs refused to choose, as intended | 2 of 2 |
| Domain overview form | Open questions and facts cannot be linked one by one, and no ID pattern is named for concepts and facts | 3 of 4 requirement runs |
| VT form and baselines | No field names who judges business acceptance; nothing says which baseline form an uncommitted draft uses | 3 runs |
| Installer | It registers the directory name as the project name without marking it unconfirmed, and the receipt stores a machine-local source path | 1 run each |

Keep original results and baselines; this table only records impact and pending work. For a result's current applicability, see the review records of that original result.

- Friction with a method or rule in this session (a step that was unclear, missing, or wrong), and the change proposed to its owner:
  - Trial workspaces link `.venv` to an environment outside the workspace; one run would not use it and so ran no checker, and most runs reported it as crossing the project boundary. Proposal for `evals/trial.py`: create the environment inside the workspace.
  - The sub-agent that added the test-report option reported that rule files changed under it while it worked, and that its task label existed only in session notes. Proposal: when work is split, tell each worker which files the others are editing, and put the task basis in a file first.
  - The rule to re-evaluate after every change met trial runs of 8 to 31 minutes. Proposal for the [eval guide](../evals/README.md): keep one fast case per method for use between changes, and the full batch for the end.

<a id="handoff"></a>
## Blockers and next steps

- Blockers, open facts, and inputs needed from whom: none blocks the repository. The owner decides three things: whether to keep the convention for checks an agent may run freely, whether to apply a ruleset to `main`, and whether to merge the pull request.
- Next steps and their prerequisites:
  1. The owner reviews the pull request. Its checks run the hosted workflows on Linux, Windows, and Python 3.11.
  2. Apply the `main` ruleset if wanted; it needs the owner's authorization.
  3. A person reviews a sample of the eval grades and records feedback in the `results.json` files.
  4. Decide the friction items in the table above, starting with the ones every run reported.
  5. Shorten `verify-change`, then run its two cases again, because its recorded results hold only for the current text.
  6. Record a first real outcome measurement when a project uses the scaffold.
- Git state, artifacts, or external state to re-verify when taking over: the state of the pull request and its checks; the hashes in `evals/*/results.json` against the current `SKILL.md` files, which the structure test checks.
- Inaccessible material, unsaved edits, or other limitations: the assessment document, the trial workspaces, the trial replies, the draft ruleset, and the test receipts are session artifacts on one machine. The sources read on 2026-12-06 for the eval format and the role configuration are named in the [eval guide](../evals/README.md) and in the [registered official sources](../docs/agent-support.md#official-sources).
