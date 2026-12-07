# Coffee Shop Shift Planner

A planning project for a simple shift management application for a small coffee shop.
Created for the Business Programming course (final project, option D).

## The problem

The coffee shop has 5 employees: 1 manager/owner and 4 baristas who can also work as cashiers.
Today the schedule lives on a chalkboard. Anyone can change it at any time, with no approval and no record of who changed what.
This makes it hard to guarantee enough staff on every shift, to protect people from overwork, and to handle sick leave or holidays fairly.

## The solution

A shift management app where:

- employees can see the full schedule, send leave requests and ask for shift changes;
- the manager builds the schedule, approves or rejects requests, and is the only one who can edit an approved schedule;
- the app checks the scheduling rules automatically.

## MVP features (Must have)

- Login screen and role-based permissions
- Weekly schedule overview
- Employee leave requests (holiday, sick leave, day off) and shift change requests
- Manager approval and rejection of requests
- Automatic validation of scheduling rules
- Basic staff coverage validation

**The proof of concept covers Sprint 1:** login, roles, weekly schedule, manager editing, rule checks and coverage checks.
Requests and approvals are planned for Sprint 2.

More detail on scope and priorities is in [docs/plan.md](docs/plan.md).

## Opening hours and shifts

| Days            | Shift     | Hours         |
|-----------------|-----------|---------------|
| Monday–Friday   | Morning   | 06:00 – 14:00 |
| Monday–Friday   | Afternoon | 14:00 – 22:00 |
| Saturday–Sunday | Day       | 08:00 – 16:00 |

## Scheduling rules

The business rules (BR-01 to BR-07) and their status are in [docs/business-rules.md](docs/business-rules.md).

## Running the prototype

You need Python 3. Install it from [python.org](https://www.python.org/downloads/) if you do not have it.
Download or clone this repository, then open a terminal in the `prototype` folder.

### The web app (Flask)

```
pip install flask
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

Test users: **Ana (manager)**, Bogdan, Carla, Dan, Elena. Password for all: `1234`.
The manager can edit shifts. Employees can only view the schedule.
There is no database, so changes reset when the app restarts.

### The scheduling logic only

```
python shifts.py
```

It prints a weekly schedule, checks the rules, and walks through a leave request being approved. No installation needed.

## Repository structure

```
shift-planning-project/
├── README.md                    this file
├── docs/
│   ├── problem.md               business context, current situation, objectives, users
│   ├── plan.md                  scope, MoSCoW priorities, timeline, data model
│   ├── business-rules.md        business rules BR-01 to BR-07 and their status
│   └── Sprint1_test_results.md  Sprint 1 test steps and results
├── prototype/
│   ├── shifts.py                scheduling logic (employees, shifts, rules)
│   └── app.py                   Flask web app built on shifts.py
└── screenshots/
    └── sprint1/                 test evidence, one screenshot per step
```

## Project management

Tasks, sprints and progress are tracked in **Jira**. This repository holds the documentation and the prototype.

## Team

We work in Scrum. Everyone contributes to development, testing and documentation.

| Name      | Scrum role    | Main focus                                   |
|-----------|---------------|----------------------------------------------|
| Katarzyna | Scrum Master  | Jira: project plan, backlog and sprints      |
| Maria     | Product Owner | Business problem, users and objectives       |
| Florina   | Developer     | Prototype (`shifts.py`, `app.py`) and README |
| Sonia     | Developer     | Video and documentation                      |
