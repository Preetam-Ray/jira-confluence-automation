# ECRM Weekly Status Report Automation Backlog

**Priority:** Deliver a usable local report first, then add Windows scheduling and hardening.  
**Phase order:** Setup → Core Features → Integration → Testing → Documentation.  
**Source of truth:** `project_spec.md`.

## Phase 1: Setup

- [x] Reuse the existing `.venv` and confirm it has Python 3 available; keep the implementation standard-library-only.
- [ ] Create the input, report-output, log, and test directories from the proposed project layout — [Preetam-Ray/jira-confluence-automation#1](https://github.com/Preetam-Ray/jira-confluence-automation/issues/1).
- [ ] Add a `generate_status_report.py` entry point with a clear `main()` flow and paths resolved relative to the script — [Preetam-Ray/jira-confluence-automation#2](https://github.com/Preetam-Ray/jira-confluence-automation/issues/2).
- [ ] Define shared constants for the reporting timezone (IST), required CSV headers, valid RAG values, and the five-highlight maximum.
- [ ] Define path and filename conventions for the team roster, dated weekly input folders, output reports, and log file.
- [ ] Define the chronological checkpoint file at `logs/status_report_state.json` and ignore this local runtime state in Git.

## Phase 2: Core Features

### Input loading and validation

- [ ] Read `team_roster.csv` with the Python `csv` module and validate required headers, nonblank IDs/names, unique IDs, and exact lowercase `true`/`false` values for `active`.
- [ ] Read the reporting week's `report_metadata.csv`; require exactly one data row, a Monday `week_start`, and RAG of `Green`, `Amber`, or `Red`.
- [ ] Derive the previous completed Monday–Sunday reporting week in IST and locate its dated input folder.
- [ ] Confirm the metadata `week_start` matches the dated folder and the selected reporting week (normal previous-completed-week selection or a valid manual catch-up override).
- [ ] Read `weekly_updates.csv`; validate required headers, `Yes`/`No` highlights, and ISO `YYYY-MM-DD` target dates when supplied.
- [ ] Reject duplicate, unknown, and inactive team IDs with file and row details; do not merge or silently discard data.
- [ ] Compare update IDs with active roster IDs and collect missing team members for the report without failing the run.
- [ ] Reject more than five highlighted rows with a clear validation error.

### Report generation

- [ ] Build deterministic executive-summary bullets from highlighted rows and structured update fields; do not call AI or external services.
- [ ] Enforce 3–5 total concise bullets, including update coverage and missing-member information; use factual fallback bullets when fewer than three highlights are marked.
- [ ] Preserve every supplied milestone condition and label `target_date` as a milestone target; never invent accomplishments, progress, owners, or commitments.
- [ ] Use the single canonical ECRM format in `reports/template.md`; keep generic templates explicitly out of scope for this workflow.
- [ ] Include the manager-selected RAG prominently and preserve the team-level rollup; name owners only when needed for blockers or follow-up actions.
- [ ] Render only the canonical reporting period, RAG, and executive-summary structure; do not introduce other report sections.
- [ ] Write the complete report to a same-directory temporary file and atomically replace `reports/ecrm-status-<week-start>.md`; clean up temporary files after failures and preserve any existing report.
- [ ] Maintain the last-successful-week checkpoint only after successful report replacement; enforce chronological progression for scheduled and manual catch-up runs.
- [ ] Add clear validation and file-write errors, append diagnostics to `logs/status_report.log`, and return a nonzero exit status on failure.
- [ ] Avoid logging report narratives, roster details, or other sensitive contents unnecessarily.

## Phase 3: Integration

- [ ] Support normal execution for the previous completed Monday–Sunday week in IST and explicit `--week-start YYYY-MM-DD` manual catch-up.
- [ ] Create a Windows Task Scheduler task under the manager's account for Monday at 6:30 PM IST, after the 6:00 PM input cutoff.
- [ ] Configure the task to invoke scheduled catch-up, run as soon as possible after a missed start, and expose failures through its task status.
- [ ] Process outstanding weeks oldest-first after a delayed run; stop at the first missing/invalid week without skipping it or advancing the checkpoint.
- [ ] Require an explicit `--week-start` bootstrap when checkpoint state is absent; reject manual overrides that are not the next outstanding week after bootstrap.
- [ ] Confirm the task reads only the expected local input folder and writes only the dated report and local log.
- [ ] Run a manual scheduled-task invocation with synthetic data before enabling the recurring schedule.

## Phase 4: Testing

- [ ] Add standard-library `unittest` coverage for IST week-boundary calculations, including Monday runs, year transitions, and delayed runs across week boundaries.
- [ ] Test valid roster, metadata, and weekly-update CSV inputs, including optional blank fields.
- [ ] Test missing updates are listed and do not block report generation.
- [ ] Test duplicate IDs, unknown/inactive IDs, malformed headers, invalid dates/RAG, mismatched weeks, and more than five highlights fail clearly.
- [ ] Test summary generation stays deterministic and within the required 3–5 bullet range for zero, few, and five highlights.
- [ ] Test report contents, deterministic output, dated naming, same-week reruns, chronological catch-up, and preservation of reports from other weeks.
- [ ] Test atomic replacement, cleanup of temporary files after write/replace failures, preservation of existing reports, and checkpoint progression only after successful replacement.
- [ ] Test errors are logged without leaking update narrative data and that failures return a nonzero exit status.
- [ ] Perform an end-to-end run using synthetic local CSVs; verify the generated Markdown and Task Scheduler failure/success status.

## Phase 5: Documentation

- [ ] Document the CSV schemas, accepted values (including lowercase `true`/`false`), and one-row-per-person update workflow.
- [ ] Document the weekly folder naming rule, Monday–Sunday reporting window, input cutoff, and output naming.
- [ ] Explain the manual RAG and highlight-selection process, including the five-highlight limit and summary fallback behavior.
- [ ] Add setup and manual-run instructions for the existing Python virtual environment.
- [ ] Document normal, scheduled, bootstrap, and manual catch-up commands; explain week-boundary recovery, checkpoint progression, log/state locations, and common failure recovery steps.
- [ ] Add clearly fictional sample roster, update, metadata, and generated-report examples; do not use real employee data.
- [ ] Update the project README to link to the automation instructions and requirements specification.

### Bulk Processing Approach Recommendations

- **Approach 1 – Single Request:** Suitable for small batches of 3–5 files.
- **Approach 2 – Iterative Rereading:** Suitable for one-time, quality-critical batches of 10–15 files.
- **Approach 3 – Script-Based Automation:** Recommended for recurring or large-scale bulk processing.
