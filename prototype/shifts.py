"""
Coffee Shop Shift Planner - prototype
=====================================

A small prototype of the scheduling logic for a coffee shop with 5 employees.
It uses only standard Python. Run it with:

    python shifts.py

What it shows:
  1. Employees and their roles
  2. The weekly shifts (Mon-Fri 06-14 and 14-22, Sat-Sun 08-16)
  3. An automatically generated weekly schedule
  4. Rule checks (no two consecutive shifts, a day off after 6 working days)
  5. Only the manager can edit the schedule
  6. A simple approval flow for leave and shift change requests
"""

# ---------------------------------------------------------------------------
# 1. Employees
# ---------------------------------------------------------------------------

class Employee:
    def __init__(self, emp_id, name, roles, is_manager=False):
        self.emp_id = emp_id          # unique ID
        self.name = name
        self.roles = roles            # list of roles: "barista", "cashier"
        self.is_manager = is_manager


EMPLOYEES = [
    Employee(1, "Ana (manager)", ["barista", "cashier"], is_manager=True),
    Employee(2, "Bogdan", ["barista", "cashier"]),
    Employee(3, "Carla", ["barista", "cashier"]),
    Employee(4, "Dan", ["barista", "cashier"]),
    Employee(5, "Elena", ["barista", "cashier"]),
]

# Every shift needs one barista and one cashier.
ROLES_PER_SHIFT = ["barista", "cashier"]


# ---------------------------------------------------------------------------
# 2. Shifts of the week
# ---------------------------------------------------------------------------

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def week_shifts():
    """Return the shifts of one week, in time order.
    Each shift is a tuple: (day, shift name, hours)."""
    shifts = []
    for day in DAYS:
        if day in ("Sat", "Sun"):
            shifts.append((day, "Day", "08:00-16:00"))
        else:
            shifts.append((day, "Morning", "06:00-14:00"))
            shifts.append((day, "Afternoon", "14:00-22:00"))
    return shifts


SHIFTS = week_shifts()

# The schedule is a dictionary:
#   key   = index of the shift in SHIFTS
#   value = dictionary {role: employee ID}
# Example: schedule[0] = {"barista": 2, "cashier": 3}


# ---------------------------------------------------------------------------
# 3. Rules
# ---------------------------------------------------------------------------

def shifts_of(schedule, emp_id):
    """Return the list of shift indexes where this employee works."""
    return sorted(i for i, roles in schedule.items() if emp_id in roles.values())


def days_worked(schedule, emp_id):
    """Return a list of 7 True/False values: does the employee work that day?"""
    worked = [False] * 7
    for i in shifts_of(schedule, emp_id):
        worked[DAYS.index(SHIFTS[i][0])] = True
    return worked


def check_rules(schedule):
    """Check the scheduling rules. Return a list of problems (empty = all good)."""
    problems = []
    for emp in EMPLOYEES:
        # Rule 1: no two consecutive shifts.
        # "Consecutive" means one shift directly follows the other,
        # e.g. Monday morning + Monday afternoon, or Monday afternoon + Tuesday morning.
        mine = shifts_of(schedule, emp.emp_id)
        for a, b in zip(mine, mine[1:]):
            if b == a + 1:
                problems.append(f"{emp.name} works two consecutive shifts: "
                                f"{SHIFTS[a][0]} {SHIFTS[a][1]} and {SHIFTS[b][0]} {SHIFTS[b][1]}")

        # Rule 2: at least one day off after six consecutive working days.
        if all(days_worked(schedule, emp.emp_id)):
            problems.append(f"{emp.name} works 7 days in a row (needs a day off after 6)")

    # Coverage: every shift needs a barista and a cashier.
    for i, (day, name, hours) in enumerate(SHIFTS):
        for role in ROLES_PER_SHIFT:
            if role not in schedule.get(i, {}):
                problems.append(f"No {role} on {day} {name} ({hours})")
    return problems


def can_work(schedule, emp, shift_index):
    """True if the employee can take this shift without breaking a rule."""
    if emp.emp_id in schedule.get(shift_index, {}).values():
        return False                                  # already on this shift
    trial = {i: dict(r) for i, r in schedule.items()}  # copy, so we can test
    trial.setdefault(shift_index, {})["test"] = emp.emp_id
    mine = shifts_of(trial, emp.emp_id)
    if any(b == a + 1 for a, b in zip(mine, mine[1:])):
        return False
    return not all(days_worked(trial, emp.emp_id))


# ---------------------------------------------------------------------------
# 4. Generate a weekly schedule
# ---------------------------------------------------------------------------

def generate_schedule(unavailable=None):
    """Fill every shift. Employees with the fewest shifts are picked first,
    so the work is shared fairly. The manager is used only when needed.
    `unavailable` is a set of (employee ID, day) pairs, e.g. approved leave."""
    unavailable = unavailable or set()
    schedule = {}
    for i, (day, name, hours) in enumerate(SHIFTS):
        schedule[i] = {}
        for role in ROLES_PER_SHIFT:
            candidates = [e for e in EMPLOYEES
                          if role in e.roles
                          and (e.emp_id, day) not in unavailable
                          and can_work(schedule, e, i)]
            # Fewest shifts first; baristas before the manager.
            candidates.sort(key=lambda e: (e.is_manager, len(shifts_of(schedule, e.emp_id))))
            if candidates:
                schedule[i][role] = candidates[0].emp_id
    return schedule


def print_schedule(schedule):
    names = {e.emp_id: e.name for e in EMPLOYEES}
    print(f"{'Day':<5}{'Shift':<11}{'Hours':<13}{'Barista':<16}{'Cashier':<16}")
    print("-" * 61)
    for i, (day, name, hours) in enumerate(SHIFTS):
        roles = schedule.get(i, {})
        barista = names.get(roles.get("barista"), "-- missing --")
        cashier = names.get(roles.get("cashier"), "-- missing --")
        print(f"{day:<5}{name:<11}{hours:<13}{barista:<16}{cashier:<16}")


def print_hours(schedule):
    """Each shift is 8 hours. Show weekly hours per employee."""
    for emp in EMPLOYEES:
        print(f"  {emp.name:<16} {len(shifts_of(schedule, emp.emp_id)) * 8} hours")


# ---------------------------------------------------------------------------
# 5. Editing: only the manager
# ---------------------------------------------------------------------------

def edit_shift(user, schedule, shift_index, role, new_emp_id):
    """Change who works a role on a shift. Only the manager is allowed."""
    if not user.is_manager:
        print(f"  DENIED: {user.name} is not the manager and cannot edit the schedule.")
        return False
    schedule[shift_index][role] = new_emp_id
    day, name, _ = SHIFTS[shift_index]
    new_name = next(e.name for e in EMPLOYEES if e.emp_id == new_emp_id)
    print(f"  {user.name} changed {day} {name} {role} to {new_name}.")
    return True


# ---------------------------------------------------------------------------
# 6. Requests and approvals
# ---------------------------------------------------------------------------

class Request:
    def __init__(self, req_id, employee, kind, day, reason):
        self.req_id = req_id
        self.employee = employee
        self.kind = kind        # "holiday", "sick leave", "day off", "shift change", "emergency shift change"
        self.day = day
        self.reason = reason
        self.status = "pending"

    def __str__(self):
        return (f"Request #{self.req_id}: {self.employee.name} - {self.kind} "
                f"on {self.day} ({self.reason}) -> {self.status.upper()}")


def decide(user, request, approve):
    """The manager approves or rejects a request."""
    if not user.is_manager:
        print(f"  DENIED: {user.name} is not the manager and cannot decide on requests.")
        return
    request.status = "approved" if approve else "rejected"
    print(f"  {request}")


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------

def main():
    manager, bogdan, carla = EMPLOYEES[0], EMPLOYEES[1], EMPLOYEES[2]

    print("\n=== 1. Weekly schedule (generated) ===\n")
    schedule = generate_schedule()
    print_schedule(schedule)
    print("\nWeekly hours:")
    print_hours(schedule)

    print("\n=== 2. Rule check ===\n")
    problems = check_rules(schedule)
    print("  All rules respected." if not problems else "\n".join("  " + p for p in problems))

    print("\n=== 3. Who can edit? ===\n")
    edit_shift(bogdan, schedule, 0, "barista", 2)       # an employee tries
    edit_shift(manager, schedule, 1, "barista", schedule[0]["barista"])  # manager makes a bad edit
    print("\n  Rule check after the manager's edit:")
    for p in check_rules(schedule):
        print("  ! " + p)

    print("\n=== 4. Leave request and approval ===\n")
    request = Request(1, carla, "day off", "Wed", "medical appointment")
    print(f"  New: {request}")
    decide(carla, request, approve=True)                # employee cannot approve
    decide(manager, request, approve=True)              # manager approves

    # Rebuild the schedule with the approved leave taken into account.
    unavailable = {(request.employee.emp_id, request.day)}
    schedule = generate_schedule(unavailable)
    print("\n  Updated schedule (Carla is off on Wednesday):\n")
    print_schedule(schedule)
    problems = check_rules(schedule)
    print("\n  All rules respected." if not problems else "\n".join("  " + p for p in problems))
    print()


if __name__ == "__main__":
    main()
