# UX design guide

This directory holds UX specifications (UXS): the design intent that turns stakeholder requirements into task flows, screens, states, and design acceptance for an interface that people operate. Keep this `README.md` as a static writing guide: record the project's design baseline and high-level journey navigation in [INDEX.md](INDEX.md), and each specification in its own `UXS-NNN-<slug>.md`. Business needs belong in the [stakeholder requirements](../stakeholder-requirements/README.md), software behavior in the [software requirements](../software-requirements/README.md), and structure in the [architecture](../architecture/README.md).

The activity uses [design-experience](../.github/skills/design-experience/SKILL.md); read that method in full. The [UXS form](../_templates/items/ux-specification.md) is optional structure only and implies no design decision or approval.

<a id="applicability"></a>
## When to use

Write a UXS only when the task has an interface that people operate, such as screens, pages, or dialogs. For a command-line tool, a library, a backend service, or documentation maintenance, state that UX design does not apply and leave this directory as it is; do not invent screens to fill it. A small change to an existing interface can keep using its existing task or SR.

A UXS sits between the business need and the software behavior: scenario and REQ, then UXS, then SR, architecture, code, and verification. It is not a mandatory chain. An SR, ABB, or VT can proceed without a UXS, and an architecture constraint can send a design back for revision.

<a id="uxs-writing"></a>
## Write a UXS

1. Read the [product description](../stakeholder-requirements/product.md#product), the actual REQ/QAS and their acceptance criteria, and the [domain terms and rules](../domain-model/README.md#terms). Users, tasks, and conditions come from these sources; do not invent personas.
2. Copy the [UXS form](../_templates/items/ux-specification.md) and save it as `ux-design/UXS-NNN-<slug>.md`. Following the [metadata conventions](../domain-model/README.md#artifact-metadata), fill in scope, identity, and `upstream` once project/context is clear; the initial state is `draft`.
3. Write the task flows as what the user does and sees: main, alternative, rejection, and error or interruption. Leave a flow without a source as a question.
4. List the screens and, for each, every state the flows can reach: default, empty, loading, error, no permission, and others as applicable. When the sources neither require nor exclude a state, ask the accountable owner.
5. Name data and actions with the [shared terms](../domain-model/README.md#terms). Interface copy does not rename a domain concept; when the interface needs a different word, raise it as a term question.
6. Give each design acceptance criterion a full ID and a stable ASCII anchor, for example `UXS-NNN-AC-01` with `uxs-nnn-ac-01`. State the screen, state, or flow under judgment and an observable design outcome.
7. Keep the specification to intent. Do not copy pixel values, spacing, or component trees from the design source, and do not restate rule text or SR behavior.

Design work proposes: a drafted flow, state, or layout rule is a proposal until its accountable owner confirms it. `confirmed` needs an actual confirmation source and baseline; a finished drawing is not a confirmation.

<a id="design-source"></a>
## Specification and design source

The UXS and the design source each own one thing:

| Owner | Holds | Does not hold |
|---|---|---|
| UXS in this directory | Users, flows, screens, states, interaction and content rules, layout scope, design acceptance | Pixel values, spacing, component placement |
| Design source in the design tool | Visual composition, components, prototypes | Requirements, rules, or acceptance text |

A design file changes without commits. The [design source section](../_templates/items/ux-specification.md#design-source) of the UXS therefore records the file reference, the frame or node identifiers for each screen and state, and a named version, export, or snapshot. Without one, the design has no baseline and a `confirmed` design can drift unnoticed. Record only a design that actually exists.

<a id="brief"></a>
### Design brief

The scaffold names no design tool. To draw, hand the design skill or tool used in the session a brief derived from the UXS; do not write a second specification for the tool.

| UXS section | Brief content |
|---|---|
| [Basis, users, and scope](../_templates/items/ux-specification.md#basis) | Users, primary task, surfaces in scope, and representative-demo limits |
| [Task flows](../_templates/items/ux-specification.md#flows) and [design acceptance](../_templates/items/ux-specification.md#acceptance) | Acceptance paths to walk through |
| [Screens and states](../_templates/items/ux-specification.md#screens) | The state list to draw |
| [Interaction, content, and accessibility](../_templates/items/ux-specification.md#interaction) | Interaction rules, language, and sample content |
| [Design system and layout](../_templates/items/ux-specification.md#presentation) | Design system, theme, scale, layout mode, viewport coverage, and constraints |

The project's design system and design tool are recorded once in the [project design baseline](INDEX.md#baseline) when the project has chosen them; the field is optional and a UXS can be written without it.

<a id="traceability"></a>
## References and changes

`upstream` alone declares what a UXS is based on, using the full `scope/id#anchor` of each REQ or QAS criterion. Downstream artifacts declare their own relationships: an SR that refines a state or flow lists the UXS anchor in its `upstream`, a front-end ABB does the same, and a VT lists the `UXS-NNN-AC` items it judges in `targets`. To find what depends on a UXS, search those fields; do not maintain a second mapping here.

```markdown
[UXS-NNN-AC-01](UXS-NNN-<slug>.md#uxs-nnn-ac-01)
```

The ID and link above are placeholder syntax only. When a requirement, rule, or architecture constraint changes, handle it with the [impact check](../verification/README.md#change-impact): re-review flows, states, acceptance, the recorded design baseline, and the SRs and VTs that reference the UXS. A design file that still opens does not show that the design is still current.

<a id="evidence"></a>
## Three kinds of evidence

| Evidence | Object checked | Judged against | Recorded in |
|---|---|---|---|
| Design review | The design source at its recorded version | The UXS flows, states, and `UXS-NNN-AC` criteria | A VT with the layer `Applicable design verification`; the design tool's own review record is linked as the raw report |
| Implementation conformance | The running interface at its recorded commit | The same UXS criteria, and the SR acceptance derived from them | Separate runs whose object is the application: the design VT for UXS criteria, software-behavior VTs for SR criteria |
| Usability with real users | People from the sourced user groups doing the primary task | REQ business acceptance | A business-acceptance VT with the actual participants and observations |

Each kind needs its own run and baseline per the [verification guide](../verification/README.md#execution). A passed design review does not show that the implementation conforms or that users succeed, and an agent's self-review is not user participation. A drawing or prototype is not run evidence for software behavior.

## Navigation and discovery

Individual `UXS-NNN-<slug>.md` files are discovered directly in this directory and declare their own `upstream` links in frontmatter; do not edit this `README.md` when adding or updating a UXS. Use [INDEX.md](INDEX.md) only for the project design baseline and high-level journey navigation, and track acceptance coverage gaps in [verification/INDEX.md](../verification/INDEX.md#coverage-index).
