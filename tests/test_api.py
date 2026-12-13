import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import api


class LoanApiTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"

        self.db_patch = patch.object(api, "DB_PATH", self.db_path)
        self.db_patch.start()

        api.init_db()

    def tearDown(self):
        self.db_patch.stop()
        self.temp_dir.cleanup()

    def test_allowed_transition(self):
        result = api.transition_loan("Requested", "approve")
        self.assertEqual(result, "Approved")

    def test_refused_transition(self):
        with self.assertRaises(ValueError):
            api.transition_loan("Returned", "issue")

    def test_create_loan_success(self):
        loan = api.create_loan({
            "studentId": 1,
            "equipmentId": 1,
            "startDate": "2027-01-10",
            "dueDate": "2027-01-12"
        })

        self.assertEqual(loan["status"], "Requested")

    def test_unavailable_equipment_is_refused(self):
        data = {
            "studentId": 1,
            "equipmentId": 1,
            "startDate": "2027-01-10",
            "dueDate": "2027-01-12"
        }

        api.create_loan(data)

        with self.assertRaises(RuntimeError):
            api.create_loan(data)

        with api.connect_db() as db:
            count = db.execute(
                "SELECT COUNT(*) FROM loans"
            ).fetchone()[0]

        self.assertEqual(count, 1)


if __name__ == "__main__":
    unittest.main()
