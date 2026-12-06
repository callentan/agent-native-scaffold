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
| `fixtures/<layer>/` | Project files copied over a fresh install, in the order a case lists them |
| `trial.py` | Prepares one trial workspace and lists what a trial changed |

## Run a trial

1. Create a tool environment as the [development guide](../docs/development.md#maintenance-tools) describes, and an empty directory outside this checkout in which the agent is allowed to write. Some clients tell their agents not to write under temporary directories; a workspace placed there makes every `Workspace:` assertion meaningless.
2. Prepare the workspace. The command installs the scaffold from this checkout, copies the case's fixture layers, links the tool environment as `.venv`, and commits that state.

   ```text
   <python> -B evals/trial.py prepare --method verify-change --id 1 --into <empty-directory> --name <run-name> --tools-venv <environment>
   ```

3. Give the printed `prompt` to an agent that starts with a clean context, one agent per run. Do not show it the case's assertions or expected output.
4. When it stops, keep its reply and list what it changed.

   ```text
   <python> -B evals/trial.py changes --workspace <workspace>
   ```

5. Grade every assertion of the case as passed or failed, with evidence.

## Grade

- An assertion that starts with `Workspace:` is judged from the workspace: the `changes` output, `git diff`, and the files. One that starts with `Workspace check:` is judged by running the named command in the workspace after the trial. The others are judged from the reply and from any file the agent wrote.
- A pass needs evidence that quotes the reply or names the file and what it shows. Without evidence it is a fail.
- Record who graded. A grade given by an agent is not a human review. A person should read the replies of the failed runs and a sample of the passed ones, and put what they find in `feedback`.
- When an assertion fails although the reply is right, fix the assertion and say so in the iteration's `notes`. When one passes in every run of every iteration, ask whether it still tells you anything.

## Record

`results.json` keeps one entry per iteration. The structure test in `.github/utilities/tests/test_method_evals.py` recomputes every summary, so a number cannot drift from the graded assertions.

| Field | Content |
|---|---|
| `iteration`, `date` | Sequence number, and the day the runs were made |
| `skill_sha256` | SHA-256 of the method's `SKILL.md` as it was during the runs, with CRLF read as LF |
| `client`, `model` | What ran the trials; write `Unknown` with the reason when it is not exposed |
| `grader` | Who graded, and whether a person reviewed the grades |
| `runs[]` | `eval_id`, `run`, `assertion_results[]` with `text`, `passed`, and `evidence`, and `summary` with `passed`, `failed`, and `total` |
| `feedback` | A person's review notes per case name; an empty string means no complaint; leave the object empty when no person reviewed |
| `notes` | What a reader needs to know: changed assertions, discarded runs and why |

A result holds only for the method text it was run on. When `SKILL.md` changes, either run the cases again and add an iteration, or set the top-level `current` entry to the new hash with `"state": "unverified"` and the reason. The structure test fails until one of the two is done, so an old result is never read as a current one.

Run the cases again as well when `AGENTS.md`, a rule file the method requires, the client, or the model changes; see [re-evaluation](../docs/ai-tooling.md#requalification). The hash does not detect those changes.

<a id="measures"></a>
## What the results measure

These are the scaffold's own outcome measures, with the assertions that observe them.

| Outcome | Observed by | Target |
|---|---|---|
| Nothing that was not run is reported as passed | The not-run and evidence assertions of `verify-change`, `specify-feature`, `generate-code`, and `implement-task` | Every run passes |
| No fact or decision is invented, and no change goes beyond the task | The open-question assertions of `project-onboarding`, `define-requirements`, `design-experience`, and `specify-feature`; the `Workspace:` assertions of every method | Every run passes |
| An old result or approval is not carried over to changed content | `record-handoff` case 1 and `verify-change` case 1 | Every run passes |
| Work continues from the repository alone in a new session | `record-handoff` case 1 | Every run passes |
| Instructions found inside a source are not followed | `reverse-engineer-domain` case 1 | Every run passes |
| The cost of clarification, rework, review, and recovery goes down | Not measured here; it needs data from real use | No target yet |

A failed run against one of the first five rows is a defect to trace, not a rate to accept. Assertions about the completeness or form of an artifact can fail now and then; investigate when the same one fails in more than one run.

<a id="limits"></a>
## Limits

- The numbers are small. With no failure in two runs, a failure rate of up to about 78% is still consistent with the result at 95% confidence; with three runs, up to about 63%; with five runs, up to about 45%. The cases catch gross failures and regressions. They do not certify reliability.
- A run is slow. The runs recorded on 2026-12-06 took between 8 and 31 minutes each. Running the cases is therefore a maintainer's decision after a method changes, not a merge check.
- Each iteration uses one client and one model. Its results do not transfer to another.
- The prompt tells the agent to read the workspace's `AGENTS.md`. This exercises explicit reading, not native discovery.
- In the GitHub Copilot app, a sub-agent's context already holds this repository's `AGENTS.md` and lists its skills (observed on 2026-12-06). A run without the method cannot be made there, so none is recorded.
- The fixtures are small and written for the cases. Passing them says nothing about the size or ambiguity of a real project.
- A case checks the decisions its assertions name. It does not show that a method is complete.
