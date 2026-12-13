"""从仓库根目录执行 python3 -B docs/evaluations/L01/test_learning.py。只用标准库和临时数据。"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[3] / ".agents/skills/whale-baby-learning"
SCRIPT = SKILL / "scripts/plan.py"


class LearningTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.plan = Path(folder.name) / "学习计划.md"
        template = (SKILL / "references/plan-template.md").read_text(encoding="utf-8")
        blocks = re.findall(r"<!-- datawhale-progress:v1\n.*?\n-->", template, re.S)
        self.assertEqual(len(blocks), 1)
        self.plan.write_text("# 练习计划\n\n" + blocks[0] + "\n", encoding="utf-8")

    def run_plan(self, *args, error=None):
        result = subprocess.run(
            [sys.executable, "-B", SCRIPT, self.plan, *args], cwd=self.plan.parent,
            capture_output=True, encoding="utf-8", timeout=15,
        )
        if error is not None:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_skill_references(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: whale-baby-learning\n", entry)
        links = re.findall(r"\]\((references/[^)#]+\.md)\)", entry)
        self.assertTrue(links)
        for link in links:
            self.assertTrue((SKILL / link).is_file(), link)
        self.assertEqual({SKILL / link for link in links}, set((SKILL / "references").glob("*.md")))

    def test_v1_template_and_offline_exports(self):
        original = self.plan.read_bytes()
        report = self.run_plan("--audit")
        self.assertTrue(report["routeValid"])
        self.assertEqual(report["nextStep"]["unit"], 2)
        self.assertEqual(report["knownHours"], [12, 12])
        self.assertEqual(report["scheduledWeeks"], [3, 3])
        for mode in ("map", "guide"):
            path = self.plan.with_name(mode + ".html")
            self.run_plan("--" + mode, path)
            html = path.read_text(encoding="utf-8")
            self.assertIn("第 2 章", html)
            self.assertNotRegex(html, r"(?i)<script[^>]+\bsrc=")
        self.assertEqual(self.plan.read_bytes(), original)

    def test_feedback_is_applied_once(self):
        original = self.plan.read_bytes()
        report = self.run_plan("--audit")
        feedback = self.plan.with_name("feedback.json")
        feedback.write_text(json.dumps({
            "schema": "l01-feedback-v1", "sourceSha256": report["sourceSha256"],
            "stage": "C30", "unit": 2, "action": "progress", "note": "", "spentMinutes": 25,
        }), encoding="utf-8")
        args = ["--feedback", feedback]
        preview = self.run_plan(*args)
        self.assertEqual(preview["time"]["remainingMinutes"], 215)
        self.assertEqual(self.plan.read_bytes(), original)
        save = args + ["--expect-sha256", preview["sourceSha256"], "--save"]
        result = self.run_plan(*save)
        self.assertTrue(result["saved"])
        self.assertEqual(Path(result["backup"]).read_bytes(), original)
        updated = self.plan.read_bytes()
        self.run_plan(*save, error="文件版本有变化")
        self.assertEqual(self.plan.read_bytes(), updated)
        self.assertEqual(self.run_plan("--audit")["time"]["spentMinutes"], 25)

    def test_continuous_experiments_need_separate_windows(self):
        tasks = [{"name": name, "minutes": 50, "requiresMinutes": 50, "action": "运行实验",
                  "check": "留存日志", "why": "对比结果", "rescue": "检查输入", "resume": "输入有效"}
                 for name in ("基线", "复测")]
        plan = {"planId": "demo", "weeklyHours": 2, "deadlineWeeks": 1, "stages": [{
            "id": "lab", "units": 2, "completedUnits": 0, "actualHours": None, "passed": False,
            "kind": "experiment", "hoursPerUnit": [0.5, 1], "topics": tasks,
        }], "weekTasks": []}
        self.plan.write_text("<!-- datawhale-progress:v1\n" + json.dumps(plan) + "\n-->\n",
                             encoding="utf-8")
        fits = self.run_plan("--slots", "60,60")
        self.assertEqual([r["slot"] for r in fits["time"]["reservations"]], [1, 2])
        blocked = self.run_plan("--slots", "60,20,20,20")
        self.assertEqual(blocked["timingGuard"]["unit"], 2)
        self.assertIsNone(blocked["scheduledWeeks"])


if __name__ == "__main__":
    unittest.main()
