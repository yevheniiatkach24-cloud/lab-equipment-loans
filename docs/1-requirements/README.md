
# Lab 1 — Requirements

## Use case diagram

![Use case diagram](use-case-diagram.svg)

Source: [use-case-diagram.puml](use-case-diagram.puml)

| Actor | Kind | What they want from the system |
|---|---|---|
| Student | primary, a person | Browse equipment and request loans |
| Lab Assistant | primary, a person | Manage equipment and process loan requests |
| University Sign-in | supporting, an external system | Authenticate university students |

## Use case specification: UC1 Request Equipment Loan

| Field | Content |
|---|---|
| Primary actor | Student |
| Level | user goal |
| Precondition | The student is authenticated and has access to the system. |
| Success guarantee | A loan request is created with the status Requested. |

**Main success scenario**

1. Student opens the equipment catalog.
2. System displays available equipment.
3. Student selects the required equipment.
4. Student specifies the loan period.
5. Student submits the loan request.
6. System validates the request.
7. System creates a loan record with the status Requested.
8. System displays a confirmation message.

**Extensions**

- **2a.** No equipment is available: The system informs the student. The use case ends.
- **6a.** The selected equipment is unavailable for the requested period: The system displays an error. The use case ends.
- **6b.** The loan period is invalid: The system asks the student to correct the dates. The use case continues at step 4.

**Words used above.**

- Loan — a temporary issue of laboratory equipment to a student.
- Available equipment — equipment that is not currently issued and can be borrowed.
