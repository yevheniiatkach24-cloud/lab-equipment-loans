# Lab 4 — Architecture

The architecture model is defined in [workspace.dsl](workspace.dsl). Both diagrams below are exported from this model.

## System context view

![System context view](context.svg)

## Container view

![Container view](containers.svg)

## Container descriptions

| Container | Technology | What it is responsible for |
|---|---|---|
| Web App | HTML, CSS, JavaScript (Browser) | Provides the interface for students and laboratory assistants to browse equipment, submit requests and manage loans. |
| API | Python | Validates loan requests, applies business rules, checks equipment availability and manages loan statuses. |
| Database | SQLite | Stores student and laboratory assistant data, equipment, categories and loan records. |

## ADR-001 — Use a three-container architecture

**Status:** accepted

**Context.** The system must allow students to browse available equipment and submit loan requests, while laboratory assistants review requests and manage equipment issue and return. The architecture must support the business rule that the same equipment cannot have more than one active loan at a time.

**Decision.** The system uses a browser-based Web App, a Python API and an SQLite database. The Web App communicates with the API using JSON/HTTP. The API applies business rules and reads or writes data in the database using SQL.

**Consequences.**

- ✓ The user interface, business logic and data storage are separated, making the system easier to maintain and test.
- ✓ The API centralizes validation and equipment availability checks.
- ✗ The system requires communication between separate containers, which adds some implementation complexity.

**Alternatives that were rejected.** A single application without separate API and database layers was rejected because it would make business logic and data storage harder to maintain independently.
