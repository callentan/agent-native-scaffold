# Responsive Layout

Read for every layout task and resizing audit.

## Default preview, fluid behavior

**1920x1080 is the default preview, not a fixed canvas contract or resolution
limit.** Design for the available logical viewport width and height. Do not
force 16:9, a 1920px content width, or a 1080px minimum height. A 4K monitor may
expose a smaller logical viewport through OS scaling or device pixel ratio;
record viewport units separately from physical pixels.

Preserve approved product choices. Derive a minimum usable viewport and any
breakpoints from content, task, and interaction constraints; document the scope.
Do not silently promise phone support, impose an arbitrary ceiling, or treat a
few sample widths as the only supported sizes.

## Resize the design, not its photograph

Use Figma Auto Layout with deliberate Fill container, Hug contents, min/max
dimensions, wrapping, and constraints. The default preview frame can have fixed
dimensions for presentation; its children must respond when that frame changes.
Keep SHUI fonts and control metrics readable. Expand useful content on larger
viewports instead of magnifying every control.

Viewer "Fit width and height" scales a fixed frame for presentation. It does
not test reflow. Resize the actual design frame in a safe duplicate/branch and
inspect constraints and pixels. Use explicit breakpoint variants for structural
changes that Figma cannot switch automatically; test those variants and resize
within each interval. Static screenshots at multiple zoom levels are insufficient.

## Adapt each region

| Region | Width behavior | Height behavior |
|---|---|---|
| Header and actions | Keep context; wrap or use intentional overflow | Grow naturally without covering content |
| Study / Series tables | Flexible columns with meaningful minima; deliberate horizontal scroll if needed | Fill remaining space, stable headers, separate content scroll, reachable pagination |
| Master/detail split | Keep selected-record ownership; reflow or stack deliberately | Bound each pane; neither table consumes the other's controls |
| Viewer and 2x2 images | Canvas fills available space; preserve image aspect ratios and gutters | Resize image segments; keep tools and scroll reachable |
| Side panes | Bounded readable widths; user-accessible collapse/drawer when needed | Scroll supporting content independently |
| Menus and dialogs | Anchor to the actual trigger; flip/reposition and constrain overflow | Fit available height; scroll content while keeping decisions reachable |

Preserve the user's selected Viewer layout; do not silently replace 2x2 with
1x1 or hide Findings. If a mode becomes unusable below a documented minimum,
provide a clear, reversible alternative.

For the pinned desktop SHUI modal rule, available bounds are
`maxWidth = viewportWidth - 160` and `maxHeight = viewportHeight - 160`.
Use the smaller of content needs, product maximum, and available bounds.
920px is only the Full HD example: height limits are 608px at 1366x768,
640px at 1920x800, and 1280px at 2560x1440. Short reports need internal
content scrolling or reflow, not smaller text or clipped footers. If desktop
rules cannot fit usable content, use the matched approved compact/mobile
pattern or state the minimum-size limitation; do not invent a SHUI exception.
Recalculate outside-dismiss targets whenever dialog geometry changes.

## Acceptance evidence

Record layout rules and each scoped state's actual resizing evidence. Include
the default preview, a narrower/shorter case, a wider/taller case, height-only
changes, intermediate widths, and both sides of each breakpoint. Suggested
desktop samples: 1366x768, 1920x800, 1920x1080, 2560x1440, and a relevant
ultrawide/4K logical viewport. These are test samples, not fixed breakpoints or
a supported-size allowlist.

At each target, verify readable type, no overlap/clipping, table ownership and
scrolling, Viewer proportions, popup bounds, enabled actions, and retained
selection after reflow. Restore the default preview for handoff. Record
untested ranges and Figma's simulation limits; do not claim application-level
responsiveness solely from prototypes.
