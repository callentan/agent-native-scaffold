# Figma Browser Workflow

Read when editing. Operate normal visible Figma UI; no hidden document APIs,
plugin injection, detached clones, or quota workarounds.

## Reliable edit cycle

1. Snapshot the target and inspect its current properties and source.
2. Make one coherent edit using normal controls.
3. Wait for an observable target state, not a fixed sleep as proof.
4. Select elsewhere, reselect, and read the saved property.
5. Inspect a visible screenshot. After the coherent batch saves, reload and
   repeat the relevant readback.

Record page, frame/node ID, intent, and verified result. A node ID helps locate
a layer but does not authorize modifying another file or library source.
Preserve existing prototype target IDs and unrelated user edits.

## Layers are virtualized

Figma's layer tree is flattened, lazy, and virtualized. A query seeing four
children while `aria-setsize` says five does **not** prove a missing layer.
Scroll the relevant layer viewport, collapse unrelated branches, expand the
intended ancestors, and verify the fifth child before editing.

Scope by page, ancestor, `aria-level`, `aria-posinset`, and a stable node ID.
An observed row test ID often has the form `<node-id>-layers-panel-row`; rediscover
it if the UI changes. Do not use `.first()` among identically named controls
as a substitute for identifying the correct record.

Collapse command results, caret changes, drag parenting, and variant properties
may settle asynchronously. Check actual parent depth and sibling position after
dragging. Derive drop coordinates from current row bounds; panel width and
horizontal scrolling can change between calls.

## Library integrity

Inspect the source badge, component variant, text/icon slots, and property values.
Check the container as well as the child. Maintain linked SHUI shells and atoms;
keep structural frames transparent where native surfaces own the appearance.

Populate supported content slots. If the installed Figma component cannot accept
the required business content, document a composed layout around linked controls;
do not call the wrapper itself a native SHUI component. Record justified local
overrides, including a shell adapted to the Dropdown surface specification.

## Property editing

| Pitfall | Reliable handling |
|---|---|
| Width/Height labels vary | Inspect textbox/combobox and resizing constraints |
| Variant changes reset fields | Set variant, wait, then content; re-read after reselect |
| Text editing silently fails | Confirm text-edit focus; replace; exit; reselect and inspect |
| Checkbox setter reports a race | Read actual checked state before retrying |
| Duplicate shortcut misses | Use the UI Duplicate command; verify a new node ID |
| Prototype reaction count is 0 | Await the exact known reaction; do not infer absence while mounting |
| Same-name layers | Scope by node/ancestor and compare actual content |

Prefer duplicate + normal Move to page for cross-page transfer. Clipboard
contents may belong to another app. If a paste is unrelated, stop, identify
the exact newly created node, remove only that own node, and use a verified
transfer. Never paste or delete blindly.

## Saving and collaboration

An unsaved-changes/beforeunload warning is not permission to discard. Cancel
navigation, wait for save confirmation, then reload and verify. If another editor
changes the target unexpectedly, refresh and reconcile; do not overwrite by habit.

After two unchanged failed attempts, take a fresh snapshot and choose a smaller
observable step. An unavailable capability is a blocker, not evidence of success.
