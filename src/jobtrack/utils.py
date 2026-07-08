from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB_PATH = PROJECT_ROOT / "data" / "jobtrack.db"


def get_db_path() -> Path:
    """Allows tests/users to override the database location with an environment variable."""
    return Path(os.environ.get("JOBTRACK_DB", DEFAULT_DB_PATH))


def print_table(headers: list[str], rows: list[list[object]]) -> None:
    """Prints a small ASCII table without external dependencies."""
    if not rows:
        print("No results found.")
        return

    table = [[str(value) for value in row] for row in rows]
    widths = [len(header) for header in headers]

    for row in table:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(value))

    header_line = " | ".join(header.ljust(widths[index]) for index, header in enumerate(headers))
    separator = "-+-".join("-" * width for width in widths)

    print(header_line)
    print(separator)
    for row in table:
        print(" | ".join(value.ljust(widths[index]) for index, value in enumerate(row)))
