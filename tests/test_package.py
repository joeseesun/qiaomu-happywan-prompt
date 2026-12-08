import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestHappyWanPromptSkill(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = [
            "SKILL.md",
            "README.md",
            "manifest.json",
            "agents/interface.yaml",
            "evals/trigger_cases.json",
            "references/happywan-contract.md",
            "references/cinematic-camera-glossary.md",
            "references/timeline-patterns.md",
            "reports/prior-art-research.md",
            "reports/creation-handoff.md",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing required file: {rel}")

    def test_manifest_and_trigger_cases(self) -> None:
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "qiaomu-happywan-prompt")
        self.assertEqual(manifest["version"], "1.1.0")

        cases = json.loads((ROOT / "evals/trigger_cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases["should_trigger"]), 3)
        self.assertGreaterEqual(len(cases["should_not_trigger"]), 2)
        self.assertGreaterEqual(len(cases["near_neighbor"]), 2)


if __name__ == "__main__":
    unittest.main()
