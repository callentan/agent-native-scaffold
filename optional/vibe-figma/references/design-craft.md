# Design Craft

Use for composition and user-centered decisions, not to override SHUI.

## Start with the job

Write one sentence: who needs to do what, with which information, and what
failure costs. Identify the most frequent action, the highest-risk action,
and the natural recovery path. Reuse established product conventions before
inventing an interaction.

Build the smallest complete journey: entry -> selection -> action -> feedback
-> recovery. Separate global, selected-record, and per-row actions. Persistent
context should identify which patient, Study, Series, or object an action affects.

## Enterprise polish is disciplined hierarchy

- Establish page, section, and item hierarchy with SHUI typography and spacing.
  Keep one dominant action and quiet supporting controls.
- Align related labels, columns, baselines, and control heights. Use deliberate
  grouping rather than borders around everything.
- Use semantic surface layers and one coherent elevation model. Accent color
  communicates selection or priority; it is not decoration.
- Keep dense clinical content scannable: meaningful columns, stable headers,
  independent scrolling regions, and visible selected-record context.
- Check realistic long labels, localized strings, large counts, missing values,
  and narrow content regions. Truncation is a last resort for critical text.
- Preserve reading order and content proportions. Avoid stretched imagery,
  orphan labels, inconsistent gutters, clipped shadows, and low-contrast metadata.

Use reference screens for rhythm and patterns, not pixel copying without
understanding the task. A polished screen should reduce decision effort.

## Interaction quality

| Situation | Design behavior |
|---|---|
| Selection | Visible selected state and unambiguous detail ownership |
| Unavailable action | Disabled native control plus discoverable reason |
| Operation pending | Progress/working state; prevent accidental duplicate submission |
| Success | Confirm outcome and update the affected object, not just a generic toast |
| Failure | Explain scope, preserve work, and provide a relevant retry/recovery |
| Destructive change | State consequence and require appropriate confirmation |
| Modal / menu | Predictable close, Cancel, outside behavior, and Escape |

If only one record is wired for a demonstration, label that scope. Visual
repetition does not make every row interactive. User-requested layout changes
must alter the image/content region, not only the toolbar label.

## Healthcare-specific care

Keep patient context and critical findings legible. Never fabricate diagnoses,
measurement accuracy, or correspondence between an authentic finding and an
unrelated frame. For simulated assets, state that they are illustrative and
not clinical evidence; a repeated schematic is not a set of acquired CT frames.

Use status text or icons as well as color. Distinguish AI suggestions, review
status, and committed results according to the approved SHUI pattern.

## Critique before multiplying

Review a representative screen at its intended viewport and at actual reading
size, then resize width and height independently. The 1080p preview is not a
layout limit. Ask: Is the next action obvious? Is the affected object clear? Can users
recover? Does anything appear usable but do nothing? Is hierarchy consistent
with nearby views? Fix the representative first, then apply the same correction
to every affected clone and variant.
