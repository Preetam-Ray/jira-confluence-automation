# Exploratory Training Scaffold Implementation Plan

**Scope:** Build the React/Node.js training scaffold only. The intended user-facing product remains the private native Jira dashboard; this scaffold is not its replacement. No live Jira or Confluence integration, product features, or database persistence are authorized by this plan.

The plan follows [constitution.md](./constitution.md), [specification.md](./specification.md), and unresolved findings in [clarify.md](./clarify.md). Native dashboard requirements remain requirements for the Jira dashboard, not automatic web-application features.

## Phase 1 — Backend setup

### Objectives

- Establish a minimal Node.js and Express backend skeleton.
- Set up a basic API organization boundary without inventing endpoint behavior.
- Represent PostgreSQL 15 only as an explicitly labeled, unused placeholder.

### Deliverables

- Minimal backend package configuration and `src/server.js` bootstrap.
- A basic route-registration structure with no product, Jira, or Confluence endpoints.
- A clearly marked PostgreSQL 15 placeholder in the development/Compose plan. It must not be connected to the backend or treated as a required running dependency.
- No schema, migrations, data volume, credentials, persistence, or database connection.

### Dependencies

- Node.js and npm available for local development; Express dependencies may be declared/installed as part of scaffold setup.
- The API conventions in the constitution; endpoint names and payloads remain unapproved.
- PostgreSQL's role is unresolved (M-03); only the placeholder is in scope.

### Milestones

1. Backend entry point and Express startup structure are present.
2. API route boundary is present without business endpoints.
3. PostgreSQL is documented/marked as unused placeholder and has no application connection.

### Completion criteria

- The backend skeleton starts in the local development environment.
- No product API endpoint, Jira/Confluence call, or database persistence has been added.
- The PostgreSQL placeholder is unmistakably not an implemented database dependency.

## Phase 2 — Frontend setup

### Objectives

- Establish the React 18 and Vite frontend scaffold.
- Add basic UI organization and routing infrastructure without defining product screens.

### Deliverables

- Minimal Vite setup using React 18.
- Frontend entry point and basic route structure for the training scaffold.
- A neutral placeholder view only; no dashboard, login, settings, or other product screen is implied.
- No API calls or Jira/Confluence credentials in the frontend.

### Dependencies

- Node.js and npm.
- A routing approach/library selection before routing implementation; none is specified in the reviewed documents.
- M-01: no training-scaffold behavior beyond the technology structure is currently approved.

### Milestones

1. Vite development startup renders the scaffold.
2. A route structure can be exercised without adding product behavior.

### Completion criteria

- The React 18/Vite scaffold starts successfully.
- Basic routing is limited to training-shell structure and neutral placeholders.
- No user-facing Jira dashboard screen or unapproved functionality is represented as implemented.

## Phase 3 — Feature implementation

### Objectives

- Implement only behavior explicitly approved for the exploratory training scaffold.
- Keep the scaffold separate from the native Jira dashboard and avoid inferring application features from dashboard requirements.

### Deliverables

- A feature-scope decision linked to the applicable unresolved findings before any non-placeholder behavior is implemented.
- Only the explicitly approved scaffold behavior, if any.
- If no behavior is approved, no feature code; record this phase as scope-closed without feature implementation.

### Dependencies

- M-01: clarify whether the scaffold is structure-only or has specific training demonstrations.
- Any proposed feature must have an approved scope and acceptance criteria before implementation.
- No live Jira or Confluence integration is permitted in this phase.
- No PostgreSQL persistence is permitted; M-03 must be resolved before any database behavior or schema is considered.

### Milestones

1. Review the approved feature list against the native-product boundary.
2. Obtain approval for each proposed scaffold behavior before implementation.
3. Implement only approved behavior, or close the phase with no feature work if none is approved.

### Completion criteria

- Every implemented behavior is traceable to explicit scaffold approval.
- No native Jira dashboard replacement, live Jira/Confluence integration, unapproved API, or persisted Jira data exists.
- Unresolved business requirements are not filled with assumptions.

## Phase 4 — Integration and testing

### Objectives

- Integrate frontend and backend only where an approved scaffold API contract makes integration applicable.
- Test the scaffold and any approved behavior; perform a final scope and security verification.

### Deliverables

- Frontend/backend integration only for approved endpoints; otherwise, document that no application integration is in scope.
- Automated tests for backend startup/structure, frontend startup/routing, and any approved behavior.
- Final verification record covering scope boundaries, security, and test results.

### Dependencies

- An approved API contract before frontend/backend data integration; the current specification defines no endpoints.
- An approved test approach and any required non-production environment for approved behavior.
- T-01: no Jira connection unless separately approved with identity, authorization, test-environment, and secret-handling decisions.
- T-03: measurable non-functional targets only if stakeholders require them; no targets are assumed here.

### Milestones

1. Run automated tests for the scaffold.
2. Verify any approved frontend/backend integration against its contract; skip this milestone if no contract exists.
3. Complete final checks for secrets, external integrations, database usage, and product-scope boundaries.

### Completion criteria

- Required scaffold tests and startup/build checks pass.
- No credentials are committed or exposed in frontend assets, logs, images, or errors.
- No live Jira/Confluence integration or PostgreSQL persistence is present.
- The result is documented as an exploratory training scaffold, not the user-facing native Jira dashboard.

## Open dependencies and stakeholder decisions

These items are carried forward from [clarify.md](./clarify.md). They remain unresolved; this plan does not supply answers.

| Finding | Open dependency / decision | Planning impact |
|---|---|---|
| M-01 | Decide whether the training scaffold is structure-only or may demonstrate explicitly approved behavior. | Blocks Phase 3 feature work; does not block the structural setup in Phases 1–2. |
| M-02 | No concrete Confluence use case is defined. | Confluence remains out of scope; no integration work is planned. |
| M-03 | Decide PostgreSQL's role and any approved data handling. | Placeholder only until resolved; blocks database behavior, schema, and persistence. |
| U-01 | Confirm the exact Accelerators board name or numeric ID. | Blocks configuring board-specific native Jira dashboard content; does not block the training scaffold. |
| U-02 | Define sprint-health and scope-change indicators. | Blocks those native dashboard indicators, not the training scaffold setup. |
| U-03 | Decide status mapping and treatment of statuses outside To Do, In Progress, and Done. | Blocks finalizing counts for workflows with additional/custom statuses. |
| U-04 | Verify gadget support; choose the remaining-Story-Points fallback and clarify unestimated-issue handling. | Blocks the conditional per-assignee points view/fallback decision. |
| U-05 | Identify dashboard configurator, sharing authority, and marketplace-gadget approver. | May block native dashboard configuration or sharing changes, depending on required permissions. |
| T-01 | Approve any proposed scaffold Jira connection, identity/authorization flow, test environment, and secret handling. | No Jira connection is planned; blocks any future scaffold integration. |
| T-02 | Validate available Jira gadgets and approve any marketplace fallback. | Blocks the conditional per-assignee points capability if standard gadgets do not support it. |
| T-03 | Decide whether measurable freshness, performance, availability, accessibility, browser-support, or recovery targets are required. | Not a blocker for structural setup; blocks commitments or acceptance checks that depend on those targets. |
