# Project flow from zero to one

This page is a derived view of the existing method documents. It is not a formal artifact, does not authorize any step, and records no results. The `SKILL.md` file for each step is authoritative.

<a id="overview"></a>
## Overview

```mermaid
flowchart TD
    Start(["New project or task"]) --> Onboard

    subgraph P0 ["0. Onboard"]
        Onboard["project-onboarding<br/>Confirm registration, record gaps, decide whether business modeling applies"]
    end

    Onboard --> Biz{"Business matters involved?"}
    Biz -- No --> Specify
    Biz -- Yes --> Mine{"Existing documents or code to mine?"}
    Mine -- Yes --> Extract["mine-domain-sources<br/>Candidates only, not confirmed facts"]
    Mine -- No --> Define
    Extract --> Define

    subgraph P1 ["1. Model and clarify"]
        Define["define-requirements<br/>Product description, domain model, and REQs, confirmed round by round"]
    end

    Define --> UI{"Interface that people operate?"}
    UI -- No --> Specify
    UI -- Yes --> Design

    subgraph P1b ["1b. Design the experience"]
        Design["design-experience<br/>UX specification: flows, screens, states, design acceptance; optional drawing and design review"]
    end

    Design --> Specify

    subgraph P2 ["2. Specify"]
        Specify["specify-feature<br/>Software requirements, architecture decisions, and pre-implementation verification plan"]
    end

    Specify -- Design constraint found --> Design
    Specify --> Ready{"Sources sufficient and acceptance plan confirmed?"}
    Ready -- No --> Define
    Ready -- Yes --> Kind{"What is being changed?"}

    Kind -- Documentation only --> Implement
    Kind -- Existing code --> Implement
    Kind -- New application code --> Gate{"Creation inputs complete and creation authorized?"}

    Gate -- No --> Blocked["Record blocked with exact gaps<br/>Behavioral VTs stay not-run"]
    Gate -- Yes --> Generate

    subgraph P3 ["3. Create and maintain"]
        Generate["generate-code<br/>Preflight gate, proposed files, write, verify"]
        Implement["implement-task<br/>Check prerequisites, make the smallest complete change, map to acceptance"]
    end

    Generate --> Verify
    Implement --> Verify

    subgraph P4 ["4. Verify and hand off"]
        Verify["verify-change<br/>Coverage, semantic impact, runs and records"]
        Verify --> Done{"Acceptance and evidence satisfied for this scope?"}
        Done -- No, code or document gap --> Implement
        Done -- No, requirement or plan gap --> Specify
        Done -- Yes --> Handoff
        Blocked --> Handoff["record-handoff<br/>Development log: changes, result entry points, blockers, next steps"]
    end

    Handoff --> End(["Next task or session"])

    Signal(["Signal from use: defect, incident, telemetry, feedback, or a missed outcome"]) --> Route

    subgraph P6 ["6. Learn from use"]
        Route["verify-change / field signals<br/>Trace the signal to its requirement and its verification"]
    end

    Route -- Requirement wrong or missing --> Define
    Route -- Verification missed it --> Specify
    Route -- Implementation defect --> Implement
```

<a id="stages"></a>
## Stages

| Stage | Method | Entry condition | Output | Stop or blocked condition |
| --- | --- | --- | --- | --- |
| 0. Onboard | [project-onboarding](../.github/skills/project-onboarding/SKILL.md) | Goal, scope, and authorization of the task; confirmed project materials | Confirmed registration fields, recorded gaps, applicability of business modeling | Unconfirmed fields stay unconfirmed; no guessed stage |
| 1. Model and clarify | [define-requirements](../.github/skills/define-requirements/SKILL.md) | Business matters apply | [Product description](../stakeholder-requirements/product.md#product), [domain overview](../domain-model/overview.md) or domain artifacts, REQs | Respondents or sources missing; open questions remain open |
| 1a. Mine existing material (optional) | [mine-domain-sources](../.github/skills/mine-domain-sources/SKILL.md) | Existing documents or code the user has authorized | Candidates with their sources | Candidates are never confirmed automatically |
| 1b. Design the experience (optional) | [design-experience](../.github/skills/design-experience/SKILL.md) | The task has an interface that people operate; REQs and shared terms are available | UXS files in `ux-design/`, the optional [project design baseline](../ux-design/INDEX.md#baseline), and a design in the design tool with its recorded version | No interface: state that it does not apply. An undrawn design is never recorded as drawn |
| 2. Specify | [specify-feature](../.github/skills/specify-feature/SKILL.md) | Sources and requirements sufficient | `software-requirements/`, `architecture/`, `verification/`, and [verification index](../verification/INDEX.md#coverage-index) | Insufficient sources send the work back to stage 1 |
| 3a. Create (gated) | [generate-code](../.github/skills/generate-code/SKILL.md) | Project, stack, location, commands, and creation permission all confirmed ([creation inputs](development.md#creation-inputs)) | Initial files that passed the preflight gate | Any missing input or conflicting non-empty target stops the write |
| 3b. Maintain | [implement-task](../.github/skills/implement-task/SKILL.md) | Task, acceptance criteria, and the actual directory | Smallest complete change, mapped to acceptance criteria | Missing prerequisites mark the task `blocked` |
| 4. Verify | [verify-change](../.github/skills/verify-change/SKILL.md) | Changes made and actual results available | Coverage and impact conclusions, run records kept separate | Unrun checks stay `not-run`; no pass is inferred |
| 5. Hand off | [record-handoff](../.github/skills/record-handoff/SKILL.md) | Any stopping point, including blocked work | [Development log](../_templates/items/development-log.md) and [logs directory](../logs/README.md) | Takeover rechecks the Git state and evidence first |
| 6. Learn from use | [verify-change / field signals](../.github/skills/verify-change/SKILL.md#field-signals) | A defect, an incident, a telemetry finding, user feedback, or an outcome measurement that missed its target | The signal recorded and routed: a requirement change, a new verification target, or a stated reason for no change | A fix does not start before the signal has a verification target |

<a id="gates"></a>
## Gates

- **Creation gate.** Code is created only after the user has chosen the project, stack, and location, authorized creation, and supplied the commands and working directories. Missing inputs make the task `blocked`; documentation work can continue. See [creation inputs](development.md#creation-inputs) and [project registration](project-development.md#project-registration).
- **Preflight gate.** [generate-code](../.github/skills/generate-code/SKILL.md) checks the directory, Git state, applicable rules, and every write path before writing anything.
- **Evidence gate.** [verify-change](../.github/skills/verify-change/SKILL.md) keeps coverage, impact, and run results separate. A `not-run` item is never recorded as a pass.

<a id="loops"></a>
## Loops and gates

The flow above is one large loop: what is learned in use comes back as new or corrected intent. Each row below is a smaller loop inside it. An agent iterates inside a loop without stopping for approval, using checks that need no person. A person decides at the loop's exit, on the evidence the loop produced.

| Loop | The agent iterates on | Checks inside the loop | Exit: what must hold | The person's decision at the exit |
|---|---|---|---|---|
| Intent and goals | Interviewing; drafting the product description, model, and REQs; comparing them with their sources | [Formal artifact check](../.github/utilities/README.md#artifact-checker) | Every acceptance criterion has an observable outcome and a source; open questions are listed | Confirm the content: `draft` becomes `confirmed`, with a name, a reference, and a baseline |
| Acceptance and verification plan | Deriving SR acceptance, writing one criterion per target, checking coverage | [Coverage check](../.github/utilities/README.md#traceability) | Every in-scope acceptance criterion has its own criterion; a criterion with a native test names it; rules that the criteria only assume are listed | Confirm the plan |
| Scope and guardrails | Writing down scope, non-goals, allowed paths, and authorization | None | The task basis states them | Authorize the task; review changes to instruction files |
| Implementation | Changing code or documents, running checks, fixing | The project's registered checks, and the [checks an agent may run](development.md#agent-checks) | The registered checks pass and the diff stays in scope | None of its own; its evidence goes to the two loops below |
| Safety checks | Running, fixing | The pre-commit check, the validation workflow, platform scanning | No finding, or a recorded decision for each finding | Decide exceptions and waivers only |
| Verification runs | Running, recording per target, fixing | [Test report outcomes](../.github/utilities/README.md#test-report) | Every target has a result from an actual run, or is listed as `not-run` with its reason | Review failures and `not-run` items; accept the evidence when merging |
| Outcome measurement | Measuring, comparing with the target | The project's own telemetry | The measured value, its period, and its data source are recorded against the target | Business acceptance, as a named decision |
| Field signals | Recording the signal, tracing its impact, routing it | [Impact candidates](../.github/utilities/README.md#impact-candidates) | Every signal has a destination: a requirement change, a new verification target, or a stated reason for no change | Decide the destination |

The loops are independent only through fixed baselines. A loop can run on its own while the baselines of its inputs hold. When an upstream item changes, results downstream become `unverified` for the new baseline and their loops run again; see [semantic impact](../.github/skills/verify-change/SKILL.md#impact).

How many exits need a person depends on the change:

- Small maintenance: one, the review before merging.
- A feature: three, confirming the intent, confirming the plan, and the review before merging.
- An item whose accountable owner asked for [independent review](../_templates/items/stakeholder-requirement.md#basis): one more, by a person who did not make the change.

A person at an exit reads evidence and decides; they do not repeat the work. The methods ask for a person's decision at these exits, not at each step inside a loop.

<a id="notes"></a>
## Notes

- Documentation-only work skips stage 3a and follows the documentation branch of [implement-task](../.github/skills/implement-task/SKILL.md).
- UX design is applicable only when the task has an interface that people operate. Drawing starts when the user asks and needs no separate gate; the user signs in to the design tool in the session. Design review, implementation conformance, and usability with real users stay [separate evidence](../ux-design/README.md#evidence).
- Business modeling is applicable only when business matters are involved. Technical and documentation maintenance state that it does not apply.
- A new session or a takeover starts from [record-handoff](../.github/skills/record-handoff/SKILL.md#resume), not from chat history.
