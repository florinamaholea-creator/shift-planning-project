# Sprint 1 – Flask app test results

App: `prototype/app.py` (run with `python app.py`, open http://127.0.0.1:5000)
Tested by: Florina, 7 December 2026, on Windows, in the browser.
Result: **all steps passed**.

| # | What we did | Expected result | Ticket | Result |
|---|-------------|-----------------|--------|--------|
| 1 | Opened the app | Login page with user list and password | KAN-5 | Passed |
| 2 | Logged in as Bogdan (employee) | Full week shown, own shifts highlighted, no Edit links, both checks green | KAN-8, KAN-6 | Passed |
| 3 | As Bogdan, typed `/edit/4` by hand | "Only the manager can edit the schedule." | KAN-6 | Passed |
| 4 | Logged in as Ana (manager) | Same table, with Edit links on every row | KAN-5, KAN-6 | Passed |
| 5 | Removed the cashier on Wed Morning (Carla sick) | "Needs cover" in red, coverage box red | KAN-19, KAN-21 | Passed |
| 6 | Set Dan as cashier on Wed Morning | Rules box red: Dan works two consecutive shifts (twice) | KAN-20 | Passed |
| 7 | Set Bogdan as cashier (he is already barista) | "One person cannot be barista and cashier at the same time." | KAN-19 | Passed |
| 8 | Set Ana as cashier on Wed Morning | Both boxes green again | KAN-19, KAN-20, KAN-21 | Passed |
| 9 | Re-test after fix: removed the cashier on Wed Morning, then saved again with no changes | Terminal prints "removed Carla as cashier" once; the second save prints nothing | KAN-19 | Passed |

Fixed during testing: the terminal log printed unchanged roles and did not log removals. Now it logs only real changes. Re-tested on Florina's PC after the fix (step 9, screenshots 9-11): passed.

Known limits (proof of concept): no database, so edits reset when the app restarts; one shared demo password; one week only.
