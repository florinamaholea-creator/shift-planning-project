# Project Plan

## Scope

The project covers the planning of a shift management app for the coffee shop and a small prototype of its core logic.
The prototype is a small Flask web app that shows how shifts and rules work. Approvals are planned for Sprint 2. It is not a finished product.

**In scope:** schedule overview, leave and shift change requests, manager approval, manager editing, rule checks.
**Out of scope for now:** see "Won't have" below.

## Feature prioritisation (MoSCoW)

> **The proof of concept covers Sprint 1:** login, role-based permissions, weekly schedule, manager editing, rule checks and coverage checks.
> **Requests, approvals and BR-07 (no shifts during approved leave) are planned for Sprint 2.**
> Business rules: see [business-rules.md](business-rules.md).

### Must have

- Login screen and role-based permissions
- Weekly schedule overview
- Employee leave requests (holiday, sick leave, day off) and shift change requests
- Manager approval and rejection of requests
- Automatic validation of scheduling rules
- Basic staff coverage validation

### Should have

- Emergency shift change requests
- Monthly working hours per employee
- Tracking the status of submitted requests
- Bank holidays marked in the calendar

### Could have

- Email and in-app notifications
- Schedule change history
- Employee shift preferences

### Won't have (for now)

- Payroll or salary calculation
- Integration with the cash register or sales data
- Automatic shift swaps between employees without the manager
- Support for several coffee shop locations
- Clock-in / clock-out time tracking

## Timeline and milestones

| Week | Milestone | Output |
|------|-----------|--------|
| 1 | Kick-off and problem definition | `docs/problem.md`, Jira board set up |
| 2 | Requirements and priorities | `docs/plan.md`, user stories in Jira |
| 3 | Data model and basic design | Data model, screen sketches |
| 4 | Prototype of the scheduling logic | `prototype/shifts.py` |
| 5 | Testing and review | Rule checks tested, feedback included |
| 6 | Final delivery | Report, video, README up to date |

## Data model

A simple view of the main pieces of data and how they connect.

**Employee**
- id (unique)
- name
- roles (barista, cashier)
- is_manager (yes / no)

**Shift**
- date
- type (morning, afternoon, weekend)
- start time, end time
- employee id
- role on that shift (barista or cashier)

**Request**
- id
- employee id
- type (holiday, sick leave, day off, shift change, emergency shift change)
- date(s)
- reason
- status (pending, approved, rejected)
- decided by (manager id)

**Bank holiday**
- date
- name

**Rules** (fixed in the app)
- no two consecutive shifts
- at least one day off after six consecutive working days
- only the manager edits the schedule

How they connect: one **Employee** has many **Shifts** and many **Requests**. Each **Request** is decided by the manager.
