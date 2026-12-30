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
- **Runtime:** This Windows PC, using Windows Task Scheduler. Run as soon as possible after a missed schedule becomes available, and do not silently skip a completed reporting week.
- **Report destination:** Dated Markdown file in a local `reports/` folder.
- **Distribution:** Generate a draft only; the manager reviews and shares it manually.
- **Report content:** Reporting period, overall RAG, and a 3–5-bullet executive summary only, using the canonical structure in `reports/template.md`.
- **RAG:** Manually selected by the manager; do not calculate it automatically.
- **Summary style:** Deterministic/template-driven from supplied CSV data; no AI summarization, external services, or third-party packages.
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
    status_report_state.json
```

The report date in the folder and output filename is the Monday starting the completed reporting week. `reports/` and `logs/` are local outputs; the automation must not delete prior reports or inputs.
`logs/status_report_state.json` records the last successfully generated reporting week and is local runtime state; it must be ignored by Git.

## 4. Input data

### `team_roster.csv`

One row per team member:

| Column | Requirement |
|---|---|
| `team_member_id` | Required stable identifier; unique in the roster |
| `display_name` | Required for readable missing-update reporting |
| `active` | Required boolean indicating whether an update is expected; CSV values must be exactly lowercase `true` or `false` |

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

1. In normal execution, select the input folder for the previous completed Monday–Sunday reporting week in IST. An explicit `--week-start YYYY-MM-DD` override is available for manual catch-up of completed reporting weeks.
2. Maintain a chronological checkpoint in `logs/status_report_state.json`. The initial bootstrap uses an explicit `--week-start` to generate the first tracked week. Thereafter, a manual override may process only the next outstanding week.
3. Configure the scheduled invocation to process every outstanding completed week, oldest first, through the latest previous completed week. If a week's input is missing or invalid, stop there, report the error, and do not advance the checkpoint or process a later week. This is the documented behavior when a scheduled run is missed across a week boundary.
4. Normal execution must not jump over an outstanding week; report the gap and direct the operator to scheduled catch-up or the next manual `--week-start`.
5. Validate the roster, update rows, metadata, dates, and highlight values.
6. Compare active roster IDs with update IDs and identify missing updates.
7. Put the reporting period and manager-selected RAG at the top of the Markdown report.
8. Build a deterministic 3–5-bullet executive summary from manager-highlighted rows and structured input:
   - Use up to five highlighted updates within the 3–5 total summary bullets; combine related facts when needed.
   - If fewer than three are highlighted, fill remaining bullets with concise coverage/progress and delivery-risk or milestone facts from the input.
   - Include the received-versus-expected update count and missing display names within the summary.
   - Preserve supplied milestone conditions and identify `target_date` as a milestone target; never turn a conditional plan into an unconditional commitment.
   - Do not invent accomplishments, progress, impact, priority, owners, or commitments absent from the CSV.
9. Write a complete report to a same-directory temporary file, then atomically replace `reports/ecrm-status-<week-start>.md`. Clean up the temporary file after a failed write or replacement and preserve any existing report.
10. Advance the checkpoint only after the report is safely replaced; do not send or publish the report automatically.

The canonical report has only this structure; the summary contains 3–5 concise factual bullets:

```markdown
# ECRM Weekly Status

**Reporting period:** YYYY-MM-DD to YYYY-MM-DD
**Overall RAG:** Green

## Executive Summary
- [Factual summary bullet]
- [Factual summary bullet]
- [Factual summary bullet]
```

More than five highlighted rows is a validation error. If no rows are highlighted, generate the summary from the available structured data and make that no highlights were marked clear.

## 6. Scheduling and errors

- Register a Windows Task Scheduler task for Monday at 6:30 PM IST, running under the manager’s Windows account.
- Configure the task to run `generate_status_report.py --scheduled` as soon as possible after a missed start; scheduled mode processes outstanding weeks oldest first.
- A missing input file, invalid schema/value, duplicate or unknown team ID, or write failure must produce a clear error, append diagnostics to `logs/status_report.log`, and return a non-zero exit status so Task Scheduler records failure.
- If scheduled mode has no checkpoint, fail clearly and require an explicit bootstrap `--week-start`; do not guess which earlier weeks are due.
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
- A failed report write preserves an existing report and cleans up its temporary file.
- Manual overrides cannot skip the next outstanding week except during the explicit initial bootstrap.
- A scheduled run delayed across a week boundary processes all outstanding completed weeks in chronological order or fails at the first missing/invalid week without advancing its checkpoint.
- The scheduled task runs at the specified local time and records failures in its status and the local log.

## 9. Assumptions to confirm during implementation

- The suggested filenames, directory layout, and CSV column names are accepted.
- The manager can maintain the roster and place the three week-specific input files before the cutoff.
- The Windows PC is available to run the task; delayed runs are caught up in chronological order when it becomes available.
