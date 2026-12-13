# Lab 5 — Build and check

## What was built

The main use case UC2 Request Equipment Loan was implemented from an HTTP API request to persistent SQLite database storage.

| File | What it is | Model it follows |
|---|---|---|
| `src/api.py` | HTTP API, loan creation, database operations and availability validation | Lab 1 use case specification |
| `src/api.py` | Database tables and relationships | Lab 2 class diagram and ERD |
| `src/api.py` | Loan creation and request validation | Lab 3 sequence diagram |
| `src/api.py` | Loan status transition table and transition function | Lab 3 state machine |
| `src/api.py` | API, SQLite database and system data processing | Lab 4 container diagram |
| `tests/test_api.py` | Automated tests for allowed and refused transitions and loan creation | Lab 3 state machine and business rules |
| `.gitignore` | Excludes database and temporary Python files | Build configuration |

## How to run it

Requirements:
- Python 3.13.9
- SQLite (included in Python standard library)
- No additional packages required.

Start the API server:

```bash
python3 src/api.py
```

Run automated tests in another Terminal window:

```bash
python3 -m unittest discover -s tests -v
```

Successful request example:

```bash
curl -X POST http://localhost:8000/loans \
-H "Content-Type: application/json" \
-d '{"studentId":1,"equipmentId":1,"startDate":"2027-03-10","dueDate":"2027-03-12"}'
```

The API returns HTTP 201 Created and a loan record with status `Requested`.

Refused request example (using the same equipment and dates again):

```bash
curl -i -X POST http://localhost:8000/loans \
-H "Content-Type: application/json" \
-d '{"studentId":1,"equipmentId":1,"startDate":"2027-03-10","dueDate":"2027-03-12"}'
```

The API returns HTTP 409 Conflict with the message:

`Equipment is unavailable for the requested period`

The refused request is not inserted into the database.

## The state machine in the code

The transitions are defined in one place: `src/api.py`, in the `TRANSITIONS` dictionary. The `transition_loan()` function checks whether a transition is allowed.

```python
TRANSITIONS = {
    ("Requested", "approve"): "Approved",
    ("Requested", "reject"): "Rejected",
    ("Requested", "unavailable"): "Requested",
    ("Approved", "issue"): "Issued",
    ("Approved", "unavailable"): "Approved",
    ("Issued", "return"): "Returned",
}


def transition_loan(status, event):
    key = (status
