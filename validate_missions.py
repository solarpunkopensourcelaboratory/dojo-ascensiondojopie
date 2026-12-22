#!/usr/bin/env python3
"""Tiny mission validation helper for contributors."""

import json
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "id",
    "number",
    "title",
    "skill",
    "challenge",
    "answer",
]

V1_REQUIRED_FIELDS = [
    "id",
    "number",
    "title",
    "skill",
    "tag",
    "philosophy",
    "economics",
    "techconcept",
    "lesson",
    "challenge",
    "hint",
    "answer",
    "answertype",
    "honorreward",
    "bonusfirsttry",
]
VALID_ANSWER_TYPES = {"exact", "contains"}


def describe_fix(errors):
    """Return a short, human-friendly summary of what to fix."""
    if not errors:
        return "No issues found."

    if any("Missing required field" in error for error in errors):
        return "Add the missing required fields and keep the mission schema consistent."
    if any("must be" in error for error in errors):
        return "Check the field types so each value matches the expected format."
    if any("should be named" in error for error in errors):
        return "Rename the file to match the repository's mission naming convention."
    return "Review the listed issues and adjust the mission metadata accordingly."


def validate_path(path):
    """Validate a single mission file or a mission index file."""
    path = Path(path)
    errors = []

    if not path.exists():
        return [f"File not found: {path}"]

    if path.is_dir():
        return [f"Path is a directory, not a file: {path}"]

    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Invalid JSON: {exc}"]

    if isinstance(data, dict) and "missions" in data:
        items = data.get("missions", [])
        if not isinstance(items, list):
            return ["'missions' must be a list"]
        records = items
        if path.name != "missions.json":
            errors.append(
                f"Mission index file should be named 'missions.json', found '{path.name}'"
            )
    elif isinstance(data, dict):
        records = [data]
        if path.parent.name == "missions":
            number = data.get("number")
            expected_name = f"mission{int(number):02d}.json" if isinstance(number, int) else ""
            if expected_name and path.name != expected_name:
                errors.append(
                    f"Mission file should be named '{expected_name}', found '{path.name}'"
                )
    else:
        return ["Mission file must contain a JSON object"]

    for index, mission in enumerate(records, 1):
        if not isinstance(mission, dict):
            errors.append(f"Mission #{index} is not an object")
            continue

        is_repository_mission = path.parent.name == "missions"
        required_fields = (
            V1_REQUIRED_FIELDS
            if is_repository_mission
            else REQUIRED_FIELDS
        )

        for field in required_fields:
            if field not in mission:
                errors.append(
                    f"Mission #{index}: Missing required field '{field}'"
                )

        if "number" in mission and (
            not isinstance(mission["number"], int)
            or isinstance(mission["number"], bool)
        ):
            errors.append(f"Mission #{index}: 'number' must be an integer")

        if "id" in mission and not isinstance(mission["id"], str):
            errors.append(f"Mission #{index}: 'id' must be a string")
        elif "id" in mission and not mission["id"].strip():
            errors.append(f"Mission #{index}: 'id' must not be empty")

        if "title" in mission and not isinstance(mission["title"], str):
            errors.append(f"Mission #{index}: 'title' must be a string")

        if "skill" in mission and not isinstance(mission["skill"], str):
            errors.append(f"Mission #{index}: 'skill' must be a string")

        if "challenge" in mission and not isinstance(mission["challenge"], str):
            errors.append(f"Mission #{index}: 'challenge' must be a string")

        if "answer" in mission:
            answer = mission["answer"]
            if not isinstance(answer, (str, list)):
                errors.append(
                    f"Mission #{index}: 'answer' must be a string or list"
                )
            elif isinstance(answer, str) and not answer.strip():
                errors.append(f"Mission #{index}: 'answer' must not be empty")
            elif isinstance(answer, list) and (
                not answer
                or any(not isinstance(item, str) or not item.strip() for item in answer)
            ):
                errors.append(
                    f"Mission #{index}: 'answer' lists must contain non-empty strings"
                )

        if "answertype" in mission:
            answer_type = mission["answertype"]
            if (
                not isinstance(answer_type, str)
                or answer_type not in VALID_ANSWER_TYPES
            ):
                errors.append(
                    f"Mission #{index}: 'answertype' must be 'exact' or 'contains'"
                )

        if "honorreward" in mission and (
            not isinstance(mission["honorreward"], int)
            or isinstance(mission["honorreward"], bool)
        ):
            errors.append(f"Mission #{index}: 'honorreward' must be an integer")

        for field in ("tag", "philosophy", "economics", "techconcept", "lesson", "hint"):
            if field in mission and not isinstance(mission[field], str):
                errors.append(f"Mission #{index}: '{field}' must be a string")

        if "bonusfirsttry" in mission and (
            not isinstance(mission["bonusfirsttry"], int)
            or isinstance(mission["bonusfirsttry"], bool)
        ):
            errors.append(f"Mission #{index}: 'bonusfirsttry' must be an integer")

    ids = [
        mission["id"]
        for mission in records
        if isinstance(mission, dict) and isinstance(mission.get("id"), str)
    ]
    if len(ids) != len(set(ids)):
        errors.append("Mission IDs must be unique within the file")

    return errors


def validate_index_parity(index_path):
    """Require the canonical index to exactly mirror the individual mission files."""
    index_path = Path(index_path)
    mission_dir = index_path.parent
    try:
        index_data = json.loads(index_path.read_text(encoding="utf-8"))
        indexed_missions = index_data["missions"]
        folder_missions = [
            json.loads(path.read_text(encoding="utf-8"))
            for path in sorted(mission_dir.glob("mission*.json"))
            if path.name != index_path.name
        ]
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        return ["Unable to compare mission index with individual mission files"]

    if not isinstance(indexed_missions, list):
        return ["Mission index 'missions' value must be a list"]

    if any(not isinstance(m, dict) for m in indexed_missions + folder_missions):
        return ["Mission index and individual files must contain mission objects"]
    if any(
        not isinstance(m.get("number"), int) or isinstance(m.get("number"), bool)
        for m in indexed_missions + folder_missions
    ):
        return ["Mission index and individual files must have integer numbers"]
    indexed_ids = [m.get("id") for m in indexed_missions]
    folder_ids = [m.get("id") for m in folder_missions]
    if any(not isinstance(mission_id, str) for mission_id in indexed_ids + folder_ids):
        return ["Mission index and individual files must have string IDs"]
    if len(indexed_ids) != len(set(indexed_ids)):
        return ["Mission index contains duplicate IDs"]
    if len(folder_ids) != len(set(folder_ids)):
        return ["Mission files contain duplicate IDs"]

    folder_missions.sort(key=lambda mission: mission["number"])
    indexed_by_id = {m["id"]: m for m in indexed_missions}
    folder_by_id = {m["id"]: m for m in folder_missions}
    if indexed_by_id != folder_by_id or indexed_ids != [
        mission["id"] for mission in folder_missions
    ]:
        return ["Mission index records do not exactly match mission*.json files"]
    return []


def main():
    """CLI entry point for validating mission files."""
    targets = sys.argv[1:]
    if not targets:
        mission_dir = Path("missions")
        targets = [
            str(mission_dir / f"mission{index:02d}.json")
            for index in range(1, 11)
        ] + [str(mission_dir / "missions.json")]

    all_errors = []
    for target in targets:
        errors = validate_path(target)
        if errors:
            print(f"[FAIL] {target}")
            print(f"  What to fix: {describe_fix(errors)}")
            for error in errors:
                print(f"  - {error}")
            all_errors.extend(errors)
        else:
            print(f"[OK] {target}")

    index_targets = [
        Path(target)
        for target in targets
        if Path(target).name == "missions.json"
    ]
    for index_path in index_targets:
        parity_errors = validate_index_parity(index_path)
        if parity_errors:
            print(f"[FAIL] {index_path} parity")
            for error in parity_errors:
                print(f"  - {error}")
            all_errors.extend(parity_errors)

    if all_errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
