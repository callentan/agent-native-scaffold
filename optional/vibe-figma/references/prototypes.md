# Prototype Checks

Read when wiring or verifying interactions.

## Model the journey

List each enabled actor, trigger, destination/result, cancel path, and retained
context. Preserve menus' selected state, dialog button hierarchy, and relevant
background state. Native overlays are useful; full-frame presentation states
are valid when explicitly modeled and verified.

Figma prototype navigation is page-scoped in the tested workflow. If a flow must
span design pages, create a verified same-page counterpart while preserving the
standalone source; do not wire an impossible destination.

URL checks prove only navigation. Overlays often leave the base node in the URL:
verify their visible content, background, dismiss paths, and restored state.
Test a disabled button and blank dialog interior; neither may trigger an action.

## Fit mode is a precondition

This section maps clicks for a presentation. Fit/zoom is not responsive layout
evidence. Resize actual design frames and inspect reflow using the responsive
layout reference; measure each resulting frame rather than assuming 1920x1080.

In the tested Figma viewer, `scaling=min-zoom` meant actual size, **not**
fit-to-window. Never compute `0.875` from a convenient bounding box while leaving
the viewer in that mode.

Choose the visible **Fit width and height** option and confirm the resulting
`scaling=scale-down` behavior before using the included geometry helper. With
fixed content and no device frame:

```text
scale = min(1, canvasWidth/frameWidth, canvasHeight/frameHeight)
originX = canvasX + (canvasWidth - frameWidth*scale)/2
originY = canvasY + (canvasHeight - frameHeight*scale)/2
screenPoint = origin + logicalPoint*scale
```

For a 1920x1080 frame inside canvas `(48,60,1824,945)`, fit yields scale `0.875`
and origin `(120,60)`. Those numbers are invalid until fit is confirmed.
Recompute after resizing, navigation to differently sized frames, or chrome
changes. Do not use this formula for device frames, custom pan/zoom, fill mode,
or intrinsic overlays without measuring their actual placement.

## Dismissal without click-through

Use native modal dismissal when possible. If a full-frame backdrop owns click
reactions, it must not cover the dialog interior. A disabled control does not
consume an ancestor/backdrop reaction.

For a 560x320 dialog at `(680,380)` in a 1920x1080 state, use outside-only targets:
top `(0,0,1920,380)`, bottom `(0,700,1920,380)`, left `(0,380,680,320)`,
right `(1240,380,680,320)`. The geometry helper derives these for other sizes.
These are illustrative coordinates, not fixed targets. Recompute from the
current frame and dialog bounds after every resize or movement; recheck stacking.

Provide Cancel, Close/X, outside-click policy, and Escape consistently. Sticky
modals require explicit completion/cancel and must not promise outside dismissal.
Avoid invalid self-navigation as a no-op. Unsupported options should be disabled,
not wired to unrelated actions.

## Evidence

Exercise the original entry path, not only a deep-linked result screen. Assert
exact output data and retained context after each action. Include regression
paths back to the list, Viewer, or selected record.

Use browser screenshots of the **visible page**. A WebGL canvas `toDataURL()`
can be blank despite visible rendering; reject it as evidence. If screenshots
fail, use a permitted window capture or report visual verification blocked.
Never label black/stale/cropped evidence a pass.

Reload the editor after saving and repeat source/property checks plus key
prototype paths at the scoped viewport sizes. Run keyboard/focus and assistive-technology testing in the
implemented application before making production accessibility claims.

## Runnable example

`examples/verify-layout.mjs` exports `verifyLayout(page, options)` for an existing,
authorized Node Playwright page. Pass `startUrl`, measured `frame`, exact node IDs
in `states` (`base`, `menu`, `grid`, `gridMenu`), logical `points`
(`openLayout`, `chooseGrid`, `chooseSingle`), an absolute `evidenceDirectory`,
and `fitConfirmed: true` only after the visible fit check.

It tests a four-state layout round trip and captures visible screenshots; it
does not launch a browser or certify pixels. In an MCP sandbox without module
imports, perform the same sequence with its discovered tools. Do not install
packages merely because that sandbox rejects Node imports.
