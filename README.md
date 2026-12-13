# Lab Equipment Loans

- Student: Ткач Євгенія Василівна
- Group: ІПЗ-33

## System Description

Lab Equipment Loans is a system for managing laboratory equipment loans at a university. Students use the system to browse available equipment, submit loan requests and track their loans. Lab assistants use the system to manage equipment, approve requests and record equipment returns. The system replaces manual records and helps prevent equipment conflicts, missing items and overdue returns.

## System Facts

| Item | Description |
|---|---|
| System name | Lab Equipment Loans |
| Human roles | Student, Lab Assistant |
| Main use case | Request Equipment Loan |
| Main entity | Loan |
| Loan states | Requested, Approved, Issued, Returned, Rejected |
| External system | University Sign-in |

## Business Rules

| ID | Rule |
|---|---|
| BR1 | Only authenticated students can submit equipment loan requests. |
| BR2 | Equipment can only be issued if it is available. |
