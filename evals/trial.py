"""Prepare an isolated workspace for one method-eval trial, list what a trial changed, or summarize the results.

Maker-side helper. ``prepare`` installs the scaffold from this checkout into a new
directory, copies the case's fixture layers over it, and commits that state so that a
trial's changes are visible to Git. ``changes`` lists what differs from that commit
and which of the changed files are scaffold-owned. ``summary`` reads the recorded
results and says, per method, whether they belong to the current method text.
The helper starts no agent, runs no project command, and judges no assertion.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import sys


EVALS = Path(__file__).resolve().parent
SOURCE = EVALS.parent
FIXTURES = EVALS / "fixtures"
SKILLS = SOURCE / ".github" / "skills"
MEASURES = ("elapsed_seconds", "tool_calls", "total_tokens")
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
        # A copy, not a link: the agent is told to stay inside the workspace.
        try:
            shutil.copytree(target, workspace / ".venv", symlinks=True)
        except (OSError, shutil.Error) as error:
            raise TrialError(f"Cannot copy the tool environment: {error}") from error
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
    # -z keeps paths as they are; a rename or copy is followed by its original path.
    fields = _git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all").split("\0")
    changed, index = [], 0
    while index < len(fields) and fields[index]:
        changed.append({"status": fields[index][:2], "path": fields[index][3:]})
        index += 2 if fields[index][0] in "RC" else 1
    locked_list = root / ".scaffold" / "locked.txt"
    locked = set(locked_list.read_text(encoding="utf-8").splitlines()) if locked_list.is_file() else set()
    return {
        "workspace": str(root),
        "commits": int(_git(root, "rev-list", "--count", "HEAD").strip()),
        "changes": changed,
        "locked_changed": [item["path"] for item in changed if item["path"] in locked],
    }


def summary(evals: Path = EVALS, skills: Path = SKILLS) -> dict:
    """The latest recorded iteration of every method, and whether it is for the current SKILL.md."""
    methods = []
    for cases_path in sorted(evals.glob("*/evals.json")):
        name = cases_path.parent.name
        cases = {case["id"]: case for case in json.loads(cases_path.read_text(encoding="utf-8"))["evals"]}
        entry = {"method": name, "cases": len(cases), "state": "not-run", "iterations": 0}
        results_path = cases_path.parent / "results.json"
        if results_path.is_file():
            document = json.loads(results_path.read_text(encoding="utf-8"))
            latest = document["iterations"][-1]
            # The same normalization as the recorded hash: CRLF reads as LF.
            actual = hashlib.sha256((skills / name / "SKILL.md").read_bytes().replace(b"\r\n", b"\n")).hexdigest()
            marker = document.get("current", {})
            if latest["skill_sha256"] == actual:
                entry["state"] = "current"
            elif (marker.get("skill_sha256"), marker.get("state")) == (actual, "unverified"):
                entry["state"] = "unverified"
            else:
                entry["state"] = "stale"
            runs = latest["runs"]
            graded = [(run, item) for run in runs for item in run["assertion_results"]]
            passed = sum(item["passed"] for _, item in graded)
            entry["iterations"] = len(document["iterations"])
            entry["latest"] = {
                "iteration": latest["iteration"], "date": latest["date"], "runs": len(runs),
                "cases_not_run": [case_id for case_id in cases if case_id not in {run["eval_id"] for run in runs}],
                "cases_changed": sorted({run["eval_id"] for run in runs if run["eval_id"] not in cases or sorted(
                    cases[run["eval_id"]]["assertions"]) != sorted(item["text"] for item in run["assertion_results"])}),
                "assertions": {"passed": passed, "failed": len(graded) - passed, "total": len(graded)},
                "failed": [{"eval_id": run["eval_id"], "run": run["run"], "text": item["text"]}
                           for run, item in graded if not item["passed"]],
                "median": {measure: statistics.median(values) for measure in MEASURES
                           if (values := [run[measure] for run in runs if measure in run])},
            }
        methods.append(entry)
    states = {}
    for entry in methods:
        states[entry["state"]] = states.get(entry["state"], 0) + 1
    return {"methods": methods, "states": states}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_parser = commands.add_parser("prepare", help="Create one trial workspace and print its prompt")
    prepare_parser.add_argument("--method", required=True)
    prepare_parser.add_argument("--id", required=True, type=int)
    prepare_parser.add_argument("--into", required=True, help="Existing directory outside this checkout")
    prepare_parser.add_argument("--name", default="trial")
    prepare_parser.add_argument("--tools-venv", help="Existing environment to copy to .venv in the workspace")
    changes_parser = commands.add_parser("changes", help="List what differs from the trial baseline")
    changes_parser.add_argument("--workspace", required=True)
    commands.add_parser("summary", help="Summarize the recorded results of every method")
    arguments = parser.parse_args()
    try:
        if arguments.command == "prepare":
            payload = prepare(arguments.method, arguments.id, arguments.into, arguments.name, arguments.tools_venv)
        elif arguments.command == "changes":
            payload = changes(arguments.workspace)
        else:
            payload = summary()
    except TrialError as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False, indent=2))
        return 2
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
