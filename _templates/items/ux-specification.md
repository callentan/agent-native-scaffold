---
schemaVersion: 1
id: UXS-NNN
kind: ux-specification
scope: PROJECT/CTX-NNN
contentState: draft
upstream: []
targets: []
---
# UXS-NNN: TBD

> Optional design form; not a confirmed design and not a drawing. Read the [UX design guide](../../ux-design/README.md#uxs-writing) and [metadata conventions](../../domain-model/README.md#artifact-metadata) first; copy to `ux-design/UXS-NNN-<slug>.md` only when the task has an interface that people operate. Once the project/context is clear, replace `PROJECT/CTX-NNN`, the ID, title, and anchors; check links from the actual location, then delete this notice.

<a id="basis"></a>
## Basis, users, and scope

| Field | Content |
|---|---|
| Source reading navigation, baselines, and design rationale | TBD: original text and versions of the actual REQ/QAS, product description, or task basis; declared relationships belong only in the frontmatter `upstream` |
| Users and context of use | TBD: use only roles and conditions from the sources; a missing role is an open item, not an invented persona |
| Primary task and the outcome the user needs | TBD |
| Surfaces in scope and non-goals | TBD: screens, devices, or channels covered and excluded |
| Record date and proposer | TBD; content state and confirmation statements belong in the frontmatter |

This specification states design intent: who does what, through which flows, screens, and states, and how the design is judged. Visual detail such as pixels, spacing, and component placement lives only in the [design source](#design-source). A drafted flow or state is a proposal until its accountable owner confirms it.

<a id="flows"></a>
## Task flows

| Flow and trigger | Preconditions | Steps and decision points | Outcome for the user | Source and open items |
|---|---|---|---|---|
| Main: TBD | TBD | TBD | TBD | TBD |
| Alternative: TBD | TBD | TBD | TBD | TBD |
| Rejection or unmet precondition: TBD | TBD | TBD | TBD | TBD |
| Error or interruption: awaiting a source | TBD | TBD | TBD | TBD |

Describe what the user does and sees, not how the software implements it. Rule text stays in the domain model; link to it instead of copying values. A flow without a source stays a question.

<a id="screens"></a>
## Screens and states

| Screen or surface | Purpose and key content | States to design | Entry, exit, and dismissal | Source and open items |
|---|---|---|---|---|
| TBD | TBD: name data with the [shared terms](../../domain-model/README.md#terms) | TBD: default, empty, loading, error, no permission, and others as applicable | TBD | TBD |

List every state the flows above can reach; each listed state is designed and later implemented. When the sources neither require nor exclude a state, ask; do not add or drop it silently. Software requirements derive their boundary and error behavior from this list.

<a id="interaction"></a>
## Interaction, content, and accessibility

| Concern | Content |
|---|---|
| Navigation, selection, and context kept across steps | TBD |
| Input, validation, and feedback, including disabled and destructive actions | TBD |
| Terminology and interface copy | TBD: link the owning term; do not rename a domain concept for the interface |
| Accessibility needs and input methods | TBD: sourced needs only; a drawing does not prove a standard is met |
| Sample content shown in the design | TBD |

<a id="presentation"></a>
## Design system and layout

| Item | Content |
|---|---|
| Design system, component library, and version | TBD: the project's actual choice, or the [project design baseline](../../ux-design/INDEX.md#baseline) |
| Theme, density or scale, and language | TBD |
| Layout mode and reference preview size | TBD: a reference size is not a supported-size limit |
| Viewport or device coverage | TBD |
| Adaptive rules: what reflows, scrolls, or stays fixed | TBD |

<a id="design-source"></a>
## Design source and baseline

| Item | Content |
|---|---|
| Design tool and file reference | Not drawn yet |
| Pages, frames, or node identifiers for each screen and state | TBD |
| Named version, export, or snapshot that fixes the baseline | TBD: a design file changes without commits; a link alone is not a baseline |
| Drawn scope compared with this specification | TBD: list screens and states not drawn |
| Review record or evidence entry point | No record yet |

Fill in this section only from a design that actually exists. Do not record credentials, session data, or private share tokens.

<a id="acceptance"></a>
## Design acceptance

Give each item a judgeable design outcome. When copying the block, change the full ID and anchor; `NNN` is only a placeholder and must not be kept as a real number.

<a id="uxs-nnn-ac-01"></a>
### UXS-NNN-AC-01: TBD

| Item | Content |
|---|---|
| Reading navigation and rationale for this item's basis | TBD: how the declared sources support this item; relationships still belong in the frontmatter |
| Screen, state, or flow under judgment | TBD |
| Observable design outcome and pass criterion | TBD |
| Boundaries and outcomes that must not occur | TBD |
| Related terms, rules, and parts not yet clarified | TBD |

VTs reference this item directly. Design review, implementation conformance, and usability with real users are [separate evidence](../../ux-design/README.md#evidence); results are recorded by the VT, not here.

<a id="changes"></a>
## Changes and open items

| Date and baseline | Change or question and its impact | Source, confirmation basis, or who must confirm |
|---|---|---|
| TBD | TBD | TBD |

Changes, withdrawals, and renames keep their historical basis; old IDs are not reused. When an upstream requirement or an architecture constraint changes, re-review flows, states, acceptance, the design source baseline, and linked SRs and VTs.
