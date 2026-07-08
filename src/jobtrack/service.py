from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

from jobtrack.database import connect, init_db
from jobtrack.models import ALLOWED_STATUSES, Application


def _row_to_application(row: sqlite3.Row) -> Application:
    return Application(
        application_id=row["id"],
        company=row["company"],
        role=row["role"],
        status=row["status"],
        applied_at=row["applied_at"],
        link=row["link"],
        notes=row["notes"],
    )


def add_application(db_path: str | Path, application: Application) -> int:
    """Stores a new application and returns its generated ID."""
    with connect(db_path) as conn:
        init_db(conn)
        cursor = conn.execute(
            """
            INSERT INTO applications(company, role, status, applied_at, link, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                application.company,
                application.role,
                application.status,
                application.applied_at,
                application.link,
                application.notes,
            ),
        )
        conn.commit()
        return int(cursor.lastrowid)


def list_applications(db_path: str | Path, status: str | None = None) -> list[Application]:
    """Returns applications ordered by newest first, optionally filtered by status."""
    with connect(db_path) as conn:
        init_db(conn)
        if status:
            normalized_status = status.strip().upper()
            rows = conn.execute(
                """
                SELECT * FROM applications
                WHERE status = ?
                ORDER BY applied_at DESC, id DESC
                """,
                (normalized_status,),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT * FROM applications
                ORDER BY applied_at DESC, id DESC
                """
            ).fetchall()
        return [_row_to_application(row) for row in rows]


def update_status(db_path: str | Path, application_id: int, new_status: str) -> bool:
    """Updates an application status. Returns False if the ID was not found."""
    normalized_status = new_status.strip().upper()
    if normalized_status not in ALLOWED_STATUSES:
        allowed = ", ".join(sorted(ALLOWED_STATUSES))
        raise ValueError(f"status must be one of: {allowed}")

    with connect(db_path) as conn:
        init_db(conn)
        cursor = conn.execute(
            "UPDATE applications SET status = ? WHERE id = ?",
            (normalized_status, application_id),
        )
        conn.commit()
        return cursor.rowcount > 0


def search_applications(db_path: str | Path, query: str) -> list[Application]:
    """Searches by company or role."""
    pattern = f"%{query.strip()}%"
    with connect(db_path) as conn:
        init_db(conn)
        rows = conn.execute(
            """
            SELECT * FROM applications
            WHERE company LIKE ? OR role LIKE ?
            ORDER BY applied_at DESC, id DESC
            """,
            (pattern, pattern),
        ).fetchall()
        return [_row_to_application(row) for row in rows]


def status_statistics(db_path: str | Path) -> dict[str, int]:
    """Counts how many applications exist in each status."""
    with connect(db_path) as conn:
        init_db(conn)
        rows = conn.execute(
            """
            SELECT status, COUNT(*) AS amount
            FROM applications
            GROUP BY status
            ORDER BY status
            """
        ).fetchall()
        return {row["status"]: int(row["amount"]) for row in rows}


def export_csv(db_path: str | Path, output_path: str | Path) -> int:
    """Exports all applications to CSV and returns the number of exported rows."""
    applications = list_applications(db_path)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "company", "role", "status", "applied_at", "link", "notes"])
        for item in applications:
            writer.writerow(
                [
                    item.application_id,
                    item.company,
                    item.role,
                    item.status,
                    item.applied_at,
                    item.link,
                    item.notes,
                ]
            )
    return len(applications)
