# SHUI Baseline

Read for every design task. Facts below were checked against the official
styleguide on 2026-10-26, revision **1.37.0-next.2**. This is a prerelease
snapshot, not a universal override for other library versions.

## Authority and principles

Use the product's approved, version-matched official guidance and linked assets.
When they conflict, record the difference and resolve the version/theme before
editing. The existing design is evidence of its current state, not authority.
Do not preserve a bad raw value merely because a linked child sits inside it.

| Principle | Design consequence |
|---|---|
| Joy-of-use | Clear hierarchy, calm surfaces, satisfying and reversible feedback |
| Contextual | Adapt density and composition to clinical task, environment, and users |
| Guiding | Make state, consequences, and recovery clear; avoid false affordances |

## Fonts: required, not approximate

Use **Siemens Sans** for normal UI content and **SH-Bree-Headline** for appropriate
large headlines. Use linked SHUI type styles and their scale-specific metrics,
not arbitrary font sizes. Confirm font licensing, availability, and visible
rendering in both editor and prototype.

If characters are missing, diagnose loading and glyph coverage first. Use an
organization-approved localized fallback only with a recorded approval and
licensing basis. **Noto Sans SC is not an automatic SHUI-approved substitute.**
A pending fallback makes typography an explicit exception/incomplete check,
even if the text looks correct. Do not package proprietary font files.

## Theme, spacing, and floating surfaces

Do not mix Dark, Dark Classic, and Light examples. At desktop scale S, use an
8px baseline and consistent density. Main content/container padding is generally
16px; component-specific rules take precedence. Menu Items stack without
inter-item gaps. Preserve native hover, active, focus, and disabled variants.

| Surface / control | Pinned Dark / scale S reference |
|---|---|
| Dropdown option surface | `base/4` = `#3C3C3C`, 4px radius, 8px horizontal inset |
| Contextual Popover | `base/4`, 8px container radius, 16px content inset |
| Floating elevation | Overlay shadow: `(0,0,2,0,#000,60%)` + `(0,16,40,0,#000,30%)` |
| Menu Item | Minimum height 40px; 8px horizontal content inset; active tint token |
| Modal | `base/3`; navigation elevation; at least 80px outside margin on every edge |
| Modal on any desktop viewport | Available width/height minus 160px; content/product maximum may be smaller |
| Default 1920x1080 preview example | Centered height at most 920px; this is not a universal modal height |
| Primary modal action | Primary neutral; subordinate Cancel is secondary/tertiary |

Prefer the library's own surfaces, radius, elevation, and semantic tokens.
These measurements are a reference for inspecting overrides, not a recipe for
redrawing controls. A raw blue-gray square frame with a hard border is not made
compliant by placing SHUI Menu Items inside it. Avoid clipping native shadows.
Use background blur only in the contexts the matched specification permits.
Adapt containers to the actual viewport using the responsive layout reference;
SHUI scale controls density and metrics, not a fixed screen resolution.

## Component decisions

| Need | SHUI composition |
|---|---|
| Choose a value | Dropdown with options, label, selected value, and validation |
| Quick contextual actions | Popover containing Menu Items |
| Related views | Tab Items with active state and optional Badge |
| Structured records | Table headers/content cells, selection, contextual actions |
| Critical confirmation | Modal with explicit outcome and footer action hierarchy |
| Progress / error / empty | The matching Progress, Alert, Spinner, or Empty State |
| Image viewer controls | Appropriate linked tools/toolbar, icons, panes, image segments |

For fewer than three value choices, prefer Radio Buttons or a Switch where
appropriate. If retaining a Dropdown to model an extensible application catalog,
record the product rationale; do not invent extra choices.

Table text is left-aligned; purely numeric columns are right-aligned. Prefer
row contextual icons, at most two visible actions; use a More popover for
overflow. Supply clear labels/tooltips and test recognition.

One main action per view where possible. Do not style navigation or temporary
confirmations as competing primary actions. Render unimplemented prototype
options disabled; never display them as usable actions with no effect.

Custom business layout, report content, and clearly labeled synthetic imagery
are allowed. They are not SHUI controls, library instances, or clinical evidence.
