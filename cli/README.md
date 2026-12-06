# ddd-scaffold usage

`ddd-scaffold` installs the scaffold into a new project directory and later updates it. This package is maker-side: it is not copied into projects.

## Requirements

- Python 3.11+ and `git` on the PATH.
- Network access only to fetch the scaffold repository (install and update).

## Run it

```
uvx --from git+https://github.com/callentan/agent-native-scaffold ddd-scaffold my-project
```

`pipx install` of the same URL works too. The installer runs on Windows, macOS, and Linux, and the commands are the same in PowerShell. From a checkout:

| Shell | Command |
| --- | --- |
| bash, zsh | `PYTHONPATH=cli python -m ddd_scaffold my-project --source .` |
| PowerShell | `$env:PYTHONPATH = "cli"; python -m ddd_scaffold my-project --source .` |

`ddd-scaffold --version` prints the installer version. A copy installed with `pipx` stays at the version it was installed with; `pipx upgrade ddd-scaffold` fetches the current one.

## Install

```
ddd-scaffold                 # prompts: Project name:
ddd-scaffold my-project
```

- Creates `./my-project/` in the current directory and copies every file listed in `docs/distribution-manifest.json`, keeping relative paths.
- Writes the project name into `PROJECT.md` (title and the `Project name` row). No other file is changed except the locked markers below.
- Refuses an existing non-empty target or an invalid name (letters, digits, `.`, `_`, `-`; no reserved names such as `install`, `update`, `verify`, `CON`). Nothing is written on refusal.
- Asks once for each [optional component](#optional-components) the source offers. The default answer is no.
- Does not run `git init`, install hooks, create a virtual environment, or choose a tech stack.
- On Windows, a virus scanner can hold freshly written files for a moment. A rename blocked this way is retried for about a second and a half before the command fails.
- Options: `--source <git URL or local checkout>` (default: the official repository), `--ref <tag or branch>` (default: the latest tag, else the default branch), `--with <component>` and `--without <component>` (repeatable; decide a component without being asked).

Afterwards, read `AGENTS.md`, fill in `PROJECT.md`, and commit the result before any update. Commit `.scaffold/` too; it is the update baseline.

<a id="optional-components"></a>
## Optional components

An optional component is a bundle that only some projects need. It lives under `optional/` in the scaffold source, is listed in `optional/components.json`, and is never part of the base copy. Components need installer 0.2.0 or later.

| Component | Installed to | What it is |
| --- | --- | --- |
| `vibe-figma` | `.github/skills/vibe-figma/` | A skill for drawing and reviewing UI/UX designs in Figma for Siemens Healthineers SHUI products. The tool-neutral `design-experience` method uses it for drawing. |

```
ddd-scaffold my-project                       # asks: Install the optional component 'vibe-figma' (...)? [y/N]
ddd-scaffold my-project --with vibe-figma     # installs it without asking
ddd-scaffold my-project --without vibe-figma  # leaves it out without asking
ddd-scaffold update --with vibe-figma         # plans adding it to an installed project
ddd-scaffold update --without vibe-figma      # plans releasing it; its files stay
```

- A project that does not select a component gets no file from it and no mention of it. UX design then uses whatever design tool the session provides.
- The question is asked whenever neither option names the component. With no input available, as in an unattended run, the answer is no. In a script, pass `--with` or `--without` so the command never waits for an answer.
- A selected component is recorded in `.scaffold/receipt.json`. `update` keeps it current and never adds a component on its own.
- Component files are copied byte for byte, without the visible marker, so a bundle's own checksum file stays valid. They are locked and listed in `.scaffold/locked.txt`.
- Selecting `vibe-figma` at install also records it in the design baseline of `ux-design/INDEX.md`. When it is added later with `update --with`, that project-owned file is not changed; the report asks you to record it.
- An unknown component name, or one given to both options, stops the command before anything is written.
- An installer older than 0.2.0 does not offer components. It refuses to update or verify a project that selected one, reporting no valid receipt; upgrade the installer.

To add or refresh a component in the scaffold, place its files under `optional/<name>/` and list every file in `optional/components.json`.

## Locked and project-owned files

| Kind | Which files | Rule |
| --- | --- | --- |
| Locked (default) | Methods, rules, tools, contracts, hooks, workflows, templates, guides | Never edited by the project or agents. Only `update` writes them. |
| Project-owned | Files marked `"projectOwned": true` in the manifest: `PROJECT.md`, `docs/project-development.md`, `.gitignore`, `product.md`, `overview.md`, every `INDEX.md` | Seeded once. `update` never overwrites them. |

Locked files carry a visible marker where the type allows a comment: `<!-- scaffold: locked -->` in Markdown, `# scaffold: locked` in Python, YAML, text, lock files, and shebang scripts. JSON files, `_templates/`, and extensionless files without a shebang have no marker; `.scaffold/locked.txt` lists every locked file.

## Update

```
ddd-scaffold update                 # dry run: prints the plan
ddd-scaffold update --apply         # writes it
```

Run it from the project directory (or pass `--root`). It takes the same `--source`, `--ref`, `--with`, and `--without` options as install, and never asks a question.

| Situation | Result |
| --- | --- |
| Locked file unchanged locally, changed upstream | `update`: overwritten |
| Locked file modified locally | `conflict`: not written, exit code 1 |
| Locked file modified locally and `--force-locked` | `overwrite`: old content saved to `.scaffold/overwritten/<time>/` first |
| Locked file deleted locally | `restore` |
| New upstream file, or a file of a component added with `--with` | `add` (locked) or `seed` (project-owned) |
| File of a component released with `--without` | `unmanaged`: file kept, no longer locked |
| Project-owned file changed upstream | `review`: never written; the diff against the installed baseline goes to `.scaffold/update-report.md` |
| File or selected component removed upstream | `removed-upstream`: reported only, files kept |

- `--apply` refuses a Git workspace with uncommitted changes unless `--allow-dirty` is given, so every change can be rolled back with Git.
- Without `.scaffold/receipt.json` the update stops; it never guesses a baseline.
- Exit codes: 0 success, 1 conflicts remain, 2 error.
- Nothing is committed. Review the result with `git diff`.

## Verify

```
ddd-scaffold verify
```

Lists locked files that are `modified` or `missing` compared with the receipt (exit code 1 if any). It is a check, not a permission control; wire it into a hook or CI if the project wants it enforced.

<a id="line-endings"></a>
## Line endings

- Scaffold files are written with LF line endings on every platform, including when the source was checked out with CRLF by Git for Windows.
- `verify` and `update` ignore the difference between LF and CRLF. A project checked out on Windows and on macOS compares the same.
- Component bundles keep the line endings they were published with.
- A receipt written by an earlier installer version from a CRLF checkout reports every locked file as a conflict. Run `update --apply --force-locked` once to repair it.

## State directory

| Path | Purpose |
| --- | --- |
| `.scaffold/receipt.json` | Source, ref, commit, the selected optional components, and the SHA-256 of each installed file. Its `schemaVersion` is 2 when a component is selected, otherwise 1 |
| `.scaffold/locked.txt` | One locked path per line |
| `.scaffold/base/` | Upstream copies of project-owned files, used for update diffs |
| `.scaffold/update-report.md` | Latest applied update report |
| `.scaffold/overwritten/` | Backups made by `--force-locked` |

## Tests

```
python cli/tests/test_cli.py
```

The tests install from a copy of this repository's manifest files and optional components into temporary directories. Every case runs twice: against the files as checked out, and against a copy with CRLF text files, as a Windows Git checkout produces. One case clones a local `file://` repository with Git's Windows line-ending setting, so the `git clone` path is covered. The maintainer workflow runs them on Windows, Ubuntu, and macOS. Fetching over the network and the latest-tag lookup are not covered by them.
