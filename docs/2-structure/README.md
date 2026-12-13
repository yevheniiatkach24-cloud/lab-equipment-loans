
# Lab 2 — Structure and data

## Class diagram (domain model)

```mermaid
classDiagram
    direction LR

    class Student {
        name
        email
        group
    }

    class LabAssistant {
        name
        email
    }

    class Equipment {
        name
        inventoryNumber
        description
        condition
    }

    class EquipmentCategory {
        name
        description
    }

    class Loan {
        requestedAt
        startDate
        dueDate
        returnedAt
        status : LoanStatus
    }

    class LoanStatus {
        <<enumeration>>
        Requested
        Approved
        Issued
        Returned
        Rejected
    }

    Student "1" -- "0..*" Loan : submits
    LabAssistant "0..1" -- "0..*" Loan : processes
    Equipment "1" -- "0..*" Loan : is borrowed in
    EquipmentCategory "1" -- "0..*" Equipment : classifies
    Loan ..> LoanStatus
```

How to read it:

- A student can submit zero or many loans; each loan belongs to exactly one student.
- A lab assistant can process zero or many loans; each loan can be processed by zero or one lab assistant.
- One equipment item can appear in zero or many loan records; each loan concerns exactly one equipment item.
- One equipment category can classify zero or many equipment items; each equipment item belongs to exactly one category.

A rule that the diagram cannot show: the same equipment item cannot have more than one active loan at a time.

## ERD

```mermaid
erDiagram
    students ||--o{ loans : submits
    lab_assistants o|--o{ loans : processes
    equipment ||--o{ loans : borrowed_in
    equipment_categories ||--o{ equipment : classifies

    students {
        integer id PK
        text name
        text email UK
        text group
    }

    lab_assistants {
        integer id PK
        text name
        text email UK
    }

    equipment_categories {
        integer id PK
        text name
        text description
    }

    equipment {
        integer id PK
        integer category_id FK
        text name
        text inventory_number UK
        text description
        text condition
    }

    loans {
        integer id PK
        integer student_id FK
        integer lab_assistant_id FK
        integer equipment_id FK
        text requested_at
        text start_date
        text due_date
        text returned_at
        text status
    }
```

## From the class diagram to the ERD

| In the class diagram | In the ERD | Rule used |
|---|---|---|
| class `Student` | table `students` | A class becomes a table with a primary key. |
| class `LabAssistant` | table `lab_assistants` | A class becomes a table with a primary key. |
| class `Equipment` | table `equipment` | A class becomes a table; its attributes become columns. |
| class `EquipmentCategory` | table `equipment_categories` | A class becomes a table with a primary key. |
| class `Loan` | table `loans` | A class becomes a table; its attributes become columns. |
| `Student "1" -- "0..*" Loan` | `loans.student_id` FK | One-to-many: the foreign key is on the many side. |
| `Equipment "1" -- "0..*" Loan` | `loans.equipment_id` FK | One-to-many: the foreign key is on the many side. |
| `EquipmentCategory "1" -- "0..*" Equipment` | `equipment.category_id` FK | One-to-many: the foreign key is on the many side. |
| `LoanStatus` enumeration | `loans.status` | An enumeration becomes a text column with a fixed list of values. |

**A rule the ERD cannot express — and where it will be enforced:**

- The same equipment item cannot have more than one active loan at a time. This rule will be enforced in the application code when approving or issuing a loan.
