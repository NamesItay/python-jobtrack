from __future__ import annotations

import argparse
import sys

from jobtrack.models import ALLOWED_STATUSES, Application
from jobtrack.service import (
    add_application,
    export_csv,
    list_applications,
    search_applications,
    status_statistics,
    update_status,
)
from jobtrack.utils import get_db_path, print_table


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="jobtrack",
        description="Track job applications from the command line.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new job application")
    add_parser.add_argument("--company", required=True)
    add_parser.add_argument("--role", required=True)
    add_parser.add_argument("--status", default="APPLIED", choices=sorted(ALLOWED_STATUSES))
    add_parser.add_argument("--date", default=None, help="Applied date in YYYY-MM-DD format")
    add_parser.add_argument("--link", default="")
    add_parser.add_argument("--notes", default="")

    list_parser = subparsers.add_parser("list", help="List applications")
    list_parser.add_argument("--status", choices=sorted(ALLOWED_STATUSES))

    update_parser = subparsers.add_parser("update-status", help="Update application status")
    update_parser.add_argument("id", type=int)
    update_parser.add_argument("status", choices=sorted(ALLOWED_STATUSES))

    search_parser = subparsers.add_parser("search", help="Search by company or role")
    search_parser.add_argument("query")

    subparsers.add_parser("stats", help="Show status statistics")

    export_parser = subparsers.add_parser("export", help="Export applications to CSV")
    export_parser.add_argument("output", help="Output CSV path")

    return parser


def _print_applications(applications) -> None:
    rows = [
        [
            item.application_id,
            item.company,
            item.role,
            item.status,
            item.applied_at,
        ]
        for item in applications
    ]
    print_table(["ID", "Company", "Role", "Status", "Applied At"], rows)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    db_path = get_db_path()

    try:
        if args.command == "add":
            application = Application.create(
                company=args.company,
                role=args.role,
                status=args.status,
                applied_at=args.date,
                link=args.link,
                notes=args.notes,
            )
            new_id = add_application(db_path, application)
            print(f"Application added with ID {new_id}.")
            return 0

        if args.command == "list":
            _print_applications(list_applications(db_path, args.status))
            return 0

        if args.command == "update-status":
            found = update_status(db_path, args.id, args.status)
            if not found:
                print(f"Application ID {args.id} was not found.", file=sys.stderr)
                return 1
            print(f"Application ID {args.id} updated to {args.status}.")
            return 0

        if args.command == "search":
            _print_applications(search_applications(db_path, args.query))
            return 0

        if args.command == "stats":
            stats = status_statistics(db_path)
            rows = [[status, amount] for status, amount in sorted(stats.items())]
            print_table(["Status", "Count"], rows)
            return 0

        if args.command == "export":
            amount = export_csv(db_path, args.output)
            print(f"Exported {amount} applications to {args.output}.")
            return 0

        parser.print_help()
        return 1

    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
