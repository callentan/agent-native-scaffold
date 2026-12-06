---
name: vibe-figma
description: Use when creating or refining UI/UX designs and interactive prototypes in Figma through Playwright, or auditing Siemens Healthineers SHUI component, typography, theme, and interaction consistency.
---

# Vibe Figma

Design through the authenticated Figma browser UI. Favor clinical clarity,
deliberate hierarchy, and predictable interaction over decorative novelty.
**A library link proves origin, not visual or behavioral compliance.**

## Load only what the task needs

Read this file, then the relevant references. Do not bulk-load this directory.

| Need | Read |
|---|---|
| New agent, tool access, offline delivery | [Connect](references/connect.md) |
| Every design task | [SHUI baseline](references/shui.md) |
| Every layout task and resizing audit | [Responsive layout](references/responsive.md) |
| Composition, density, user journeys | [Design craft](references/design-craft.md) |
| Editing, layer counts, paste, or stale properties | [Browser workflow](references/figma-browser.md) |
| Click paths, overlays, presentation fit | [Prototype checks](references/prototypes.md) |
| Self-review, repairs, acceptance | [Review loop](references/review.md) |
| Source versions or conflicting guidance | [Sources](references/sources.md) |

Layer-count, paste, or reaction-timing symptoms require Browser workflow, including
desk reviews. Fit or backdrop symptoms require Prototype checks. Scroll and
re-query mismatched layer counts before changing content.

## Work contract

1. **Frame the task.** Record users, primary task, content, target states,
   adaptive layout rules, viewport coverage, theme, scale, and acceptance paths.
   Default preview: **1920x1080**, Dark, scale S. This is a reference size, not a
   minimum, maximum, fixed layout, or device restriction. Honor approved choices.
2. **Establish authority.** Use matched official SHUI guidance and linked
   `Shui Universal Library` / `Shui Icons - Redesigned` assets. Inherited fills,
   layer names, and appearance are observations, not specifications.
   Use the bundled versioned baseline when offline; disclose its age.
3. **Compose before multiplying.** Build one complete user journey with real
   library instances, semantic tokens, approved SHUI fonts, Auto Layout, and
   suitable Fill/Hug/min-max constraints. Reflow usable content rather than
   shrinking the whole screen. Prove one state, then propagate fixes to its copies.
4. **Inspect -> act -> read back.** Discover the current tool schema and UI;
   use scoped locators, stable node IDs, and condition-based waits. Re-query
   after navigation or variant changes. Never bypass authentication, approvals,
   quota restrictions, or component ownership through hidden Figma APIs.
5. **Review -> repair -> re-test.** Test relevant control states and real frame
   resizing at the preview, smaller/larger widths, and shorter/taller heights.
   Test intermediate sizes and content-driven breakpoints. Viewer fit/zoom is
   not responsiveness. Reload after saving and verify persistence.
6. **Hand off evidence.** Supply design/prototype entry links, verified scope,
   representative-demo limits, and unresolved exceptions. Do not claim
   whole-file compliance from a sample, or production accessibility from Figma.

## Release blockers

Unapproved font substitution, missing glyphs, detached lookalikes, wrong floating
surfaces, clipped content, misleading enabled actions, backdrop click-through,
unverified saves, or missing acceptance evidence block a clean pass.

Retain an explicit exception or incomplete verdict for unmet requirements.

## Optional tools

- [Prototype round trip](examples/verify-layout.mjs): transport-neutral Playwright example.
- [Geometry](scripts/geometry.mjs): fit coordinates and outside-only modal targets.
- [Review ledger](templates/review.json) and [validator](scripts/validate.mjs):
  local evidence checks, not SHUI certification.
