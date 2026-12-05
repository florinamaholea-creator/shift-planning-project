# Project Plan

## Scope

The project covers the planning of a shift management app for the coffee shop and a small prototype of its core logic.
The prototype shows how shifts, rules and approvals work. It is not a finished product.

**In scope:** schedule overview, leave and shift change requests, manager approval, manager editing, rule checks.
**Out of scope for now:** see "Won't have" below.

## Feature prioritisation (MoSCoW)

### Must have (MVP)

- Login screen
- Schedule overview (preview)
- Approval process for leave and shift change requests
- Edit process (manager edits the approved schedule)

### Should have

> *Suggestions for the team to confirm.*

- Automatic rule checks when the schedule is built or edited (no consecutive shifts, day off after six working days)
- Leave and absence requests: holiday, sick leave, day off
- Emergency shift change requests from employees
- Monthly working hours per employee, visible to the manager
- Bank holidays marked in the calendar

### Could have (nice to have)

- Tracking the status of leave requests
- Notifications about new or changed schedules (email, or in-app on mobile)

### Won't have (for now)

> *Suggestions for the team to confirm.*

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
