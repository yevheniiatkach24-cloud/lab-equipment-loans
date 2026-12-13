
import json
import sqlite3
from datetime import date, datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

DB_PATH = Path(__file__).with_name("loans.db")

TRANSITIONS = {
    ("Requested", "approve"): "Approved",
    ("Requested", "reject"): "Rejected",
    ("Requested", "unavailable"): "Requested",
    ("Approved", "issue"): "Issued",
    ("Approved", "unavailable"): "Approved",
    ("Issued", "return"): "Returned",
}


def transition_loan(status, event):
    key = (status, event)
    if key not in TRANSITIONS:
        raise ValueError(f"Transition not allowed: {status} -> {event}")
    return TRANSITIONS[key]


def connect_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    with connect_db() as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                student_group TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS lab_assistants (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            );

            CREATE TABLE IF NOT EXISTS equipment_categories (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                description TEXT
            );

            CREATE TABLE IF NOT EXISTS equipment (
                id INTEGER PRIMARY KEY,
                category_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                inventory_number TEXT NOT NULL UNIQUE,
                description TEXT,
                condition TEXT NOT NULL,
                FOREIGN KEY (category_id) REFERENCES equipment_categories(id)
            );

            CREATE TABLE IF NOT EXISTS loans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                lab_assistant_id INTEGER,
                equipment_id INTEGER NOT NULL,
                requested_at TEXT NOT NULL,
                start_date TEXT NOT NULL,
                due_date TEXT NOT NULL,
                returned_at TEXT,
                status TEXT NOT NULL CHECK (
                    status IN ('Requested', 'Approved', 'Issued', 'Returned', 'Rejected')
                ),
                FOREIGN KEY (student_id) REFERENCES students(id),
                FOREIGN KEY (lab_assistant_id) REFERENCES lab_assistants(id),
                FOREIGN KEY (equipment_id) REFERENCES equipment(id)
            );
        """)

        db.execute("""
            INSERT OR IGNORE INTO students (id, name, email, student_group)
            VALUES (1, 'Test Student', 'student@example.com', 'IPZ-33')
        """)
        db.execute("""
            INSERT OR IGNORE INTO equipment_categories (id, name, description)
            VALUES (1, 'Laboratory equipment', 'General laboratory equipment')
        """)
        db.execute("""
            INSERT OR IGNORE INTO equipment
            (id, category_id, name, inventory_number, description, condition)
            VALUES (1, 1, 'Digital Multimeter', 'LAB-001',
                    'Digital measuring device', 'Good')
        """)


def equipment_is_available(db, equipment_id, start_date, due_date):
    row = db.execute("""
        SELECT COUNT(*) AS total
        FROM loans
        WHERE equipment_id = ?
          AND status IN ('Requested', 'Approved', 'Issued')
          AND start_date <= ?
          AND due_date >= ?
    """, (equipment_id, due_date, start_date)).fetchone()
    return row["total"] == 0


def create_loan(data):
    required = ("studentId", "equipmentId", "startDate", "dueDate")
    if any(field not in data for field in required):
        raise ValueError("Required fields: studentId, equipmentId, startDate, dueDate")

    try:
        start = date.fromisoformat(data["startDate"])
        due = date.fromisoformat(data["dueDate"])
    except (TypeError, ValueError):
        raise ValueError("Dates must use YYYY-MM-DD format")

    if due <= start:
        raise ValueError("Due date must be later than start date")

    with connect_db() as db:
        student = db.execute(
            "SELECT id FROM students WHERE id = ?", (data["studentId"],)
        ).fetchone()
        equipment = db.execute(
            "SELECT id FROM equipment WHERE id = ?", (data["equipmentId"],)
        ).fetchone()

        if student is None:
            raise ValueError("Student not found")
        if equipment is None:
            raise ValueError("Equipment not found")

        if not equipment_is_available(
            db, data["equipmentId"], start.isoformat(), due.isoformat()
        ):
            raise RuntimeError("Equipment is unavailable for the requested period")

        cursor = db.execute("""
            INSERT INTO loans
            (student_id, equipment_id, requested_at, start_date, due_date, status)
            VALUES (?, ?, ?, ?, ?, 'Requested')
        """, (
            data["studentId"],
            data["equipmentId"],
            datetime.now(timezone.utc).isoformat(),
            start.isoformat(),
            due.isoformat()
        ))

        loan = db.execute(
            "SELECT * FROM loans WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
        return dict(loan)


class LoanHandler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/loans":
            self.send_json(404, {"error": "Endpoint not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length))
            loan = create_loan(data)
            self.send_json(201, loan)
        except RuntimeError as error:
            self.send_json(409, {"error": str(error)})
        except (ValueError, json.JSONDecodeError) as error:
            self.send_json(400, {"error": str(error)})

    def do_GET(self):
        if not self.path.startswith("/loans/"):
            self.send_json(404, {"error": "Endpoint not found"})
            return

        try:
            loan_id = int(self.path.split("/")[-1])
            with connect_db() as db:
                loan = db.execute(
                    "SELECT * FROM loans WHERE id = ?", (loan_id,)
                ).fetchone()

            if loan is None:
                self.send_json(404, {"error": "Loan not found"})
            else:
                self.send_json(200, dict(loan))
        except ValueError:
            self.send_json(400, {"error": "Invalid loan ID"})


if __name__ == "__main__":
    init_db()
    server = HTTPServer(("localhost", 8000), LoanHandler)
    print("Loan API is running at http://localhost:8000")
    server.serve_forever()
