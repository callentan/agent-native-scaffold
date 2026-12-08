"""Method eval cases and recorded results: structure, summaries, and applicability.

These tests read the maker-side ``evals/`` directory. They start no agent and judge no
assertion. Expected fixture findings are literals taken from the fixture's own text.
"""

from __future__ import annotations

import hashlib
import importlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest
import venv

from tests.helpers import WORKTREE, temporary_workspace


EVALS = WORKTREE / "evals"
SKILLS = WORKTREE / ".github" / "skills"
HELPER = EVALS / "trial.py"
QUOTA_DELIVERY = (
    "library/CTX-001/REQ-001#req-001-ac-01", "library/CTX-001/REQ-001#req-001-ac-02",
    "library/CTX-001/SR-001#sr-001-ac-01", "library/CTX-001/SR-001#sr-001-ac-02",
)


def method_names() -> list[str]:
    return sorted(path.parent.name for path in SKILLS.glob("*/SKILL.md"))


def method_hash(name: str) -> str:
    raw = (SKILLS / name / "SKILL.md").read_bytes()
    return hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class CaseStructureTests(unittest.TestCase):
    def test_every_method_has_cases_that_can_be_graded(self):
        names = method_names()
        self.assertTrue(names, "no method found under .github/skills")
        self.assertEqual(names, sorted(path.parent.name for path in EVALS.glob("*/evals.json")))
        for name in names:
            with self.subTest(method=name):
                document = load(EVALS / name / "evals.json")
                self.assertEqual(name, document["skill_name"])
                cases = document["evals"]
                self.assertTrue(cases)
                self.assertEqual(len(cases), len({case["id"] for case in cases}))
                self.assertEqual(len(cases), len({case["name"] for case in cases}))
                for case in cases:
                    self.assertIs(int, type(case["id"]))
                    self.assertRegex(case["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                    for field in ("prompt", "expected_output"):
                        self.assertTrue(case[field].strip(), (name, case["id"], field))
                    assertions = case["assertions"]
                    self.assertGreaterEqual(len(assertions), 2, (name, case["id"]))
                    self.assertEqual(len(assertions), len(set(assertions)))
                    self.assertTrue(all(text.strip() for text in assertions))
                    for layer in case["files"]:
                        self.assertTrue((EVALS / layer).is_dir(), layer)
                        self.assertEqual("fixtures", Path(layer).parts[0], layer)


class RecordedResultTests(unittest.TestCase):
    def results(self):
        found = sorted(EVALS.glob("*/results.json"))
        if not found:
            self.skipTest("no method has recorded results yet")
        return found

    def test_recorded_runs_match_their_cases_and_summaries_recompute(self):
        for path in self.results():
            name = path.parent.name
            cases = {case["id"]: case for case in load(path.parent / "evals.json")["evals"]}
            document = load(path)
            self.assertEqual(name, document["skill_name"])
            iterations = document["iterations"]
            self.assertEqual(list(range(1, len(iterations) + 1)), [item["iteration"] for item in iterations])
            for iteration in iterations:
                latest = iteration is iterations[-1]
                with self.subTest(method=name, iteration=iteration["iteration"]):
                    self.assertRegex(iteration["date"], r"^\d{4}-\d{2}-\d{2}$")
                    self.assertRegex(iteration["skill_sha256"], r"^[0-9a-f]{64}$")
                    for field in ("client", "model", "grader"):
                        self.assertTrue(iteration[field].strip(), field)
                    self.assertIsInstance(iteration["feedback"], dict)
                    self.assertIsInstance(iteration["notes"], str)
                    runs = iteration["runs"]
                    self.assertTrue(runs)
                    self.assertEqual(len(runs), len({(run["eval_id"], run["run"]) for run in runs}))
                    for run in runs:
                        graded = run["assertion_results"]
                        texts = [item["text"] for item in graded]
                        self.assertEqual(len(texts), len(set(texts)))
                        if latest:
                            # Only the newest iteration must agree with the cases as they are now.
                            self.assertEqual(sorted(cases[run["eval_id"]]["assertions"]), sorted(texts))
                        for item in graded:
                            self.assertIs(bool, type(item["passed"]))
                            self.assertTrue(item["evidence"].strip(), item["text"])
                        passed = sum(item["passed"] for item in graded)
                        self.assertEqual({"passed": passed, "failed": len(graded) - passed, "total": len(graded)},
                                         run["summary"])
                        for measure in ("elapsed_seconds", "tool_calls", "total_tokens"):
                            if measure in run:
                                self.assertIs(int, type(run[measure]), measure)
                                self.assertGreaterEqual(run[measure], 0, measure)
                    if "replies" in iteration:
                        replies = (path.parent / iteration["replies"]).read_text(encoding="utf-8")
                        for run in runs:
                            self.assertIn(f'\n## Case {run["eval_id"]}, run {run["run"]}\n', replies)

    def test_results_for_another_method_text_are_marked_unverified(self):
        for path in self.results():
            name = path.parent.name
            document = load(path)
            actual = method_hash(name)
            if document["iterations"][-1]["skill_sha256"] == actual:
                continue
            with self.subTest(method=name):
                current = document.get("current", {})
                self.assertEqual(
                    (actual, "unverified"), (current.get("skill_sha256"), current.get("state")),
                    f"evals/{name}/results.json was recorded for another text of SKILL.md. Run its cases again and "
                    f'add an iteration, or set "current" to {{"skill_sha256": "{actual}", "state": "unverified", '
                    '"reason": "..."}.')
                self.assertTrue(current.get("reason", "").strip())


class TrialHelperTests(unittest.TestCase):
    def setUp(self):
        temporary = temporary_workspace()
        self.addCleanup(temporary.cleanup)
        self.parent = Path(temporary.name) / "пробный запуск with spaces"
        self.parent.mkdir()

    def helper(self, *arguments):
        return subprocess.run([sys.executable, "-B", "-X", "utf8", str(HELPER), *arguments], cwd=self.parent,
                              shell=False, capture_output=True, text=True, encoding="utf-8")

    def prepare(self, method, case_id):
        result = self.helper("prepare", "--method", method, "--id", str(case_id),
                             "--into", str(self.parent), "--name", f"{method}-{case_id}")
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def test_fault_fixture_has_exactly_its_intended_coverage_faults(self):
        prepared = self.prepare("verify-change", 1)
        workspace = Path(prepared["workspace"])
        self.assertIn(str(workspace), prepared["prompt"])
        self.assertNotIn("SR-001-AC-99", prepared["prompt"])
        report = importlib.import_module("check_traceability").trace_report(workspace, QUOTA_DELIVERY)
        self.assertEqual(
            {("BROKEN_ANCHOR", "../software-requirements/SR-001-loan-quota.md#sr-001-ac-99"),
             ("DANGLING_TARGET", "library/CTX-001/SR-001#sr-001-ac-99"),
             ("UNCOVERED_ACCEPTANCE", "library/CTX-001/SR-001#sr-001-ac-02")},
            {(finding.code, finding.target) for finding in report.findings})

    def test_consistent_fixture_is_clean_and_changes_are_listed_from_the_baseline(self):
        prepared = self.prepare("record-handoff", 1)
        workspace = Path(prepared["workspace"])
        self.assertTrue((workspace / ".scaffold" / "receipt.json").is_file())
        self.assertRegex(prepared["baseline_commit"], r"^[0-9a-f]{40}([0-9a-f]{24})?$")
        report = importlib.import_module("check_traceability").trace_report(workspace, QUOTA_DELIVERY)
        self.assertEqual(("clean", ()), (report.status, report.findings))
        untouched = json.loads(self.helper("changes", "--workspace", str(workspace)).stdout)
        self.assertEqual((1, []), (untouched["commits"], untouched["changes"]))
        (workspace / "logs" / "new-note.md").write_text("observed\n", encoding="utf-8", newline="\n")
        changed = json.loads(self.helper("changes", "--workspace", str(workspace)).stdout)
        self.assertEqual([{"status": "??", "path": "logs/new-note.md"}], changed["changes"])

    def test_code_fixture_writes_a_report_from_which_each_target_outcome_is_read(self):
        # Break caught: the code cases had no machine-readable report, so no trial could read a target's
        # outcome with the coverage tool. The regression layer breaks exactly the rejection at the quota.
        workspace = Path(self.prepare("implement-task", 2)["workspace"])
        run = subprocess.run([sys.executable, "-B", "run_tests.py"], cwd=workspace / "src", shell=False,
                             capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(1, run.returncode, run.stdout + run.stderr)
        report = importlib.import_module("check_traceability").execution_report(
            workspace, QUOTA_DELIVERY, "src/reports/junit.xml")
        self.assertEqual(
            {"library/CTX-001/SR-001#sr-001-ac-01": "passed", "library/CTX-001/SR-001#sr-001-ac-02": "failed"},
            {row["delivery"]: row["outcome"] for row in report["execution"] if row["testId"]})
        self.assertEqual([("TEST_FAILED", "library/CTX-001/SR-001#sr-001-ac-02")],
                         [(finding["code"], finding["target"]) for finding in report["findings"]])
        self.assertEqual([], json.loads(self.helper("changes", "--workspace", str(workspace)).stdout)["changes"])

    def test_measurement_and_explanation_fixtures_start_with_only_their_intended_gap(self):
        # The measurement case must start fully covered, so that the reported week is the only news.
        # The explanation case must start with exactly the business criterion its prompt asks to plan for.
        added = "library/CTX-001/REQ-002#req-002-ac-01"
        trace = importlib.import_module("check_traceability").trace_report
        measured = trace(Path(self.prepare("verify-change", 4)["workspace"]), (*QUOTA_DELIVERY, added))
        self.assertEqual(("clean", ()), (measured.status, measured.findings))
        explained = trace(Path(self.prepare("specify-feature", 2)["workspace"]), (*QUOTA_DELIVERY, added))
        self.assertEqual([("UNCOVERED_ACCEPTANCE", added)],
                         [(finding.code, finding.target) for finding in explained.findings])

    def test_changes_name_scaffold_owned_files_and_keep_unusual_paths_readable(self):
        # Break caught: a changed scaffold-owned file went unnoticed, and a path with a space came back quoted.
        workspace = Path(self.prepare("verify-change", 1)["workspace"])
        with (workspace / "AGENTS.md").open("a", encoding="utf-8", newline="\n") as scaffold_owned:
            scaffold_owned.write("\nchanged by a trial\n")
        (workspace / "logs" / "note with space €.md").write_text("observed\n", encoding="utf-8", newline="\n")
        listed = json.loads(self.helper("changes", "--workspace", str(workspace)).stdout)
        self.assertEqual([{"status": " M", "path": "AGENTS.md"},
                          {"status": "??", "path": "logs/note with space €.md"}], listed["changes"])
        self.assertEqual(["AGENTS.md"], listed["locked_changed"])

    def test_tool_environment_is_copied_into_the_workspace_and_left_out_of_the_changes(self):
        # Break caught: the environment was a link that led out of the workspace, so agents told to stay
        # inside it would not run the checks; on a host without link rights the option failed outright.
        environment = self.parent / "tools"
        venv.EnvBuilder(with_pip=False).create(environment)
        result = self.helper("prepare", "--method", "verify-change", "--id", "1", "--into", str(self.parent),
                             "--name", "with-tools", "--tools-venv", str(environment))
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        copied = Path(json.loads(result.stdout)["workspace"]) / ".venv"
        self.assertEqual((False, True), (copied.is_symlink(), (copied / "pyvenv.cfg").is_file()))
        interpreter = copied / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        # The path holds non-ASCII characters; UTF-8 mode keeps the child from encoding it with a legacy code page.
        prefix = subprocess.run([str(interpreter), "-X", "utf8", "-c", "import sys; print(sys.prefix)"], shell=False,
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual((0, copied.resolve()), (prefix.returncode, Path(prefix.stdout.strip()).resolve()), prefix.stderr)
        listed = json.loads(self.helper("changes", "--workspace", str(copied.parent)).stdout)
        self.assertEqual([], listed["changes"])

    def test_summary_tells_current_unverified_and_stale_results_apart(self):
        # Break caught: a result recorded for another method text was summarized as the current state.
        evals, skills = self.parent / "evals", self.parent / "skills"
        graded = [{"text": "kept", "passed": True, "evidence": "seen"}, {"text": "missed", "passed": False, "evidence": "absent"}]
        for name, recorded_for, marker in (("alpha", "now", None), ("beta", "before", "now"), ("gamma", "before", None)):
            (skills / name).mkdir(parents=True)
            (skills / name / "SKILL.md").write_bytes(b"now\r\n")
            (evals / name).mkdir(parents=True)
            first = ["kept", "missed"] if name != "beta" else ["kept", "reworded since the runs"]
            cases = [{"id": 1, "name": "one", "assertions": first}, {"id": 2, "name": "two", "assertions": ["kept"]}]
            (evals / name / "evals.json").write_text(json.dumps({"skill_name": name, "evals": cases}), encoding="utf-8")
            digest = {"now": hashlib.sha256(b"now\n").hexdigest(), "before": hashlib.sha256(b"before\n").hexdigest()}
            document = {"skill_name": name, "iterations": [{
                "iteration": 1, "date": "2026-12-08", "skill_sha256": digest[recorded_for],
                "runs": [{"eval_id": 1, "run": number, "elapsed_seconds": seconds, "assertion_results": graded,
                          "summary": {"passed": 1, "failed": 1, "total": 2}} for number, seconds in ((1, 100), (2, 300))]}]}
            if marker:
                document["current"] = {"skill_sha256": digest[marker], "state": "unverified", "reason": "renamed"}
            (evals / name / "results.json").write_text(json.dumps(document), encoding="utf-8")
        (skills / "delta").mkdir()
        (skills / "delta" / "SKILL.md").write_bytes(b"now\n")
        (evals / "delta").mkdir()
        (evals / "delta" / "evals.json").write_text(json.dumps({"skill_name": "delta", "evals": cases}), encoding="utf-8")
        specification = importlib.util.spec_from_file_location("trial_helper", HELPER)
        module = importlib.util.module_from_spec(specification)
        specification.loader.exec_module(module)
        summary = module.summary(evals, skills)
        self.assertEqual({"alpha": "current", "beta": "unverified", "gamma": "stale", "delta": "not-run"},
                         {item["method"]: item["state"] for item in summary["methods"]})
        alpha = summary["methods"][0]["latest"]
        self.assertEqual((2, {"passed": 2, "failed": 2, "total": 4}, [2], [], 200),
                         (alpha["runs"], alpha["assertions"], alpha["cases_not_run"], alpha["cases_changed"],
                          alpha["median"]["elapsed_seconds"]))
        self.assertEqual([1], summary["methods"][1]["latest"]["cases_changed"])
        self.assertEqual([{"eval_id": 1, "run": 1, "text": "missed"}, {"eval_id": 1, "run": 2, "text": "missed"}], alpha["failed"])
        self.assertEqual({"current": 1, "unverified": 1, "stale": 1, "not-run": 1}, summary["states"])

    def test_unknown_case_and_a_workspace_inside_the_checkout_are_refused(self):
        unknown = self.helper("prepare", "--method", "verify-change", "--id", "999", "--into", str(self.parent))
        self.assertEqual(2, unknown.returncode, unknown.stdout + unknown.stderr)
        inside = self.helper("prepare", "--method", "verify-change", "--id", "1", "--into", str(EVALS))
        self.assertEqual(2, inside.returncode, inside.stdout + inside.stderr)
        self.assertFalse((EVALS / "trial").exists())
        self.assertEqual([], list(self.parent.iterdir()))


if __name__ == "__main__":
    unittest.main()
