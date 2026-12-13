
# Lab 3 — Behavior

## Sequence diagram: UC2 Request Equipment Loan

```mermaid
sequenceDiagram
    actor Student
    participant Web as Web App
    participant API
    participant DB as Database

    Student->>Web: Submit loan request
    Web->>API: POST /loans
    API->>DB: Check equipment availability
    DB-->>API: Return availability

    alt Equipment is unavailable
        API-->>Web: 409 Conflict
        Web-->>Student: Show unavailable message
    else Loan period is invalid
        API-->>Web: 400 Bad Request
        Web-->>Student: Ask to correct dates
    else Request is valid
        API->>DB: Save loan with status Requested
        DB-->>API: Return saved loan
        API-->>Web: 201 Created
        Web-->>Student: Show confirmation
    end
```

### Use case mapping

| Use case step | Message in the diagram |
|---|---|
| Steps 1-4: Browse equipment, select an item and specify the loan period | Student selects equipment and loan period |
| Step 5: Submit the loan request | Submit loan request, POST /loans |
| Step 6: Validate the request | Check equipment availability |
| Step 7: Create the loan record | Save loan with status Requested |
| Step 8: Display confirmation | Show confirmation |
| Extension 6a: Equipment is unavailable | 409 Conflict |
| Extension 6b: Loan period is invalid | 400 Bad Request |

## State machine: Loan

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Requested : submitRequest

    Requested --> Approved : approve [equipment is available] / notifyStudent
    Requested --> Requested : approve [equipment is unavailable] / notifyStudent
    Requested --> Rejected : reject / notifyStudent

    Approved --> Issued : issue [equipment is available] / recordIssue
    Approved --> Approved : issue [equipment is unavailable] / notifyLabAssistant

    Issued --> Returned : returnEquipment / updateEquipmentAvailability

    Returned --> [*]
    Rejected --> [*]
```

The states are the values of the LoanStatus enumeration in the [class diagram](../2-structure/README.md).

## State-event table

| State / Event | approve | reject | issue | returnEquipment |
|---|---|---|---|---|
| Requested | → Approved, if available; otherwise remains Requested | → Rejected | reject | n/a |
| Approved | ignore | reject | → Issued, if available; otherwise remains Approved | reject |
| Issued | reject | reject | ignore | → Returned |
| Returned | reject | reject | reject | ignore |
| Rejected | reject | ignore | reject | n/a |

## Findings

| # | Cell | What the table showed | Decision |
|---|---|---|---|
| F1 | Approved × issue | Equipment may become unavailable after a request has been approved but before it is issued. | The system checks availability again when issuing equipment. If it is unavailable, the issue operation is rejected and the loan remains Approved. |

## Tests that follow from the model

| Test | Events | Expected result | Covers |
|---|---|---|---|
| TC1 | submitRequest, approve, issue, returnEquipment | Requested → Approved → Issued → Returned | Main path |
| TC2 | approve when equipment is unavailable | Operation is rejected; state remains Requested | Approval guard |
| TC3 | issue when equipment is unavailable | Operation is rejected; state remains Approved | Finding F1 |
