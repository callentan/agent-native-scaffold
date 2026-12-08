# Agent integration and verification records

**GitHub Copilot App has limited real-session observations; per-item results are in [template entry-point observations](#template-observations).** Providing a file does not mean the client loaded it, and one role's or skill's result cannot represent all entry points. File checks, ordinary sub-agent results, and other clients cannot replace actual App testing.

<a id="reading"></a>
## Common file-reading path

People choose a method from the [README activity navigation](../README.md#activities); an Agent that can read repository files first explicitly reads [AGENTS.md](../AGENTS.md), then the complete `SKILL.md` for the activity, the applicable rules, and the actual artifacts. Links are for navigation, not include syntax, and do not guarantee that the client loads their targets.

Ordinary file reading also works without native discovery or prompt support; it needs no personal or global skills, reference repository, or hidden chat. Start in natural language, filling in the actual inputs:

```text
First explicitly read AGENTS.md in the repository root.
Goal, scope, basis, and completion criteria for this task: [TBD].
From the README activity navigation, choose the matching .github/skills/<activity>/SKILL.md,
read it completely before acting, and read the instructions that apply to documentation/test and code changes.
State which files were actually read, the missing inputs, and the evidence limitations; do not treat links as loaded.
```

This is an operational entry point for explicit reading, not a tested result. People can apply the ten shared methods directly; optional prompts need no universal slash syntax, and no core method depends on prompt loading.

<a id="entry-points"></a>
## Thin entry points provided

| Surface | Files and responsibilities |
|---|---|
| Common entry point | [AGENTS](../AGENTS.md) points to the activity navigation shared by people and Agents |
| Repository instructions | [copilot-instructions.md](../.github/copilot-instructions.md) points to the common entry point and task rules |
| Path rules | [docs](../.github/instructions/docs.instructions.md), [tests](../.github/instructions/tests.instructions.md), [architecture](../.github/instructions/architecture.instructions.md), [coding](../.github/instructions/coding.instructions.md), and [security](../.github/instructions/security.instructions.md), five in total; all globs are initial match scopes and do not mean that automatic loading has been verified |
| Custom roles | [planner](../.github/agents/planner.agent.md), [implementer](../.github/agents/implementer.agent.md), and [reviewer](../.github/agents/reviewer.agent.md) only select a method and a working perspective; they are not an automatic team |
| Shared methods | [project-onboarding](../.github/skills/project-onboarding/SKILL.md), [define-requirements](../.github/skills/define-requirements/SKILL.md), [mine-domain-sources](../.github/skills/mine-domain-sources/SKILL.md), [design-experience](../.github/skills/design-experience/SKILL.md), [specify-feature](../.github/skills/specify-feature/SKILL.md), [implement-task](../.github/skills/implement-task/SKILL.md), [generate-code](../.github/skills/generate-code/SKILL.md), [update-template](../.github/skills/update-template/SKILL.md), [verify-change](../.github/skills/verify-change/SKILL.md), [record-handoff](../.github/skills/record-handoff/SKILL.md); each method's content is maintained only in its own file |
| Optional prompts | [start-project](../.github/prompts/start-project.prompt.md), [plan-feature](../.github/prompts/plan-feature.prompt.md), [implement-task](../.github/prompts/implement-task.prompt.md), [review-change](../.github/prompts/review-change.prompt.md), and [resume-work](../.github/prompts/resume-work.prompt.md) provide the current input fields and method links |
| Domain-activity prompts | [domain-interview](../.github/prompts/domain-interview.prompt.md), [mine-domain-sources](../.github/prompts/mine-domain-sources.prompt.md), [distill-domain](../.github/prompts/distill-domain.prompt.md), [glossary-sync](../.github/prompts/glossary-sync.prompt.md), [published-interface](../.github/prompts/published-interface.prompt.md), [amend-intended-use](../.github/prompts/amend-intended-use.prompt.md) |
| Read-only review/query prompts | [review-artifacts](../.github/prompts/review-artifacts.prompt.md), [assess-impact](../.github/prompts/assess-impact.prompt.md), [query-artifacts](../.github/prompts/query-artifacts.prompt.md), [review-backlog](../.github/prompts/review-backlog.prompt.md); running or writing still requires authorization for the current task |
| BC activity prompts | [derive-requirements](../.github/prompts/derive-requirements.prompt.md), [design-architecture](../.github/prompts/design-architecture.prompt.md), [plan-verification](../.github/prompts/plan-verification.prompt.md), [generate-code](../.github/prompts/generate-code.prompt.md), [sequence-diagram](../.github/prompts/sequence-diagram.prompt.md), [build-architecture-spec](../.github/prompts/build-architecture-spec.prompt.md); they provide only the current inputs and the actual method links |
| UX design prompt | [design-experience](../.github/prompts/design-experience.prompt.md) provides only the current inputs for writing a UX specification, drawing, or design review; it names no design tool |
| Update-proposal prompt | [update-template](../.github/prompts/update-template.prompt.md) provides only the inputs for this run's three-way sources, explicit targets, and scope; it does not approve applying or propagating |

There are currently ten methods, twenty-three prompts, and three modes. The template-update method and its thin entry points reuse the same read-only Python core. The design-experience method and its prompt add the UX specification, drawing, and design review activities and name no design tool. The other eight methods are kept, and no role is added and no permission is granted. Native discovery, App prompt invocation, and manual use of the new methods, subsections, and rules are not verified; explicit-reading use cannot be retroactively recorded as results for these clients.

Test-rule patterns are not a universal naming convention and do not prescribe a test layout; real projects should extend them to their actual paths. When modifying any test, read that rule explicitly even without an automatic match.

Coding rules initially cover directories such as `src/app/apps/lib/packages/services`, and architecture rules also cover `architecture` documents; these patterns do not cover every code location. When modifying code elsewhere, explicitly read the architecture, coding, and security rules and the applicable test rules in full; do not change the layout to match, and do not infer automatic activation or real ACLs from configuration text.

<a id="evidence-types"></a>
## Record four kinds of basis separately

| Category | What it can show | What it cannot show |
|---|---|---|
| Native discovery tested | In a specified client, version, and environment, the entry point was actually observed being discovered and used without an explicit request to read files | Native discovery cannot be asserted from file existence, role selection, or manual reading alone |
| Explicit reading tested | After an explicit request to read, the file was actually observed being read and used for the current task, with the inputs and evidence kept | It cannot imply automatic discovery, or that other entry points or other clients also work |
| Official documentation only | Official material exists for the corresponding client/feature; record the link, consultation date, and applicable version | It cannot replace actual verification in this project |
| Unverified | Not enough observation yet; missing versions, missing environments, or items not run must be stated | It must not be written as supported, nor as unsupported without testing |

<a id="official-sources"></a>
## Registered official sources

The following sources were checked on **2026-10-14**. All are "Official documentation only" and are not client tests in this repository; recheck the applicable scope when the clients change.

| Official material | Confirmed documentation content and boundaries |
|---|---|
| [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration) | `description` is required and `name` optional; omitting `model` inherits the user's setting, and none of this repository's three roles pins a model. Aliases such as `read`, `search`, and `execute` are listed; unknown tool names are ignored, so fictitious names cannot claim restricted permissions. Read again on 2026-12-06: `tools` takes a list or a comma-separated string; unset or `["*"]` enables all tools and `[]` disables all; the aliases are `execute`, `read`, `edit`, `search`, `agent`, `web`, and `todo` |
| [Add skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) | Repository skills are `.github/skills/<lowercase-name>/SKILL.md` with `name` and `description`; the file format is not execution authorization |
| [Repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) | `applyTo` supports comma-separated globs; client discovery and matching must still be tested in practice |
| [Customize GitHub Copilot App](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app) | App docs say repository and CLI skills are available and describe the custom agent picker; not observed for this project in the App |
| [Customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | The matrix lists prompt files as unsupported on GitHub.com and in the CLI; prompt files in the repository do not imply loading |
| [VS Code prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files) | `description` is optional and relative Markdown links can be used; per current docs, Agent Host sessions do not load prompt files while the Local agent still supports them. Do not claim all IDE modes work |

<a id="client-records"></a>
## Registration by client

Copy the registration set below separately for each client, version, and environment. Record one entry point and one mode at a time; keep native discovery and explicit reading separate, and do not let one skill, agent, or prompt result represent all files of its type.

| Context of this set | Actual value |
|---|---|
| Client name | GitHub Copilot App (registration for this project: TBD) |
| Client version/build number | TBD |
| Environment | TBD: system, run mode, workspace, permission/tool configuration; do not record secrets |
| Date, recorder, and observation identifier | TBD |
| Object baseline | TBD: branch, commit, uncommitted scope, and versions of the files used |

The table below is a placeholder for projects adopting the template; it does not copy the template-making observations below. When testing, copy the relevant row and fill in the specific files, inputs, observable behavior, and accessible raw records; untested entry points remain Unverified.

| Entry point/scenario | Mode (native discovery or explicit reading) | Actual input | Files actually discovered | Files actually read | Result and raw-record entry point | Corrections and items to retest |
|---|---|---|---|---|---|---|
| AGENTS common entry point | To be tested separately | TBD | Not observed | Not observed | Unverified | TBD |
| Repository instructions | To be tested separately | TBD | Not observed | Not observed | Unverified | TBD |
| Markdown path rule | To be tested separately | TBD: include the actual target path | Not observed | Not observed | Unverified | TBD |
| Test path rule | To be tested separately | TBD: include actual matching/non-matching paths | Not observed | Not observed | Unverified | TBD |
| A single custom agent | To be tested separately | TBD: role name and task | Not observed | Not observed | Unverified | TBD |
| A single shared skill | To be tested separately | TBD: task trigger or explicit read request | Not observed | Not observed | Unverified | TBD |
| A single optional prompt | To be tested separately | TBD: file and client run mode | Not observed | Not observed | Unverified | TBD |

Record discovery and reading separately; "the Agent says it read the file" or one completed task is not observable evidence. Results state the scope of success, the failure symptoms, or the reason for not running; after a correction, keep the original record and record the retest baseline. When official material and observations disagree, keep the difference and distinguish discovery failure, explicit non-support in the documentation, and untested, rather than merging them into one "supported" mark.

<a id="template-observations"></a>
## Template entry-point observations (2026-10-14)

This is a historical observation against the baseline of the original six methods and five prompts; new files or method revisions do not extend it to claim that the current ten methods and twenty-three prompts were verified in the App.

These are limited tests in four real App sessions during template making; they do not mean a new project completed onboarding. The object was an independent local Git copy of the P2 content and its documentation-exercise checkpoint, with no remote and no application. The App created isolated worktrees in the default work mode and, via the API, selected reviewer, planner, and implementer respectively; no ordinary task sub-agent was substituted for the client. The GUI agent picker was not observed, and the whole shared App was not restarted.

| Environment and baseline | Actual observation |
|---|---|
| Host and backend | GitHub Copilot App 1.1.29, CLI 1.0.95-3; the tool process ancestry links the two; the versions come from process files, not the About dialog |
| System and run mode | Windows 10.0.26200.0, PowerShell 7.6.6, App `interactive` worktree session |
| Content baseline | Clean test checkpoint `7e478845fc64ceb0b66ba5b655771c543728d0eb` of the P2 candidate; App onboarding `29eacba`, partial-change takeover input `59aebcd`, new-session handoff `312c3f8` |
| Personal configuration limitation | This machine has personal/plugin skills and MCP, which were not uninstalled; what this shows is that the project methods were actually loaded from the repository, not a clean installation without personal configuration |

| Entry point | Observed behavior | Behavior not yet proven |
|---|---|---|
| Three custom work modes | The App API selected reviewer/planner/implementer respectively; native selected-agent events matched the repository names; the first two were read-only, and the last wrote only the authorized handoff record | The GUI picker, behavior under arbitrary tasks, and enforced tool boundaries |
| Six project skills | The startup list had six entries; all six showed native invocations with `source=project` and successful tool completions; paths were in each worktree's `.github\skills`; complete content was delivered and used for onboarding, planning, or checking/handoff | All natural triggering situations, other models/configurations or clients; general reliability is not inferred from this limited use |
| AGENTS and repository instructions | The startup content matched the files; both were then explicitly read, and work followed the activity navigation | Isolated proof of each one's automatic loading mechanism; recursive inclusion of links |
| Two path instructions | The startup manifest had the files and their `applyTo` scopes, and the content was actually read | Automatic activation for matching and non-matching paths |
| Five optional prompts | Actually read as files; the flow does not depend on shortcut entry points | Native App prompt invocation; neither support nor non-support can be claimed from this |
| Real onboarding without prompts | Natural-language tasks, combined with native method loading/explicit file reading, filled in a fixed project name and scope and left real logs and a local checkpoint; the tech stack and commands remained not configured | Cannot be used to claim that GUI shortcut entry points were tested or that a business application can run |
| New-session Git takeover | A new implementer took over from the source checkpoint using only the repository, logs, and actual Git; identified the exact coverage gap, stale boundaries, the historical B1 source, and not-run items; modified only logs and indexes | Did not implement the whole quota-specification correction; a successful handoff is not taken as current documentation consistency or a behavior pass |

The native selected-agent events for all three roles recorded `tools: ["*"]`, consistent with the files configuring no allowlist. reviewer and planner followed the read-only agreement of this run; tool permissions were not restricted, and this does not prove additional App/OS security controls. No dangerous operations were used to probe for blocking.

Raw sessions and tool events were saved locally by the template-making sessions and are not distributed with the candidate; recipients cannot treat this summary as a raw report they can access. Users should fill in the registration above again under their own client, version, and permission configuration, and cannot inherit conclusions for untested entry points.

<a id="subagent-observations"></a>
## Sub-agent observations (2026-12-06)

These were made while changing the methods, in one GitHub Copilot app session. They are what sub-agents reported about their own context, plus files seen on disk afterwards; no native event log was read. They do not extend the 2026-10-14 observations above.

| Environment | Value |
|---|---|
| Client | GitHub Copilot app; the session's own context states CLI version 1.0.119-3 |
| System and workspace | macOS; a branch workspace on `main` at `ed9b61475ba67fac87e3d1f5688a5bd2bb2e3938` with uncommitted changes |
| Sub-agent model | Not exposed: a general-purpose sub-agent found no model name in its context |

| Subject | Observed | Not shown |
|---|---|---|
| Repository instructions in a sub-agent | A general-purpose sub-agent reported that its starting context already held the texts of `AGENTS.md` and `.github/copilot-instructions.md`, and quoted the first heading of each | Which mechanism loaded them; behavior in other agent types |
| Project skills in a sub-agent | The same sub-agent listed the ten project skills by name as loadable | That each one triggers by itself for a matching task |
| reviewer tool list | A reviewer sub-agent started after `tools: ["read", "search"]` was added reported 58 callable tools, including shell and file-editing tools | Whether a new session applies the list. The role may have been loaded before the change, so this shows neither enforcement nor its absence |
| Writing under a temporary directory | Sub-agents declined to write under the system temporary folder, citing a standing instruction of their own; they wrote under the session's `files/` folder | Any restriction enforced by a tool or the operating system |

A consequence for [method evals](../evals/README.md#limits): in this client a run without the scaffold's entry point cannot be made from a sub-agent, and trial workspaces must not sit under a temporary directory.

<a id="subagent-observations-2"></a>
## Sub-agent observations (2026-12-08)

Made in a later session of the same client, after the role file with the tool list had been merged to the default branch. The sources are what a sub-agent reported about itself and the client's session event log, which records each sub-agent's model, tool calls, tokens, and duration. The log's format is the client's own and is not documented.

| Environment | Value |
|---|---|
| Client | GitHub Copilot app; the session's own context states CLI version 1.0.119-3 |
| System and workspace | macOS; a branch workspace on `main` at `6b91e1edf3b3501f52e9be307b0070ba2a8b3139` with uncommitted changes |
| Sub-agent model | `claude-fable-5.2` with reasoning effort `max`, as the session event log records for every sub-agent of that day |

| Subject | Observed | Not shown |
|---|---|---|
| reviewer tool list | A reviewer sub-agent asked for its tools reported three, `view`, `grep`, and `glob`, and none that runs commands or edits files | That the three are all the client offers under the `read` and `search` aliases |
| reviewer tools in use | Twenty-seven reviewer sub-agents graded eval trials. The event log records 733 tool calls by them, all `view`, `grep`, or `glob`; several said in their answers that they could not run Git or recompute a digest | That a write or a command is refused when attempted; no reviewer tried one |
| Sub-agent model and cost | The same log gives the model named above for the trial runs of 2026-12-06 too, and each run's duration, tool calls, and tokens | Whether the log is complete; it is read as the client's record, not as a billing statement |

A consequence for [method evals](../evals/README.md#grade): in this client the reviewer role can grade a trial from the reply and the workspace, and the facts that need a command have to be gathered for it beforehand.

<a id="boundaries"></a>
## Permission and runtime boundaries

Copying Markdown or explicitly reading AGENTS does not enable a sandbox, approvals, branch protection, or tool restrictions; the client, the operating system, and the hosting platform must configure and verify these. This repository has no preset business application or application-language CI; the [development guide](development.md) is authoritative for command status.

The [optional hooks and documentation workflow](../.github/hooks/README.md) are explicit opt-in only: the installer proposes by default and changes no real project, user, or global configuration; the installed pre-commit checks the actual index, and commit-msg checks only the text format of declared managed paths, without authenticating manual review. Maker-side tests and downstream documentation validation are separate; platform runs and required checks stay not-run until actually tested. Neither expands any Agent's permissions, and a single local fixture commit cannot be recorded retroactively as all clients or hosting platforms having passed.

The three roles are working perspectives, not independent human approvers or automatic team orchestration. Since 2026-12-06 reviewer declares `tools: ["read", "search"]` in the official format; planner and implementer declare none. In the 2026-10-14 entry-point observations, made before that change, the actual tool selection was `["*"]`. The [2026-12-06 observation](#subagent-observations) did not show the restriction being applied. The [2026-12-08 observation](#subagent-observations-2), in a later session of the same client, showed reviewer sub-agents with reading and search tools only. That is one client on one day, and no reviewer attempted a write, **so the role still does not establish an enforced read-only boundary and does not prove that host security controls are effective**. Verify a tool list with a real client in a new session; file rules cannot replace permission configuration.

Methods and prompts do not pre-approve shell use, installation, commits, pushes, PRs, or other external side effects; operations still follow the current authorization. Do not treat local-machine evidence, permissions from old sessions, or official feature descriptions as authorization for the current task.
