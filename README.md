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

- Login screen
- Schedule overview (everyone can see who works when)
- Approval process for leave and shift change requests
- Manager can edit the approved schedule

More detail on scope and priorities is in [docs/plan.md](docs/plan.md).

## Opening hours and shifts

| Days            | Shift     | Hours         |
|-----------------|-----------|---------------|
| Monday–Friday   | Morning   | 06:00 – 14:00 |
| Monday–Friday   | Afternoon | 14:00 – 22:00 |
| Saturday–Sunday | Day       | 08:00 – 16:00 |

## Scheduling rules

1. An employee cannot work two consecutive shifts.
2. An employee must have at least one day off after six consecutive working days.
3. Only the manager can directly edit the schedule.
4. All employees can view the full schedule.

## Running the prototype

The prototype is a small Python script that shows the core logic (shifts, rules, approvals). It uses only standard Python, with nothing to install.

1. Install Python 3 from [python.org](https://www.python.org/downloads/) if you do not have it.
2. Download or clone this repository.
3. Open a terminal in the `prototype` folder and run:

```
python shifts.py
```

It prints a weekly schedule, checks the rules, and walks through a leave request being approved.

## Repository structure

```
shift-planning-project/
├── README.md            this file
├── docs/
│   ├── problem.md       business context, current situation, objectives, users
│   └── plan.md          scope, MoSCoW priorities, timeline, data model
└── prototype/
    └── shifts.py        Python prototype of the scheduling logic
```

## Project management

Tasks, sprints and progress are tracked in **Jira**. This repository holds the documentation and the prototype.

## Team

| Name        | Role                          |
|-------------|-------------------------------|
| [Name]      | Project manager / Scrum master |
| [Name]      | Business analyst              |
| [Name]      | Developer                     |
| [Name]      | Tester / documentation        |
