from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


ROSTER_COLUMNS = frozenset({"team_member_id", "display_name", "active"})
UPDATE_COLUMNS = frozenset(
    {
        "team_member_id",
        "workstream",
        "accomplishments",
        "blockers_risks",
        "next_week_plan",
        "milestone",
        "target_date",
        "highlight",
    }
)


class CoverageError(ValueError):
    pass


def read_csv_rows(
    path: Path, label: str, required_columns: frozenset[str]
) -> list[tuple[int, dict[str, str]]]:
    try:
        with path.open(encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file, strict=True)
            headers = reader.fieldnames
            if headers is None:
                raise CoverageError(f"{label} CSV '{path}' is missing its header row")

            if any(not header for header in headers):
                raise CoverageError(f"{label} CSV '{path}' contains an empty column name")

            duplicate_headers = sorted(
                header for header in set(headers) if headers.count(header) > 1
            )
            if duplicate_headers:
                raise CoverageError(
                    f"{label} CSV '{path}' has duplicate columns: "
                    f"{', '.join(duplicate_headers)}"
                )

            missing_columns = sorted(required_columns.difference(headers))
            if missing_columns:
                raise CoverageError(
                    f"{label} CSV '{path}' is missing required columns: "
                    f"{', '.join(missing_columns)}"
                )

            rows: list[tuple[int, dict[str, str]]] = []
            for row in reader:
                row_number = reader.line_num
                if None in row:
                    raise CoverageError(
                        f"{label} CSV '{path}' row {row_number} has more fields "
                        "than its header"
                    )
                if any(value is None for value in row.values()):
                    raise CoverageError(
                        f"{label} CSV '{path}' row {row_number} has fewer fields "
                        "than its header"
                    )

                clean_row = {
                    column: value
                    for column, value in row.items()
                    if column is not None and value is not None
                }
                rows.append((row_number, clean_row))
            return rows
    except CoverageError:
        raise
    except (OSError, UnicodeError, csv.Error) as error:
        raise CoverageError(f"could not read {label} CSV '{path}': {error}") from error


def load_roster(path: Path) -> tuple[dict[str, tuple[str, bool]], list[str]]:
    rows = read_csv_rows(path, "roster", ROSTER_COLUMNS)
    members: dict[str, tuple[str, bool]] = {}
    active_ids: list[str] = []

    for row_number, row in rows:
        member_id = row["team_member_id"]
        display_name = row["display_name"]
        active_value = row["active"]

        if not member_id.strip():
            raise CoverageError(
                f"roster CSV '{path}' row {row_number} has a blank team_member_id"
            )
        if not display_name.strip():
            raise CoverageError(
                f"roster CSV '{path}' row {row_number} has a blank display_name"
            )
        if member_id in members:
            raise CoverageError(
                f"roster CSV '{path}' row {row_number} duplicates "
                f"team_member_id {member_id!r}"
            )
        if active_value not in {"true", "false"}:
            raise CoverageError(
                f"roster CSV '{path}' row {row_number} has invalid active value "
                f"{active_value!r}; use exactly 'true' or 'false'"
            )

        is_active = active_value == "true"
        members[member_id] = (display_name, is_active)
        if is_active:
            active_ids.append(member_id)

    return members, active_ids


def load_update_ids(path: Path, members: dict[str, tuple[str, bool]]) -> set[str]:
    rows = read_csv_rows(path, "weekly updates", UPDATE_COLUMNS)
    update_ids: set[str] = set()

    for row_number, row in rows:
        member_id = row["team_member_id"]
        if not member_id.strip():
            raise CoverageError(
                f"weekly updates CSV '{path}' row {row_number} has a blank "
                "team_member_id"
            )
        if member_id in update_ids:
            raise CoverageError(
                f"weekly updates CSV '{path}' row {row_number} duplicates "
                f"team_member_id {member_id!r}"
            )

        member = members.get(member_id)
        if member is None:
            raise CoverageError(
                f"weekly updates CSV '{path}' row {row_number} has unknown "
                f"team_member_id {member_id!r}"
            )
        if not member[1]:
            raise CoverageError(
                f"weekly updates CSV '{path}' row {row_number} uses inactive "
                f"team_member_id {member_id!r}"
            )

        update_ids.add(member_id)

    return update_ids


def calculate_coverage(roster_path: Path, updates_path: Path) -> dict[str, object]:
    members, active_ids = load_roster(roster_path)
    update_ids = load_update_ids(updates_path, members)
    missing_ids = [member_id for member_id in active_ids if member_id not in update_ids]

    return {
        "active_member_count": len(active_ids),
        "received_update_count": len(update_ids),
        "missing_update_count": len(missing_ids),
        "missing_members": [
            {
                "team_member_id": member_id,
                "display_name": members[member_id][0],
            }
            for member_id in missing_ids
        ],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Compare active team members in a roster CSV with submitted weekly "
            "update IDs."
        )
    )
    parser.add_argument("roster_csv", type=Path, help="path to team_roster.csv")
    parser.add_argument(
        "weekly_updates_csv", type=Path, help="path to weekly_updates.csv"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = calculate_coverage(args.roster_csv, args.weekly_updates_csv)
    except CoverageError as error:
        print(f"calculate_roster_coverage.py: error: {error}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
