# Connect

Read for onboarding, runtime changes, or disconnected handoff.

## Minimum capability

Use an authorized Figma design URL, an authenticated browser context, enabled
SHUI libraries, and approved font access. The agent needs:

| Capability | Use |
|---|---|
| Discover tools and browser tabs | Find the actual authenticated Figma session |
| Snapshot / DOM read | Inspect controls, layers, properties, and source badges |
| Click, fill, key, drag, scroll | Normal Figma editing |
| Visible screenshot | Check composition, text, overlays, and pixel output |
| Local files | Read this skill; keep an evidence ledger |

Discover schemas before calling deferred tools. Do not assume a provider has
`run_code`, a tab-list tool, an unlimited Figma MCP, or Node imports inside an
evaluation sandbox. Prefer standard Playwright locators when a `page` object
is available. A local Playwright client may use an explicitly permitted browser
endpoint; do not search for credentials or reuse an unrelated private profile.

When only granular MCP tools exist, translate the same operations into
snapshot/click/fill/key calls. Use page evaluation for DOM inspection, not
undocumented application stores. If a tool is missing, use another permitted
surface; never fabricate its name or arguments.

## Start

1. Confirm file, page, branch/version if relevant, current browser session, and
   whether another editor is active. Do not alter their workspace or close
   their tabs.
2. Inspect the existing design and identify primary paths and duplicated states.
   Capture a baseline before changing anything.
3. Check Assets for `Shui Universal Library` and `Shui Icons - Redesigned`.
   Read source links on representative controls and on every suspicious instance.
4. Check the approved SHUI font installation and prototype glyph rendering.
   A Figma font-menu entry is not proof that the prototype can load it.
5. Record default preview, adaptive-layout rules, viewport coverage, theme,
   scale, language, and source revision. Preserve approved choices across the
   affected family; default preview dimensions do not restrict supported sizes.

An expired session is an access blocker. Report the actual server/provider and
the host app's supported sign-in route. Do not ask for passwords or export
session cookies. Quota exhaustion does not authorize a hidden-API workaround.

## Offline

Keep this bundle, a sanitized brief, a state inventory, and the review ledger
together. Reference evidence by relative path. Strip patient identifiers,
private document URLs, credentials, and browser state from shareable examples.
Transfer existing private links only inside the authorized workspace.

With no network, use the bundled SHUI baseline and mark checks needing live
evidence unverified. Obtain Figma libraries and font licenses separately.
Never call a speculative plan a completed edit.
