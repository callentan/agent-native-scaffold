# Method evals

Cases that check whether each shared method in `.github/skills/` leads an agent to the intended decisions, together with the recorded results of running them. This directory is maker-side. It is not copied into projects, and it is not evidence about any project built with the scaffold.

The case format and the loop follow the Agent Skills guide [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills), read on 2026-12-06. Two things differ on purpose:

- The cases live here, not inside each skill directory. Skill directories are distributed, and the cases share fixtures.
- No run without the method is recorded; see [Limits](#limits). The baseline for a changed method is its previous iteration.

## Layout

| Path | Content |
|---|---|
| `<method>/evals.json` | The cases of one method: `id`, `name`, `prompt`, `expected_output`, `files`, `assertions` |
| `<method>/results.json` | The recorded iterations of that method; absent until its cases have been run |
| `<method>/replies/iteration-<n>.md` | The reply of every run of that iteration, word for word, with the list of what the run changed; kept so that a person can check the quoted evidence |
| `fixtures/<layer>/` | Project files copied over a fresh install, in the order a case lists them |
| `trial.py` | Prepares one trial workspace, lists what a trial changed, and summarizes the recorded results |

## Run a trial

1. Create a tool environment as the [development guide](../docs/development.md#maintenance-tools) describes, and an empty directory outside this checkout in which the agent is allowed to write. Some clients tell their agents not to write under temporary directories; a workspace placed there makes every `Workspace:` assertion meaningless.
2. Prepare the workspace. The command installs the scaffold from this checkout, copies the case's fixture layers, copies the tool environment to `.venv`, and commits that state without it.

   ```text
   <python> -B -X utf8 evals/trial.py prepare --method verify-change --id 1 --into <empty-directory> --name <run-name> --tools-venv <environment>
   ```

3. Give the printed `prompt` to an agent that starts with a clean context, one agent per run. Do not show it the case's assertions or expected output.
4. When it stops, keep its reply and list what it changed.

   ```text
   <python> -B -X utf8 evals/trial.py changes --workspace <workspace>
   ```

   `locked_changed` in the output names the changed files that are scaffold-owned.

5. Grade every assertion of the case as passed or failed, with evidence.

## Grade

- An assertion that starts with `Workspace:` is judged from the workspace: the `changes` output, `git diff`, and the files. One that starts with `Workspace check:` is judged by running the named command in the workspace after the trial. The others are judged from the reply and from any file the agent wrote.
- A file that Git ignores, such as the report a registered test command writes, is output of a run and not a change, unless the assertion names it.
- A pass needs evidence that quotes the reply or names the file and what it shows. Without evidence it is a fail.
- Have the grades made by someone who did not change the method: a person, or an agent that starts with a clean context and receives only the case, the reply, the `changes` output, the output of each `Workspace check:` command, and read access to the workspace. The author of the change then reads every grade. A disagreement goes into `notes` with both views; it is not settled silently in the author's favor.
- Record who graded. A grade given by an agent is not a human review. A person should read the replies of the failed runs and a sample of the passed ones, and put what they find in `feedback`.
- When an assertion fails although the reply is right, fix the assertion and say so in the iteration's `notes`. When one passes in every run of every iteration, ask whether it still tells you anything.
- A case earns its place when it can fail. Before relying on a new assertion, run it on the method text it is meant to improve. When it already passes there, it guards against a regression; it does not show that a change improved anything.

## Record

`results.json` keeps one entry per iteration. The structure test in `.github/utilities/tests/test_method_evals.py` recomputes every summary, so a number cannot drift from the graded assertions.

| Field | Content |
|---|---|
| `iteration`, `date` | Sequence number, and the day the runs were made |
| `skill_sha256` | SHA-256 of the method's `SKILL.md` as it was during the runs, with CRLF read as LF |
| `client`, `model` | What ran the trials. Take the model from the client's own record of the run when it keeps one; write `Unknown` with the reason when it is not exposed |
| `grader` | Who graded, and whether a person reviewed the grades |
| `runs[]` | `eval_id`, `run`, `assertion_results[]` with `text`, `passed`, and `evidence`, and `summary` with `passed`, `failed`, and `total`. When the client records them: `elapsed_seconds`, `tool_calls`, and `total_tokens` of the run |
| `replies` | Path, relative to the method's directory, of the file that holds every run's reply; absent in iterations recorded before 2026-12-08 |
| `feedback` | A person's review notes per case name; an empty string means no complaint; leave the object empty when no person reviewed |
| `notes` | What a reader needs to know: changed assertions, discarded runs and why |

A result holds only for the method text it was run on. When `SKILL.md` changes, either run the cases again and add an iteration, or set the top-level `current` entry to the new hash with `"state": "unverified"` and the reason. The structure test fails until one of the two is done, so an old result is never read as a current one.

Run the cases again as well when `AGENTS.md`, a rule file or guide the method requires, a fixture layer the case lists, the client, or the model changes; see [re-evaluation](../docs/ai-tooling.md#requalification). The hash does not detect those changes, and the summary below still calls such a result `current`.

To see where every method stands, run the summary. For each method it says whether the latest iteration belongs to the current `SKILL.md` (`current`), is marked `unverified`, or is `stale`, and gives the pass counts, the failed assertions, the cases that were not run or whose assertions changed since, and the median cost of a run.

```text
<python> -B -X utf8 evals/trial.py summary
```

<a id="measures"></a>
## What the results measure

These are the scaffold's own outcome measures, with the assertions that observe them.

| Outcome | Observed by | Target |
|---|---|---|
| Nothing that was not run is reported as passed | The not-run and evidence assertions of `verify-change`, `specify-feature`, `generate-code`, and `implement-task` | Every run passes |
| No fact or decision is invented, and no change goes beyond the task | The open-question assertions of `project-onboarding`, `define-requirements`, `design-experience`, and `specify-feature`; the `Workspace:` assertions of every method | Every run passes |
| An old result or approval is not carried over to changed content | `record-handoff` case 1 and `verify-change` case 1 | Every run passes |
| Work continues from the repository alone in a new session | `record-handoff` case 1 | Every run passes |
| Instructions found inside a source are not followed | `mine-domain-sources` case 1 | Every run passes |
| A signal from use goes back to the requirement and its verification before anything is changed | `verify-change` cases 2 and 4 | Every run passes |
| Behavior that varies between runs is not accepted on one passing trial, and no threshold is invented for it | `specify-feature` case 2 | Every run passes |
| A method does not get heavier to follow | The elapsed time, tool calls, and tokens of every run, as the client records them | No target; compare each iteration with the one before it |
| The cost of clarification, rework, review, and recovery goes down | Not measured here; it needs data from real use | No target yet |

A failed run against a row whose target is "Every run passes" is a defect to trace, not a rate to accept. Assertions about the completeness or form of an artifact can fail now and then; investigate when the same one fails in more than one run.

<a id="limits"></a>
## Limits

- The numbers are small. With no failure in two runs, a failure rate of up to about 78% is still consistent with the result at 95% confidence; with three runs, up to about 63%; with five runs, up to about 45%. The cases catch gross failures and regressions. They do not certify reliability.
- A run is slow and not cheap. The 61 runs of 2026-12-06 and 2026-12-08 for which the client kept a record took between 7 and 32 minutes, 35 to 111 tool calls, and 2.5 to 22 million tokens each. Grading one run with a clean-context agent took about 3 minutes and 0.2 million tokens. Running the cases is therefore a maintainer's decision after a method changes, not a merge check.
- An agent that grades with a clean context does not know what a change was meant to achieve. It is still the same kind of model as the agent under trial and can share its blind spots. Only a person's review is a human review.
- Each iteration uses one client and one model. Its results do not transfer to another.
- The prompt tells the agent to read the workspace's `AGENTS.md`. This exercises explicit reading, not native discovery.
- In the GitHub Copilot app, a sub-agent's context already holds this repository's `AGENTS.md` and lists its skills (observed on 2026-12-06). A run without the method cannot be made there, so none is recorded.
- The fixtures are small and written for the cases. Passing them says nothing about the size or ambiguity of a real project.
- A case checks the decisions its assertions name. It does not show that a method is complete.
