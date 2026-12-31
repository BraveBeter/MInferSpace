"""Regression checks for workspace links, file scanning, project metadata, and task records."""

import importlib.util
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "check_workspace.py"
SPEC = importlib.util.spec_from_file_location("check_workspace", SCRIPT)
CHECKER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = CHECKER
SPEC.loader.exec_module(CHECKER)


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        (self.root / ".gitignore").write_text("/run/raw/\n")
        (self.root / "run/raw").mkdir(parents=True)
        (self.root / "run/raw/trace.txt").touch()
        (self.root / "run/manifest.json").write_text("{}\n")
        self.readme = self.root / "README.md"

    def check_link(self, destination):
        self.readme.write_text(f"[Evidence]({destination})\n")
        paths = CHECKER.git_paths(self.root, "ls-files", "--cached", "--others", "--exclude-standard", "-z")
        available = CHECKER.available_link_targets(self.root, paths)
        problems = []
        CHECKER.check_links(self.root, self.readme, available, lambda *problem: problems.append(problem))
        return problems

    def test_local_ignored_file_and_its_directory_are_rejected(self):
        for target in ("run/raw/trace.txt", "run/raw/"):
            with self.subTest(target=target):
                self.assertEqual(self.check_link(target), [
                    (self.readme, 1, "relative Markdown link target would be absent from a clone")
                ])

    def test_git_visible_manifest_and_its_directory_are_allowed(self):
        self.assertEqual(self.check_link("run/manifest.json"), [])
        self.assertEqual(self.check_link("run/"), [])

    def test_staged_credential_detected_with_clean_working_copy(self):
        path = self.root / "staged.txt"
        path.write_text("ghp_" + "x" * 36 + "\n")
        subprocess.run(["git", "-C", str(self.root), "add", path.name], check=True)
        path.write_text("redacted\n")
        problems = []
        CHECKER.check_staged_files(self.root, lambda *problem: problems.append(problem))
        self.assertEqual(problems, [(path, 1, "possible credential (GitHub token)")])

    def test_lfs_worktree_size_exception_still_checks_credentials_and_staged_size(self):
        (self.root / ".gitattributes").write_text("/input.jsonl filter=lfs\n")
        path = self.root / "input.jsonl"
        path.write_bytes(b"x" * CHECKER.MAX_SIZE + b"\n" + b"ghp_" + b"x" * 36 + b"\n")
        problems = []
        report = lambda *problem: problems.append(problem)

        self.assertTrue(CHECKER.scan_file(self.root, path, report))
        self.assertEqual(problems, [(path, 2, "possible credential (GitHub token)")])

        problems.clear()
        subprocess.run(
            ["git", "-C", str(self.root), "-c", "filter.lfs.process=", "-c", "filter.lfs.clean=",
             "-c", "filter.lfs.required=false", "add", path.name],
            check=True,
        )
        CHECKER.check_staged_files(self.root, report)
        self.assertEqual(problems, [(path, None, "file exceeds 10 MiB")])


class ProjectConditionTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)

    def write_project(self, content):
        (self.root / "PROJECT.md").write_text(content, encoding="utf-8")

    def test_valid_project_headers_pass(self):
        for header in ("填写指引", "当前配置与说明"):
            with self.subTest(header=header):
                self.write_project(
                    f"# 项目入口\n\n| 项目条件 | {header} |\n| --- | --- |\n"
                    "| 目标负载与场景 | 在线流式，主档位 C16，防退化档位 C32 |\n"
                )
                self.assertEqual(CHECKER.check_workspace(self.root), [])

    def test_missing_or_placeholder_workload_is_reported(self):
        cases = [
            ("missing row", "# 项目入口\n\n| 项目条件 | 当前配置与说明 |\n| --- | --- |\n| 模型 | demo |\n"),
            ("empty value", "# 项目入口\n\n| 项目条件 | 当前配置与说明 |\n| --- | --- |\n| 目标负载与场景 |   |\n"),
            ("pending placeholder", "# 项目入口\n\n| 项目条件 | 当前配置与说明 |\n| --- | --- |\n| 目标负载与场景 | 待填写 |\n"),
            ("dash placeholder", "# 项目入口\n\n| 项目条件 | 当前配置与说明 |\n| --- | --- |\n| 目标负载与场景 | — |\n"),
        ]
        for label, content in cases:
            with self.subTest(label=label):
                self.write_project(content)
                problems = "\n".join(CHECKER.check_workspace(self.root))
                self.assertIn("PROJECT.md must declare non-empty 目标负载与场景", problems)

    def test_missing_project_conditions_table_is_reported(self):
        self.write_project("# 项目入口\n\n无表格内容\n")
        problems = "\n".join(CHECKER.check_workspace(self.root))
        self.assertIn("missing 项目条件 table", problems)


class TaskRecordTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.first_task = self.write_task("OPT-0001", "reduce-latency", "in-progress")
        self.second_task = self.write_task("OPT-0002", "improve-throughput", "blocked")

    def write_task(self, number, name, state, extra="", declared_number=None):
        task = Path("tasks") / f"{number}-{name}" / "task.md"
        destination = self.root / task
        destination.parent.mkdir(parents=True, exist_ok=True)
        stored_number = number if declared_number is None else declared_number
        destination.write_text(
            f"# Test task\n\n| 字段 | 值 |\n| --- | --- |\n"
            f"| 任务编号 | {stored_number} |\n| 状态 | `{state}` |\n\n{extra}",
            encoding="utf-8",
        )
        return task

    def test_opt_tasks_and_valid_evidence_pass(self):
        report = self.root / "benchmark-results" / "report.md"
        report.parent.mkdir()
        report.write_text("# Result\n", encoding="utf-8")
        self.write_task("OPT-0001", "reduce-latency", "in-progress",
                        "[Evidence](../../benchmark-results/report.md#result)\n")
        self.assertEqual(CHECKER.check_workspace(self.root), [])

    def test_duplicate_task_id_is_reported(self):
        self.write_task("OPT-0001", "other-latency", "planned")
        problems = "\n".join(CHECKER.check_workspace(self.root))
        self.assertIn("duplicate task ID OPT-0001", problems)

    def test_all_valid_task_states_pass(self):
        self.write_task("OPT-0003", "planned-task", "planned")
        self.write_task("OPT-0004", "done-task", "done")
        self.write_task("OPT-0005", "cancelled-task", "cancelled")
        self.assertEqual(CHECKER.check_workspace(self.root), [])

    def test_invalid_state_and_mismatched_id_are_reported(self):
        self.write_task("OPT-0001", "reduce-latency", "finished", declared_number="OPT-0012")
        problems = "\n".join(CHECKER.check_workspace(self.root))
        self.assertIn("任务编号 must match directory ID OPT-0001", problems)
        self.assertIn("状态 must be", problems)

    def test_broken_evidence_link_is_reported(self):
        self.write_task("OPT-0001", "reduce-latency", "in-progress", "[Evidence](missing.md)\n")
        problems = "\n".join(CHECKER.check_workspace(self.root))
        self.assertIn("missing relative Markdown link target", problems)

    def test_non_opt_task_prefix_is_rejected(self):
        self.write_task("ADP-0001", "support-model", "in-progress")
        problems = "\n".join(CHECKER.check_workspace(self.root))
        self.assertIn("task directory must use OPT-0001-short-name", problems)


if __name__ == "__main__":
    unittest.main()
