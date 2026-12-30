# Module 17 Specification Verification Checklist

**Verification date:** 2026-12-30
**Current commit checked:** `e1de88cf6cf37daa6a1bd27569fa930461cea89c`
**Scope:** This checklist assesses the exploratory React/Node training scaffold against the product specification. The intended user-facing product remains the native Jira dashboard; the scaffold does not implement or replace it.

## Classification meanings

- **Implemented and verified:** Present in the scaffold and supported by a recorded check.
- **Not implemented — explicitly out of scope:** Not part of the exploratory scaffold; it may still be a confirmed native-Jira product requirement.
- **Blocked by unresolved stakeholder decision:** Cannot be finalized until the named scope, product, or technical decision is made.
- **Not yet verified:** Evidence or a target is missing; the absence is not treated as an approval or a pass.

## Verification evidence snapshot

| Area | Evidence |
|---|---|
| Frontend shell and routing | React 18/Vite package and React Router DOM 7 are in [`../frontend/package.json`](../frontend/package.json). [`../frontend/src/routes/AppRoutes.jsx`](../frontend/src/routes/AppRoutes.jsx) defines only `/`; [`../frontend/test/App.test.jsx`](../frontend/test/App.test.jsx) verifies the neutral shell. Frontend test passed 1/1; build passed with 22 modules. |
| Backend shell and empty routing | [`../backend/src/server.js`](../backend/src/server.js) starts Express on loopback and mounts the empty router in [`../backend/src/routes/index.js`](../backend/src/routes/index.js). [`../backend/test/server.test.js`](../backend/test/server.test.js) verifies startup and 404 responses for `/` and `/api/`. Backend test passed 1/1. |
| Services and persistence | [`../docker-compose.yml`](../docker-compose.yml) validates and defines only placeholder frontend/backend services. PostgreSQL is labeled unused with unresolved role; no PostgreSQL service, schema, or persistence is configured. |
| Dependencies and static scope checks | The verification report records zero vulnerabilities for frontend/backend audits and no Jira/Confluence clients or credentials. The frontend source makes no API calls; the backend test uses loopback only. |
| Current test/build checks | On current HEAD, `npm.cmd test` passed in both packages; frontend `npm.cmd run build` passed; both `npm.cmd audit` checks and `docker compose config` passed. The frontend build emits two non-fatal React Router `use client` directive warnings. |
| Verification-record revision | [`../reports/scaffold-verification.md`](../reports/scaffold-verification.md) records checked commit `24d9af0b6571f4e1d1d597c759409fad6e96caf4` in its header, while current HEAD is `e1de88cf6cf37daa6a1bd27569fa930461cea89c`. The checks above were rerun on current HEAD; the report header does not identify that newer snapshot. |

## 1. Product outcome, objectives, and users

| Specification requirement | Classification | Evidence and gap |
|---|---|---|
| Product outcome: a private, at-a-glance view of the Accelerators team's current Jira sprint, delivered as a native Jira dashboard. | **Not implemented — explicitly out of scope** | The scaffold README identifies the native Jira dashboard as the intended product and says the scaffold does not implement product functionality. No Jira dashboard was configured by this work. See [`../README.md`](../README.md) and constitution §1–3. |
| Objective 1: show sprint health and scope changes. | **Blocked by unresolved stakeholder decision** | The outcome is confirmed, but definitions and presentation remain unresolved (U-02); no dashboard screen is implemented. |
| Objective 2: show the current sprint burndown in Story Points. | **Not implemented — explicitly out of scope** | This is native Jira dashboard content, not a React feature. No burndown or Jira data is in the scaffold. |
| Objective 3: show counts for To Do, In Progress, and Done. | **Not implemented — explicitly out of scope** | No product counts are implemented. Status mapping beyond the named categories is unresolved (U-03). |
| Objective 4: identify `Blocked` issues with summary, assignee, and status. | **Not implemented — explicitly out of scope** | No issue list or Jira data is implemented in the scaffold. |
| Objective 5: show remaining Story Points by assignee or the specified fallback. | **Blocked by unresolved stakeholder decision** | Gadget support, unestimated-issue handling, and fallback/marketplace approval remain unresolved (U-04/T-02/U-05). |
| Objective 6: preserve privacy and Jira permissions. | **Not implemented — explicitly out of scope** | These are native Jira dashboard access rules. The scaffold has no authentication or Jira data and cannot demonstrate permission propagation. |
| Requesting user/dashboard owner is the private dashboard's intended user. | **Not implemented — explicitly out of scope** | No product dashboard or account flow is implemented. |
| Accelerators team is represented by sprint data; membership alone does not grant dashboard access. | **Not implemented — explicitly out of scope** | No membership-based access behavior exists in the scaffold. |
| Other stakeholders receive no access unless sharing is deliberately changed. | **Not implemented — explicitly out of scope** | No dashboard sharing or authorization behavior is implemented. |
| Administrator/configurator role and workflow. | **Not yet verified** | The specification labels this an assumption; no role or configuration workflow was approved or implemented. |

## 2. Functional requirements

| ID | Classification | Evidence and gap |
|---|---|---|
| FR-01 — Private dashboard for the requesting user. | **Not implemented — explicitly out of scope** | No native Jira dashboard or dashboard-sharing configuration was performed. |
| FR-02 — Use the Accelerators dedicated Scrum board and its current active sprint. | **Blocked by unresolved stakeholder decision** | The exact board name/ID is not confirmed (U-01). No dashboard is configured. |
| FR-03 — Exclude historical sprint comparisons. | **Not implemented — explicitly out of scope** | No sprint view exists in the scaffold. |
| FR-04 — Show sprint health and scope changes. | **Blocked by unresolved stakeholder decision** | The outcome is confirmed; definitions and presentation remain unresolved (U-02). |
| FR-05 — Show current sprint burndown in Story Points. | **Not implemented — explicitly out of scope** | No Jira gadget or sprint data is implemented. |
| FR-06 — Show issue counts for To Do, In Progress, and Done. | **Not implemented — explicitly out of scope** | No dashboard counts are implemented. Treatment of other/custom statuses remains unresolved (U-03). |
| FR-07 — List exact-status `Blocked` issues with summary, assignee, and status. | **Not implemented — explicitly out of scope** | No issue data or list is implemented. |
| FR-08 — Show remaining Story Points per assignee when an available standard Jira gadget supports it. | **Blocked by unresolved stakeholder decision** | Target-instance gadget capability has not been verified; the conditional view remains pending U-04/T-02. |
| FR-09 — Use an issue-list or approved marketplace-gadget fallback if FR-08 is unsupported. | **Blocked by unresolved stakeholder decision** | Fallback selection, unestimated-issue behavior, and marketplace approval remain unresolved (U-04/U-05/T-02). |
| FR-10 — Respect existing Jira project and issue permissions. | **Not implemented — explicitly out of scope** | No Jira connection or dashboard configuration exists in the scaffold. |
| FR-11 — Use the exact Accelerators board after its name or ID is confirmed. | **Blocked by unresolved stakeholder decision** | Board identity is still unresolved (U-01). |
| FR-12 — Decide what, if any, training-scaffold behavior is approved beyond its technology structure. | **Blocked by unresolved stakeholder decision** | This is an open scope question (M-01), not an approved feature. The implemented scaffold remains neutral and structural. |
| FR-13 — Determine whether a concrete Confluence use case exists. | **Not implemented — explicitly out of scope** | No Confluence use case or integration is in confirmed product scope. |

## 3. User stories and workflows

| ID | Classification | Evidence and gap |
|---|---|---|
| US-01 — Inspect the private active-sprint view. | **Not implemented — explicitly out of scope** | No native Jira dashboard is delivered by the scaffold. |
| US-02 — Review health, scope changes, and Story Point burndown. | **Blocked by unresolved stakeholder decision** | The dashboard is not implemented; health/scope definitions remain unresolved (U-02). |
| US-03 — Review To Do, In Progress, and Done counts. | **Not implemented — explicitly out of scope** | No product counts are implemented; custom status handling remains unresolved (U-03). |
| US-04 — Find exact-status `Blocked` work with the required fields. | **Not implemented — explicitly out of scope** | No Jira issue list is implemented. |
| US-05 — Review remaining Story Points by assignee or an accepted fallback. | **Blocked by unresolved stakeholder decision** | Gadget capability and fallback approvals remain unresolved (U-04/T-02/U-05). |
| US-06 — Preserve private-by-default access and Jira permission boundaries. | **Not implemented — explicitly out of scope** | No dashboard access control is implemented in the training scaffold. |
| UC-01 — View current sprint dashboard for the Accelerators board. | **Blocked by unresolved stakeholder decision** | Board identifier is unresolved (U-01), and native dashboard configuration is not part of this scaffold. |
| UC-02 — Review sprint progress and Story Point burndown. | **Blocked by unresolved stakeholder decision** | Sprint-health/scope definitions remain unresolved (U-02); no native dashboard is configured. |
| UC-03 — Review issue-status distribution. | **Blocked by unresolved stakeholder decision** | Counts are not implemented; mapping other statuses remains unresolved (U-03). |
| UC-04 — Inspect blocked issues subject to Jira permissions. | **Not implemented — explicitly out of scope** | No native dashboard or Jira issue integration is implemented. |
| UC-05 — Review assignee remaining work using supported gadget/fallback. | **Blocked by unresolved stakeholder decision** | Gadget capability and fallback choices remain unresolved (U-04/T-02/U-05). |
| Viewing workflow using the requesting user's existing Jira account and permissions. | **Not implemented — explicitly out of scope** | No sign-in, authentication, or Jira permission flow exists in the scaffold; no new login flow was inferred. |
| Creating/editing dashboards, changing Jira issues, or interacting with Confluence. | **Not implemented — explicitly out of scope** | No such workflow is approved; the scaffold contains no product endpoints or integrations. |
| Issue creation/editing, workflow transitions, comments, notifications, AI summaries, cross-project reporting, or other unapproved capabilities. | **Implemented and verified** | The backend exposes no product endpoint; the React app contains only the neutral root route. Tests verify the absence of product routes. |

## 4. UI requirements

| Requirement | Classification | Evidence and gap |
|---|---|---|
| Native dashboard: sprint health and scope-change area. | **Blocked by unresolved stakeholder decision** | Definition/presentation needs U-02; no Jira dashboard UI is implemented. |
| Native dashboard: Story Point burndown area. | **Not implemented — explicitly out of scope** | No dashboard gadget or sprint data exists in the scaffold. |
| Native dashboard: To Do, In Progress, Done count area. | **Not implemented — explicitly out of scope** | No dashboard counts are implemented; status mapping beyond these names remains unresolved. |
| Native dashboard: blocked-issue list with summary, assignee, and status. | **Not implemented — explicitly out of scope** | No product list or Jira data is implemented. |
| Native dashboard: remaining Story Points per assignee. | **Blocked by unresolved stakeholder decision** | Jira gadget capability and fallback approval are unresolved (U-04/T-02/U-05). |
| No approved standalone login, credential, dashboard-setup, settings, or product-dashboard screen. | **Implemented and verified** | The frontend renders only the neutral training placeholder in [`../frontend/src/routes/AppRoutes.jsx`](../frontend/src/routes/AppRoutes.jsx); [`../frontend/test/App.test.jsx`](../frontend/test/App.test.jsx) passes. No product screen is represented as implemented. |

## 5. API and error-handling requirements

| Requirement | Classification | Evidence and gap |
|---|---|---|
| No endpoint, request, response, or data schema is currently approved. | **Implemented and verified** | [`../backend/src/routes/index.js`](../backend/src/routes/index.js) is empty; [`../backend/test/server.test.js`](../backend/test/server.test.js) verifies `/` and `/api/` return 404. |
| Dashboard-data API contract. | **Not implemented — explicitly out of scope** | No endpoint or contract is authorized; P4-03 remains blocked. |
| Direct Jira REST endpoint/authentication flow. | **Not implemented — explicitly out of scope** | No Jira client, credential, or upstream call exists in the application. Any future connection also requires T-01 approval. |
| Confluence endpoint or operation. | **Not implemented — explicitly out of scope** | No Confluence use case is approved; no client or endpoint exists. |
| If an API is approved: versioned/resource-oriented JSON contract, input validation, status codes, stable safe errors, and differentiated failure handling. | **Not implemented — explicitly out of scope** | No API contract or product route is approved. The current 404s demonstrate absence of endpoints, not fulfillment of an API error contract. |
| If an API is approved: do not expose stack traces, credentials, raw upstream errors, or unauthorized data. | **Not implemented — explicitly out of scope** | No upstream API or product error response exists to verify. Source/security checks found no credential literals or integration calls. |
| If an API is approved: define invalid-input, authentication/authorization, upstream, timeout, rate-limit, retry, and partial-data behavior. | **Blocked by unresolved stakeholder decision** | These cases require an approved contract; no such contract exists (P4-03/specification §5). |

## 6. Data model and PostgreSQL requirements

| Requirement/data concept | Classification | Evidence and gap |
|---|---|---|
| Accelerators board identity and Jira board fields. | **Blocked by unresolved stakeholder decision** | Exact board name/ID remains open (U-01); no Jira data is consumed by the scaffold. |
| Current active sprint; no historical sprint data. | **Not implemented — explicitly out of scope** | Native Jira dashboard data is not represented in the React app or stored in a database. |
| To Do, In Progress, Done, and exact `Blocked` statuses. | **Not implemented — explicitly out of scope** | No status mapping or issue data model is implemented; mapping additional/custom statuses remains unresolved (U-03). |
| Issue summary and assignee fields for blocked issues. | **Not implemented — explicitly out of scope** | No Jira issue data is copied or displayed by the scaffold. |
| Story Points for burndown and conditional assignee totals. | **Blocked by unresolved stakeholder decision** | The native dashboard feature is not implemented; gadget support, fallback, and estimate handling remain unresolved (U-04/T-02). |
| Sprint-health/scope-change fields and calculations. | **Blocked by unresolved stakeholder decision** | Required meaning, source fields, and presentation remain unresolved (U-02). |
| Field IDs, status-category mapping, null/missing-estimate handling, and refresh timing. | **Blocked by unresolved stakeholder decision** | These are explicitly unspecified in specification §6.1 and require product/technical decisions before a dashboard can be verified. |
| PostgreSQL entities, schema, tables, columns, keys, or migrations. | **Not implemented — explicitly out of scope** | No database entities are approved. Compose has no PostgreSQL service; no schema, migration, connection, or persistence exists. |
| PostgreSQL's role in the training scaffold. | **Blocked by unresolved stakeholder decision** | The scaffold documents PostgreSQL as unused with an unresolved role (M-03); no persistence requirement is inferred. |

## 7. Jira and Confluence integrations

| Integration requirement | Classification | Evidence and gap |
|---|---|---|
| Native Jira dashboard configured for the Accelerators board/current sprint. | **Not implemented — explicitly out of scope** | The training scaffold is not the native Jira dashboard; no Jira API, data, or dashboard configuration was added. |
| Preserve Jira project and issue permissions. | **Not implemented — explicitly out of scope** | No Jira integration or dashboard visibility behavior is implemented or tested. |
| Jira status `Blocked` and Story Points used by the dashboard. | **Not implemented — explicitly out of scope** | These remain native Jira dashboard requirements, not React features. |
| Direct Jira REST access, service identity, OAuth/token, synchronization, or caching. | **Not implemented — explicitly out of scope** | None is approved or present. Any proposed connection is gated by T-01 and security decisions. |
| Confluence read/write, credentials, or content access. | **Not implemented — explicitly out of scope** | No use case is confirmed; M-02 requires concrete approved requirements first. |

## 8. Non-functional requirements

| Area | Classification | Evidence and gap |
|---|---|---|
| Native dashboard privacy and Jira permission preservation. | **Not implemented — explicitly out of scope** | No dashboard or authorization behavior is implemented in the scaffold. |
| No hard-coded credentials, frontend API calls, or integrations in scaffold code. | **Implemented and verified** | Source/package review found no credential literals or integration markers; frontend source has no network calls. Backend test requests are loopback-only. |
| Secure transport, boundary validation, maintained dependencies, and review of permission changes for future remote integrations. | **Not yet verified** | The scaffold has no remote integrations or input-bearing product endpoints. Current npm audits report zero vulnerabilities; that does not verify future transport, validation, or access-control behavior. |
| Least privilege and approved runtime secret delivery for a future integration. | **Blocked by unresolved stakeholder decision** | No integration identity or secret mechanism is approved (T-01); no credentials are currently used. |
| Data minimization/no Jira persistence until approved. | **Implemented and verified** | No PostgreSQL service, database dependency, schema, connection, or persistence is present; Compose validation passed. |
| Performance and response-time targets. | **Blocked by unresolved stakeholder decision** | No measurable target is specified (T-03). |
| Reliability, availability, recovery, retry, and stale-data targets. | **Blocked by unresolved stakeholder decision** | Targets and API failure behavior are unspecified (T-03/specification §5.3). |
| At-a-glance dashboard usability, layout, accessibility, device support, and refresh indication. | **Blocked by unresolved stakeholder decision** | Product presentation is not implemented; detailed criteria are unspecified (T-03/specification §4 and §8). The neutral scaffold placeholder is not the product UI. |
| Training stack: React 18/Vite, Node.js/Express, Docker/Compose. | **Implemented and verified** | Package manifests, local startup, build/tests, and `docker compose config` were checked. |
| Runtime/browser support ranges and deployment target. | **Not yet verified** | The specification does not define a supported browser/runtime matrix or deployment target. |
| Separation of frontend rendering, backend bootstrap, route boundary, and documentation. | **Implemented and verified** | Frontend route is in `frontend/src/routes/`; backend route boundary is in `backend/src/routes/`; setup/scope are documented in [`../README.md`](../README.md). |
| JavaScript/JSX, focused React modules, explicit imports, naming/file conventions, and clearly organized tests. | **Implemented and verified** | The implementation uses React function components, `AppRoutes.jsx`, `createApp`/`startServer`, and separately named `test/` files. No formatter or linter was specified or added. |
| Testability using sanitized/synthetic data and approved-integration tests only. | **Implemented and verified** | Frontend test asserts only neutral placeholder rendering; backend test uses an ephemeral loopback port and no external service. No real Jira/Confluence data or credentials are used. |
| Authorization and safe-error tests for any approved integration. | **Not implemented — explicitly out of scope** | No integration is approved or present, so those integration-specific tests are not applicable to this scaffold. |

## 9. Acceptance criteria

| ID | Classification | Evidence and gap |
|---|---|---|
| AC-01 — Native Jira platform, private by default, existing Jira permissions. | **Not implemented — explicitly out of scope** | No native Jira dashboard was configured. The React shell is explicitly a training placeholder, not a substitute. |
| AC-02 — Confirmed board's current active sprint only; no historical comparisons. | **Blocked by unresolved stakeholder decision** | Board identifier is unresolved (U-01); no native dashboard or sprint filters are configured. |
| AC-03 — Sprint health/scope changes and Story Point burndown. | **Blocked by unresolved stakeholder decision** | Health/scope definitions remain unresolved (U-02); neither dashboard view is implemented. |
| AC-04 — Counts for To Do, In Progress, and Done. | **Not implemented — explicitly out of scope** | No native dashboard counts exist in the scaffold; mapping other statuses remains unresolved (U-03). |
| AC-05 — Exact `Blocked` issues listed with summary, assignee, status, and permissions. | **Not implemented — explicitly out of scope** | No Jira data or native dashboard list is implemented. |
| AC-06 — Per-assignee remaining Story Points with permitted fallback. | **Blocked by unresolved stakeholder decision** | Gadget support and fallback are unresolved (U-04/T-02/U-05). |
| AC-07 — No unsupported integration or PostgreSQL persistence. | **Implemented and verified** | Empty backend router, no integrations or database dependency, and Compose with placeholder services only; tests, audits, and source checks passed. |

## 10. Assumptions, dependencies, and unresolved questions

| Assumption, dependency, or question | Classification | Evidence and gap |
|---|---|---|
| Requesting user can configure and view a private dashboard for the Accelerators board. | **Not yet verified** | The specification labels this an assumption; no Jira access/configuration test was performed. |
| Access to Jira instance and dedicated Scrum board. | **Not yet verified** | No Jira connection or instance access was used for this scaffold verification. |
| Exact board name or numeric ID. | **Blocked by unresolved stakeholder decision** | U-01 remains open. |
| Definitions for sprint health and scope changes. | **Blocked by unresolved stakeholder decision** | U-02 remains open. |
| Treatment of custom statuses and status mapping. | **Blocked by unresolved stakeholder decision** | U-03 remains open. |
| Gadget support, fallback, unestimated issues, marketplace approval. | **Blocked by unresolved stakeholder decision** | U-04/T-02/U-05 remain open. |
| Dashboard configurator, sharing authority, and marketplace-gadget approver. | **Blocked by unresolved stakeholder decision** | U-05 remains open. |
| Measurable freshness, performance, availability, accessibility, recovery, and browser-support targets. | **Blocked by unresolved stakeholder decision** | T-03 remains open. |
| Whether the scaffold may demonstrate behavior beyond its structural shell. | **Blocked by unresolved stakeholder decision** | M-01/P3-01 remains blocked; no product feature was inferred. |
| Whether any Jira connection is needed and the identity/authentication/test environment/secret model. | **Blocked by unresolved stakeholder decision** | T-01 remains unresolved; no connection was added. |
| PostgreSQL role and any future persistence/data handling. | **Blocked by unresolved stakeholder decision** | M-03 remains open; PostgreSQL stays unused. |
| Concrete Confluence user task, content, operations, permissions, and authentication. | **Not implemented — explicitly out of scope** | No use case is confirmed (M-02); no Confluence integration or credentials were added. |
| API endpoints, fields, filtering, pagination, rate limits, and error contract if scaffold behavior is approved. | **Blocked by unresolved stakeholder decision** | No contract exists; P4-03 remains blocked. |
| Verification report's checked-commit identity. | **Not yet verified** | The report header names `24d9af0b6571f4e1d1d597c759409fad6e96caf4`; current HEAD is `e1de88cf6cf37daa6a1bd27569fa930461cea89c`. Tests/build/Compose checks were rerun at current HEAD for this checklist, but the report header itself was not changed. |

## Genuine gaps and remaining blockers

- No native Jira dashboard functionality has been implemented or verified. The confirmed FRs and ACs remain requirements for the native Jira product, not features of this React/Node scaffold.
- Decisions U-01 through U-05, T-01 through T-03, M-01, and M-03 remain open where cited above. Confluence remains out of scope pending a concrete use case (M-02).
- P3-01 remains blocked pending an explicit stakeholder scope decision. P4-03 remains blocked pending that decision and an approved internal API contract. No frontend/backend data integration is present.
- Current scaffold tests/build/audits pass, but the verification report's header commit does not match the current HEAD; update that record if it is to serve as the canonical current-snapshot report.
