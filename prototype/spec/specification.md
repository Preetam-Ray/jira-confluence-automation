# Product Specification: Accelerators Jira Sprint Progress Dashboard

**Status:** Draft — the intended user-facing product is the native Jira dashboard. The training-mandated application stack is an exploratory scaffold, not its replacement.
**Project:** Module 17 prototype
**Related documents:** [constitution.md](./constitution.md), `JIRA_DASHBOARD_REQUIREMENTS.md`

This specification uses the Jira dashboard requirements as the product source of truth. The React/Node/PostgreSQL stack is mandated for a separate exploratory training scaffold only; it is not an approved replacement for, or implementation of, the user-facing native Jira dashboard. The existing `backlog.md` is for the separate ECRM weekly-report automation and does not define requirements for this product.

Requirement statuses used below:

- **Confirmed:** Explicitly present in the Jira dashboard requirements or constitution.
- **Conditional:** Required only under the condition stated.
- **Unresolved:** Needs a product or technical decision; do not infer an implementation.
- **Training scaffold constraint:** Mandated for the exploratory scaffold, but not a confirmed dashboard capability.

## 1. Product overview, objectives, and target users

### 1.1 Product overview

The requested product outcome is a private, at-a-glance view of the Accelerators team's progress in its current Jira sprint. The source requirements specify a **native Jira dashboard**, not a separate web application.

The exploratory training scaffold is mandated to use React 18 with Vite, Node.js with Express, PostgreSQL 15, Docker, and Docker Compose. It is not the user-facing dashboard and is not approved to replace the native Jira dashboard. The scaffold's intended behavior and PostgreSQL's role remain unresolved; this specification does not authorize a standalone dashboard, Jira API proxy, or database-backed copy of Jira data.

### 1.2 Objectives

1. Make the current active sprint's health and scope changes visible to the requesting user.
2. Show the sprint burndown in Story Points.
3. Show issue counts for To Do, In Progress, and Done.
4. Make issues in Jira status `Blocked` easy to identify, with their summary, assignee, and status.
5. Show remaining Story Points by assignee when an available Jira gadget supports it; otherwise use the stated issue-list or approved marketplace-gadget fallback.
6. Preserve the requesting user's privacy and Jira's existing project and issue permissions.

The source material supplies no numerical success metrics, freshness targets, performance targets, or availability targets.

### 1.3 Target users

| User | Status | Need |
|---|---|---|
| Requesting user / dashboard owner | Confirmed | Privately inspect the current sprint's progress. |
| Accelerators team | Confirmed as the team represented in the dashboard | Its current active sprint is the dashboard's scope. Membership alone does not grant dashboard access. |
| Other stakeholders | Confirmed as not having access by default | Must not view the dashboard unless the owner deliberately changes sharing. |
| Administrator configuring the board/dashboard | Assumption; role and workflow are not specified | May be involved in confirming the board and available gadgets. This document does not grant administrative functions. |

## 2. Functional requirements and user stories

### 2.1 Functional requirements

| ID | Requirement | Status |
|---|---|---|
| FR-01 | Present a private dashboard for the requesting user. | Confirmed |
| FR-02 | Scope dashboard content to the Accelerators team's dedicated Scrum board and its current active sprint. | Confirmed |
| FR-03 | Do not include historical sprint comparisons. | Confirmed |
| FR-04 | Show sprint health and scope changes. The precise health definition and scope-change presentation are not defined. | Confirmed outcome; details unresolved |
| FR-05 | Show the current sprint burndown in Story Points. | Confirmed |
| FR-06 | Show issue counts grouped by To Do, In Progress, and Done. | Confirmed |
| FR-07 | Identify blocked issues by the exact Jira status `Blocked` and show each issue's summary, assignee, and status. | Confirmed |
| FR-08 | Show remaining Story Points per assignee if an available Jira gadget supports that aggregation. | Conditional |
| FR-09 | If FR-08 cannot be satisfied by an available standard gadget, use an issue list with assignee and Story Points columns, or an approved marketplace gadget. Which fallback to choose is unresolved. | Conditional |
| FR-10 | Respect Jira's existing project and issue permissions; do not reveal data the viewer cannot access in Jira. | Confirmed |
| FR-11 | Use the exact Accelerators board, after its name or numeric board ID is confirmed. | Confirmed scope; board identifier unresolved |
| FR-12 | What, if any, behavior should the training scaffold demonstrate beyond its mandated technology structure? | Unresolved scope question; not an approved product feature or a replacement for the native Jira dashboard |
| FR-13 | Is there a concrete Confluence use case for this product? | Unresolved scope question; Confluence integration is not in confirmed product scope |

### 2.2 User stories

- **US-01 — Inspect the active sprint:** As the requesting user, I want one private view of the Accelerators team's current active sprint so I can see its progress without comparing historical sprints.
- **US-02 — Assess sprint progress:** As the requesting user, I want sprint health, scope changes, and a Story Point burndown so I can review the sprint's progress.
- **US-03 — Review workflow distribution:** As the requesting user, I want issue counts for To Do, In Progress, and Done so I can see the current distribution of work.
- **US-04 — Find blocked work:** As the requesting user, I want a list of issues whose Jira status is `Blocked`, including summary, assignee, and status, so I can identify blocked items.
- **US-05 — Review remaining work by assignee:** As the requesting user, I want remaining Story Points per assignee when Jira supports that aggregation; otherwise I want the specified issue-list or approved-gadget fallback.
- **US-06 — Preserve access boundaries:** As the dashboard owner, I want the dashboard private by default and governed by Jira's existing permissions so other users do not gain access implicitly.

No user stories are defined for modifying Jira issues, managing sprints, publishing reports, or using Confluence.

## 3. User workflows and use cases

The only confirmed workflow is viewing the private native Jira dashboard. These steps describe the expected product outcome, not a new sign-in or configuration flow:

1. The requesting user opens the Jira dashboard while using their existing Jira account.
2. Jira applies its existing account, project, issue, board, and dashboard visibility permissions.
3. The dashboard's sprint-related gadgets or filters use the confirmed Accelerators Scrum board and current active sprint.
4. The user reviews sprint health and scope changes, Story Point burndown, issue counts by the named statuses, blocked issues, and—when supported—remaining Story Points per assignee.
5. If the standard Jira gadget cannot aggregate remaining Story Points by assignee, the selected approved fallback presents the specified issue-list columns or uses an approved marketplace gadget.

### Use cases

| ID | Use case | Expected outcome |
|---|---|---|
| UC-01 | View current sprint dashboard | The owner sees only the current active sprint for the Accelerators board, subject to Jira permissions. |
| UC-02 | Review sprint progress | The owner can inspect health/scope-change information and Story Point burndown. The precise health and scope-change definitions remain open. |
| UC-03 | Review issue status distribution | Counts are presented for To Do, In Progress, and Done. Status mapping beyond those named categories is not specified. |
| UC-04 | Inspect blocked issues | Issues with Jira status exactly `Blocked` are listed with summary, assignee, and status, subject to Jira permissions. |
| UC-05 | Review assignee remaining work | The supported gadget aggregation is shown, or an unresolved approved fallback is selected and used. |

There is no confirmed workflow for creating or editing a dashboard through the prototype, configuring user accounts, changing Jira issues, or interacting with Confluence.

## 4. UI screens and expected behavior

### 4.1 Confirmed native Jira dashboard

The source requirements call for one native Jira dashboard that is private to the requesting user. Its content must include the items below. Exact gadget names, positions, refresh behavior, responsive layout, and visual design are not specified.

| Dashboard area | Expected behavior | Status |
|---|---|---|
| Sprint health and scope changes | Show these for the current active sprint. The meaning and specific visualizations need clarification. | Outcome confirmed; presentation unresolved |
| Sprint burndown | Display burndown in Story Points for the current active sprint. | Confirmed |
| Issue counts | Display counts for To Do, In Progress, and Done. | Confirmed |
| Blocked issues | List issues in Jira status `Blocked` with summary, assignee, and status. | Confirmed |
| Remaining Story Points by assignee | Show the aggregation if a standard gadget supports it; otherwise use an accepted fallback. | Conditional; fallback choice unresolved |

The dashboard must not silently broaden its scope to other boards, sprints, or historical comparisons.

### 4.2 Standalone prototype screens

No standalone web-app screen or behavior is approved for the user-facing product. In particular, the requirements do not define a login screen, account/credential form, dashboard setup screen, settings screen, or separate dashboard page. React placeholder files belong to the exploratory training scaffold only; they do not establish product screens or behavior.

## 5. API endpoints, request/response expectations, and errors

### 5.1 Endpoint inventory

The confirmed user-facing platform is a native Jira dashboard, and neither the requirements nor the backlog defines application API endpoints. The exploratory training scaffold has no approved API behavior. Therefore:

| API area | Endpoint | Request/response contract | Status |
|---|---|---|---|
| Dashboard data | None specified | No route, parameters, payload, or response schema is approved. | Unresolved / not authorized |
| Jira integration | None specified | No direct Jira REST integration contract or authentication flow is approved. | Unresolved |
| Confluence integration | None specified | No Confluence endpoint or operation is defined. | Out of scope pending requirements |

Do not invent endpoint paths, query parameters, data schemas, or CRUD operations to fill this section. If API behavior is separately approved for the training scaffold, define and review its contract before implementation.

### 5.2 API conventions if an API is later approved

These are constitution-level design principles, not an endpoint contract:

- Prefer a versioned, resource-oriented HTTP API with JSON bodies; confirm version prefix and resource names before implementation.
- Validate inputs at the request boundary and use appropriate HTTP status codes.
- Return stable machine-readable error codes and safe messages.
- Do not return stack traces, credentials, or raw upstream Jira/Confluence error payloads.
- Distinguish validation, authorization, upstream-service, and unexpected server failures. Never disguise failures as successful empty data.
- Log actionable diagnostics without credential values or unnecessary issue/person data.

### 5.3 Error cases to address if an API is approved

The exact transport representation is unresolved, but an approved API must define safe handling for invalid input, unauthenticated or unauthorized access, unavailable or rejected upstream Jira responses, and unexpected server failures. Error responses must not expose secrets or data that the caller is not allowed to see. Retry, timeout, rate-limit, and partial-data behavior also require an explicit contract; none is specified here.

## 6. Data model and PostgreSQL entities

### 6.1 Confirmed information needed for the dashboard

The requirements identify these Jira concepts or display values:

| Concept | Required use | Source/status |
|---|---|---|
| Accelerators dedicated Scrum board | Limits the dashboard to the team's board. Exact name or numeric ID is pending confirmation. | Jira; confirmed scope |
| Current active sprint | Limits all sprint-related content; excludes historical comparisons. | Jira; confirmed scope |
| Issue status | Used for To Do, In Progress, Done counts and exact `Blocked` identification. | Jira; confirmed use |
| Issue summary and assignee | Shown in the blocked-issues list. | Jira; confirmed use |
| Story Points | Used for sprint burndown and the conditional remaining-points-by-assignee view. | Jira; confirmed use |
| Sprint health and scope-change information | Shown on the dashboard; exact fields, calculation, and representation are unspecified. | Jira; details unresolved |

The source requirements do not define field IDs, status-category mappings, missing-estimate treatment, null handling, data-refresh timing, or whether “remaining Story Points” is available as a Jira field/gadget value.

### 6.2 PostgreSQL decision

PostgreSQL 15 is mandated as part of the exploratory training scaffold, but its intended role is unresolved. No requirement establishes persistence, caching, synchronization, or a database-backed read model. **No PostgreSQL entities or schema are approved.** The current specification therefore defines no tables, columns, keys, or migrations.

Do not persist Jira issues, user identities, credentials, or sprint snapshots solely because PostgreSQL is in the scaffold. If persistence is later justified, approve its purpose, exact data fields, source of truth, retention/deletion policy, access controls, and migration strategy first. Jira remains the source of truth for the confirmed dashboard information.

## 7. Integration requirements for Jira and Confluence

### 7.1 Jira

- The confirmed deliverable is a native Jira dashboard using the Accelerators team's dedicated Scrum board.
- Configure sprint-related gadgets and filters for the current active sprint only.
- Respect existing Jira project and issue permissions.
- Use Jira's existing status `Blocked` to identify blocked issues.
- Use Story Points for the burndown and conditional remaining-work aggregation.
- Confirm the exact board name or numeric board ID before configuration.
- Standard Jira gadgets may not support remaining Story Points per assignee. If unavailable, use the requirements' issue-list alternative or an approved marketplace gadget.
- No direct Jira REST API integration, service account, token type, OAuth flow, synchronization process, or caching behavior is specified. Any such integration, including for the exploratory scaffold, requires separate approval and a defined security model.

### 7.2 Confluence

No Confluence feature or integration is defined in `JIRA_DASHBOARD_REQUIREMENTS.md`. The title/context “Jira/Confluence automation” alone does not define a business capability. The product must not request Confluence credentials, read or write Confluence content, or claim Confluence integration until requirements define the use case, users, content scope, allowed operations, permissions, and authentication model.

## 8. Non-functional requirements

| Area | Requirement | Status / gap |
|---|---|---|
| Security and privacy | Keep the dashboard private to the requesting user unless sharing is deliberately changed; respect Jira's existing permissions. Never expose credentials in source, frontend assets, images, logs, or errors. | Confirmed and constitution principle |
| Credential handling | Any future integration credentials must remain server-side and be supplied through an approved runtime secret mechanism; use least privilege. Exact mechanism and identity model are unresolved. | Constitution principle; integration unresolved |
| Data minimization | Do not persist Jira data in PostgreSQL until purpose, fields, access policy, and retention are approved. Do not collect Confluence credentials without an approved Confluence scope. | Confirmed constraint |
| Performance | Dashboard should serve the “at-a-glance” purpose, but no response-time, load, or concurrency target is specified. Define measurable targets after platform and integration decisions. | Unresolved |
| Reliability | No uptime, recovery-time, retry, refresh, or stale-data target is specified. Do not silently substitute stale or empty data for a failed upstream request if an API is later approved. | Unresolved plus API error principle |
| Usability | Present the listed sprint information in a way that supports at-a-glance review; preserve the named fields and status groupings. Layout, accessibility target, device support, and refresh indication are unspecified. | Goal confirmed; details unresolved |
| Compatibility | Training-mandated exploratory scaffold stack is React 18/Vite, Node.js/Express, PostgreSQL 15, Docker, and Docker Compose. Runtime/browser support ranges and deployment target are unspecified. | Training scaffold constraint; not the user-facing product platform |
| Maintainability | Keep presentation, request handling, integrations, and persistence concerns separated; document approved API and security-sensitive configuration. | Constitution guidance |
| Testability | Use synthetic or sanitized fixtures. Test permissions and safe errors for any approved integration, using an approved non-production environment. | Constitution requirement |

## 9. Acceptance criteria

These criteria are based on the confirmed Jira dashboard requirements. Items requiring a product decision are marked blocked rather than treated as implicitly accepted.

### AC-01 — Platform and privacy

- **Given** the dashboard is configured,
- **When** the requesting user opens it,
- **Then** it is a native Jira dashboard and is private to that user by default.
- **And** dashboard visibility is not broadened implicitly.
- **And** any viewer sees only information permitted by their existing Jira project and issue permissions.

**Status:** The native dashboard behavior is confirmed. A separate React web application is not an acceptable substitute without an explicit scope change.

### AC-02 — Board and sprint scope

- **Given** the exact Accelerators Scrum board has been confirmed,
- **When** the dashboard displays sprint content,
- **Then** its sprint gadgets and filters use that board's current active sprint only.
- **And** historical sprint comparisons are absent.

**Status:** Blocked until the board name or numeric ID is confirmed.

### AC-03 — Sprint progress views

- **When** the dashboard is available,
- **Then** it shows sprint health and scope changes,
- **And** it shows the sprint burndown in Story Points.

**Status:** The outcomes are confirmed. Acceptance details for “health” and “scope changes” need clarification.

### AC-04 — Status counts

- **When** the dashboard displays issue counts,
- **Then** it shows counts for To Do, In Progress, and Done for the current active sprint.

**Status:** Confirmed. Handling of statuses outside those named categories needs clarification.

### AC-05 — Blocked-issue list

- **When** issues have Jira status exactly `Blocked`,
- **Then** those issues are identifiable in a list showing summary, assignee, and status,
- **And** the list respects the viewer's Jira permissions.

**Status:** Confirmed.

### AC-06 — Remaining Story Points by assignee

- **Given** an available Jira gadget supports the aggregation,
- **When** the dashboard is configured,
- **Then** it shows remaining Story Points per assignee.
- **Otherwise**, it uses an issue list with assignee and Story Points columns or an approved marketplace gadget.

**Status:** Conditional; fallback selection and marketplace approval process need clarification.

### AC-07 — No unsupported integration or persistence

- **When** the prototype is developed,
- **Then** no Confluence integration, unapproved Jira API behavior, or PostgreSQL persistence is introduced without an approved requirement and security/data-handling decisions.

**Status:** Confirmed constraint.

## 10. Assumptions, dependencies, and unresolved questions

### 10.1 Assumptions requiring confirmation

1. The requesting user has or can obtain permission to configure and view a private dashboard for the Accelerators board.

These assumptions do not authorize implementing the implied behavior. The native Jira dashboard is the intended user-facing product; the training stack is only an exploratory scaffold.

### 10.2 Dependencies

- Access to the Jira instance and the Accelerators team's dedicated Scrum board.
- Confirmation of that board's exact name or numeric ID.
- Jira gadgets capable of showing the requested metrics, or a decision on the permitted fallback for remaining Story Points by assignee.
- Existing Jira permissions that allow the requesting user to see the relevant board and issue data.
- If any application behavior or Jira connection is proposed for the training scaffold: an explicitly approved scope, API contract if applicable, authentication/authorization model, secret-delivery mechanism, and runtime/deployment target.
- A decision on PostgreSQL's role in the training scaffold before adding database behavior or entities.
- If Confluence is brought into scope: approved Confluence use cases, data boundaries, permissions, authentication, and test environment.

### 10.3 Unresolved questions

1. What, if any, behavior should the exploratory training scaffold demonstrate beyond its mandated technology structure?
2. What is the exact Accelerators Scrum board name or numeric ID?
3. How should “sprint health” and “scope changes” be defined and displayed?
4. What is the accepted behavior for issues with statuses outside To Do, In Progress, Done, and Blocked?
5. Which gadget supports remaining Story Points per assignee in the target Jira environment? If none, which fallback is selected, and who approves a marketplace gadget?
6. What data-refresh/freshness, performance, availability, accessibility, and browser-support targets are required?
7. Is any Jira connection needed for the training scaffold? If so, what identity/authentication flow and permission propagation are approved?
8. What is PostgreSQL's intended role in the training scaffold? No product persistence requirement is established.
9. Is any Confluence capability actually required? If so, what specific user task and content are in scope?
10. If API behavior is approved for the training scaffold, what endpoints, fields, filtering, pagination, rate-limit behavior, and error contract are required?

### 10.4 Source and scope notes

- `JIRA_DASHBOARD_REQUIREMENTS.md` is the product source for the confirmed dashboard content and constraints.
- `prototype/spec/constitution.md` records the training scaffold stack, security principles, conventions, and scope boundaries.
- The root `backlog.md` is explicitly an ECRM weekly-report automation backlog with a Python standard-library implementation. It does not supply Jira or Confluence capabilities and is not used as a feature source for this specification.
- No application code, API contract, database schema, or Confluence workflow is created or implied by this document.
