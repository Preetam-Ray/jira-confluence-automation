# ECRM Weekly Status Report Automation

## 1. Purpose

Create a concise, manager-reviewed weekly status report for the ECRM project. The Delivery Manager consolidates updates from a 20-person team into local CSV files; the automation validates and summarizes them without connecting to Jira, Confluence, an AI service, or another external system.

## 2. Confirmed requirements

- **Owner and audience:** Delivery Manager; stakeholder-facing draft.
- **Project/team:** ECRM; 20 people.
- **Input source:** Manual local files, using CSV.
- **Input workflow:** The manager consolidates team submissions locally.
- **Report cadence:** Every Monday at 6:30 PM IST, with inputs due by 6:00 PM IST.
- **Reporting period:** Previous completed Monday–Sunday week.
- **Runtime:** This Windows PC, using Windows Task Scheduler. Run as soon as possible after a missed schedule becomes available.
- **Report destination:** Dated Markdown file in a local `reports/` folder.
- **Distribution:** Generate a draft only; the manager reviews and shares it manually.
- **Report content:** Overall RAG and a 3–5-bullet executive summary only.
- **RAG:** Manually selected by the manager; do not calculate it automatically.
- **Summary style:** Deterministic/template-driven; no AI summarization.
- **Presentation:** Team-level rollup. Name an owner only when needed for a blocker or follow-up action.
- **Missing updates:** List missing team members in the report.
- **Duplicate updates:** Fail validation with a clear error; do not merge or silently overwrite.
- **Dependencies:** Python 3 standard library only; no external services or third-party packages.

## 3. Proposed local layout

```text
project root/
  generate_status_report.py
  input/
    team_roster.csv
    weeks/
      YYYY-MM-DD/              # Monday starting the reporting week
        weekly_updates.csv
        report_metadata.csv
  reports/
    ecrm-status-YYYY-MM-DD.md
  logs/
    status_report.log
```

The report date in the folder and output filename is the Monday starting the completed reporting week. `reports/` and `logs/` are local outputs; the automation must not delete prior reports or inputs.

## 4. Input data

### `team_roster.csv`

One row per team member:

| Column | Requirement |
|---|---|
| `team_member_id` | Required stable identifier; unique in the roster |
| `display_name` | Required for readable missing-update reporting |
| `active` | Required boolean indicating whether an update is expected |

### `weekly_updates.csv`

One row per active team member for the reporting week:

| Column | Requirement |
|---|---|
| `team_member_id` | Required; must match one active roster entry |
| `workstream` | Workstream name |
| `accomplishments` | Progress or completed work for the week |
| `blockers_risks` | Blocker or risk details, if any |
| `next_week_plan` | Planned work for the upcoming week |
| `milestone` | Relevant milestone, if any |
| `target_date` | Milestone date in `YYYY-MM-DD` format, if applicable |
| `highlight` | `Yes` or `No`; manager marks stakeholder-worthy updates |

Allow blank optional narrative/date fields. Reject unknown or inactive IDs and duplicate IDs with file and row details. If fewer than 20 active roster members are present, use the active roster count as the expected count.

### `report_metadata.csv`

Exactly one row per reporting week:

| Column | Requirement |
|---|---|
| `week_start` | Required Monday date in `YYYY-MM-DD` format |
| `overall_rag` | Required; one of `Green`, `Amber`, or `Red`, selected manually by the manager |

The metadata week must match the dated input folder. Missing or invalid metadata is a generation error.

## 5. Report generation

1. Select the input folder for the previous completed Monday–Sunday reporting week.
2. Validate the roster, update rows, metadata, dates, and highlight values.
3. Compare active roster IDs with update IDs and identify missing updates.
4. Put the manager-selected RAG prominently at the top of the Markdown report.
5. Build a deterministic 3–5-bullet executive summary from manager-highlighted rows and structured input:
   - Include up to five highlighted updates.
   - If fewer than three are highlighted, fill remaining bullets with concise coverage/progress and delivery-risk or milestone facts from the input.
   - Include the received-versus-expected update count and missing display names within the summary.
   - Do not invent status, impact, or priority information absent from the CSV.
6. Write a new dated report under `reports/`; do not send or publish it automatically.

More than five highlighted rows is a validation error. If no rows are highlighted, generate the summary from the available structured data and make that no highlights were marked clear.

## 6. Scheduling and errors

- Register a Windows Task Scheduler task for Monday at 6:30 PM IST, running under the manager’s Windows account.
- Configure the task to run as soon as possible after a missed start.
- A missing input file, invalid schema/value, duplicate or unknown team ID, or write failure must produce a clear error, append diagnostics to `logs/status_report.log`, and return a non-zero exit status so Task Scheduler records failure.
- Missing person updates are not a generation failure; report them visibly.
- Do not log sensitive narrative contents unnecessarily.

## 7. Privacy and security

- Keep roster, updates, metadata, reports, and logs on the local PC.
- Apply normal Windows account and file permissions; do not include employee data in source code or commit generated reports.
- Do not transmit input data to external services or use AI summarization.
- The manager reviews the generated report before sharing it with stakeholders.

## 8. Acceptance criteria

- A complete valid week of CSV inputs generates one Markdown report with the selected RAG and 3–5 concise summary bullets.
- Missing team updates are named in the report without silently disappearing.
- Duplicate or invalid IDs, invalid RAG values, mismatched week dates, and more than five highlights fail with actionable diagnostics and no success-shaped partial report.
- Running the generator twice for the same reporting week does not create duplicate reports; it updates that week’s dated output.
- The scheduled task runs at the specified local time and records failures in its status and the local log.

## 9. Assumptions to confirm during implementation

- The suggested filenames, directory layout, and CSV column names are accepted.
- The manager can maintain the roster and place the three week-specific input files before the cutoff.
- The Windows PC is available to run the task; missed runs are caught up when it becomes available.
