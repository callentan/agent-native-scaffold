# Project scaffold guide

Entry point to the project's materials. Record known goals, business facts, and the current task first. Create a project only when needed; reading and maintaining the materials does not require choosing a tech stack. All "TBD" values and `NNN` are placeholders, not confirmed facts or formal artifacts.

This guide is scaffold-owned and holds no project content. The project name, stage, scope, and template source version are registered in [PROJECT.md](PROJECT.md#project); the tech stack, environment, and development commands are registered in the [project development registration](docs/project-development.md#project-registration).

<a id="first-setup"></a>
## First-time setup

To start a project from this scaffold or update an installed copy, use the `ddd-scaffold` installer. Its usage guide is `cli/README.md` in the scaffold repository; the installer is not part of an installed copy.

Humans and agents onboard a project with [project-onboarding](.github/skills/project-onboarding/SKILL.md). To compare old, local, and new template versions or propose scenarios for explicitly named BCs, use [update-template](.github/skills/update-template/SKILL.md). Keep owner content and existing rule locations, and never overwrite the whole repository. A proposal neither applies changes nor authorizes propagation.

Fill in confirmed information only. Take the coding path only when the user has chosen the project, tech stack, and location, has authorized creation, and the [development inputs](docs/development.md#creation-inputs) are complete. When working with an agent, also read the [common entry point](AGENTS.md) and the [distribution scope](docs/distribution.md). The distribution candidate does not include historical client observations. A file's presence does not mean any entry point has been verified in practice.

<a id="daily-work"></a>
## Daily work

Once the goal, scope, basis, and completion conditions of the current task are clear, choose a method from the table below and read the actual artifacts it links to. A small maintenance request or existing issue can serve directly as the task basis; no REQ/SR/US/ABB chain is needed.

Method text is maintained only in the ten `SKILL.md` files listed below; the existing guides and forms define fields, and formal artifacts hold facts and results. To submit work for review, you can use the [PR form](.github/pull_request_template.md). Neither a file nor a role constitutes approval, and neither automatically authorizes external operations.

<a id="resume"></a>
## Take over or resume

Follow the [record-handoff takeover order](.github/skills/record-handoff/SKILL.md#resume) to recheck the task, materials, Git state, and evidence, then continue from an unfinished step whose inputs are complete. A "pass" in an old log, an inaccessible report, or unsaved state does not automatically become current evidence.

<a id="layout"></a>
## Directory map

Each folder's role and how to use it. Subdirectory `README.md` files stay static writing guides; put project-specific scope, overview tables, and high-level navigation in the corresponding `product.md`, `overview.md`, or `INDEX.md` instead of logging every record into a `README.md`. The method for each task is in [Find materials by activity](#activities).

| Path | Purpose | How to use it |
| --- | --- | --- |
| `AGENTS.md` | Common entry point and reading path for agents | Read first, then the method for your task. |
| `PROJECT.md` | Project registration: name, stage, scope, template source version | Project-owned; fill in confirmed values only. |
| `stakeholder-requirements/` | Product description (`product.md`), high-level index (`INDEX.md`), stakeholder requirements (REQ), and QAS | Fill in [product.md](stakeholder-requirements/product.md#product) first. Read the [REQ guide](stakeholder-requirements/README.md) and copy REQ forms from `_templates/items/` when needed. |
| `domain-model/` | Shared terms, bounded contexts, concepts (`overview.md`), high-level index (`INDEX.md`), and [artifact metadata conventions](domain-model/README.md#artifact-metadata) | Record confirmed lightweight terms, rules, and contexts in [overview.md](domain-model/overview.md) or standalone domain artifacts. |
| `ux-design/` | UX specifications (UXS), the optional project design baseline, and journey navigation (`INDEX.md`) | Only for an interface that people operate. Derive a UXS from confirmed REQs using [design-experience](.github/skills/design-experience/SKILL.md); see the [UX design guide](ux-design/README.md). |
| `software-requirements/` | Software requirements (SR), their acceptance criteria, and optional cluster navigation (`INDEX.md`) | Derive SRs from confirmed REQs using [specify-feature](.github/skills/specify-feature/SKILL.md). |
| `user-stories/` | Optional delivery units (US) and milestone navigation (`INDEX.md`) | Add a US only when a delivery needs one. |
| `architecture/` | Architecture guide, view navigation (`INDEX.md`), optional BC configuration, and `decisions/` for ADRs | Start from the [architecture guide](architecture/README.md). `decisions/` is created with the first ADR. |
| `verification/` | Verification guide, coverage index (`INDEX.md`), VT plans, and run records | Keep each run's result with its own baseline, and track coverage in [verification/INDEX.md](verification/INDEX.md#coverage-index). See the [verification guide](verification/README.md). |
| `logs/` | Development logs, one per task or session | Record handoffs using the [logs guide](logs/README.md). Link to results instead of copying them. |
| `src/` | Project code, in any native layout | Create code only after the [development inputs](docs/development.md#creation-inputs) are complete. Keep the layout the project actually uses. |
| `docs/` | Guides for development, governance, tooling, distribution, and template updates, plus the [project flow](docs/project-flow.md) | Start with the [development guide](docs/development.md) for maintenance commands and the [project development registration](docs/project-development.md) for the application. Maker-side design, plan, and research notes (`docs/design/`, `docs/plan/`, `docs/research/`) are not part of a distributed copy. |
| `_templates/` | Blank forms in `items/`, configuration in `config/`, and report templates in `reports/` | Copy a form to its formal location. Do not edit the blank form in place. |
| `.github/` | Agent instructions, agents, skills (methods), prompts, the PR template, and optional tools: `utilities/` (Python maintenance tools), `contracts/` (JSON schemas), `hooks/` (git hooks), and `workflows/` (CI) | Start with [copilot-instructions](.github/copilot-instructions.md). Read the [utilities guide](.github/utilities/README.md) before running any tool. |

<a id="activities"></a>
## Find materials by activity

| Activity | Method shared by humans and agents | Inputs and field guidance | Forms | Formal location |
| --- | --- | --- | --- | --- |
| Onboard project materials | [project-onboarding](.github/skills/project-onboarding/SKILL.md) | Confirmed project inputs, existing files, and Git; [project registration](PROJECT.md#project) | [Project registration](PROJECT.md#project), [development registration](docs/project-development.md#project-registration), [log](_templates/items/development-log.md) | [PROJECT.md](PROJECT.md), [product description](stakeholder-requirements/product.md#product), [project development registration](docs/project-development.md), [logs](logs/README.md) |
| Shape the domain model and stakeholder requirements | [define-requirements](.github/skills/define-requirements/SKILL.md) | Goals, users, scope, and sources; [domain guide](domain-model/README.md), [REQ guide](stakeholder-requirements/README.md) | Fill-in sections of [domain overview](domain-model/overview.md), [optional domain forms](domain-model/README.md#optional-forms), [REQ](_templates/items/stakeholder-requirement.md), [QAS](_templates/items/quality-attribute-scenario.md) | [Domain overview](domain-model/overview.md) and `domain-model/`, [product description](stakeholder-requirements/product.md#product) and `stakeholder-requirements/` |
| Extract domain candidates from existing materials | [reverse-engineer-domain](.github/skills/reverse-engineer-domain/SKILL.md) | Documents, implementations, excerpts, or external records you are authorized to read, with their actual locations/versions; [source boundaries](domain-model/README.md#sources) | [Existing domain forms](domain-model/README.md#optional-forms) as needed; when identity is missing, keep authorized notes first | Authorized candidate records or the owning domain/requirements directory; never write back to sources or confirm automatically |
| Design the user experience for an interface that people operate | [design-experience](.github/skills/design-experience/SKILL.md) | The actual product description, REQ/QAS, and shared terms; [UX design guide](ux-design/README.md); for drawing, the design skill or tool used in the session | [UXS](_templates/items/ux-specification.md); [VT](_templates/items/verification-test.md) for design review | `ux-design/` and the optional [project design baseline](ux-design/INDEX.md#baseline); the design itself stays in the design tool |
| Refine behavior, necessary design, and the verification plan | [specify-feature](.github/skills/specify-feature/SKILL.md) | The actual domain/REQ or maintenance request; [SR guide](software-requirements/README.md), [architecture guide](architecture/README.md), [verification guide](verification/README.md) | [SR](_templates/items/software-requirement.md), [VT](_templates/items/verification-test.md), and additional artifacts as needed | `software-requirements/`, `architecture/`, `verification/`, and [verification index](verification/INDEX.md#coverage-index) |
| Maintain existing code or specified documents | [implement-task](.github/skills/implement-task/SKILL.md) | Task, acceptance criteria, actual directories, and authorization; coding also requires the [development inputs](docs/development.md#creation-inputs) | The existing task; [US](_templates/items/user-story.md) as needed | The specified documents or the [project's actual location](src/README.md); do not force changes to the native layout |
| Safe initial code generation | [generate-code](.github/skills/generate-code/SKILL.md) | Confirmed task/acceptance criteria, the user-chosen project/stack/path, real commands/cwd/reports, and authorization to create | The existing development registration; [BC configuration](_templates/config/bc-config.yaml) as needed | Only authorized targets with no conflicts in the preflight check; stop when inputs are missing; never create an application by default |
| Compare template versions and make explicit multi-target proposals | [update-template](.github/skills/update-template/SKILL.md) | Actual old/local/new roots and versions, and owner changes; [tool contract](docs/template-updates.md) | Optional [path/version/file registration](_templates/config/template-updates.yaml), which contains no commands or authorization | stdout or an explicitly named new local report; keep conflicting/unavailable targets; never apply changes or write back to sources |
| Check coverage and evidence | [verify-change](.github/skills/verify-change/SKILL.md) | All delivery acceptance criteria, old and new baselines, and real records; [verification guide](verification/README.md), [governance fields](docs/governance.md) as needed | [VT](_templates/items/verification-test.md); [development log](_templates/items/development-log.md) for review or tool-use notes as needed | [Verification directory](verification/README.md) and actual report entry points; test code stays in the project's native location |
| Hand off or resume a task | [record-handoff](.github/skills/record-handoff/SKILL.md) | Task, Git, changes, result entry points, and gaps; [log guide](logs/README.md), [minimal tool record](docs/ai-tooling.md#minimal-record) as needed | [Development log](_templates/items/development-log.md) | [Logs directory](logs/README.md); results and decisions are still read from their original records |

For domain and review activities, go directly to the subsections below and must still read the owning method in full; there is no separate process:

| Current need | Method subsection and inputs |
|---|---|
| Interview or iterative confirmation | [define-requirements / interview](.github/skills/define-requirements/SKILL.md#interview): goals, participants, scope, sources, and open questions |
| Knowledge crunching, model drift | [define-requirements / distill](.github/skills/define-requirements/SKILL.md#distill): actual model version, statements, and usage clues |
| Glossary sync | [define-requirements / glossary-sync](.github/skills/define-requirements/SKILL.md#glossary-sync): local/external definitions, contexts, and explicit versions |
| Published Interface evolution | [define-requirements / published-interface](.github/skills/define-requirements/SKILL.md#published-interface): actual contract, differences, and known consumers (recorded in the owning domain model or subdomain) |
| Incoming ADR or Intended Use change | [incoming-adr](.github/skills/define-requirements/SKILL.md#incoming-adr) / [intended-use](.github/skills/define-requirements/SKILL.md#intended-use): handle only the original text, baseline, and authorization actually provided; the [governance guide](docs/governance.md#intended-use) does not replace the original text and is not required for every project |
| Domain artifact review | [verify-change / domain-review](.github/skills/verify-change/SKILL.md#domain-review): full scope, actual artifacts, and evidence; read-only by default |
| Query the inventory | [verify-change / query](.github/skills/verify-change/SKILL.md#query): real root directory, types, scope, and question; read-only by default |
| Review open questions | [verify-change / backlog-review](.github/skills/verify-change/SKILL.md#backlog-review): original question/BL, decision basis, and residual impact; read-only by default |
| Coverage and semantic impact | [coverage](.github/skills/verify-change/SKILL.md#coverage) / [impact](.github/skills/verify-change/SKILL.md#impact): all acceptance sources, each target, old and new baselines, and raw results |
| Defect, incident, or feedback from use | [field-signals](.github/skills/verify-change/SKILL.md#field-signals): the report with its date and source, and the requirement and verification it touches; it is routed before any fix |
| UX specification, drawing, and design review | [specify](.github/skills/design-experience/SKILL.md#specify) / [draw](.github/skills/design-experience/SKILL.md#draw) / [review](.github/skills/design-experience/SKILL.md#review): actual REQ/QAS, users, terms, the UXS, and the recorded design version; not applicable without an interface that people operate |
| BC software requirements and optional slices | [derive-requirements](.github/skills/specify-feature/SKILL.md#derive-requirements) / [delivery-slice](.github/skills/specify-feature/SKILL.md#delivery-slice): actual REQ/UC/INV/CAP/QAS, confirmation basis, and task scope |
| Necessary architecture and verification plan | [design-architecture](.github/skills/specify-feature/SKILL.md#design-architecture) / [plan-verification](.github/skills/specify-feature/SKILL.md#plan-verification): plan each independently once its own necessary inputs are complete; a US is not required |
| Sequence diagrams and architecture specifications | [sequence-diagram](.github/skills/specify-feature/SKILL.md#sequence-diagram) / [build-architecture-spec](.github/skills/specify-feature/SKILL.md#build-architecture-spec): actual participants, contracts, source views, and baselines; keep missing items visible |
| BC derivation and generation-boundary review | [bc-review](.github/skills/verify-change/SKILL.md#bc-review): actual artifacts, code scope/conflicts, and per-item evidence; read-only by default |
| Optional human review, waivers, and tool-use checks | [domain-review](.github/skills/verify-change/SKILL.md#domain-review) and [handoff](.github/skills/record-handoff/SKILL.md): for fields and locations see [governance](docs/governance.md#records)/[tooling notes](docs/ai-tooling.md); use the [minimal interaction ledger](docs/ai-tooling.md#interaction-ledger) as needed; no new approval or execution process is added |

Use other artifacts only as needed: the [UXS form](_templates/items/ux-specification.md) goes in the [UX design directory](ux-design/README.md); the [US form](_templates/items/user-story.md) goes in the [delivery directory](user-stories/README.md); [ABB](_templates/items/architecture-building-block.md) and [ADR](_templates/items/architecture-decision.md) follow the [architecture guide](architecture/README.md) and go in `architecture/` or `architecture/decisions/` (created with the first decision). They are not a mandatory chain.

Adopt [SEQ](_templates/items/sequence-diagram.md) and the [Gherkin companion](_templates/items/verification-test.feature) only when needed. Diagrams and scenario text are not run evidence. The optional [local document export](docs/document-exports.md) generates JSON/SVG/HTML relationship diagrams and HTML/SVG architecture views and parameterized presentations from explicit sources; PDF/PPTX still has no authorized renderer and remains an unavailable gate. The [BC data configuration](architecture/README.md#bc-configuration) only registers actual identities/sources and the development entry point; it is not an application or execution manifest.

When a standalone Intended Use, external risk reference, or governance note is needed, record it in the owning [domain model](domain-model/README.md#governance-forms), stakeholder requirement, or development log and keep a gap for any unknown policy, source, or decision. A blank form does not establish a QMS, qualification, or approval.

The [thin Copilot entry point](.github/copilot-instructions.md) only links to the methods above. When the client does not discover them automatically, explicitly read the specific `SKILL.md` and the applicable rules; links do not guarantee automatic inclusion, and optional prompt files are not a prerequisite for running these methods.

<a id="forms"></a>
## Filling-in conventions

Artifact forms are in `_templates/items/` and optional configuration in `_templates/config/`; put formal content in the locations given in the table above and in each guide. Assign a unique number only when needed. After copying a form, delete its prompts, replace placeholders in the file name, title, IDs, and anchors, and check relative links against the final location.

Path examples in prose use forward slashes `/`, as Markdown relative links do. Acceptance criteria use stable IDs qualified by their owning artifact, such as `REQ-NNN-AC-01`, `UXS-NNN-AC-01`, and `SR-NNN-AC-01`, each with a matching ASCII anchor. Example numbers are not approved requirements, and forms are not records of actual results.

Fill in the frontmatter of the standalone domain/QAS/scenario, REQ/UXS/SR/US/ABB/ADR/VT, SEQ/SWAS, and four optional governance/tool forms per the [metadata conventions](domain-model/README.md#artifact-metadata); do not guess the scope while the project and context are unclear. Relationships and content state belong in the metadata, the body holds meaning and criteria, and task progress and actual results are recorded separately; the [decision fields](docs/governance.md#ownership) do not constitute a second content state. The [lightweight domain overview](domain-model/overview.md) and existing formal artifacts remain usable and are not migrated automatically; filling in every optional form is not mandatory.
