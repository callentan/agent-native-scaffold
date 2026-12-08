# Project development registration

Project-owned registration of the downstream business application and its open items. The scaffold's maintenance tools, creation prerequisites, and document checks stay in the [development guide](development.md).

<a id="project-registration"></a>
## Subproject location and command registration

| Project information | Current value |
|---|---|
| Subproject name or identifier | lending |
| Subproject relative location | `src/` |
| Native layout (actual locations of source, tests, and configuration) | Source in `src/lending/`, tests in `src/tests/`; no configuration files |
| Tech stack, tools, and versions | Python 3.11 or later, standard library only; tests use `unittest` and are run by `src/run_tests.py` |
| Environment prerequisites and dependency sources | A `python3` interpreter on the PATH; no third-party dependencies |
| Basis for the task/user selection and its scope | Chosen by the project team on 2026-11-26 for the lending quota |
| Checks an agent may run without asking each time | Test |

| Operation | Actual command | Actual working directory (repository-relative path) | Raw report/output location | Applicability conditions and limitations |
|---|---|---|---|---|
| Install dependencies | None needed | Not applicable | Not applicable | The standard library is enough |
| Build | None needed | Not applicable | Not applicable | Nothing is compiled or packaged |
| Run | None | Not applicable | Not applicable | The code is a library with no entry point yet |
| Test | `python3 run_tests.py` | `src` | `src/reports/junit.xml`, a JUnit XML report that every run replaces and that Git does not track; a summary is also printed | Runs every test under `src/tests/`; exits 1 when a test fails or when none runs. Besides the report it writes only Python bytecode caches, which Git ignores |

A zero exit code does not mean acceptance passed; record the check scope, discovered, executed, and skipped counts, and the actual result according to the [verification guide](../verification/README.md#execution).

<a id="troubleshooting"></a>
## Missing items and troubleshooting

| Missing item or problem | Known basis and impact | Inputs to add or next step |
|---|---|---|
| The test report is not kept between runs | `src/reports/junit.xml` is replaced by every run and is not tracked by Git, so an earlier run can be read only where its record copied or cited the report | Decide where reports of runs that matter are kept |
