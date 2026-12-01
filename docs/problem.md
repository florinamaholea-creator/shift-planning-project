# Problem Definition

## Business context

A small coffee shop offering both takeaway and on-site service.

- 5 employees: 1 manager/owner and 4 baristas
- 2 cash registers
- Employees can work as **barista** or **cashier**, depending on the day's needs

Opening hours:

- **Monday–Friday:** morning shift 06:00–14:00, afternoon shift 14:00–22:00
- **Saturday–Sunday:** one shift 08:00–16:00

## Current way of working

The schedule is written by hand on a physical chalkboard in the shop.
Shifts can be changed by anyone, at any time.
There is no approval process and no supervision by the manager.

This leads to several problems:

- Nobody knows for sure whether a change was agreed.
- There is no history of who changed what, or why.
- Employees must be in the shop to see the schedule.
- It is easy to break rules by accident, for example scheduling someone too many days in a row.
- Sick leave and holidays are handled informally, often at the last minute.

## Business objectives

1. Ensure enough staff throughout opening hours.
2. Prevent employees from being overworked.
3. Handle sick leave, planned holidays and unexpected absences.
4. Make it easy to view and manage shifts.
5. Give the manager control over schedule changes.
6. Simplify communication between employees and the manager.

## Users

| User | What they need |
|------|----------------|
| **Manager / owner** | Build the weekly schedule, approve or reject requests, edit the approved schedule, see working hours per employee. |
| **Employee (barista / cashier)** | See the full schedule, request leave (holiday, sick leave, day off), request shift changes, including urgent ones, and follow the status of their requests. |

## Data the application manages

- Employee names and unique IDs
- Employee roles (barista / cashier)
- Opening hours and shift hours
- Bank holidays
- Planned days off and absences
- Scheduling rules
- Working hours per employee per month
