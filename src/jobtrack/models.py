from __future__ import annotations

from dataclasses import dataclass
from datetime import date


ALLOWED_STATUSES = {"INTERESTED", "APPLIED", "INTERVIEW", "OFFER", "REJECTED"}


@dataclass(frozen=True)
class Application:
    """Represents one job application in the system."""

    company: str
    role: str
    status: str
    applied_at: str
    link: str = ""
    notes: str = ""
    application_id: int | None = None

    @staticmethod
    def create(
        company: str,
        role: str,
        status: str = "APPLIED",
        applied_at: str | None = None,
        link: str = "",
        notes: str = "",
    ) -> "Application":
        """Factory method that normalizes and validates user input."""
        normalized_status = status.strip().upper()
        chosen_date = applied_at or date.today().isoformat()

        if not company.strip():
            raise ValueError("company cannot be empty")
        if not role.strip():
            raise ValueError("role cannot be empty")
        if normalized_status not in ALLOWED_STATUSES:
            allowed = ", ".join(sorted(ALLOWED_STATUSES))
            raise ValueError(f"status must be one of: {allowed}")

        # Validates YYYY-MM-DD format.
        date.fromisoformat(chosen_date)

        return Application(
            company=company.strip(),
            role=role.strip(),
            status=normalized_status,
            applied_at=chosen_date,
            link=link.strip(),
            notes=notes.strip(),
        )
