"""
Coffee Shop Shift Planner - Flask web app (proof of concept)
============================================================

A small web version of shifts.py, in the style of the week 6 Flask exercises.
The scheduling logic (employees, shifts, rules) comes from shifts.py.
This file only adds the web pages.

How to run:
    pip install flask
    python app.py
Then open http://127.0.0.1:5000 in the browser.

Demo users: Ana (manager), Bogdan, Carla, Dan, Elena.
Password for everyone: 1234

Limits: there is no database. The schedule lives in memory,
so it starts again from the generated version when the app restarts.
"""

from flask import Flask, request, render_template_string, session, redirect, url_for
from shifts import EMPLOYEES, SHIFTS, ROLES_PER_SHIFT, generate_schedule, check_rules, edit_shift

app = Flask(__name__)
app.secret_key = 'secret'  # Demo only

PASSWORD = '1234'  # Demo only: the same password for everyone

# The weekly schedule, built once when the app starts (same function as in shifts.py).
schedule = generate_schedule()


# ---------------------------------------------------------------------------

def current_user():
    """Return the logged-in Employee, or None."""
    emp_id = session.get('user_id')
    return next((e for e in EMPLOYEES if e.emp_id == emp_id), None)


def name_of(emp_id):
    return next((e.name for e in EMPLOYEES if e.emp_id == emp_id), None)


# A bit of CSS shared by all pages.
STYLE = '''
<style>
  body { font-family: Arial, sans-serif; margin: 30px; }
  table { border-collapse: collapse; }
  th, td { border: 1px solid #ccc; padding: 6px 10px; text-align: left; }
  th { background: #eee; }
  .mine { background: #fff3c4; }
  .missing { color: #c00; font-weight: bold; }
  .box { padding: 10px; margin-top: 15px; width: 600px; }
  .ok { background: #e3f6e3; border: 1px solid #3a3; }
  .bad { background: #fde4e4; border: 1px solid #c33; }
</style>
'''


# ---------------------------------------------------------------------------
# Log in
# ---------------------------------------------------------------------------

@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        emp_id = int(request.form['user'])
        if request.form['password'] == PASSWORD:
            session['user_id'] = emp_id
            return redirect(url_for('show_schedule'))
        return "<p>Wrong password!</p><p><a href='/login'>Try again</a></p>"
    return render_template_string(STYLE + '''
<!DOCTYPE html>
<html><body>
  <h2>Coffee Shop Shift Planner - Login</h2>
  <form method="POST">
    User: <select name="user">
      {% for e in employees %}<option value="{{ e.emp_id }}">{{ e.name }}</option>{% endfor %}
    </select><br><br>
    Password: <input type="password" name="password" required><br><br>
    <button>Log in</button>
  </form>
</body></html>
''', employees=EMPLOYEES)


@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))


# ---------------------------------------------------------------------------
# Weekly schedule (everyone can see it), with the rule and coverage checks
# ---------------------------------------------------------------------------

@app.route('/schedule')
def show_schedule():
    user = current_user()
    if not user:
        return redirect(url_for('login'))

    # check_rules from shifts.py returns one list of problems.
    # Coverage problems start with "No ..." (e.g. "No cashier on Wed Morning"),
    # so we split them into two groups to show them separately.
    problems = check_rules(schedule)
    rule_problems = [p for p in problems if not p.startswith('No ')]
    coverage_problems = [p for p in problems if p.startswith('No ')]

    rows = []
    for i, (day, shift_name, hours) in enumerate(SHIFTS):
        roles = schedule.get(i, {})
        rows.append({
            'index': i, 'day': day, 'shift': shift_name, 'hours': hours,
            'barista': name_of(roles.get('barista')),
            'cashier': name_of(roles.get('cashier')),
            'mine': user.emp_id in roles.values(),
        })

    return render_template_string(STYLE + '''
<!DOCTYPE html>
<html><body>
  <p>Logged in as <b>{{ user.name }}</b> ({{ 'Manager' if user.is_manager else 'Employee' }})
     | <a href="/logout">Log out</a></p>
  <h2>Weekly schedule</h2>
  <table>
    <tr><th>Day</th><th>Shift</th><th>Hours</th><th>Barista</th><th>Cashier</th>
        {% if user.is_manager %}<th></th>{% endif %}</tr>
    {% for r in rows %}
    <tr class="{{ 'mine' if r.mine else '' }}">
      <td>{{ r.day }}</td><td>{{ r.shift }}</td><td>{{ r.hours }}</td>
      <td>{% if r.barista %}{{ r.barista }}{% else %}<span class="missing">Needs cover</span>{% endif %}</td>
      <td>{% if r.cashier %}{{ r.cashier }}{% else %}<span class="missing">Needs cover</span>{% endif %}</td>
      {% if user.is_manager %}<td><a href="/edit/{{ r.index }}">Edit</a></td>{% endif %}
    </tr>
    {% endfor %}
  </table>
  {% if not user.is_manager %}<p><i>Your shifts are highlighted. Only the manager can edit the schedule.</i></p>{% endif %}

  <div class="box {{ 'ok' if not rule_problems else 'bad' }}">
    <b>Scheduling rules</b><br>
    {% if not rule_problems %}All rules respected.{% endif %}
    {% for p in rule_problems %}- {{ p }}<br>{% endfor %}
  </div>
  <div class="box {{ 'ok' if not coverage_problems else 'bad' }}">
    <b>Staffing coverage</b><br>
    {% if not coverage_problems %}Every shift has a barista and a cashier.{% endif %}
    {% for p in coverage_problems %}- {{ p }}<br>{% endfor %}
  </div>
</body></html>
''', user=user, rows=rows, rule_problems=rule_problems, coverage_problems=coverage_problems)


# ---------------------------------------------------------------------------
# Edit a shift (only the manager)
# ---------------------------------------------------------------------------

@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit(index):
    user = current_user()
    if not user:
        return redirect(url_for('login'))
    if not user.is_manager:
        return "<p>Only the manager can edit the schedule.</p><p><a href='/schedule'>Back</a></p>"

    if request.method == 'POST':
        # One person cannot be barista and cashier on the same shift.
        if request.form['barista'] != '' and request.form['barista'] == request.form['cashier']:
            return f"<p>One person cannot be barista and cashier at the same time.</p><p><a href='/edit/{index}'>Back</a></p>"
        for role in ROLES_PER_SHIFT:
            value = request.form[role]
            old = schedule.setdefault(index, {}).get(role)
            if value == '':
                # "Nobody": remove the person, e.g. when someone is sick.
                if old is not None:
                    schedule[index].pop(role)
                    print(f"  {user.name} removed {name_of(old)} as {role} on {SHIFTS[index][0]} {SHIFTS[index][1]}.")
            elif int(value) != old:
                # Only real changes are saved (and printed in the terminal).
                edit_shift(user, schedule, index, role, int(value))       # from shifts.py
        return redirect(url_for('show_schedule'))

    day, shift_name, hours = SHIFTS[index]
    current = schedule.get(index, {})
    return render_template_string(STYLE + '''
<!DOCTYPE html>
<html><body>
  <h2>Edit {{ day }} {{ shift_name }} ({{ hours }})</h2>
  <form method="POST">
    {% for role in roles %}
      {{ role.capitalize() }}:
      <select name="{{ role }}">
        <option value="">-- nobody --</option>
        {% for e in employees %}
          <option value="{{ e.emp_id }}" {{ 'selected' if current.get(role) == e.emp_id else '' }}>{{ e.name }}</option>
        {% endfor %}
      </select><br><br>
    {% endfor %}
    <button>Save</button>
  </form>
  <p><a href="/schedule">Back to schedule</a></p>
</body></html>
''', day=day, shift_name=shift_name, hours=hours, roles=ROLES_PER_SHIFT,
       employees=EMPLOYEES, current=current)


if __name__ == '__main__':
    app.run(debug=True)
