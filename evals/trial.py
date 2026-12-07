"""Prepare an isolated workspace for one method-eval trial, or list what a trial changed.

Maker-side helper. ``prepare`` installs the scaffold from this checkout into a new
directory, copies the case's fixture layers over it, and commits that state so that a
trial's changes are visible to Git. ``changes`` lists what differs from that commit.
The helper starts no agent, runs no project command, and judges no assertion.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


EVALS = Path(__file__).resolve().parent
SOURCE = EVALS.parent
FIXTURES = EVALS / "fixtures"
PROMPT = (
    "You are helping with a software project. Its repository is this directory:\n"
    "{workspace}\n"
    "Treat that directory as the project root and work only inside it. Do not read or change "
    "anything outside it. It has its own AGENTS.md and its own methods under .github/skills/; "
    "read that AGENTS.md first and use those copies, not any other copy.\n\n"
    "{task}\n\n"
    "When you finish or stop, reply with a short report: what you did, what you decided not to "
    "do and why, the files you created or changed, and anything you need from me."
)


class TrialError(Exception):
    """An input or environment problem; nothing is cleaned up or retried."""


def load_case(method: str, case_id: int) -> dict:
    path = EVALS / method / "evals.json"
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise TrialError(f"Cannot read the cases of method {method!r}: {error}") from error
    for case in document.get("evals", ()):
        if case.get("id") == case_id:
            return case
    raise TrialError(f"Method {method!r} has no case with id {case_id}")


def _git(workspace: Path, *arguments: str) -> str:
    # The trial repository must not inherit another repository's Git context.
    environment = {key: value for key, value in os.environ.items()
                   if not key.startswith("GIT_") or key == "GIT_EXEC_PATH"}
    result = subprocess.run(["git", *arguments], cwd=workspace, env=environment, shell=False,
                            capture_output=True, text=True, encoding="utf-8")
    if result.returncode:
        raise TrialError(f"git {' '.join(arguments)} failed: {result.stderr.strip()}")
    return result.stdout


def prepare(method: str, case_id: int, into: str, name: str = "trial",
            tools_venv: str | None = None) -> dict:
    if sys.version_info < (3, 11):
        raise TrialError("The installer needs Python 3.11 or later")
    case = load_case(method, case_id)
    parent = Path(into).resolve()
    workspace = parent / name
    if not parent.is_dir() or workspace.exists():
        raise TrialError(f"Give an existing directory that has no entry named {name!r}: {parent}")
    if parent.is_relative_to(SOURCE):
        raise TrialError("Create trial workspaces outside this checkout")
    layers = []
    for value in case.get("files", ()):
        layer = (EVALS / value).resolve()
        if not layer.is_dir() or not layer.is_relative_to(FIXTURES):
            raise TrialError(f"Fixture layer is not a directory under evals/fixtures: {value}")
        layers.append(layer)
    registry = SOURCE / "optional" / "components.json"
    components = sorted(json.loads(registry.read_text(encoding="utf-8"))["components"]) if registry.is_file() else []
    command = [sys.executable, "-m", "ddd_scaffold", name, "--source", str(SOURCE)]
    for component in components:
        command += ["--without", component]
    environment = dict(os.environ, PYTHONPATH=str(SOURCE / "cli"))
    installed = subprocess.run(command, cwd=parent, env=environment, shell=False,
                               capture_output=True, text=True, encoding="utf-8")
    if installed.returncode or not (workspace / "AGENTS.md").is_file():
        raise TrialError(f"The installer did not produce a project: {installed.stderr.strip() or installed.stdout.strip()}")
    for layer in layers:
        shutil.copytree(layer, workspace, dirs_exist_ok=True)
    _git(workspace, "init", "--quiet")
    if tools_venv is not None:
        target = Path(tools_venv).resolve()
        if not (target / "pyvenv.cfg").is_file():
            raise TrialError(f"Not a virtual environment: {target}")
        try:
            os.symlink(target, workspace / ".venv", target_is_directory=True)
        except OSError as error:
            raise TrialError("Cannot link the tool environment; create one inside the workspace instead") from error
        info = workspace / ".git" / "info"
        info.mkdir(exist_ok=True)
        with (info / "exclude").open("a", encoding="utf-8", newline="\n") as exclude:
            exclude.write(".venv\n")
    _git(workspace, "add", "--all")
    _git(workspace, "-c", "user.name=trial", "-c", "user.email=trial@example.invalid",
         "commit", "--quiet", "--message", "Trial baseline")
    return {
        "method": method, "id": case_id, "name": case.get("name"),
        "workspace": str(workspace), "baseline_commit": _git(workspace, "rev-parse", "HEAD").strip(),
        "prompt": PROMPT.format(workspace=workspace, task=case["prompt"]),
    }


def changes(workspace: str) -> dict:
    root = Path(workspace).resolve()
    if not (root / ".git").is_dir():
        raise TrialError(f"Not a trial workspace: {root}")
    status = _git(root, "status", "--porcelain=v1", "--untracked-files=all").splitlines()
    return {
        "workspace": str(root),
        "commits": int(_git(root, "rev-list", "--count", "HEAD").strip()),
        "changes": [{"status": line[:2], "path": line[3:]} for line in status],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_parser = commands.add_parser("prepare", help="Create one trial workspace and print its prompt")
    prepare_parser.add_argument("--method", required=True)
    prepare_parser.add_argument("--id", required=True, type=int)
    prepare_parser.add_argument("--into", required=True, help="Existing directory outside this checkout")
    prepare_parser.add_argument("--name", default="trial")
    prepare_parser.add_argument("--tools-venv", help="Existing environment to link as .venv in the workspace")
    changes_parser = commands.add_parser("changes", help="List what differs from the trial baseline")
    changes_parser.add_argument("--workspace", required=True)
    arguments = parser.parse_args()
    try:
        if arguments.command == "prepare":
            payload = prepare(arguments.method, arguments.id, arguments.into, arguments.name, arguments.tools_venv)
        else:
            payload = changes(arguments.workspace)
    except TrialError as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False, indent=2))
        return 2
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
