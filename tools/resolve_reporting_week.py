from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


try:
    ASIA_KOLKATA = ZoneInfo("Asia/Kolkata")
except ZoneInfoNotFoundError:
    # Windows may not have IANA timezone data; India currently uses UTC+05:30
    # year-round, so this fallback keeps contemporary reporting deterministic.
    ASIA_KOLKATA = timezone(timedelta(hours=5, minutes=30), name="Asia/Kolkata")


def parse_as_of(value: str) -> datetime:
    if not any(separator in value for separator in ("T", "t", " ")):
        raise ValueError(
            f"invalid --as-of timestamp {value!r}; expected an ISO 8601 date and time"
        )

    try:
        reference = datetime.fromisoformat(value)
    except ValueError as error:
        raise ValueError(
            f"invalid --as-of timestamp {value!r}; expected ISO 8601 format"
        ) from error

    if reference.tzinfo is None:
        reference = reference.replace(tzinfo=ASIA_KOLKATA)

    return reference.astimezone(ASIA_KOLKATA)


def previous_completed_week(as_of: datetime) -> tuple[date, date]:
    if as_of.tzinfo is None or as_of.utcoffset() is None:
        raise ValueError("reference timestamp must include a timezone")

    local_date = as_of.astimezone(ASIA_KOLKATA).date()
    current_week_monday = local_date - timedelta(days=local_date.weekday())
    week_start = current_week_monday - timedelta(days=7)
    week_end = week_start + timedelta(days=6)
    return week_start, week_end


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Resolve the previous completed Monday-Sunday reporting week in "
            "Asia/Kolkata. Naive --as-of timestamps are treated as local "
            "Asia/Kolkata time."
        )
    )
    parser.add_argument(
        "--as-of",
        help="optional ISO 8601 reference timestamp for reproducible resolution",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        reference = (
            parse_as_of(args.as_of)
            if args.as_of is not None
            else datetime.now(ASIA_KOLKATA)
        )
        week_start, week_end = previous_completed_week(reference)
    except ValueError as error:
        print(f"resolve_reporting_week.py: error: {error}", file=sys.stderr)
        return 2

    project_root = Path(__file__).resolve().parent.parent
    input_folder = project_root / "input" / "weeks" / week_start.isoformat()
    result = {
        "week_start": week_start.isoformat(),
        "week_end": week_end.isoformat(),
        "input_folder": str(input_folder),
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
