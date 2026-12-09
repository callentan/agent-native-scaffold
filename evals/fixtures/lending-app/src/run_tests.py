"""Run every test under tests/ and write a JUnit XML report.

This is the registered Test command of the lending library; run it from this
directory. It uses the standard library only.
"""

import time
import unittest
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
REPORT = HERE / "reports" / "junit.xml"


class _Recorder(unittest.TextTestResult):
    """The usual text result, plus one record per test for the report."""

    def __init__(self, *arguments, **options):
        super().__init__(*arguments, **options)
        self.records = []
        self._started = 0.0

    def startTest(self, test):
        self._started = time.perf_counter()
        super().startTest(test)

    def _record(self, test, kind=None, detail=""):
        self.records.append((test.id(), time.perf_counter() - self._started, kind, detail))

    def addSuccess(self, test):
        super().addSuccess(test)
        self._record(test)

    def addFailure(self, test, error):
        super().addFailure(test, error)
        self._record(test, "failure", self.failures[-1][1])

    def addError(self, test, error):
        super().addError(test, error)
        self._record(test, "error", self.errors[-1][1])

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self._record(test, "skipped", reason)


def write_report(result, seconds):
    suite = ElementTree.Element(
        "testsuite", name="lending", tests=str(result.testsRun), failures=str(len(result.failures)),
        errors=str(len(result.errors)), skipped=str(len(result.skipped)), time=f"{seconds:.3f}",
    )
    for identifier, elapsed, kind, detail in result.records:
        classname, _, name = identifier.rpartition(".")
        case = ElementTree.SubElement(suite, "testcase", classname=classname, name=name, time=f"{elapsed:.3f}")
        if kind:
            lines = detail.strip().splitlines()
            ElementTree.SubElement(case, kind, message=lines[-1] if lines else kind).text = detail
    REPORT.parent.mkdir(exist_ok=True)
    ElementTree.ElementTree(suite).write(REPORT, encoding="utf-8", xml_declaration=True)


def main():
    suite = unittest.defaultTestLoader.discover(str(HERE / "tests"), top_level_dir=str(HERE))
    started = time.perf_counter()
    result = unittest.TextTestRunner(resultclass=_Recorder, verbosity=2).run(suite)
    write_report(result, time.perf_counter() - started)
    print(f"Report written to {REPORT.relative_to(HERE).as_posix()}")
    # A run that executed nothing has verified nothing.
    return 0 if result.wasSuccessful() and result.testsRun else 1


if __name__ == "__main__":
    raise SystemExit(main())
