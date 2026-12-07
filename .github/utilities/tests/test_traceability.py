"""ENH-08 / TRACE-01..09: full owner inventory, layered criteria and impact.

Each expectation uses independent source files/IDs and real Git or subprocesses.
No business VT is executed by these maintenance tests.
"""

from __future__ import annotations

import hashlib
import importlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from artifact_io import parse_artifact
from tests.helpers import (
    WORKTREE, criterion_block, directory_link, git, metadata, seed_git_repo, source_bytes,
    temporary_workspace, write_artifact, write_delivery_fixture, write_metadata,
)


DELIVERY = (
    "sample/CTX-001/REQ-001#req-001-ac-01", "sample/CTX-001/REQ-001#req-001-ac-02",
    "sample/CTX-001/SR-001#sr-001-ac-01", "sample/CTX-001/SR-001#sr-001-ac-02",
)
SCRIPT = WORKTREE / ".github" / "utilities" / "check_traceability.py"


class TraceFixture(unittest.TestCase):
    def setUp(self):
        temporary = temporary_workspace()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name)
        self.root = self.workspace / "поставка € inputs with spaces"
        self.root.mkdir()
        self.delivery = write_delivery_fixture(self.root)

    def tool(self):
        self.assertIsNotNone(importlib.util.find_spec("check_traceability"),
                             "Task7 traceability module is not implemented")
        return importlib.import_module("check_traceability")

    def report(self, delivery=DELIVERY):
        return self.tool().trace_report(self.root, delivery)

    def replace(self, relative, before, after):
        path = self.root / relative
        original = path.read_text(encoding="utf-8")
        self.assertIn(before, original)
        path.write_text(original.replace(before, after), encoding="utf-8", newline="\n")

    def cli(self, *arguments, root=None):
        self.assertTrue(SCRIPT.is_file(), "Task7 traceability CLI is not implemented")
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(SCRIPT),
             "--root", str(self.root if root is None else root), *arguments],
            cwd=self.workspace, shell=False, capture_output=True, text=True, encoding="utf-8",
        )

    def delivery_args(self):
        return [arg for target in DELIVERY for arg in ("--delivery", target)]

    def finding(self, report, code):
        found = [item for item in report.findings if item.code == code]
        self.assertTrue(found, (code, report))
        return found[0]


class TraceabilityTests(TraceFixture):
    def test_fixture_omission_keeps_all_four_owner_acceptances_and_other_files(self):
        original = source_bytes(self.root)
        self.assertEqual(DELIVERY, self.delivery)
        self.assertEqual(DELIVERY, write_delivery_fixture(self.root, True))
        after = source_bytes(self.root)
        self.assertEqual(["verification/VT-002.md"],
                         [name for name in original if original[name] != after[name]])
        self.assertEqual(DELIVERY[2:], parse_artifact(
            "software-requirements/SR-001.md", self.root).acceptance_ids)
        self.assertEqual(1, len(parse_artifact("verification/VT-002.md", self.root).targets))

    def test_all_four_have_independent_layered_coverage_without_us_or_execution(self):
        before, cwd = source_bytes(self.root), Path.cwd()
        report = self.report()
        self.assertEqual("clean", report.status)
        self.assertEqual((5, 5), (report.checked_count, report.attempted_count))
        self.assertEqual((), report.findings)
        self.assertEqual("working-tree", report.baseline.target)
        self.assertEqual(report, self.report())
        self.assertEqual(before, source_bytes(self.root))
        self.assertEqual(cwd, Path.cwd())
        self.assertNotIn("execution", report.to_dict())

    def test_omitted_software_reject_has_exact_owner_path_line_and_baseline(self):
        write_delivery_fixture(self.root, True)
        before = source_bytes(self.root)
        report = self.report()
        self.assertEqual("invalid", report.status)
        self.assertEqual([("UNCOVERED_ACCEPTANCE", DELIVERY[3])],
                         [(f.code, f.target) for f in report.findings])
        item = report.findings[0]
        self.assertEqual("sample/CTX-001/SR-001", item.owner)
        self.assertEqual(str(self.root / "software-requirements/SR-001.md"), item.path)
        lines = before["software-requirements/SR-001.md"].decode().splitlines()
        self.assertEqual(lines.index("### SR-001-AC-02: Rejected request has no side effects") + 1, item.line)
        source = next(f for f in report.baseline.files if f.path == "software-requirements/SR-001.md")
        self.assertEqual(hashlib.sha256(before[source.path]).hexdigest(), source.sha256)
        self.assertEqual(before, source_bytes(self.root))

    def test_dangling_target_outside_delivery_still_has_origin_location(self):
        write_metadata(self.root, metadata(id="VT-003", kind="verification-test", targets=[
            {"target": "other/CTX-002/REQ-999#req-999-ac-01", "criterionAnchor": "extra"}]),
            '# VT-003: Out of scope\n<a id="plan"></a>\n## Plan\n'
            '| Verification layer | Business acceptance |\n' +
            criterion_block("extra", "No new loan is created under the known preconditions.",
                            "Submit, then compare the business records.",
                            "Eligibility is already valid but concurrency is unknown."),
            "verification/VT-003.md")
        report = self.report()
        self.assertEqual("invalid", report.status)
        finding = self.finding(report, "DANGLING_TARGET")
        self.assertEqual("other/CTX-002/REQ-999#req-999-ac-01", finding.target)
        self.assertEqual("sample/CTX-001/VT-003", finding.owner)
        self.assertEqual(str(self.root / "verification/VT-003.md"), finding.path)
        self.assertEqual(8, finding.line)
        self.assertNotIn("UNCOVERED_ACCEPTANCE", [f.code for f in report.findings])

    def test_target_ordinary_anchor_is_not_owner_acceptance(self):
        self.replace("verification/VT-001.md", DELIVERY[0], "sample/CTX-001/DM-001#rule-001")
        report = self.report()
        self.finding(report, "TARGET_NOT_ACCEPTANCE")
        self.assertEqual([DELIVERY[0]], [f.target for f in report.findings if f.code == "UNCOVERED_ACCEPTANCE"])

    def test_same_short_id_other_scope_cannot_fill_omitted_owner(self):
        write_delivery_fixture(self.root, True)
        write_artifact(self.root, id="SR-001", scope="sample/CTX-002", kind="software-requirement",
                       acceptance_ids=("SR-001-AC-02",), relative_path="other/SR-001.md")
        self.replace("verification/VT-002.md", DELIVERY[2], "sample/CTX-002/SR-001#sr-001-ac-02")
        report = self.report()
        self.assertEqual(set(DELIVERY[2:]), {f.target for f in report.findings if f.code == "UNCOVERED_ACCEPTANCE"})
        self.assertNotIn("DUPLICATE_ARTIFACT_ID", [f.code for f in report.findings])

    def test_missing_criterion_anchor_keeps_parser_input_failure(self):
        self.replace("verification/VT-002.md", '<a id="no-write"></a>', "")
        report = self.report()
        self.assertEqual("input-error", report.status)
        self.finding(report, "MISSING_CRITERION_ANCHOR")
        self.assertNotIn("UNCOVERED_ACCEPTANCE", [f.code for f in report.findings])

    def test_anchor_heading_placeholders_and_generic_summary_are_not_criteria(self):
        path = self.root / "verification/VT-002.md"
        original = path.read_text(encoding="utf-8")
        start = original.index('<a id="no-write">')
        stop = original.index('<a id="runs">')
        for content in ("", "All tests passed.", "all pass", "<!-- meaningful-looking ignored text -->",
                        "```text\nExpected: reject; method: observe; precondition: valid.\n```",
                        "| Expected outcome and independent pass criterion for this target | TBD |\n"):
            with self.subTest(content=content):
                path.write_text(original[:start] + '<a id="no-write"></a>\n### Independent criterion\n'
                                + content + "\n" + original[stop:], encoding="utf-8")
                report = self.report()
                self.finding(report, "INSUFFICIENT_CRITERION")
                self.assertIn(DELIVERY[3], [f.target for f in report.findings if f.code == "UNCOVERED_ACCEPTANCE"])

    def test_declared_wrong_layer_is_not_inferred_from_vt_filename(self):
        self.replace("verification/VT-002.md", "| Verification layer | Software behavior |",
                     "| Verification layer | Business acceptance |")
        report = self.report()
        self.assertEqual(set(DELIVERY[2:]), {f.target for f in report.findings if f.code == "LAYER_MISMATCH"})

    def test_missing_unknown_or_ambiguous_plan_layer_is_explicit(self):
        path = self.root / "verification/VT-002.md"
        original = path.read_text(encoding="utf-8")
        for row in ("", "| Verification layer | unknown |",
                    "| Verification layer | Software behavior / Business acceptance |",
                    "| Verification layer | Software behavior |\n| Verification layer | Business acceptance |",
                    "```text\n| Verification layer | Software behavior |\n```"):
            with self.subTest(row=row):
                path.write_text(original.replace("| Verification layer | Software behavior |", row),
                                encoding="utf-8")
                report = self.report()
                self.finding(report, "UNKNOWN_VALIDATION_LAYER")
                self.assertEqual(set(DELIVERY[2:]), {f.target for f in report.findings if f.code == "UNCOVERED_ACCEPTANCE"})

    def test_layer_declaration_in_runs_cannot_replace_missing_plan(self):
        self.replace("verification/VT-002.md", "| Verification layer | Software behavior |", "")
        self.replace("verification/VT-002.md", "## Actual runs",
                     "## Actual runs\n| Verification layer | Software behavior |")
        self.finding(self.report(), "UNKNOWN_VALIDATION_LAYER")

    def test_two_targets_cannot_share_one_criterion(self):
        self.replace("verification/VT-002.md", "criterionAnchor: no-write", "criterionAnchor: record")
        report = self.report()
        self.finding(report, "SHARED_CRITERION")
        self.assertEqual(set(DELIVERY[2:]), {f.target for f in report.findings if f.code == "UNCOVERED_ACCEPTANCE"})

    def test_business_vt_cannot_cover_software_acceptance(self):
        self.replace("verification/VT-001.md", DELIVERY[0], DELIVERY[2])
        self.finding(self.report(), "LAYER_MISMATCH")

    def test_mentions_code_and_comments_do_not_become_acceptance_inventory(self):
        path = self.root / "stakeholder-requirements/REQ-001.md"
        with path.open("a", encoding="utf-8") as stream:
            stream.write('\nMention REQ-001-AC-99 and SR-001-AC-03.\n'
                         '<!-- <a id="req-001-ac-03"></a>\n### REQ-001-AC-03: comment -->\n'
                         '```md\n<a id="req-001-ac-04"></a>\n### REQ-001-AC-04: code\n```\n')
        self.assertEqual("clean", self.report().status)

    def test_bad_formal_inventory_cannot_be_reclassified_as_coverage(self):
        write_artifact(self.root, relative_path="duplicate/REQ-001.md")
        report = self.report()
        self.assertEqual("input-error", report.status)
        self.finding(report, "DUPLICATE_ARTIFACT_ID")
        self.assertNotIn("UNCOVERED_ACCEPTANCE", [f.code for f in report.findings])

    def test_unreadable_primary_injected_io_error_is_not_empty_success(self):
        # Explicit I/O failure injection only; all source parsing remains real.
        read = Path.read_bytes
        denied = self.root / "software-requirements/SR-001.md"
        def read_or_deny(path):
            if path == denied:
                raise PermissionError("Injected unavailable primary input")
            return read(path)
        self.tool()
        with patch.object(Path, "read_bytes", read_or_deny):
            report = self.report()
        self.assertEqual("input-error", report.status)
        self.finding(report, "FILE_READ_ERROR")

    def test_bad_root_preserves_input_error(self):
        report = self.tool().trace_report(self.root / "absent", DELIVERY)
        self.assertEqual("input-error", report.status)
        self.finding(report, "INVALID_ROOT")

    def test_malformed_duplicate_unknown_and_empty_delivery_are_input_errors(self):
        for delivery, code in (
            ("not-a-list", "INVALID_DELIVERY"), ([], "EMPTY_DELIVERY"),
            ([DELIVERY[0], DELIVERY[0]], "DUPLICATE_DELIVERY_ID"),
            (["SR-001-AC-01"], "INVALID_DELIVERY_ID"), ([None], "INVALID_DELIVERY_ID"),
            (["sample/CTX-001/SR-999#sr-999-ac-01"], "UNKNOWN_DELIVERY_ID"),
            (["sample/CTX-001/DM-001#rule-001"], "UNKNOWN_DELIVERY_ID"),
        ):
            with self.subTest(delivery=delivery):
                report = self.report(delivery)
                self.assertEqual("input-error", report.status)
                self.finding(report, code)
                self.assertNotIn("UNCOVERED_ACCEPTANCE", [f.code for f in report.findings])

    def test_duplicate_unknown_selection_is_not_silently_shrunk(self):
        unknown = "sample/CTX-001/SR-999#sr-999-ac-01"
        report = self.report([DELIVERY[0], unknown, unknown])
        self.assertEqual("input-error", report.status)
        self.finding(report, "UNKNOWN_DELIVERY_ID")
        self.finding(report, "DUPLICATE_DELIVERY_ID")

    def test_explicit_design_and_maintenance_layers_use_actual_owner_kinds(self):
        for owner, kind, layer, item in (
                ("ABB-001", "architecture-building-block", "Applicable design verification", "VC"),
                ("UXS-001", "ux-specification", "Applicable design verification", "AC"),
                ("TASK-001", "development-log", "Standalone maintenance or document check", "VC")):
            with self.subTest(owner=owner):
                write_artifact(self.root, id=owner, kind=kind, acceptance_ids=(f"{owner}-{item}-01",))
                target = f"sample/CTX-001/{owner}#{owner.lower()}-{item.lower()}-01"
                write_metadata(self.root, metadata(id="VT-003", kind="verification-test",
                               targets=[{"target": target, "criterionAnchor": "inspect"}]),
                               f'# VT-003: Constraint check\n<a id="plan"></a>\n## Plan\n'
                               f'| Verification layer | {layer} |\n'
                               + criterion_block("inspect", "The actual change stays within the boundary "
                                                 "stated in the source.",
                                                 "Compare the source and the maintenance scope item by item.",
                                                 "Do not run the application or change unrelated owner files."),
                               "verification/VT-003.md")
                self.assertEqual("clean", self.report([*DELIVERY, target]).status)

    def test_ux_specification_acceptance_is_design_layer_and_uncovered_without_a_vt(self):
        target = "sample/CTX-001/UXS-001#uxs-001-ac-01"
        write_artifact(self.root, id="UXS-001", kind="ux-specification",
                       upstream=[DELIVERY[0]], acceptance_ids=("UXS-001-AC-01",),
                       relative_path="ux-design/UXS-001.md")
        uncovered = self.finding(self.report([*DELIVERY, target]), "UNCOVERED_ACCEPTANCE")
        self.assertEqual(target, uncovered.target)
        self.assertTrue(uncovered.path.endswith("UXS-001.md"))
        write_metadata(self.root, metadata(id="VT-003", kind="verification-test",
                       targets=[{"target": target, "criterionAnchor": "empty-state"}]),
                       '# VT-003: Design check\n<a id="plan"></a>\n## Plan\n'
                       '| Verification layer | Software behavior |\n'
                       + criterion_block("empty-state", "The empty worklist screen names the next action "
                                         "stated in the specification.",
                                         "Open the recorded design version and read the empty-state frame.",
                                         "Do not judge the implemented application from the design file."),
                       "verification/VT-003.md")
        mismatch = self.finding(self.report([*DELIVERY, target]), "LAYER_MISMATCH")
        self.assertEqual(target, mismatch.target)

    def test_cli_real_exits_and_explicit_report_never_overwrite_inputs(self):
        before = source_bytes(self.root)
        clean = self.cli(*self.delivery_args())
        self.assertEqual(0, clean.returncode, clean.stdout + clean.stderr)
        self.assertEqual("clean", json.loads(clean.stdout)["status"])
        self.assertEqual(before, source_bytes(self.root))
        write_delivery_fixture(self.root, True)
        invalid = self.cli(*self.delivery_args())
        self.assertEqual(1, invalid.returncode, invalid.stdout + invalid.stderr)
        bad = self.cli("--delivery", "SR-001")
        self.assertEqual(2, bad.returncode, bad.stdout + bad.stderr)
        usage = self.cli()
        self.assertEqual(2, usage.returncode)
        output = self.workspace / "trace-report.json"
        written = self.cli(*self.delivery_args(), "--report", str(output))
        self.assertEqual(1, written.returncode)
        saved = output.read_bytes()
        conflict = self.cli(*self.delivery_args(), "--report", str(output))
        self.assertEqual(2, conflict.returncode)
        self.assertEqual(saved, output.read_bytes())
        before = source_bytes(self.root)
        source_conflict = self.cli(*self.delivery_args(), "--report",
                                   str(self.root / "software-requirements/SR-001.md"))
        self.assertEqual(2, source_conflict.returncode)
        self.assertEqual(before, source_bytes(self.root))


class ImpactTests(TraceFixture):

    def setUp(self):
        super().setUp()
        seed_git_repo(self.root)
        write_metadata(self.root, metadata(id="TASK-001", kind="development-log",
                       upstream=["sample/CTX-001/SR-001"]),
                       "# TASK-001: Maintain delivery\n\n"
                       "The task depends on the software requirement; no application was run.\n",
                       "tasks/TASK-001.md")
        git(self.root, "add", "--", ".")
        git(self.root, "commit", "--quiet", "-m", "Independent rule and delivery baseline")
        self.base = git(self.root, "rev-parse", "HEAD")

    def impact(self, base=None, tasks=("sample/CTX-001/TASK-001",)):
        return self.tool().impact_report(self.root, self.base if base is None else base, tasks)

    def change_rule(self):
        self.replace("domain-model/DM-001.md", "Allowance limit: 2", "Allowance limit: 3")

    def test_rule_only_change_reaches_requirements_tests_and_supplied_task(self):
        before = (self.root / "domain-model/DM-001.md").read_bytes()
        self.change_rule()
        sources = source_bytes(self.root)
        report = self.impact()
        self.assertEqual("clean", report["status"])
        self.assertEqual(["sample/CTX-001/" + key for key in ("REQ-001", "SR-001", "TASK-001", "VT-001", "VT-002")],
                         [item["key"] for item in report["candidates"]])
        change = report["changed_sources"][0]
        self.assertEqual("domain-model/DM-001.md", change["path"])
        self.assertEqual(hashlib.sha256(before).hexdigest(), change["before_sha256"])
        self.assertNotEqual(change["before_sha256"], change["after_sha256"])
        req = report["candidates"][0]
        self.assertEqual("sample/CTX-001/DM-001#rule-001", req["reasons"][0]["reference"])
        self.assertEqual("upstream", req["reasons"][0]["relation"])
        self.assertEqual("stakeholder-requirements/REQ-001.md", req["after"]["path"])
        self.assertTrue(all(item["before"] and item["after"] and item["reasons"] for item in report["candidates"]))
        self.assertEqual(report, self.impact())
        self.assertEqual(sources, source_bytes(self.root))

    def test_requirement_change_reaches_ux_specification_and_its_dependents(self):
        write_artifact(self.root, id="UXS-001", kind="ux-specification",
                       upstream=[DELIVERY[0]], acceptance_ids=("UXS-001-AC-01",),
                       relative_path="ux-design/UXS-001.md")
        write_artifact(self.root, id="SR-002", kind="software-requirement",
                       upstream=["sample/CTX-001/UXS-001#uxs-001-ac-01"],
                       acceptance_ids=("SR-002-AC-01",),
                       relative_path="software-requirements/SR-002.md")
        git(self.root, "add", "--", ".")
        git(self.root, "commit", "--quiet", "-m", "Design specification baseline")
        base = git(self.root, "rev-parse", "HEAD")
        self.replace("stakeholder-requirements/REQ-001.md",
                     "A valid member can complete a loan", "A valid member can renew a loan")
        report = self.impact(base)
        candidates = {item["key"]: item for item in report["candidates"]}
        self.assertIn("sample/CTX-001/UXS-001", candidates)
        self.assertIn("sample/CTX-001/SR-002", candidates)
        self.assertEqual(DELIVERY[0], candidates["sample/CTX-001/UXS-001"]["reasons"][0]["reference"])
        self.assertEqual("sample/CTX-001/UXS-001#uxs-001-ac-01",
                         candidates["sample/CTX-001/SR-002"]["reasons"][0]["reference"])

    def test_deleted_source_and_removed_dependency_do_not_erase_old_chain(self):
        (self.root / "domain-model/DM-001.md").unlink()
        self.replace("stakeholder-requirements/REQ-001.md",
                     "upstream:\n- sample/CTX-001/DM-001#rule-001", "upstream: []")
        report = self.impact()
        self.assertIn("sample/CTX-001/TASK-001", [item["key"] for item in report["candidates"]])
        self.assertTrue(any(item["status"] == "deleted" for item in report["changed_sources"]))
        sr = next(item for item in report["candidates"] if item["key"].endswith("/SR-001"))
        self.assertTrue(sr["reasons"])

    def test_cycle_terminates_with_unique_candidates_and_real_reasons(self):
        self.replace("stakeholder-requirements/REQ-001.md",
                     "upstream:\n", "upstream:\n- sample/CTX-001/SR-001\n")
        self.change_rule()
        report = self.impact()
        keys = [item["key"] for item in report["candidates"]]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertIn("sample/CTX-001/VT-002", keys)

    def test_no_changes_is_empty_candidates_not_semantic_approval(self):
        report = self.impact()
        self.assertEqual([], report["candidates"])
        self.assertEqual([], report["changed_sources"])
        self.assertNotIn("approved", report)
        self.assertEqual(self.base, report["baseline"]["base_sha"])

    def test_invalid_exact_base_and_task_selection_fail_explicitly(self):
        for base in ("HEAD", self.base[:8], "0" * 40, git(self.root, "rev-parse", f"{self.base}:README.md")):
            with self.subTest(base=base):
                report = self.impact(base)
                self.assertEqual("input-error", report["status"])
                self.assertIn(report["findings"][0]["code"], ("INVALID_BASE", "BASE_UNAVAILABLE"))
        for tasks in (["TASK-001"], ["sample/CTX-001/TASK-999"], ["sample/CTX-001/TASK-001"] * 2):
            with self.subTest(tasks=tasks):
                self.assertEqual("input-error", self.impact(tasks=tasks)["status"])

    def test_impact_cli_reads_exact_git_and_does_not_write_sources(self):
        self.change_rule()
        before = source_bytes(self.root)
        result = self.cli("--base", self.base, "--task", "sample/CTX-001/TASK-001")
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual(5, len(json.loads(result.stdout)["candidates"]))
        self.assertEqual(before, source_bytes(self.root))
        bad = self.cli("--base", "HEAD")
        self.assertEqual(2, bad.returncode)

    def test_fix1_i5_public_api_rejects_none_without_fixture_base_fallback(self):
        self.change_rule()
        before = source_bytes(self.root)
        # Call the production boundary directly: self.impact(None) substitutes self.base.
        report = self.tool().impact_report(self.root, None, ["sample/CTX-001/TASK-001"])
        self.assertEqual("input-error", report["status"])
        self.assertIn("INVALID_BASE", [finding["code"] for finding in report["findings"]])
        self.assertIsNone(report["baseline"])
        self.assertEqual([], report["candidates"])
        self.assertEqual(before, source_bytes(self.root))


class CriterionIsolationTests(TraceFixture):
    def test_fix1_i4_next_criterion_cannot_fill_an_empty_previous_criterion(self):
        path = self.root / "verification/VT-002.md"
        text = path.read_text(encoding="utf-8")
        start, end = text.index('<a id="record">'), text.index('<a id="no-write">')
        path.write_text(text[:start] + '<a id="record"></a>\n### Independent criterion\n\n' + text[end:],
                        encoding="utf-8")
        report = self.report()
        self.assertEqual("invalid", report.status)
        self.assertEqual([DELIVERY[2]], [f.target for f in report.findings if f.code == "UNCOVERED_ACCEPTANCE"])
        self.finding(report, "INSUFFICIENT_CRITERION")


def junit_case(name, child="", classname="tests.test_loans"):
    """One literal JUnit testcase; this builds report input, never an expectation."""
    owner = "" if classname is None else f'classname="{classname}" '
    return f'<testcase {owner}name="{name}" time="0.001">{child}</testcase>'


def junit_suite(*cases):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<testsuites>\n'
            f'<testsuite name="pytest" tests="{len(cases)}">\n' + "\n".join(cases)
            + "\n</testsuite>\n</testsuites>\n")


class ExecutionReportTests(TraceFixture):
    """README #test-report: one existing JUnit XML file is read per target; no test is run here."""

    NEW_KEYS = ("test_report", "execution", "execution_summary")
    NONE = {"passed": 0, "failed": 0, "skipped": 0}
    ONE_PASS = {"passed": 1, "failed": 0, "skipped": 0}
    VT_002 = "sample/CTX-001/VT-002"

    def bind(self, plan, anchor, test_id):
        self.replace(f"verification/{plan}.md", f"  criterionAnchor: {anchor}\n",
                     f"  criterionAnchor: {anchor}\n  testId: {json.dumps(test_id, ensure_ascii=False)}\n")

    def bind_software(self):
        self.bind("VT-002", "record", "test_record")
        self.bind("VT-002", "no-write", "test_no_write")

    def junit(self, text, name="отчёт € junit results.xml"):
        path = self.workspace / name
        path.write_bytes(text.encode("utf-8"))
        return path

    def target_line(self, plan, reference):
        lines = (self.root / f"verification/{plan}.md").read_text(encoding="utf-8").splitlines()
        return lines.index(f"- target: {reference}") + 1

    def execution(self, test_report, delivery=DELIVERY, root=None):
        return self.tool().execution_report(self.root if root is None else root, delivery, test_report)

    def run_report(self, test_report, *arguments):
        result = self.cli(*self.delivery_args(), "--test-report", str(test_report), *arguments)
        return result, json.loads(result.stdout)

    def row(self, payload, reference):
        found = [item for item in payload["execution"] if item["delivery"] == reference]
        self.assertEqual(1, len(found), payload["execution"])
        return found[0]

    def codes(self, payload):
        return [item["code"] for item in payload["findings"]]

    def assert_rejected(self, payload, path, reason, line=1):
        self.assertEqual("input-error", payload["status"])
        self.assertEqual(["INVALID_TEST_REPORT"], self.codes(payload))
        finding = payload["findings"][0]
        self.assertEqual((str(path), line, None, None),
                         (finding["path"], finding["line"], finding["owner"], finding["target"]))
        self.assertIn(reason, finding["message"])
        self.assertEqual((None, [], {}), tuple(payload[key] for key in self.NEW_KEYS))

    def test_all_bound_tests_pass_and_an_unbound_target_is_listed_without_a_finding(self):
        self.bind("VT-001", "reject", "test_reject")
        self.bind_software()
        report = self.junit(junit_suite(
            junit_case("test_reject"), junit_case("test_record"), junit_case("test_no_write"),
            junit_case("test_unrelated_to_this_delivery")))
        before = source_bytes(self.root)
        result, payload = self.run_report(report)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual("clean", payload["status"])
        self.assertEqual([], payload["findings"])
        self.assertEqual((5, 5), (payload["checked_count"], payload["attempted_count"]))
        self.assertEqual("working-tree", payload["baseline"]["target"])
        self.assertEqual(list(DELIVERY), payload["delivery_ids"])
        business, software = "sample/CTX-001/VT-001", self.VT_002
        self.assertEqual([
            {"delivery": DELIVERY[0], "source": business, "path": "verification/VT-001.md", "line": 8,
             "criterionAnchor": "allow", "testId": None, "outcome": "unbound", "matched": self.NONE},
            {"delivery": DELIVERY[1], "source": business, "path": "verification/VT-001.md", "line": 10,
             "criterionAnchor": "reject", "testId": "test_reject", "outcome": "passed", "matched": self.ONE_PASS},
            {"delivery": DELIVERY[2], "source": software, "path": "verification/VT-002.md", "line": 8,
             "criterionAnchor": "record", "testId": "test_record", "outcome": "passed", "matched": self.ONE_PASS},
            {"delivery": DELIVERY[3], "source": software, "path": "verification/VT-002.md", "line": 11,
             "criterionAnchor": "no-write", "testId": "test_no_write", "outcome": "passed",
             "matched": self.ONE_PASS},
        ], payload["execution"])
        self.assertEqual({"passed": 3, "failed": 0, "skipped": 0, "not-found": 0, "unbound": 1, "uncovered": 0},
                         payload["execution_summary"])
        self.assertEqual(4, payload["test_report"]["testcases"])
        self.assertEqual(before, source_bytes(self.root))

    def test_failure_and_error_children_fail_the_target_at_its_exact_declaration(self):
        self.bind_software()
        self.assertEqual(11, self.target_line("VT-002", DELIVERY[3]))
        before = source_bytes(self.root)
        for child in ('<failure message="records differ">assert 3 == 2</failure>',
                      '<error message="fixture setup failed">RuntimeError</error>'):
            with self.subTest(child=child):
                report = self.junit(junit_suite(junit_case("test_record"), junit_case("test_no_write", child)))
                result, payload = self.run_report(report)
                self.assertEqual(1, result.returncode, result.stdout + result.stderr)
                self.assertEqual("invalid", payload["status"])
                self.assertEqual(["TEST_FAILED"], self.codes(payload))
                finding = payload["findings"][0]
                self.assertEqual(
                    (str(self.root / "verification/VT-002.md"), 11, self.VT_002, DELIVERY[3]),
                    (finding["path"], finding["line"], finding["owner"], finding["target"]))
                self.assertIn("'test_no_write'", finding["message"])
                self.assertIn("passed=0, failed=1, skipped=0", finding["message"])
                failed = self.row(payload, DELIVERY[3])
                self.assertEqual(("failed", {"passed": 0, "failed": 1, "skipped": 0}, 11),
                                 (failed["outcome"], failed["matched"], failed["line"]))
                self.assertEqual("passed", self.row(payload, DELIVERY[2])["outcome"])
                self.assertEqual(
                    {"passed": 1, "failed": 1, "skipped": 0, "not-found": 0, "unbound": 2, "uncovered": 0},
                    payload["execution_summary"])
                self.assertEqual(before, source_bytes(self.root))

    def test_only_direct_children_classify_a_testcase_and_failure_outranks_skipped(self):
        self.bind_software()
        # Neither a status attribute nor a nested element classifies; only direct children do.
        report = self.junit(junit_suite(
            '<testcase classname="tests.test_loans" name="test_record" status="notrun" result="skipped">'
            "<system-out><failure/><error/><skipped/></system-out></testcase>",
            junit_case("test_no_write", '<skipped message="later"/><failure message="records differ"/>')))
        payload = self.execution(report)
        self.assertEqual(("passed", self.ONE_PASS),
                         tuple(self.row(payload, DELIVERY[2])[key] for key in ("outcome", "matched")))
        self.assertEqual(("failed", {"passed": 0, "failed": 1, "skipped": 0}),
                         tuple(self.row(payload, DELIVERY[3])[key] for key in ("outcome", "matched")))
        self.assertEqual((2, 1, 1, 0), tuple(payload["test_report"][key]
                                             for key in ("testcases", "passed", "failed", "skipped")))

    def test_bound_test_absent_from_the_report_is_reported_not_assumed_passed(self):
        self.bind_software()
        before = source_bytes(self.root)
        report = self.junit(junit_suite(junit_case("test_record"), junit_case("test_other_behavior")))
        result, payload = self.run_report(report)
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual("invalid", payload["status"])
        self.assertEqual(["TEST_NOT_IN_REPORT"], self.codes(payload))
        finding = payload["findings"][0]
        self.assertEqual((str(self.root / "verification/VT-002.md"), 11, self.VT_002, DELIVERY[3]),
                         (finding["path"], finding["line"], finding["owner"], finding["target"]))
        self.assertIn("'test_no_write'", finding["message"])
        self.assertIn("passed=0, failed=0, skipped=0", finding["message"])
        missing = self.row(payload, DELIVERY[3])
        self.assertEqual(("not-found", self.NONE), (missing["outcome"], missing["matched"]))
        self.assertEqual({"passed": 1, "failed": 0, "skipped": 0, "not-found": 1, "unbound": 2, "uncovered": 0},
                         payload["execution_summary"])
        self.assertEqual(before, source_bytes(self.root))

    def test_skipped_test_is_a_finding_but_a_skipped_parameter_beside_a_pass_is_only_counted(self):
        self.bind_software()
        report = self.junit(junit_suite(
            junit_case("test_record[at-limit]"),
            junit_case("test_record[legacy-store]", '<skipped message="legacy store is not installed"/>'),
            junit_case("test_no_write", '<skipped type="pytest.skip" message="needs a database"/>')))
        result, payload = self.run_report(report)
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["TEST_SKIPPED"], self.codes(payload))
        finding = payload["findings"][0]
        self.assertEqual((str(self.root / "verification/VT-002.md"), 11, self.VT_002, DELIVERY[3]),
                         (finding["path"], finding["line"], finding["owner"], finding["target"]))
        self.assertIn("'test_no_write'", finding["message"])
        self.assertIn("passed=0, failed=0, skipped=1", finding["message"])
        parametrized, skipped = self.row(payload, DELIVERY[2]), self.row(payload, DELIVERY[3])
        self.assertEqual(("passed", {"passed": 1, "failed": 0, "skipped": 1}),
                         (parametrized["outcome"], parametrized["matched"]))
        self.assertEqual(("skipped", {"passed": 0, "failed": 0, "skipped": 1}),
                         (skipped["outcome"], skipped["matched"]))
        self.assertEqual({"passed": 1, "failed": 0, "skipped": 1, "not-found": 0, "unbound": 2, "uncovered": 0},
                         payload["execution_summary"])
        self.assertEqual((3, 1, 0, 2), tuple(payload["test_report"][key]
                                             for key in ("testcases", "passed", "failed", "skipped")))

    def test_one_failing_parameter_fails_the_parametrized_test(self):
        self.bind_software()
        report = self.junit(junit_suite(
            junit_case("test_record"), junit_case("test_no_write[over-by-one]"),
            junit_case("test_no_write[over-by-many]", '<failure message="one record was added"/>'),
            junit_case("test_no_write[at-zero-allowance]")))
        result, payload = self.run_report(report)
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(["TEST_FAILED"], self.codes(payload))
        self.assertIn("passed=2, failed=1, skipped=0", payload["findings"][0]["message"])
        failed = self.row(payload, DELIVERY[3])
        self.assertEqual(("failed", {"passed": 2, "failed": 1, "skipped": 0}),
                         (failed["outcome"], failed["matched"]))

    def test_test_id_matches_only_exact_names_of_a_testcase(self):
        python, java = "tests.test_loans", "com.example.LoanTest"
        anchor = bound = "  criterionAnchor: no-write\n"
        for test_id, classname, name, outcome in (
            ("test_no_write", python, "test_no_write", "passed"),
            ("tests.test_loans.test_no_write", python, "test_no_write", "passed"),
            ("tests.test_loans::test_no_write", python, "test_no_write", "passed"),
            ("testNoWrite", java, "testNoWrite()", "passed"),
            ("testNoWrite()", java, "testNoWrite()", "passed"),
            ("com.example.LoanTest.testNoWrite", java, "testNoWrite()", "passed"),
            ("com.example.LoanTest::testNoWrite", java, "testNoWrite()", "passed"),
            ("com.example.LoanTest.testNoWrite()", java, "testNoWrite()", "passed"),
            ("test_no_write", None, "test_no_write[over-limit]", "passed"),
            ("test_no_write[over-limit]", python, "test_no_write[over-limit]", "passed"),
            ("tests.test_loans::test_no_write", python, "test_no_write[over-limit]", "passed"),
            ("test_no_write", python, "test_no_write[items[0]-over]", "passed"),
            ("testNoWrite()", java, "testNoWrite()[2]", "passed"),
            # Not the same test: a substring, another letter case, or an unlisted form never matches.
            ("test_no_write", python, "test_no_write_twice", "not-found"),
            ("test_no_write", python, "no_write", "not-found"),
            ("test_no_write", python, "Test_No_Write", "not-found"),
            ("test_no_write", python, "test_no_write ", "not-found"),
            ("test_no_write", python, "test_no_write[over] again", "not-found"),
            ("Tests.Test_Loans.test_no_write", python, "test_no_write", "not-found"),
            ("test_loans.test_no_write", python, "test_no_write", "not-found"),
            ("tests.test_loans/test_no_write", python, "test_no_write", "not-found"),
            ("tests/test_loans.py::test_no_write", python, "test_no_write", "not-found"),
            ("tests.test_loans.test_no_write", "", "test_no_write", "not-found"),
            ("tests.test_loans.test_no_write", None, "test_no_write", "not-found"),
            (".test_no_write", "", "test_no_write", "not-found"),
            ("::test_no_write", "", "test_no_write", "not-found"),
            ("testNoWrite", java, "testNoWrite()[2]", "not-found"),
            ("testNoWrite", java, "testNoWrite(int)", "not-found"),
        ):
            with self.subTest(test_id=test_id, classname=classname, name=name):
                rebound = anchor + f"  testId: {json.dumps(test_id)}\n"
                self.replace("verification/VT-002.md", bound, rebound)
                bound = rebound
                report = self.junit(junit_suite(junit_case(name, classname=classname)))
                payload = self.execution(report)
                target = self.row(payload, DELIVERY[3])
                self.assertEqual(test_id, target["testId"])
                self.assertEqual(outcome, target["outcome"])
                self.assertEqual(self.ONE_PASS if outcome == "passed" else self.NONE, target["matched"])
                self.assertEqual([] if outcome == "passed" else ["TEST_NOT_IN_REPORT"], self.codes(payload))

    def test_bare_name_matches_every_class_and_a_qualified_name_selects_one(self):
        self.bind("VT-002", "record", "test_no_write")
        self.bind("VT-002", "no-write", "tests.test_loans.test_no_write")
        report = self.junit(junit_suite(
            junit_case("test_no_write"),
            junit_case("test_no_write", '<failure message="another module"/>', classname="tests.test_returns")))
        payload = self.execution(report)
        bare, qualified = self.row(payload, DELIVERY[2]), self.row(payload, DELIVERY[3])
        self.assertEqual(("failed", {"passed": 1, "failed": 1, "skipped": 0}), (bare["outcome"], bare["matched"]))
        self.assertEqual(("passed", self.ONE_PASS), (qualified["outcome"], qualified["matched"]))
        self.assertEqual([("TEST_FAILED", DELIVERY[2])],
                         [(item["code"], item["target"]) for item in payload["findings"]])

    def test_nested_suites_and_a_single_suite_root_are_read_at_any_depth(self):
        self.bind_software()
        for label, text, count in (
            ("nested", '<?xml version="1.0" encoding="utf-8"?>\n<testsuites name="all">\n'
             '<testsuite name="loans">\n<testsuite name="loans.write">\n'
             + junit_case("test_no_write") + "\n</testsuite>\n</testsuite>\n"
             '<testsuite name="other">\n' + junit_case("test_record") + "\n</testsuite>\n</testsuites>\n", 2),
            ("single", '<testsuite name="loans">\n<testsuite name="inner">\n<testsuite name="innermost">\n'
             + junit_case("test_record") + "\n" + junit_case("test_no_write")
             + "\n</testsuite>\n</testsuite>\n" + junit_case("test_extra") + "\n</testsuite>\n", 3),
        ):
            with self.subTest(root=label):
                result, payload = self.run_report(self.junit(text))
                self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                self.assertEqual("clean", payload["status"])
                self.assertEqual((count, count), (payload["test_report"]["testcases"],
                                                  payload["test_report"]["passed"]))
                self.assertEqual(["passed", "passed"], [self.row(payload, reference)["outcome"]
                                                        for reference in DELIVERY[2:]])

    def test_unusable_test_reports_are_one_input_error_and_change_nothing(self):
        self.bind("VT-002", "no-write", "test_no_write")
        before = source_bytes(self.root)
        directory = self.workspace / "каталог € reports"
        directory.mkdir()
        malformed = ('<?xml version="1.0" encoding="utf-8"?>\n<testsuite name="broken">\n'
                     '<testcase classname="tests.test_loans" name="test_no_write">\n</testsuite>\n')
        self.assertEqual(4, malformed.splitlines().index("</testsuite>") + 1)
        files = (
            ("malformed", malformed, "Malformed XML", 4),
            ("doctype", '<?xml version="1.0" encoding="utf-8"?>\n'
             '<!DOCTYPE testsuite [<!ENTITY bound "test_no_write">]>\n'
             '<testsuite name="s"><testcase name="&bound;"/></testsuite>\n', "DOCTYPE/ENTITY", 1),
            ("lowercase doctype", '<?xml version="1.0" encoding="utf-8"?>\n<testsuite name="s">\n'
             '<!doctype testsuite>\n' + junit_case("test_no_write") + "\n</testsuite>\n", "DOCTYPE/ENTITY", 1),
            ("entity", '<testsuite name="s"><!-- <!ENTITY bound "x"> -->'
             + junit_case("test_no_write") + "</testsuite>\n", "DOCTYPE/ENTITY", 1),
            ("wrong root", "<testrun>" + junit_case("test_no_write") + "</testrun>\n", "Root element", 1),
            ("no testcase", '<testsuites><testsuite name="empty" tests="0"/></testsuites>\n', "No testcase", 1),
            ("nameless", '<testsuite name="s">' + junit_case("test_no_write")
             + '<testcase classname="tests.test_loans"/></testsuite>\n', "name attribute", 1),
            ("empty name", '<testsuite name="s"><testcase classname="tests.test_loans" name=""/></testsuite>\n',
             "name attribute", 1),
        )
        for label, text, reason, line in files:
            with self.subTest(report=label):
                report = self.junit(text, name=f"отчёт € {label}.xml")
                saved = report.read_bytes()
                result, payload = self.run_report(report)
                self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                self.assert_rejected(payload, report, reason, line)
                self.assertEqual(saved, report.read_bytes())
                self.assertEqual(before, source_bytes(self.root))
        for label, value, reason in (
            ("missing", str(self.workspace / "нет такого отчёта.xml"), "does not exist"),
            ("directory", str(directory), "not a regular file"),
            ("url", "https://example.invalid/reports/junit.xml", "network/URL"),
            ("file url", "file://localhost/junit.xml", "network/URL"),
            ("unc", "//server/share/junit.xml", "network/URL"),
            ("backslash unc", "\\\\server\\share\\junit.xml", "network/URL"),
        ):
            with self.subTest(report=label):
                result, payload = self.run_report(value)
                self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                self.assert_rejected(payload, value, reason)
                self.assertEqual(before, source_bytes(self.root))
        self.assertEqual([], list(directory.iterdir()))
        self.assertFalse((self.workspace / "нет такого отчёта.xml").exists())

    def test_api_rejects_non_paths_encodings_hidden_declarations_and_oversized_reports(self):
        self.bind("VT-002", "no-write", "test_no_write")
        before = source_bytes(self.root)
        for value in (None, 7, b"junit.xml", "", "   "):
            with self.subTest(value=value):
                self.assert_rejected(self.execution(value), value, "path is required")
        # A drive-relative path exists only on Windows; elsewhere the same text is a file name under the root.
        location, reason = (("C:relative.xml", "ambiguous") if os.name == "nt"
                            else (self.root / "C:relative.xml", "does not exist"))
        self.assert_rejected(self.execution("C:relative.xml"), location, reason)
        unresolvable = self.execution("junit\x00.xml")
        self.assertEqual(("input-error", ["INVALID_TEST_REPORT"]),
                         (unresolvable["status"], self.codes(unresolvable)))
        self.assertEqual((None, [], {}), tuple(unresolvable[key] for key in self.NEW_KEYS))
        declared = ('<?xml version="1.0" encoding="utf-16"?>\n'
                    '<!DOCTYPE testsuite [<!ENTITY bound "test_no_write">]>\n'
                    '<testsuite name="s"><testcase name="&bound;"/></testsuite>\n')
        for label, raw, reason in (
            ("utf-16 declaration", declared.encode("utf-16"), "DOCTYPE/ENTITY"),
            ("utf-16 without a byte order mark", declared.encode("utf-16-le"), "DOCTYPE/ENTITY"),
            ("unknown encoding", b'<?xml version="1.0" encoding="no-such-encoding"?>\n'
             b'<testsuite><testcase name="test_no_write"/></testsuite>\n', "encoding"),
            ("multi-byte encoding", b'<?xml version="1.0" encoding="shift_jis"?>\n'
             b'<testsuite><testcase name="test_no_write"/></testsuite>\n', "encoding"),
            ("declaration text in CDATA", b'<testsuite name="s"><testcase name="test_no_write"><system-out>'
             b"<![CDATA[<!DocType html>]]></system-out></testcase></testsuite>\n", "DOCTYPE/ENTITY"),
            ("lowercase entity in a comment", b'<testsuite name="s"><!-- <!entity bound "x"> -->'
             b'<testcase name="test_no_write"/></testsuite>\n', "DOCTYPE/ENTITY"),
            ("namespaced root", b'<testsuite xmlns="urn:example:junit">'
             b'<testcase name="test_no_write"/></testsuite>\n', "Root element"),
            ("empty file", b"", "Malformed XML"),
        ):
            with self.subTest(report=label):
                report = self.workspace / f"отчёт € {label}.xml"
                report.write_bytes(raw)
                self.assert_rejected(self.execution(report), report, reason)
                self.assertEqual(raw, report.read_bytes())
        limit = 64 * 1024 * 1024
        report = self.workspace / "отчёт € large.xml"
        for size, reason in ((limit + 1, "exceeds 64 MiB"), (limit, "Malformed XML")):
            with self.subTest(size=size):
                with report.open("wb") as stream:
                    stream.truncate(size)
                self.assert_rejected(self.execution(report), report, reason)
                self.assertEqual(size, report.stat().st_size)
        self.assertEqual(before, source_bytes(self.root))

    def test_unreadable_test_report_injected_io_error_is_an_input_error_not_a_pass(self):
        # Explicit I/O failure injection only; the inventory, the plan and the report file stay real.
        self.bind_software()
        report = self.junit(junit_suite(junit_case("test_record"), junit_case("test_no_write")))
        read = Path.read_bytes
        def read_or_deny(path):
            if path == report:
                raise PermissionError(13, "Injected unavailable test report")
            return read(path)
        self.tool()
        with patch.object(Path, "read_bytes", read_or_deny):
            payload = self.execution(report)
        self.assert_rejected(payload, report, "Cannot read the test report")
        self.assertEqual("clean", self.execution(report)["status"])

    def test_utf16_and_byte_order_marked_reports_without_declarations_are_read(self):
        self.bind_software()
        text = junit_suite(junit_case("test_record"), junit_case("test_no_write"))
        for label, raw in (
            ("utf-8 with a byte order mark", text.encode("utf-8-sig")),
            ("utf-16", text.replace('encoding="utf-8"', 'encoding="utf-16"').encode("utf-16")),
        ):
            with self.subTest(report=label):
                report = self.workspace / f"отчёт € {label}.xml"
                report.write_bytes(raw)
                payload = self.execution(report)
                self.assertEqual(("clean", []), (payload["status"], self.codes(payload)))
                self.assertEqual((hashlib.sha256(raw).hexdigest(), len(raw), 2),
                                 tuple(payload["test_report"][key] for key in ("sha256", "size", "testcases")))
                self.assertEqual(raw, report.read_bytes())

    def test_inventory_or_delivery_input_error_wins_and_the_test_report_is_not_read(self):
        self.bind_software()
        never_read = self.workspace / "этот отчёт не читается.xml"

        def unread(payload, code):
            self.assertEqual("input-error", payload["status"])
            self.assertIn(code, self.codes(payload))
            self.assertNotIn("INVALID_TEST_REPORT", self.codes(payload))
            self.assertEqual((None, [], {}), tuple(payload[key] for key in self.NEW_KEYS))

        unknown = [*DELIVERY, "sample/CTX-001/SR-999#sr-999-ac-01"]
        unread(self.execution(never_read, unknown), "UNKNOWN_DELIVERY_ID")
        unread(self.execution(never_read, "not-a-list"), "INVALID_DELIVERY")
        unread(self.execution(never_read, []), "EMPTY_DELIVERY")
        absent = self.execution(never_read, root=self.root / "absent")
        unread(absent, "INVALID_ROOT")
        self.assertIsNone(absent["baseline"])
        result = self.cli("--delivery", unknown[-1], "--test-report", str(never_read))
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        unread(json.loads(result.stdout), "UNKNOWN_DELIVERY_ID")
        write_artifact(self.root, relative_path="duplicate/REQ-001.md")
        result, payload = self.run_report(never_read)
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        unread(payload, "DUPLICATE_ARTIFACT_ID")
        self.assertNotIn("UNCOVERED_ACCEPTANCE", self.codes(payload))
        self.assertFalse(never_read.exists())

    def test_structural_findings_are_kept_beside_the_execution_rows(self):
        write_delivery_fixture(self.root, True)
        self.bind("VT-002", "record", "test_record")
        before = source_bytes(self.root)
        report = self.junit(junit_suite(junit_case("test_record"), junit_case("test_no_write")))
        result, payload = self.run_report(report)
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual("invalid", payload["status"])
        self.assertEqual([("UNCOVERED_ACCEPTANCE", DELIVERY[3])],
                         [(item["code"], item["target"]) for item in payload["findings"]])
        uncovered = payload["findings"][0]
        self.assertEqual(str(self.root / "software-requirements/SR-001.md"), uncovered["path"])
        lines = before["software-requirements/SR-001.md"].decode().splitlines()
        self.assertEqual(lines.index("### SR-001-AC-02: Rejected request has no side effects") + 1,
                         uncovered["line"])
        self.assertEqual([(DELIVERY[0], "unbound"), (DELIVERY[1], "unbound"), (DELIVERY[2], "passed")],
                         [(item["delivery"], item["outcome"]) for item in payload["execution"]])
        self.assertEqual({"passed": 1, "failed": 0, "skipped": 0, "not-found": 0, "unbound": 2, "uncovered": 1},
                         payload["execution_summary"])
        self.assertEqual(before, source_bytes(self.root))
        # A rejected report keeps the structural finding already obtained.
        result, payload = self.run_report(self.workspace / "нет такого отчёта.xml")
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        self.assertEqual("input-error", payload["status"])
        self.assertEqual({"UNCOVERED_ACCEPTANCE", "INVALID_TEST_REPORT"}, set(self.codes(payload)))
        self.assertEqual((None, [], {}), tuple(payload[key] for key in self.NEW_KEYS))

    def test_target_declared_outside_a_verification_test_gets_no_row_and_stays_uncovered(self):
        write_delivery_fixture(self.root, True)
        write_metadata(self.root, metadata(id="TASK-001", kind="development-log", targets=[
            {"target": DELIVERY[3], "criterionAnchor": "check", "testId": "test_no_write"}]),
            "# TASK-001: Maintenance note\n\n"
            + criterion_block("check", "The rejected request leaves the stored records unchanged.",
                              "Compare the stored records before and after one rejected request.",
                              "No record may be added; the concurrency policy stays undecided."),
            "tasks/TASK-001.md")
        report = self.junit(junit_suite(junit_case("test_record"), junit_case("test_no_write")))
        payload = self.execution(report)
        self.assertEqual("invalid", payload["status"])
        self.assertEqual([("UNCOVERED_ACCEPTANCE", "sample/CTX-001/SR-001"),
                          ("INVALID_TARGET_SOURCE", "sample/CTX-001/TASK-001")],
                         [(item["code"], item["owner"]) for item in payload["findings"]])
        self.assertEqual(["sample/CTX-001/VT-001", "sample/CTX-001/VT-001", self.VT_002],
                         [item["source"] for item in payload["execution"]])
        self.assertEqual({"passed": 0, "failed": 0, "skipped": 0, "not-found": 0, "unbound": 3, "uncovered": 1},
                         payload["execution_summary"])

    def test_target_with_a_structural_finding_still_has_its_row_and_findings_stay_sorted(self):
        self.bind_software()
        self.replace("verification/VT-002.md", "| Verification layer | Software behavior |",
                     "| Verification layer | Business acceptance |")
        report = self.junit(junit_suite(
            junit_case("test_record"), junit_case("test_no_write", '<failure message="records differ"/>')))
        payload = self.execution(report)
        self.assertEqual("invalid", payload["status"])
        self.assertEqual(
            [("UNCOVERED_ACCEPTANCE", DELIVERY[2]), ("UNCOVERED_ACCEPTANCE", DELIVERY[3]),
             ("TEST_FAILED", DELIVERY[3]), ("LAYER_MISMATCH", DELIVERY[2]), ("LAYER_MISMATCH", DELIVERY[3])],
            [(item["code"], item["target"]) for item in payload["findings"]])
        self.assertEqual(["unbound", "unbound", "passed", "failed"],
                         [item["outcome"] for item in payload["execution"]])
        self.assertEqual({"passed": 1, "failed": 1, "skipped": 0, "not-found": 0, "unbound": 2, "uncovered": 0},
                         payload["execution_summary"])

    def test_rows_follow_delivery_then_plan_path_then_target_line(self):
        self.bind_software()
        write_metadata(self.root, metadata(id="VT-003", kind="verification-test", targets=[
            {"target": DELIVERY[3], "criterionAnchor": "zeta", "testId": "test_no_write_response"},
            {"target": DELIVERY[2], "criterionAnchor": "middle"},
            {"target": DELIVERY[3], "criterionAnchor": "alpha", "testId": "test_no_write_records"}]),
            '# VT-003: Additional software checks\n<a id="plan"></a>\n## Plan\n'
            '| Verification layer | Software behavior |\n'
            + criterion_block("zeta", "The over-allowance response carries the rejection reason.",
                              "Send one request over the allowance and read the response body.",
                              "No loan may be added; the concurrency policy stays undecided.")
            + criterion_block("middle", "The stored record names the borrowing member.",
                              "Send one request within the allowance and read the stored member field.",
                              "Eligibility is fixed as valid; expiry is not asserted.")
            + criterion_block("alpha", "The record count is the same before and after a rejection.",
                              "Count the records, send one request over the allowance, and count again.",
                              "No record may be modified; other members stay untouched."),
            "checks before verification/VT-003.md")
        report = self.junit(junit_suite(
            junit_case("test_record"), junit_case("test_no_write"), junit_case("test_no_write_response"),
            junit_case("test_no_write_records", "<skipped/>")))
        payload = self.execution(report, list(reversed(DELIVERY)))
        extra, extra_path = "sample/CTX-001/VT-003", "checks before verification/VT-003.md"
        self.assertEqual([
            (DELIVERY[0], "sample/CTX-001/VT-001", "verification/VT-001.md", 8, "allow", "unbound"),
            (DELIVERY[1], "sample/CTX-001/VT-001", "verification/VT-001.md", 10, "reject", "unbound"),
            (DELIVERY[2], extra, extra_path, 11, "middle", "unbound"),
            (DELIVERY[2], self.VT_002, "verification/VT-002.md", 8, "record", "passed"),
            (DELIVERY[3], extra, extra_path, 8, "zeta", "passed"),
            (DELIVERY[3], extra, extra_path, 13, "alpha", "skipped"),
            (DELIVERY[3], self.VT_002, "verification/VT-002.md", 11, "no-write", "passed"),
        ], [tuple(item[key] for key in ("delivery", "source", "path", "line", "criterionAnchor", "outcome"))
            for item in payload["execution"]])
        self.assertEqual([("TEST_SKIPPED", str(self.root / extra_path), 13, extra, DELIVERY[3])],
                         [tuple(item[key] for key in ("code", "path", "line", "owner", "target"))
                          for item in payload["findings"]])
        self.assertEqual({"passed": 3, "failed": 0, "skipped": 1, "not-found": 0, "unbound": 3, "uncovered": 0},
                         payload["execution_summary"])
        self.assertEqual(payload["execution"],
                         self.execution(report, (item for item in DELIVERY))["execution"])

    def test_report_identity_is_the_raw_bytes_read_and_no_input_is_modified(self):
        self.bind_software()
        raw = ("\ufeff" + junit_suite(
            junit_case("test_record"), junit_case("test_no_write", '<failure message="records differ"/>'),
            junit_case("test_unbound_elsewhere", "<skipped/>"), junit_case("test_unrelated"),
        ).replace("\n", "\r\n")).encode("utf-8")
        report = self.workspace / "отчёт € raw bytes.xml"
        report.write_bytes(raw)
        self.assertFalse(report.is_relative_to(self.root))
        before, cwd = source_bytes(self.root), Path.cwd()
        expected = {"path": str(report), "sha256": hashlib.sha256(raw).hexdigest(), "size": len(raw),
                    "testcases": 4, "passed": 2, "failed": 1, "skipped": 1}
        result, payload = self.run_report(report)
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(expected, payload["test_report"])
        for value in (report, str(report)):
            with self.subTest(value=type(value).__name__):
                self.assertEqual(expected, self.execution(value)["test_report"])
        self.assertEqual(raw, report.read_bytes())
        self.assertEqual(before, source_bytes(self.root))
        self.assertEqual(cwd, Path.cwd())
        source = next(item for item in payload["baseline"]["files"] if item["path"] == "verification/VT-002.md")
        self.assertEqual(hashlib.sha256(before["verification/VT-002.md"]).hexdigest(), source["sha256"])

    def test_relative_test_report_resolves_against_the_root_not_the_working_directory(self):
        self.bind_software()
        reports = self.root / "отчёты € reports"
        reports.mkdir()
        raw = junit_suite(junit_case("test_record"), junit_case("test_no_write")).encode("utf-8")
        (reports / "junit.xml").write_bytes(raw)
        (self.workspace / "отчёты € reports").mkdir()
        (self.workspace / "отчёты € reports" / "junit.xml").write_bytes(b"not the selected report")
        before = source_bytes(self.root)
        for value in ("отчёты € reports/junit.xml", "verification/../отчёты € reports/junit.xml"):
            with self.subTest(value=value):
                result, payload = self.run_report(value)
                self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                self.assertEqual("clean", payload["status"])
                self.assertEqual((str(reports / "junit.xml"), hashlib.sha256(raw).hexdigest(), len(raw)),
                                 tuple(payload["test_report"][key] for key in ("path", "sha256", "size")))
        self.assertEqual("clean", self.execution(Path("отчёты € reports") / "junit.xml")["status"])
        self.assertEqual(before, source_bytes(self.root))
        # ".." is normalized literally before links are followed, as for the other explicit paths.
        outside = self.junit(raw.decode("utf-8"), name="отчёт € beside the link.xml")
        (self.workspace / "elsewhere" / "inner").mkdir(parents=True)
        with directory_link(self.workspace / "ссылка € link", self.workspace / "elsewhere" / "inner") as link:
            payload = self.execution(link / ".." / outside.name)
        self.assertEqual(("clean", str(outside)), (payload["status"], payload["test_report"]["path"]))
        self.assertFalse((self.workspace / "elsewhere" / outside.name).exists())

    def test_cli_usage_and_protected_output_keep_the_existing_rules(self):
        self.bind_software()
        raw = junit_suite(junit_case("test_record"), junit_case("test_no_write")).encode("utf-8")
        report = self.junit(raw.decode("utf-8"))
        before = source_bytes(self.root)
        plain = self.cli(*self.delivery_args())
        self.assertEqual(0, plain.returncode, plain.stdout + plain.stderr)
        self.assertEqual(set(), set(self.NEW_KEYS) & set(json.loads(plain.stdout)))
        impact = self.cli("--base", "0" * 40, "--test-report", str(report))
        self.assertEqual(2, impact.returncode, impact.stdout + impact.stderr)
        self.assertEqual("", impact.stdout)
        self.assertIn("--test-report", impact.stderr)
        self.assertIn("usage:", impact.stderr.lower())
        named_json = self.junit(raw.decode("utf-8"), name="отчёт € junit results.json")
        for existing in (report, named_json):
            with self.subTest(output=existing.name):
                result, payload = self.run_report(existing, "--report", str(existing))
                self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                self.assertEqual("input-error", payload["status"])
                self.assertEqual(["REPORT_CONFLICT"], self.codes(payload))
                self.assertEqual({"path": str(existing), "written": False}, payload["report_output"])
                self.assertEqual(hashlib.sha256(raw).hexdigest(), payload["test_report"]["sha256"])
                self.assertEqual(raw, existing.read_bytes())
        output = self.workspace / "trace € execution.json"
        result, payload = self.run_report(report, "--report", str(output))
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual({"path": str(output), "written": True}, payload["report_output"])
        self.assertEqual(payload, json.loads(output.read_text(encoding="utf-8")))
        self.assertEqual(["passed", "passed"], [self.row(payload, reference)["outcome"]
                                                for reference in DELIVERY[2:]])
        saved = output.read_bytes()
        result, payload = self.run_report(report, "--report", str(output))
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        self.assertEqual(saved, output.read_bytes())
        self.assertEqual(raw, report.read_bytes())
        self.assertEqual(before, source_bytes(self.root))


if __name__ == "__main__":
    unittest.main()
