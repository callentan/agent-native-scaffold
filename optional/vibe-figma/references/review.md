# Review and Repair

Read before acceptance and whenever visual or interaction defects appear.

## Evidence loop

1. **Inventory.** Enumerate pages, states, overlays, component families, variants,
   and planned viewport checks. Record unreviewed areas explicitly.
2. **Inspect.** Check provenance, visual composition, typography, behavior,
   accessibility design, and persistence as separate dimensions.
3. **Prioritize.** Fix blocker defects first, then workflow/readability issues,
   then visual inconsistencies. Match the official baseline before changing tokens.
4. **Repair the cause.** Correct the native variant, wrapper, constraints, or
   reaction. Preserve business data and unrelated edits. Propagate the fix across
   all affected copies, not just the selected screen.
5. **Re-test.** Reproduce the original failure; run the positive and negative
   paths; reload after save. Record before/after and retest evidence per issue.
6. **Accept honestly.** Report verified, verified-with-exceptions, or incomplete.
   The strict local release gate only accepts a fully evidenced clean pass.

| Verdict | Meaning |
|---|---|
| Verified | All scoped states and viewport targets audited; seven checks pass; no unresolved issues |
| Verified-with-exceptions | Scoped audit complete; only explicit owned, nonblocking exceptions remain |
| Incomplete | Any open blocker, failed/unverified check, or uninspected scoped state |

Do not use "verified with blockers." A pending localized-font decision can be an
owned exception only when text is readable and no blocker remains.

## Seven required dimensions

| Check | Required evidence |
|---|---|
| Component provenance | Actual library source and variants for controls; wrappers identified |
| SHUI visuals | Matched theme/scale/version, surfaces, padding, radius, elevation, type metrics |
| Typography | Approved fonts, glyph rendering, long/localized text, fallback approval |
| Responsive layout | Actual frame resizing and rules; preview plus narrower/wider/shorter/taller targets, intermediate and breakpoint checks |
| Interaction | Enabled outcomes, disabled guards, cancel/close, selected context, state feedback |
| Accessibility design | Labels, reading order, focus intent, non-color status, contrast measurements where applicable |
| Persistence | Saved/reloaded properties and repeatable original-entry prototype paths |

SHUI framework guidance targets contrast of 4.5:1 for normal text and 3:1 for
large text/non-text controls. Measure actual composites where necessary; a token
name alone does not prove contrast. Figma design checks do not establish DOM
semantics, complete keyboard support, or WCAG certification.

## Failure traps

| Temptation | Correction |
|---|---|
| "All controls have a library badge." | Audit surrounding chrome and behavior separately. |
| "The inherited hex values are evidence." | Observed defect values are not normative SHUI tokens. |
| "Four children means the fifth is missing." | Inspect virtualized siblings and `aria-setsize` before changing content. |
| "It looks good with a replacement font." | Verify licensing/central UX approval; keep a pending exception. |
| "The coordinate math is correct." | Verify actual fit mode and visible target first. |
| "Fit-to-window proves responsiveness." | Resize the design frame; inspect reflow and current-viewport overlay bounds. |
| "The screenshot call succeeded." | Inspect the image; blank/stale pixels prove nothing. |
| "One clone passed, so all clones pass." | Track every affected state; identify sampling limits. |
| "The dialog is disabled." | Test ancestor/backdrop reactions and blank interior. |

## Acceptance record

Use `templates/review.json`. Each pass needs local evidence references. Each fixed
issue needs failure evidence **and** retest evidence. Exceptions need a named owner;
an open blocker cannot be waived into a clean verdict.

Review schema 2 requires `layout.mode: "responsive"`, `defaultPreview`,
`rulesEvidence`, and `viewports`. Each target records its ID, logical width/height,
method, status, audited state IDs, and evidence. Use `frame-resize` or
`breakpoint-variant` for a pass; `presentation-fit` cannot prove responsiveness.
The release gate requires the preview, narrower/wider and shorter/taller
coverage, every declared target passing, and every scoped state audited there.
Add intermediate/breakpoint cases from the brief; the validator cannot infer
their visual correctness or whether a particular breakpoint is appropriate.

The validator checks ledger consistency, not the truth of screenshots, font
approval, clinical content, or component certification. Review the evidence.
Do not use the validator's exit code as a substitute for design judgment.

Final handoff has four parts: entry links, meaningful changes, verified coverage,
and outstanding exceptions/demo limits. Do not claim all layers inspected from
component-family sampling. Keep licensed assets and patient data out of portable
handoffs.
