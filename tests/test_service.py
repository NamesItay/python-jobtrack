from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from jobtrack.models import Application
from jobtrack.service import (
    add_application,
    export_csv,
    list_applications,
    search_applications,
    status_statistics,
    update_status,
)


class JobTrackServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_add_and_list_application(self) -> None:
        app = Application.create(
            company="Google",
            role="Software Intern",
            status="APPLIED",
            applied_at="2026-07-08",
        )
        new_id = add_application(self.db_path, app)

        applications = list_applications(self.db_path)

        self.assertEqual(new_id, 1)
        self.assertEqual(len(applications), 1)
        self.assertEqual(applications[0].company, "Google")
        self.assertEqual(applications[0].role, "Software Intern")

    def test_update_status(self) -> None:
        app = Application.create("Microsoft", "Backend Developer", "APPLIED", "2026-07-08")
        new_id = add_application(self.db_path, app)

        updated = update_status(self.db_path, new_id, "INTERVIEW")
        applications = list_applications(self.db_path)

        self.assertTrue(updated)
        self.assertEqual(applications[0].status, "INTERVIEW")

    def test_search_applications(self) -> None:
        add_application(self.db_path, Application.create("Apple", "iOS Developer", "INTERESTED"))
        add_application(self.db_path, Application.create("Amazon", "Data Engineer", "APPLIED"))

        results = search_applications(self.db_path, "data")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].company, "Amazon")

    def test_status_statistics(self) -> None:
        add_application(self.db_path, Application.create("A", "Role 1", "APPLIED"))
        add_application(self.db_path, Application.create("B", "Role 2", "APPLIED"))
        add_application(self.db_path, Application.create("C", "Role 3", "REJECTED"))

        stats = status_statistics(self.db_path)

        self.assertEqual(stats["APPLIED"], 2)
        self.assertEqual(stats["REJECTED"], 1)

    def test_export_csv(self) -> None:
        add_application(self.db_path, Application.create("Nvidia", "C Developer", "APPLIED"))
        output_path = Path(self.temp_dir.name) / "out" / "applications.csv"

        exported = export_csv(self.db_path, output_path)

        self.assertEqual(exported, 1)
        self.assertTrue(output_path.exists())
        self.assertIn("Nvidia", output_path.read_text(encoding="utf-8"))

    def test_invalid_status_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            Application.create("Company", "Role", "BAD_STATUS")


if __name__ == "__main__":
    unittest.main()
