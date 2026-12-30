# ECRM Weekly Status Report Automation Backlog

**Priority:** Deliver a usable local report first, then add Windows scheduling and hardening.  
**Phase order:** Setup → Core Features → Integration → Testing → Documentation.  
**Source of truth:** `project_spec.md`.

## Phase 1: Setup

- [x] Reuse the existing `.venv` and confirm it has Python 3 available; keep the implementation standard-library-only.
- [ ] Create the input, report-output, log, and test directories from the proposed project layout.
- [ ] Add a `generate_status_report.py` entry point with a clear `main()` flow and paths resolved relative to the script.
- [ ] Define shared constants for the reporting timezone (IST), required CSV headers, valid RAG values, and the five-highlight maximum.
- [ ] Define path and filename conventions for the team roster, dated weekly input folders, output reports, and log file.

## Phase 2: Core Features

### Input loading and validation

- [ ] Read `team_roster.csv` with the Python `csv` module and validate required headers, nonblank IDs/names, unique IDs, and boolean `active` values.
- [ ] Read the reporting week's `report_metadata.csv`; require exactly one data row, a Monday `week_start`, and RAG of `Green`, `Amber`, or `Red`.
- [ ] Derive the previous completed Monday–Sunday reporting week in IST and locate its dated input folder.
- [ ] Confirm the metadata `week_start` matches the dated folder and the derived reporting week.
- [ ] Read `weekly_updates.csv`; validate required headers, `Yes`/`No` highlights, and ISO `YYYY-MM-DD` target dates when supplied.
- [ ] Reject duplicate, unknown, and inactive team IDs with file and row details; do not merge or silently discard data.
- [ ] Compare update IDs with active roster IDs and collect missing team members for the report without failing the run.
- [ ] Reject more than five highlighted rows with a clear validation error.

### Report generation

- [ ] Build deterministic executive-summary bullets from highlighted rows and structured update fields; do not call AI or external services.
- [ ] Enforce 3–5 concise bullets, including update coverage and missing-member information; use factual fallback bullets when fewer than three highlights are marked.
- [ ] Include the manager-selected RAG prominently and preserve the team-level rollup; name owners only when needed for blockers or follow-up actions.
- [ ] Render the agreed Markdown report with reporting dates, summary, and RAG; replace missing or unavailable facts with explicit wording rather than invented status.
- [ ] Write `reports/ecrm-status-<week-start>.md`; make repeat runs for the same week update that week's file without creating duplicates.
- [ ] Add clear validation and file-write errors, append diagnostics to `logs/status_report.log`, and return a nonzero exit status on failure.
- [ ] Avoid logging report narratives, roster details, or other sensitive contents unnecessarily.

## Phase 3: Integration

- [ ] Support a manual command-line run using the same previous-completed-week logic as the scheduled run.
- [ ] Create a Windows Task Scheduler task under the manager's account for Monday at 6:30 PM IST, after the 6:00 PM input cutoff.
- [ ] Configure the task to run as soon as possible after a missed start and to expose script failures through its task status.
- [ ] Confirm the task reads only the expected local input folder and writes only the dated report and local log.
- [ ] Run a manual scheduled-task invocation with synthetic data before enabling the recurring schedule.

## Phase 4: Testing

- [ ] Add standard-library `unittest` coverage for week-boundary calculations, including Monday runs and year transitions.
- [ ] Test valid roster, metadata, and weekly-update CSV inputs, including optional blank fields.
- [ ] Test missing updates are listed and do not block report generation.
- [ ] Test duplicate IDs, unknown/inactive IDs, malformed headers, invalid dates/RAG, mismatched weeks, and more than five highlights fail clearly.
- [ ] Test summary generation stays deterministic and within the required 3–5 bullet range for zero, few, and five highlights.
- [ ] Test report contents, dated naming, same-week reruns, and preservation of reports from other weeks.
- [ ] Test errors are logged without leaking update narrative data and that failures return a nonzero exit status.
- [ ] Perform an end-to-end run using synthetic local CSVs; verify the generated Markdown and Task Scheduler failure/success status.

## Phase 5: Documentation

- [ ] Document the CSV schemas, accepted values, and one-row-per-person update workflow.
- [ ] Document the weekly folder naming rule, Monday–Sunday reporting window, input cutoff, and output naming.
- [ ] Explain the manual RAG and highlight-selection process, including the five-highlight limit and summary fallback behavior.
- [ ] Add setup and manual-run instructions for the existing Python virtual environment.
- [ ] Document Windows Task Scheduler creation, missed-run behavior, log location, and common failure recovery steps.
- [ ] Add clearly fictional sample roster, update, metadata, and generated-report examples; do not use real employee data.
- [ ] Update the project README to link to the automation instructions and requirements specification.
