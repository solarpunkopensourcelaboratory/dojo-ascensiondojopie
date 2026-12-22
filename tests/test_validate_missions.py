import json
import tempfile
import unittest
from pathlib import Path

import validate_missions


class MissionValidationTests(unittest.TestCase):
    def test_repository_missions_have_v1_schema_and_exact_index_parity(self):
        mission_dir = Path(validate_missions.__file__).resolve().parent / "missions"
        mission_files = sorted(
            path
            for path in mission_dir.glob("mission*.json")
            if path.name != "missions.json"
        )

        self.assertEqual(len(mission_files), 10)
        for path in mission_files:
            self.assertEqual(validate_missions.validate_path(path), [], path.name)
        self.assertEqual(
            validate_missions.validate_path(mission_dir / "missions.json"),
            [],
        )
        self.assertEqual(
            validate_missions.validate_index_parity(mission_dir / "missions.json"),
            [],
        )

    def test_accepts_valid_single_mission_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "mission.json"
            path.write_text(
                json.dumps({
                    "id": "demo_mission",
                    "number": 11,
                    "title": "Demo Mission",
                    "skill": "python",
                    "challenge": "What is 2 + 2?",
                    "answer": "4"
                }),
                encoding="utf-8"
            )

            errors = validate_missions.validate_path(path)
            self.assertEqual(errors, [])

    def test_accepts_valid_mission_index_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "missions.json"
            path.write_text(
                json.dumps({
                    "missions": [{
                        "id": "demo_mission",
                        "number": 11,
                        "title": "Demo Mission",
                        "skill": "python",
                        "challenge": "What is 2 + 2?",
                        "answer": "4"
                    }]
                }),
                encoding="utf-8"
            )

            errors = validate_missions.validate_path(path)
            self.assertEqual(errors, [])

    def test_accepts_folder_style_mission_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            mission_dir = Path(tmpdir) / "missions"
            mission_dir.mkdir()
            path = mission_dir / "mission02.json"
            path.write_text(
                json.dumps({
                    "id": "demo_folder_mission",
                    "number": 2,
                    "title": "Folder Mission",
                    "skill": "python",
                    "tag": "Python",
                    "philosophy": "A short philosophy note.",
                    "economics": "A short economics note.",
                    "techconcept": "A short tech note.",
                    "lesson": "A short lesson note.",
                    "challenge": "What is 2 + 2?",
                    "hint": "Think carefully.",
                    "answer": ["4"],
                    "answertype": "exact",
                    "honorreward": 20,
                    "bonusfirsttry": 5
                }),
                encoding="utf-8"
            )

            errors = validate_missions.validate_path(path)
            self.assertEqual(errors, [])

    def test_reports_missing_required_fields(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "mission.json"
            path.write_text(json.dumps({"id": "broken"}), encoding="utf-8")

            errors = validate_missions.validate_path(path)
            self.assertTrue(any("Missing required field" in error for error in errors))

    def test_rejects_invalid_answer_shape_and_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            mission_dir = Path(tmpdir) / "missions"
            mission_dir.mkdir()
            mission = {
                "id": "duplicate",
                "number": 1,
                "title": "Test",
                "skill": "python",
                "tag": "Python",
                "philosophy": "A note.",
                "economics": "A note.",
                "techconcept": "A note.",
                "lesson": "A note.",
                "challenge": "Answer.",
                "hint": "A hint.",
                "answer": [3],
                "answertype": "partial",
                "honorreward": 20,
                "bonusfirsttry": 5,
            }
            index = mission_dir / "missions.json"
            index.write_text(
                json.dumps({"missions": [mission, mission]}),
                encoding="utf-8",
            )

            errors = validate_missions.validate_path(index)

            self.assertTrue(any("'answer' lists" in error for error in errors))
            self.assertTrue(any("'answertype'" in error for error in errors))
            self.assertTrue(any("IDs must be unique" in error for error in errors))

    def test_reports_index_folder_content_mismatch(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            mission_dir = Path(tmpdir) / "missions"
            mission_dir.mkdir()
            mission = {
                "id": "demo",
                "number": 1,
                "title": "Folder title",
                "skill": "python",
                "tag": "Python",
                "philosophy": "A note.",
                "economics": "A note.",
                "techconcept": "A note.",
                "lesson": "A note.",
                "challenge": "Answer.",
                "hint": "A hint.",
                "answer": "yes",
                "answertype": "exact",
                "honorreward": 20,
                "bonusfirsttry": 5,
            }
            (mission_dir / "mission01.json").write_text(
                json.dumps(mission), encoding="utf-8"
            )
            indexed_mission = dict(mission, title="Different index title")
            index_path = mission_dir / "missions.json"
            index_path.write_text(
                json.dumps({"missions": [indexed_mission]}),
                encoding="utf-8",
            )

            errors = validate_missions.validate_index_parity(index_path)

            self.assertTrue(any("do not exactly match" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
