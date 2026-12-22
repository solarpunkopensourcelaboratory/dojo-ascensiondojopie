import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import dojo_classroom


class MissionSchemaCompatibilityTests(unittest.TestCase):
    def test_load_missions_reads_the_canonical_index(self):
        missions = dojo_classroom.load_missions()

        self.assertEqual(len(missions), 10)
        self.assertEqual(missions[0]["id"], "git_system_grounding")

    def test_answer_matching_supports_strings_lists_and_match_modes(self):
        self.assertTrue(dojo_classroom.validate_answer(
            "  CLASS  ", "class", "exact"
        ))
        self.assertTrue(dojo_classroom.validate_answer(
            "The command is GIT CLONE", ["git clone", "clone"], "contains"
        ))
        self.assertFalse(dojo_classroom.validate_answer(
            "classroom", "class", "exact"
        ))
        self.assertFalse(dojo_classroom.validate_answer(
            "class", "class", "unsupported"
        ))

    def test_core_mission_fixtures_use_supported_answer_shapes(self):
        mission_dir = Path(dojo_classroom.__file__).resolve().parent / "missions"
        expected = {
            "mission01.json": (str, "contains"),
            "mission09.json": (list, "exact"),
            "mission10.json": (list, "contains"),
        }

        for filename, (answer_type, match_type) in expected.items():
            with self.subTest(mission=filename):
                mission = json.loads(
                    (mission_dir / filename).read_text(encoding="utf-8")
                )
                self.assertIs(type(mission["answer"]), answer_type)
                self.assertEqual(mission["answertype"], match_type)
                submitted = (
                    mission["answer"][0]
                    if isinstance(mission["answer"], list)
                    else mission["answer"]
                )
                self.assertTrue(
                    dojo_classroom.validate_answer(
                        submitted,
                        mission["answer"],
                        mission["answertype"],
                    )
                )

    def test_legacy_and_v1_rewards_are_awarded_once_with_first_try_bonus(self):
        mission = {
            "id": "demo_mission",
            "number": 1,
            "title": "Demo Mission",
            "philosophy": "A note.",
            "economics": "A note.",
            "techconcept": "Legacy technical concept.",
            "lesson": "V1 lesson.",
            "challenge": "Type the answer.",
            "hint": "A helpful hint.",
            "answer": ["accepted answer"],
            "answertype": "exact",
            "skill": "python",
            "honorreward": 25,
            "honor_base": 90,
            "bonusfirsttry": 5,
        }

        with tempfile.TemporaryDirectory() as tmpdir:
            original_save_file = dojo_classroom.SAVE_FILE
            dojo_classroom.SAVE_FILE = Path(tmpdir) / "save.json"
            self.addCleanup(
                setattr, dojo_classroom, "SAVE_FILE", original_save_file
            )
            player = dojo_classroom.Player("Actor")

            with patch.object(dojo_classroom, "wait"), \
                    patch.object(
                        dojo_classroom,
                        "run_code_challenge",
                        return_value=(True, True),
                    ) as challenge, \
                    patch.object(dojo_classroom, "journal_reflection"), \
                    patch("builtins.print") as output:
                dojo_classroom.execute_mission(mission, player)
                dojo_classroom.execute_mission(mission, player)

            self.assertEqual(player.honor, 30)
            self.assertEqual(player.skills["python"], 1)
            challenge.assert_any_call(
                "Type the answer.",
                ["accepted answer"],
                "exact",
                "A helpful hint.",
            )
            self.assertTrue(
                any(
                    "V1 lesson." in str(call)
                    for call in output.call_args_list
                )
            )

    def test_honor_base_remains_a_fallback_for_older_mission_data(self):
        mission = {
            "id": "legacy_mission",
            "number": 2,
            "title": "Legacy Mission",
            "philosophy": "A note.",
            "economics": "A note.",
            "techconcept": "Legacy concept.",
            "challenge": "Type the answer.",
            "hint": "A helpful hint.",
            "answer": "yes",
            "skill": "python",
            "honor_base": 12,
        }

        with tempfile.TemporaryDirectory() as tmpdir:
            original_save_file = dojo_classroom.SAVE_FILE
            dojo_classroom.SAVE_FILE = Path(tmpdir) / "save.json"
            self.addCleanup(
                setattr, dojo_classroom, "SAVE_FILE", original_save_file
            )
            player = dojo_classroom.Player("Actor")

            with patch.object(dojo_classroom, "wait"), \
                    patch.object(
                        dojo_classroom,
                        "run_code_challenge",
                        return_value=(True, False),
                    ) as challenge, \
                    patch.object(dojo_classroom, "journal_reflection"), \
                    patch("builtins.print"):
                dojo_classroom.execute_mission(mission, player)

            self.assertEqual(player.honor, 12)
            challenge.assert_called_once_with(
                "Type the answer.", "yes", "contains", "A helpful hint."
            )


if __name__ == "__main__":
    unittest.main()
