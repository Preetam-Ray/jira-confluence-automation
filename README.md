# Simple Python Calculator

A small Python project with functions for adding, subtracting, multiplying, and dividing two numbers.

## Run

From this directory, run:

```bash
python main.py
```

The program demonstrates addition, subtraction, and multiplication using the numbers 10 and 5.

## Multiplication

Import and call `multiply(a, b)` to return the product of its two arguments:

```python
from calculator import multiply

result = multiply(10, 5)  # 50
```

`main.py` demonstrates this function by printing `10 * 5 = 50`.

## Division

Import and call `divide(a, b)` to return the quotient of its two arguments:

```python
from calculator import divide

result = divide(10, 5)  # 2.0
```

As with Python's `/` operator, dividing by zero raises `ZeroDivisionError`.

## Weekly Jira REST Status Report (Separate Workflow)

`generate_weekly_status.py` creates a dated Markdown report from Jira issues
accessible to the configured account. It includes issues resolved in the prior
seven days, active issues in `Blocked` or `On Hold` status, and unresolved issues
due in the next seven days. Reports are saved under `status-reports/`, which is
ignored by Git.

The script uses Jira's REST API with a personal access token. Set `JIRA_API_TOKEN`
as a Windows user environment variable; do not put the token in this repository.
`JIRA_BASE_URL` is optional and defaults to `https://jiraeu.epam.com`.

Run once from the workspace with:

```powershell
py -3 .\generate_weekly_status.py
```

To schedule it, create a weekly task in Windows Task Scheduler for Monday at
6:30 PM. Use the Python launcher (`py.exe`) as the program, pass
`-3 "C:\Workspace\hello-genai\work\module03-task\generate_weekly_status.py"` as
the arguments, and set the workspace as the "Start in" folder. Configure it to
run only while you are logged in so it can use your user environment variable.

## ECRM Weekly Status Report (Local CSV Workflow)

This is a separate workflow from the Jira REST script above. It reads only the
local CSV files specified in [project_spec.md](./project_spec.md), does not use a
Jira token or external service, and writes a manager-reviewed Markdown draft to
`reports/ecrm-status-<week-start>.md`. The canonical ECRM layout is
[reports/template.md](./reports/template.md); the generic
`STATUS_REPORT_TEMPLATE.md` is not used by this workflow.

The roster's `active` field accepts exactly lowercase `true` or `false`. Weekly
input folders are named for their Monday start date and contain
`weekly_updates.csv` and `report_metadata.csv`.

After initializing checkpoint state, run normally to select the previous
completed Monday–Sunday week in IST. If an earlier week remains outstanding,
normal mode reports the gap rather than skipping it; use scheduled or manual
catch-up:

```powershell
py -3 .\generate_status_report.py
```

For the first tracked week, bootstrap with an explicit completed Monday. Later
manual catch-up overrides must select only the next outstanding week:

```powershell
py -3 .\generate_status_report.py --week-start 2026-12-21
```

Configure the ECRM Windows Task Scheduler task for Monday at 6:30 PM IST (after
the 6:00 PM input cutoff) with these arguments:

```text
-3 "C:\Workspace\hello-genai\work\module03-task\generate_status_report.py" --scheduled
```

Enable Task Scheduler's option to run the task as soon as possible after a
scheduled start is missed.

Scheduled mode processes outstanding completed weeks oldest-first through the
previous completed week. If the task is delayed across a week boundary, it
generates each outstanding week in order; a missing or invalid week's input
stops the run without skipping ahead or advancing the checkpoint. The
checkpoint is stored in `logs/status_report_state.json`; diagnostics go to
`logs/status_report.log`. The checkpoint file is ignored by Git. Reports are
written atomically so a failed generation or replacement preserves an existing
report and cleans up its temporary file.
