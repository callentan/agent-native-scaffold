---
name: design-experience
description: Use when a task with an interface that people operate needs its requirements turned into a UX specification (task flows, screens, states, design acceptance), a design drawn or refined from that specification with the session's design tool, or a design reviewed against it. Not for unclear business needs (use define-requirements), software behavior, architecture, or verification plans (use specify-feature), or interface code (use implement-task or generate-code).
---

# Design the user experience

Turn requirements into design intent before software behavior and architecture are fixed: who does what, through which flows, screens, and states, and how the design is judged. **The specification holds intent and the design tool holds the visuals. Never record a drawing that was not made.**

## Choose the activity

Complete the common steps first. Then choose only the activities this task needs:

- [Write the UX specification](#specify): turn REQ acceptance, users, and domain terms into a UX specification (UXS).
- [Draw or refine the design](#draw): produce the design in the session's design tool from the UXS.
- [Review the design against the specification](#review): judge the design item by item and record the evidence.

The activities are not a mandatory chain:

- Use this method only when the task has an interface that people operate. Otherwise state that UX design does not apply.
- A UXS can stop at the specification; drawing is optional.
- SRs, ABBs, and VTs can proceed without a UXS. A small change to an existing interface may reuse its task or SR.

## Checklist

A reminder of the sections below, not a replacement for them. Tick each item before reporting.

- [ ] Read [AGENTS](../../../AGENTS.md) and this method in full; the chosen activities are named.
- [ ] Applicability is stated: the task has an interface that people operate, or UX design does not apply.
- [ ] Users, tasks, and conditions come from the sources; proposals and open questions are kept apart from confirmed facts.
- [ ] Every screen lists the states its flows can reach, and interface copy uses the shared domain terms.
- [ ] Every design acceptance criterion has a full owner-qualified ID and a stable anchor.
- [ ] The UXS holds intent only; no pixel values or component trees are copied from the design source.
- [ ] A drawn design has its file reference, frame identifiers, and named version recorded; nothing undrawn is recorded as drawn.
- [ ] Design review, implementation conformance, and usability with real users are recorded as separate evidence.
- [ ] New drafts are `draft`; no review result is prefilled.
- [ ] Documentation rules read for any Markdown change.

## Inputs

- Required:
  - The task: scope, non-goals, and completion conditions.
  - The basis: the [product description](../../../stakeholder-requirements/product.md#product) and the actual REQ/QAS acceptance criteria with their baselines, or a locatable maintenance request.
  - The [shared terms and rules](../../../domain-model/README.md#terms) that the interface shows or enforces.
- When applicable:
  - The [project design baseline](../../../ux-design/INDEX.md#baseline) and any existing UXS, design source, SR, or ABB, with their baselines.
  - For drawing: a design skill or tool available in the session, and the design file the user names.

## Common steps

1. Read the source text first. Distinguish what is confirmed, what is a candidate, and what is unknown.
2. When a business need or rule is unclear, go back to [define-requirements](../define-requirements/SKILL.md). Do not settle it with a design choice.
3. State whether this session is analysis, drafting, or an authorized revision.
4. Check every file you will write and its existing content. On conflict, stop writing.
5. Fill in metadata according to the [existing contract](../../../domain-model/README.md#artifact-metadata): source relationships and content state in frontmatter, meaning and criteria in the body.
6. Run the chosen activities; each follows the same pattern: purpose, inputs, actions, output, and stop points.

<a id="specify"></a>
## Write the UX specification

Purpose: record the design intent as a UXS with design acceptance criteria that the design, the SRs, and the implementation can be judged against.

Inputs: the actual REQ/QAS acceptance criteria, the product description's users and scope, the shared terms, and existing UXS files.

Actions:

1. Fill in the [UXS form](../../../_templates/items/ux-specification.md#basis) following the [UX design guide](../../../ux-design/README.md#uxs-writing). New drafts are always `draft`.
2. Take users, context of use, and the primary task from the sources. Without participant material, list the gap; do not invent personas.
3. Write the task flows as what the user does and sees: main, alternative, rejection, and error or interruption.
4. List each screen and every state its flows can reach, such as default, empty, loading, error, and no permission. When the sources neither require nor exclude a state, ask.
5. Name data and actions with the shared terms. When the interface needs a different word, raise a term question instead of renaming the concept.
6. Record the layout scope and design system from the project's actual choice. When none is chosen, keep the gap; do not pick one on the project's behalf.
7. Give every design acceptance criterion a full owner ID and a stable anchor, with an observable design outcome.
8. Declare locatable sources in `upstream`. Mark each flow, state, or rule you propose as a proposal until its accountable owner confirms it.
9. Check existing UXS files to avoid duplicate numbers or silent overrides. For source changes, go through [semantic impact](../verify-change/SKILL.md#impact) first.
10. Hand over to [specify-feature](../specify-feature/SKILL.md#derive-requirements): SRs derive boundary and error behavior from the states and declare the UXS anchors in their own `upstream`.

Output: a UXS in `ux-design/` with source locations, baselines, anchored design acceptance criteria, and specific questions for missing facts.

Stop points:

- A missing source or an ambiguity blocks confirmation of the affected flow or state. Keep the known parts as drafts or questions.
- An architecture constraint that the design cannot meet goes back through semantic impact; do not hide it by narrowing the acceptance criteria.

<a id="draw"></a>
## Draw or refine the design

Purpose: produce or refine the design in the design tool from the UXS, and fix its baseline.

Inputs: the UXS, the project design baseline when recorded, the design skill or tool available in the session, and the design file the user names or asks to create.

Actions:

1. Derive the [design brief](../../../ux-design/README.md#brief) from the UXS. Do not write a second specification for the tool; values the UXS leaves open stay open in the brief.
2. Use the design skill or tool recorded in the [project design baseline](../../../ux-design/INDEX.md#baseline); when none is recorded, use the one the session provides. Follow its own instructions in full. This method names no tool and adds no tool steps.
3. Start when the user asks for a design. No separate preflight is needed: the user signs in to the design tool in the current session, and the project's existing design system is used as it is. Do not ask for, store, or record credentials.
4. Compose one complete flow first, then the remaining states in the state list.
5. When drawing shows that a flow or state should change, update the UXS as a proposal and say so. The drawing does not silently become the specification.
6. Record the file reference, the frame or node identifiers for each screen and state, a named version, and the drawn scope in the UXS [design source section](../../../_templates/items/ux-specification.md#design-source).

Output: the design in the design tool, and the UXS design source section filled in from what actually exists.

Stop points:

- When the session has no design skill or tool, say so and stop at the specification. Do not install or choose one on the project's behalf.
- When sign-in, a library, or the tool fails during the session, say what happened and record what was actually drawn. The specification work continues.
- Never describe a planned or partial design as complete, and never claim whole-file coverage from a sample.

<a id="review"></a>
## Review the design against the specification

Purpose: judge the design against the UXS item by item and keep the evidence where it belongs.

Inputs: the UXS with its acceptance criteria, the design source at its recorded version, and any existing VT or review record.

Actions:

1. Inventory every design acceptance criterion and every listed state, including those not yet drawn.
2. Check each one in the design source at the recorded version: the state exists, the flow can be walked, and the copy uses the shared terms.
3. Plan or reuse a [VT](../../../_templates/items/verification-test.md#plan) with the layer `Applicable design verification` per [plan-verification](../specify-feature/SKILL.md#plan-verification). Record runs per the [verification guide](../../../verification/README.md#execution), and link the design tool's own review record as the raw report.
4. Keep the [three kinds of evidence](../../../ux-design/README.md#evidence) separate: design review, implementation conformance, and usability with real users. An agent's self-review is not user participation.
5. When authorized to revise, repair the design and recheck the affected items. Otherwise list the findings with their screen, state, and criterion.

Output: findings or run records in the VT, with the checked design version; undrawn or unchecked items stay `not-run`.

Stop points:

- Without a recorded design version, report the review as unbaselined and record no pass.
- A design review result is not a software behavior result and not business acceptance.

## Outputs

- Create or revise UXS files in `ux-design/`, following the [UX design guide](../../../ux-design/README.md).
- Record the optional project design baseline and high-level journey navigation in [ux-design/INDEX.md](../../../ux-design/INDEX.md). Keep the subdirectory `README.md` untouched.
- Put VTs and run records in `verification/`. The design itself stays in the design tool.
- For software requirements, architecture, and verification plans, use [specify-feature](../specify-feature/SKILL.md). For interface code, use [implement-task](../implement-task/SKILL.md) or [generate-code](../generate-code/SKILL.md).

## Done when

Deliver this design work only when:

- applicability is stated, and every in-scope flow, screen, and state is listed or kept as a question;
- design acceptance criteria are anchored and locatable;
- a drawn design has its baseline recorded, and undrawn scope is explicit.

Delivery does not mean the design was confirmed by its owner, implemented, or accepted by users.

## Stop conditions

- Stop the affected confirmation when sources cannot determine a flow or state, acceptance targets cannot be located, or boundaries conflict.
- Stop writing when a file to be written conflicts with its existing content.
- Then keep known drafts and exact gaps.
- **Do not finish the task by deleting in-scope states or acceptance criteria, or by borrowing results from another kind of evidence.**
