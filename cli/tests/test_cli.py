import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

CLI_DIR = Path(__file__).resolve().parents[1]
REPO = CLI_DIR.parent
MANIFEST = "docs/distribution-manifest.json"
OPTIONAL = "optional"
COMPONENT = "vibe-figma"
SKILL_DIR = ".github/skills/vibe-figma"


def lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def crlf(data: bytes) -> bytes:
    return lf(data).replace(b"\n", b"\r\n")


def run_cli(cwd: Path, *arguments: str, answers: str | None = None,
            env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    """Run the real CLI. Without ``answers`` its standard input is empty, as in an unattended run."""
    env = {**os.environ, "PYTHONPATH": str(CLI_DIR), "PYTHONDONTWRITEBYTECODE": "1", **(env or {})}
    stdin = {"stdin": subprocess.DEVNULL} if answers is None else {"input": answers}
    return subprocess.run([sys.executable, "-B", "-X", "utf8", "-m", "ddd_scaffold", *arguments],
                          cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8",
                          shell=False, check=False, **stdin)


def copy_source(destination: Path, windows_checkout: bool) -> list[dict]:
    """Copy the scaffold source; optionally with the CRLF text files a Windows Git checkout produces."""
    entries = json.loads((REPO / MANIFEST).read_text(encoding="utf-8"))["files"]
    for entry in entries:
        target = destination / entry["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        raw = (REPO / entry["path"]).read_bytes()
        target.write_bytes(crlf(raw) if windows_checkout else raw)
    shutil.copytree(REPO / OPTIONAL, destination / OPTIONAL)
    return entries


def rewrite_line_endings(project: Path, convert) -> None:
    for path in project.rglob("*"):
        if path.is_file() and ".scaffold" not in path.parts:
            path.write_bytes(convert(path.read_bytes()))


class ScaffoldCliTests(unittest.TestCase):
    windows_checkout = False

    def setUp(self) -> None:
        self._temp = tempfile.TemporaryDirectory(prefix="ddd cli 项目 ")
        self.addCleanup(self._temp.cleanup)
        self.work = Path(self._temp.name).resolve()
        self.source = self.work / "source"
        self.entries = copy_source(self.source, self.windows_checkout)
        self.parent = self.work / "parent"
        self.parent.mkdir()

    def install(self, name: str = "demo", *extra: str, answers: str | None = None) -> Path:
        result = run_cli(self.parent, name, "--source", str(self.source), *extra, answers=answers)
        self.assertEqual(result.returncode, 0, result.stderr)
        return self.parent / name

    def receipt(self, project: Path) -> dict:
        return json.loads((project / ".scaffold/receipt.json").read_text(encoding="utf-8"))

    def test_install_copies_every_manifest_file_with_name_and_markers(self):
        project = self.install("demo")
        for entry in self.entries:
            self.assertTrue((project / entry["path"]).is_file(), entry["path"])
        project_md = (project / "PROJECT.md").read_text(encoding="utf-8")
        self.assertTrue(project_md.startswith("# demo\n"))
        self.assertIn("| Project name | demo |", project_md)
        self.assertTrue((project / "AGENTS.md").read_text(encoding="utf-8").startswith("<!-- scaffold: locked -->"))
        self.assertEqual((project / "stakeholder-requirements/product.md").read_bytes(),
                         lf((self.source / "stakeholder-requirements/product.md").read_bytes()))
        skill = (project / ".github/skills/implement-task/SKILL.md").read_bytes()
        self.assertTrue(skill.startswith(b"---\nname: implement-task"))
        self.assertIn(b"\n---\n<!-- scaffold: locked -->\n", skill)
        self.assertNotIn(b"\r", skill)
        locked = (project / ".scaffold/locked.txt").read_text(encoding="utf-8").splitlines()
        self.assertIn("AGENTS.md", locked)
        self.assertNotIn("PROJECT.md", locked)
        self.assertEqual(run_cli(project, "verify").returncode, 0)

    def test_install_refuses_non_empty_target_and_bad_names(self):
        (self.parent / "taken").mkdir()
        (self.parent / "taken" / "file.txt").write_text("keep", encoding="utf-8")
        result = run_cli(self.parent, "taken", "--source", str(self.source))
        self.assertEqual(result.returncode, 2)
        self.assertEqual((self.parent / "taken" / "file.txt").read_text(encoding="utf-8"), "keep")
        for bad in ("..", "a/b", "con", "update", "-x", "a b"):
            with self.subTest(name=bad):
                result = run_cli(self.parent, "install", bad, "--source", str(self.source))
                self.assertNotEqual(result.returncode, 0)
        self.assertEqual([p.name for p in self.parent.iterdir()], ["taken"])

    def test_verify_reports_modified_and_missing_locked_files(self):
        project = self.install()
        (project / "AGENTS.md").write_text("changed", encoding="utf-8")
        (project / "README.md").unlink()
        (project / "PROJECT.md").write_text("project edits are fine", encoding="utf-8")
        result = run_cli(project, "verify")
        self.assertEqual(result.returncode, 1)
        self.assertIn("modified: AGENTS.md", result.stdout)
        self.assertIn("missing: README.md", result.stdout)
        self.assertNotIn("PROJECT.md", result.stdout)

    def test_update_without_receipt_is_refused(self):
        result = run_cli(self.parent, "update", "--source", str(self.source))
        self.assertEqual(result.returncode, 2)

    def test_update_dry_run_then_apply_follows_ownership(self):
        project = self.install()
        (project / "stakeholder-requirements/product.md").write_text("my product", encoding="utf-8")
        (project / "domain-model/overview.md").write_text("my overview", encoding="utf-8")
        agents = self.source / "AGENTS.md"
        agents.write_text(agents.read_text(encoding="utf-8") + "\nnew rule\n", encoding="utf-8")
        product = self.source / "stakeholder-requirements/product.md"
        product.write_text(product.read_text(encoding="utf-8") + "\nnew section\n", encoding="utf-8")
        (self.source / "docs/extra-guide.md").write_text("# Extra\n", encoding="utf-8")
        manifest = json.loads((self.source / MANIFEST).read_text(encoding="utf-8"))
        manifest["files"].append({"path": "docs/extra-guide.md", "component": "basic-guidance"})
        (self.source / MANIFEST).write_text(json.dumps(manifest), encoding="utf-8")

        before = (project / "AGENTS.md").read_bytes()
        dry = run_cli(project, "update", "--source", str(self.source))
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertIn("update: AGENTS.md", dry.stdout)
        self.assertIn("add: docs/extra-guide.md", dry.stdout)
        self.assertIn("review: stakeholder-requirements/product.md", dry.stdout)
        self.assertEqual((project / "AGENTS.md").read_bytes(), before)
        self.assertFalse((project / "docs/extra-guide.md").exists())

        applied = run_cli(project, "update", "--source", str(self.source), "--apply")
        self.assertEqual(applied.returncode, 0, applied.stderr)
        self.assertIn("new rule", (project / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertTrue((project / "docs/extra-guide.md").read_text(encoding="utf-8").startswith("<!-- scaffold: locked -->"))
        self.assertEqual((project / "stakeholder-requirements/product.md").read_text(encoding="utf-8"), "my product")
        self.assertEqual((project / "domain-model/overview.md").read_text(encoding="utf-8"), "my overview")
        report = (project / ".scaffold/update-report.md").read_text(encoding="utf-8")
        self.assertIn("+new section", report)
        self.assertEqual(run_cli(project, "verify").returncode, 0)
        again = run_cli(project, "update", "--source", str(self.source))
        self.assertIn("Everything is up to date.", again.stdout)

    def test_modified_locked_file_conflicts_until_forced_with_backup(self):
        project = self.install()
        (project / "AGENTS.md").write_text("local edit", encoding="utf-8")
        agents = self.source / "AGENTS.md"
        agents.write_text(agents.read_text(encoding="utf-8") + "\nnew rule\n", encoding="utf-8")
        result = run_cli(project, "update", "--source", str(self.source), "--apply")
        self.assertEqual(result.returncode, 1)
        self.assertIn("conflict: AGENTS.md", result.stdout)
        self.assertEqual((project / "AGENTS.md").read_text(encoding="utf-8"), "local edit")
        forced = run_cli(project, "update", "--source", str(self.source), "--apply", "--force-locked")
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertIn("new rule", (project / "AGENTS.md").read_text(encoding="utf-8"))
        backups = list((project / ".scaffold/overwritten").glob("*/AGENTS.md"))
        self.assertEqual([b.read_text(encoding="utf-8") for b in backups], ["local edit"])

    def test_apply_refuses_dirty_git_workspace(self):
        project = self.install()
        subprocess.run(["git", "init", "-q"], cwd=project, check=True, shell=False)
        result = run_cli(project, "update", "--source", str(self.source), "--apply")
        self.assertEqual(result.returncode, 2)
        self.assertIn("uncommitted", result.stderr)
        allowed = run_cli(project, "update", "--source", str(self.source), "--apply", "--allow-dirty")
        self.assertEqual(allowed.returncode, 0, allowed.stderr)

    def test_unsafe_manifest_path_is_rejected(self):
        manifest = json.loads((self.source / MANIFEST).read_text(encoding="utf-8"))
        manifest["files"].append({"path": "../escape.txt", "component": "basic-guidance"})
        (self.source / MANIFEST).write_text(json.dumps(manifest), encoding="utf-8")
        result = run_cli(self.parent, "demo", "--source", str(self.source))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(list(self.parent.iterdir()), [])

    def test_remote_source_cloned_by_windows_git_installs_the_published_bytes(self):
        git = ["git", "-c", "user.name=Local fixture", "-c", "user.email=fixture@example.invalid",
               "-c", "commit.gpgSign=false", "-c", "core.autocrlf=false",
               "-c", f"core.hooksPath={self.work / 'no-hooks'}"]
        for arguments in (["init", "--quiet"], ["add", "--all"], ["commit", "--quiet", "-m", "Scaffold source"]):
            subprocess.run([*git, *arguments], cwd=self.source, check=True, shell=False, capture_output=True)
        windows_git = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "core.autocrlf", "GIT_CONFIG_VALUE_0": "true"}
        result = run_cli(self.parent, "demo", "--source", self.source.as_uri(), "--with", COMPONENT, env=windows_git)
        self.assertEqual(result.returncode, 0, result.stderr)
        project = self.parent / "demo"
        skill = (project / ".github/skills/implement-task/SKILL.md").read_bytes()
        self.assertTrue(skill.startswith(b"---\nname: implement-task"))
        self.assertNotIn(b"\r", (project / "AGENTS.md").read_bytes())
        for name in ("SKILL.md", "SHA256SUMS", "scripts/validate.mjs"):
            self.assertEqual((project / SKILL_DIR / name).read_bytes(),
                             (REPO / OPTIONAL / COMPONENT / name).read_bytes(), name)
        scaffold = self.receipt(project)["scaffold"]
        self.assertEqual(scaffold["source"], self.source.as_uri())
        self.assertRegex(scaffold["commit"], r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")
        self.assertEqual(run_cli(project, "verify").returncode, 0)

    def test_rename_blocked_by_another_process_is_retried_then_reported(self):
        # Injected failure: a Windows scanner holding fresh files cannot be provoked safely on every platform.
        sys.path.insert(0, str(CLI_DIR))
        self.addCleanup(sys.path.remove, str(CLI_DIR))
        from ddd_scaffold import core
        real, attempts = os.rename, []

        def blocked(times):
            def rename(source, target):
                attempts.append(target)
                if len(attempts) <= times:
                    raise PermissionError(13, "The process cannot access the file")
                real(source, target)
            return rename

        with mock.patch.object(core.os, "rename", blocked(2)), mock.patch.object(core.time, "sleep", lambda _: None):
            target, _ = core.install("demo", self.parent, str(self.source), None)
        self.assertEqual(len(attempts), 3)
        self.assertTrue((target / "AGENTS.md").is_file())

        attempts.clear()
        with mock.patch.object(core.os, "rename", blocked(99)), mock.patch.object(core.time, "sleep", lambda _: None):
            with self.assertRaises(PermissionError):
                core.install("other", self.parent, str(self.source), None)
        self.assertEqual([path.name for path in self.parent.iterdir()], ["demo"])

    def test_path_the_console_cannot_encode_does_not_fail_the_command(self):
        result = run_cli(self.parent, "demo", "--source", str(self.source), env={"PYTHONIOENCODING": "ascii"})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Installed the scaffold into", result.stdout)
        self.assertTrue((self.parent / "demo" / "AGENTS.md").is_file())

    def test_checkout_line_endings_do_not_look_like_modifications(self):
        project = self.install("demo", "--with", COMPONENT)
        for convert in (crlf, lf):
            with self.subTest(checkout=convert.__name__):
                rewrite_line_endings(project, convert)
                self.assertEqual(run_cli(project, "verify").returncode, 0)
                dry = run_cli(project, "update", "--source", str(self.source))
                self.assertIn("Everything is up to date.", dry.stdout)
        agents = project / "AGENTS.md"
        agents.write_bytes(agents.read_bytes() + b"real edit\n")
        result = run_cli(project, "verify")
        self.assertEqual(result.returncode, 1)
        self.assertIn("modified: AGENTS.md", result.stdout)

    def test_declined_component_leaves_no_trace(self):
        project = self.install()
        self.assertFalse((project / SKILL_DIR).exists())
        self.assertEqual(self.receipt(project)["components"], [])
        self.assertEqual(self.receipt(project)["schemaVersion"], 1)
        self.assertEqual((project / "ux-design/INDEX.md").read_bytes(),
                         lf((self.source / "ux-design/INDEX.md").read_bytes()))
        mentions = [path.relative_to(project).as_posix() for path in project.rglob("*")
                    if path.is_file() and COMPONENT.encode() in path.read_bytes()]
        self.assertEqual(mentions, [])

    def test_selected_component_is_installed_byte_for_byte_and_locked(self):
        project = self.install("demo", "--with", COMPONENT)
        bundle = REPO / OPTIONAL / COMPONENT
        registry = json.loads((REPO / OPTIONAL / "components.json").read_text(encoding="utf-8"))
        files = registry["components"][COMPONENT]["files"]
        self.assertEqual(sorted(files),
                         sorted(path.relative_to(bundle).as_posix() for path in bundle.rglob("*") if path.is_file()))
        sums = dict(reversed(line.split(maxsplit=1))
                    for line in (bundle / "SHA256SUMS").read_text(encoding="utf-8").splitlines())
        self.assertEqual(sorted(sums), sorted(set(files) - {"SHA256SUMS"}))
        locked = (project / ".scaffold/locked.txt").read_text(encoding="utf-8").splitlines()
        for name in files:
            installed = (project / SKILL_DIR / name).read_bytes()
            self.assertEqual(installed, (bundle / name).read_bytes(), name)
            if name in sums:
                self.assertEqual(hashlib.sha256(installed).hexdigest(), sums[name], name)
            self.assertIn(f"{SKILL_DIR}/{name}", locked)
        self.assertEqual(self.receipt(project)["components"], [COMPONENT])
        self.assertIn(f"[{COMPONENT}](../{SKILL_DIR}/SKILL.md)",
                      (project / "ux-design/INDEX.md").read_text(encoding="utf-8"))
        self.assertEqual(run_cli(project, "verify").returncode, 0)

    def test_install_question_follows_the_typed_answer(self):
        for name, answer, expected in (("yes", "y\n", True), ("no", "n\n", False), ("default", "\n", False)):
            with self.subTest(answer=answer):
                project = self.install(name, answers=answer)
                self.assertEqual((project / SKILL_DIR / "SKILL.md").is_file(), expected)
        named = run_cli(self.parent, "--source", str(self.source), "--without", COMPONENT, answers="prompted\n")
        self.assertEqual(named.returncode, 0, named.stderr)
        self.assertNotIn("optional component", named.stdout)
        self.assertFalse((self.parent / "prompted" / SKILL_DIR).exists())

    def test_update_adds_updates_and_releases_a_component(self):
        project = self.install()
        index = (project / "ux-design/INDEX.md").read_bytes()
        update = ("update", "--source", str(self.source))
        dry = run_cli(project, *update, "--with", COMPONENT)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertIn(f"add: {SKILL_DIR}/SKILL.md", dry.stdout)
        self.assertIn("review: ux-design/INDEX.md", dry.stdout)
        self.assertFalse((project / SKILL_DIR).exists())

        applied = run_cli(project, *update, "--with", COMPONENT, "--apply")
        self.assertEqual(applied.returncode, 0, applied.stderr)
        upstream = self.source / OPTIONAL / COMPONENT / "SKILL.md"
        self.assertEqual((project / SKILL_DIR / "SKILL.md").read_bytes(), upstream.read_bytes())
        self.assertEqual((project / "ux-design/INDEX.md").read_bytes(), index)
        self.assertEqual(self.receipt(project)["components"], [COMPONENT])

        upstream.write_bytes(upstream.read_bytes() + b"new guidance\r\n")
        changed = run_cli(project, *update, "--apply")
        self.assertIn(f"update: {SKILL_DIR}/SKILL.md", changed.stdout)
        self.assertEqual((project / SKILL_DIR / "SKILL.md").read_bytes(), upstream.read_bytes())

        (project / SKILL_DIR / "README.md").write_text("local edit", encoding="utf-8")
        conflict = run_cli(project, *update, "--apply")
        self.assertEqual(conflict.returncode, 1)
        self.assertIn(f"conflict: {SKILL_DIR}/README.md", conflict.stdout)

        released = run_cli(project, *update, "--without", COMPONENT, "--apply")
        self.assertEqual(released.returncode, 0, released.stderr)
        self.assertIn(f"unmanaged: {SKILL_DIR}/SKILL.md", released.stdout)
        self.assertEqual((project / SKILL_DIR / "README.md").read_text(encoding="utf-8"), "local edit")
        self.assertEqual(self.receipt(project)["components"], [])
        self.assertEqual(run_cli(project, "verify").returncode, 0)
        quiet = run_cli(project, *update)
        self.assertIn("Everything is up to date.", quiet.stdout)
        self.assertNotIn(COMPONENT, quiet.stdout)

    def test_component_added_to_a_project_without_the_design_index_seeds_it_filled_in(self):
        project = self.install()
        (project / "ux-design/INDEX.md").unlink()
        applied = run_cli(project, "update", "--source", str(self.source), "--with", COMPONENT, "--apply")
        self.assertEqual(applied.returncode, 0, applied.stderr)
        self.assertIn("seed: ux-design/INDEX.md", applied.stdout)
        self.assertIn(f"[{COMPONENT}](../{SKILL_DIR}/SKILL.md)",
                      (project / "ux-design/INDEX.md").read_text(encoding="utf-8"))

    def test_receipt_with_a_component_is_refused_by_installers_that_cannot_manage_it(self):
        project = self.install("demo", "--with", COMPONENT)
        path = project / ".scaffold/receipt.json"
        receipt = self.receipt(project)
        # Installer 0.1.0 accepts only version 1, so it stops here instead of releasing the component.
        self.assertEqual(receipt["schemaVersion"], 2)
        update = ("update", "--source", str(self.source))
        released = run_cli(project, *update, "--without", COMPONENT, "--apply")
        self.assertEqual(released.returncode, 0, released.stderr)
        self.assertEqual(self.receipt(project)["schemaVersion"], 1)
        path.write_text(json.dumps({**receipt, "schemaVersion": 3}), encoding="utf-8")
        before = path.read_bytes()
        for command in (update, ("verify",)):
            newer = run_cli(project, *command)
            self.assertEqual(newer.returncode, 2)
            self.assertIn("newer installer", newer.stderr)
        self.assertEqual(path.read_bytes(), before)

    def test_unknown_or_contradictory_component_names_are_refused(self):
        install = ("demo", "--source", str(self.source))
        unknown = run_cli(self.parent, *install, "--with", "no-such-component")
        self.assertEqual(unknown.returncode, 2)
        self.assertIn("Unknown optional component", unknown.stderr)
        both = run_cli(self.parent, *install, "--with", COMPONENT, "--without", COMPONENT)
        self.assertEqual(both.returncode, 2)
        self.assertEqual(list(self.parent.iterdir()), [])
        project = self.install()
        later = run_cli(project, "update", "--source", str(self.source), "--with", "no-such-component")
        self.assertEqual(later.returncode, 2)


class WindowsCheckoutSourceTests(ScaffoldCliTests):
    """The same cases against a source whose text files were checked out with CRLF."""
    windows_checkout = True


if __name__ == "__main__":
    unittest.main()
