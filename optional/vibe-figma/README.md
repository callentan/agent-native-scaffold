# Vibe Figma

A portable agent skill for Figma + Playwright UI/UX work under Siemens
Healthineers SHUI constraints. All guidance, examples, tests, and local validation
are included. There are no required plugins, MCP subscriptions, package downloads,
or external skills for reading or validating this bundle.

## Install

Extract the archive so the skill root contains `vibe-figma/SKILL.md`.
Copy that folder to the skill directory recognized by the agent:

| Runtime | Typical location |
|---|---|
| Cross-runtime discovery | `~/.agents/skills/vibe-figma` |
| Claude Code | `~/.claude/skills/vibe-figma` |
| GitHub Copilot | The configured personal or repository skill directory |
| Other agents | Register `SKILL.md` as an on-demand skill or provide its path |

On Windows, resolve `~` to the user profile and use native backslash paths.
Runtime support varies; verify discovery in that runtime rather than assuming
all agents share a global registry.

Example request:

> Use vibe-figma to refine this Figma worklist and its menus. Preserve the
> approved layout scope and Dark theme. Use authenticated Playwright, linked SHUI
> components, and SHUI typography. Review and repair the affected state family.

## Layout policy

Design responsively; use **1920x1080 only as the default preview**. Adapt to
available viewport width and height with Auto Layout, constraints, reflow, and
intentional scrolling. Do not shrink the entire interface or restrict support to
1080p. See [responsive layout](references/responsive.md) for sizing and evidence.

Without skill discovery, tell the agent to read `SKILL.md` first and follow its
reference routing table. Do not inject the whole folder into every prompt.

## Offline boundary

**Offline delivery is not offline Figma.** Documentation, geometry helpers,
fixtures, and validation work locally. Live Figma editing still needs access to
Figma, an authorized account, and the approved libraries/fonts. A disconnected
agent can prepare or audit recorded evidence, but cannot claim new Figma edits.

Fonts, icons, library binaries, screenshots, credentials, and browser profiles
are intentionally not bundled. Obtain licensed assets through the organization.
The baseline is a dated reference, not an official compliance certificate.

## Validate

Node.js 22.13+ is needed only for the optional tools. Set the execution tool's
working directory explicitly to the extracted skill root, then run:

| Check | Node CLI invocation (Windows paths) |
|---|---|
| Behavioral tests | `node --test` |
| Package structure | `node scripts\validate.mjs bundle .` |
| Review structure | `node scripts\validate.mjs review templates\review.json` |

Use native path separators on other operating systems. Propagate each exit code
in automation. The template deliberately starts incomplete. Add `--release`
to enforce a clean, fully evidenced local release.
Exit codes: `0` valid, `1` malformed/invalid, `2` structurally valid but not ready.

Version 1.1.0 uses review schema 2 with seven checks and a responsive-layout
matrix. Migrate older ledgers using the current template; a single Full HD
screenshot or a presentation-fit result does not satisfy the resize gate.

See [sources](references/sources.md) for provenance and
[original evaluation](evals/results.json) and
[responsive evaluation](evals/responsive-results.json) for the tested scope.
