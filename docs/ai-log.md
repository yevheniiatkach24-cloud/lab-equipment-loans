
## Lab 1 — Requirements

- Asked AI to review the system description, use case diagram and use case specification.
- Accepted suggestions about structuring the requirements and alternative flows.
- Reviewed the final content and checked the diagram.

## Lab 2 — Structure and data

- Asked AI to help create a domain class diagram and an ERD for the Lab Equipment Loans system.
- Accepted: the proposed classes, attributes, relationships, multiplicities and database tables.
- Reviewed the diagrams and mapping table against the lab requirements.

## Lab 3 — Behavior

- Used AI to prepare and review the sequence diagram, state machine, state-event table and test cases.
- Checked the diagrams against the use case from Lab 1 and the class model from Lab 2.
- Documented the equipment availability check before issuing a loan.

## Lab 4 — Architecture

- Used AI assistance to prepare and review the Structurizr DSL model.
- Created the system context and container views.
- Used AI assistance to prepare the container descriptions and ADR-001.
- Checked consistency with the actors from Lab 1 and the sequence diagram from Lab 3.
- Reviewed the architecture decisions and their consequences.

## Lab 5 — Build and check

- Used AI assistance to plan the Python HTTP API and SQLite database implementation.
- Generated and reviewed the loan creation logic, equipment availability validation and state transition table.
- Created automated tests for allowed and refused transitions, successful loan creation and unavailable equipment.
- Used AI assistance to prepare the Lab 5 report and compare the implementation with models from Labs 1–4.
- Ran the tests locally using Python 3.13.9. All 4 tests passed.
- Verified successful HTTP request (201 Created), refused request (409 Conflict) and SQLite data persistence.
