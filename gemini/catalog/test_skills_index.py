import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CATALOG_DIR = Path(__file__).resolve().parent
GEMINI_DIR = CATALOG_DIR.parent
SCRIPT_PATH = CATALOG_DIR / "build_skills_index.py"
INDEX_PATH = CATALOG_DIR / "skills-index.json"

if str(CATALOG_DIR) not in sys.path:
    sys.path.insert(0, str(CATALOG_DIR))


def _write_skill(base_dir: Path, rel_dir: str, name: str, description: str, body: str = "# Skill\n") -> Path:
    skill_dir = base_dir / rel_dir
    skill_dir.mkdir(parents=True, exist_ok=True)
    skill_file = skill_dir / "SKILL.md"
    skill_file.write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n{body}",
        encoding="utf-8",
    )
    return skill_file


class TestBuildSkillsIndex(unittest.TestCase):
    def test_generate_and_check_in_temp_dir(self) -> None:
        import build_skills_index

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "gemini"
            tmp_out = Path(tmp) / "skills-index.json"

            _write_skill(
                tmp_root,
                "professional-technical-operations",
                "professional-technical-operations",
                "|\n  Governance   tier 0\n  multiline desc",
            )
            _write_skill(tmp_root, "weth-agent-coordination", "weth-agent-coordination", "Coordination tier 1")
            _write_skill(tmp_root, "shadcn", "shadcn", "UI components tier 2")
            _write_skill(tmp_root, "agency-agents/engineering/agency-backend-architect", "agency-backend-architect", "Backend specialist")
            _write_skill(tmp_root, "mantis/mantis-advise", "mantis-advise", "Proactive mantis")
            _write_skill(tmp_root, "mantis/mantis-review", "mantis-review", "Review mantis")
            _write_skill(tmp_root, "mantis/mantis-pipeline-adapter", "mantis-pipeline-adapter", "Reference only mantis")
            _write_skill(tmp_root, "weth_sgi_skills/weth-guidelines", "weth-guidelines", "WETH SGI guidelines")

            rc_gen = build_skills_index.main(["--root", str(tmp_root), "--output", str(tmp_out)])
            self.assertEqual(rc_gen, 0)
            self.assertTrue(tmp_out.is_file())

            rc_check = build_skills_index.main(["--root", str(tmp_root), "--output", str(tmp_out), "--check"])
            self.assertEqual(rc_check, 0)

            data = json.loads(tmp_out.read_text(encoding="utf-8"))
            self.assertEqual(data["total_skills"], 8)
            by_name = {item["name"]: item for item in data["skills"]}

            self.assertEqual(by_name["professional-technical-operations"]["tier"], "tier-0")
            self.assertEqual(by_name["professional-technical-operations"]["description"], "Governance tier 0 multiline desc")
            self.assertEqual(by_name["weth-agent-coordination"]["tier"], "tier-1")
            self.assertEqual(by_name["shadcn"]["tier"], "tier-2")
            self.assertEqual(by_name["agency-backend-architect"]["tier"], "tier-2a-agency")
            self.assertEqual(by_name["agency-backend-architect"]["domain"], "engineering")
            self.assertEqual(by_name["mantis-advise"]["tier"], "tier-1")
            self.assertEqual(by_name["mantis-review"]["tier"], "tier-2b-mantis")
            self.assertEqual(by_name["mantis-pipeline-adapter"]["tier"], "tier-2b-mantis-ref")
            self.assertEqual(by_name["weth-guidelines"]["tier"], "weth-sgi")
            self.assertEqual(by_name["weth-guidelines"]["canonical_path"], "weth_sgi_skills/weth-guidelines/SKILL.md")

            # Stale index detection
            tmp_out.write_text('{"version": 1, "total_skills": 0, "skills": []}\n', encoding="utf-8")
            rc_stale = build_skills_index.main(["--root", str(tmp_root), "--output", str(tmp_out), "--check"])
            self.assertNotEqual(rc_stale, 0)

    def test_detects_name_mismatch_and_invalid_frontmatter(self) -> None:
        import build_skills_index

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "gemini"
            tmp_out = Path(tmp) / "skills-index.json"
            _write_skill(tmp_root, "my-skill", "wrong-name", "Mismatch name")
            rc = build_skills_index.main(["--root", str(tmp_root), "--output", str(tmp_out)])
            self.assertNotEqual(rc, 0)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "gemini"
            tmp_out = Path(tmp) / "skills-index.json"
            bad_dir = tmp_root / "broken-skill"
            bad_dir.mkdir(parents=True)
            (bad_dir / "SKILL.md").write_text("# No frontmatter here\n", encoding="utf-8")
            rc = build_skills_index.main(["--root", str(tmp_root), "--output", str(tmp_out)])
            self.assertNotEqual(rc, 0)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "gemini"
            tmp_out = Path(tmp) / "skills-index.json"
            bad_dir = tmp_root / "missing-desc"
            bad_dir.mkdir(parents=True)
            (bad_dir / "SKILL.md").write_text("---\nname: missing-desc\n---\n\n# Body\n", encoding="utf-8")
            rc = build_skills_index.main(["--root", str(tmp_root), "--output", str(tmp_out)])
            self.assertNotEqual(rc, 0)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "gemini"
            tmp_out = Path(tmp) / "skills-index.json"
            _write_skill(tmp_root, "dup-skill", "dup-skill", "First")
            _write_skill(tmp_root, "agency-agents/design/dup-skill", "dup-skill", "Second")
            rc = build_skills_index.main(["--root", str(tmp_root), "--output", str(tmp_out)])
            self.assertNotEqual(rc, 0)

    def test_real_catalog_coverage_and_check(self) -> None:
        skill_files = sorted(
            p.relative_to(GEMINI_DIR).as_posix()
            for p in GEMINI_DIR.rglob("SKILL.md")
        )
        self.assertGreater(len(skill_files), 0)

        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), "--check"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=f"stdout={proc.stdout}\nstderr={proc.stderr}")
        self.assertTrue(INDEX_PATH.is_file())

        data = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["total_skills"], len(skill_files))
        self.assertEqual(len(data["skills"]), len(skill_files))

        indexed_paths = [item["canonical_path"] for item in data["skills"]]
        self.assertEqual(sorted(indexed_paths), skill_files)

        for item in data["skills"]:
            for field in ("name", "tier", "domain", "description", "canonical_path"):
                self.assertIsInstance(item[field], str)
                self.assertTrue(item[field].strip(), msg=f"Empty {field} in {item}")
            self.assertNotIn("\n", item["description"])


if __name__ == "__main__":
    unittest.main()
