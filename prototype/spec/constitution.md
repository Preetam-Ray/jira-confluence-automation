# Project Constitution

**Status:** Draft. The intended user-facing product is the native Jira dashboard; the mandated application stack is for an exploratory training scaffold only.

## 1. Project identity and purpose

- **Project name:** Accelerators Jira Sprint Progress Dashboard Prototype.
- **Purpose in the requirements:** Provide the requesting user a private, at-a-glance view of the Accelerators team's current active sprint in Jira.
- **Target user:** The requesting user who owns the private dashboard. The Accelerators team is the subject of its sprint information, not an automatically authorized audience. Other stakeholders must not gain access unless dashboard sharing is deliberately changed.
- **Confluence:** The project name used in conversation mentions Confluence, but the inspected requirements do not define a Confluence use case or capability. Confluence integration is out of scope until requirements are supplied and approved.

## 2. Technology stack and scope boundary

The exploratory training scaffold is mandated to use:

- React 18 with Vite for the frontend.
- Node.js with Express for the backend.
- PostgreSQL 15 for the database.
- Docker and Docker Compose for local container orchestration.

The user-facing product remains the private **native Jira dashboard**, as required by the Jira dashboard requirements. The training scaffold is exploratory only; it is not a separate user-facing web application or a replacement for that dashboard. This stack does not authorize application features, Jira API integration, or persistence.

PostgreSQL's intended role in the training scaffold is unresolved. The requirements do not establish that sprint data must be copied to PostgreSQL. Do not persist Jira data there unless its purpose, data model, retention, and access controls are approved.

## 3. Product scope and non-goals

The confirmed dashboard scope is limited to the Accelerators team's dedicated Scrum board and its current active sprint:

- Show sprint health and scope changes.
- Show sprint burndown in Story Points.
- Show issue counts by To Do, In Progress, and Done.
- List issues whose Jira status is `Blocked`, showing summary, assignee, and status.
- Show remaining Story Points per assignee only if an available Jira gadget supports that aggregation. If it does not, use an issue list with assignee and Story Points columns, or an approved marketplace gadget.

Use Story Points for estimation. Do not add historical sprint comparisons. Scope filters and gadgets to the team's board and active sprint, and respect Jira's existing project and issue permissions.

No requirements authorize issue creation or editing, workflow transitions, comments, notifications, AI summaries, cross-project reporting, or other business capabilities. Do not add them by inference. The existing backlog describes a separate ECRM weekly-report automation workflow in Python; it is not a source of Jira dashboard features and its requirements must not be transferred to this project.

## 4. Project structure and conventions

The current scaffold and intended organization are:

```text
prototype/
  README.md
  docker-compose.yml
  spec/
    constitution.md
  frontend/
    package.json
    src/
      App.jsx
      main.jsx
      components/          # Add reusable UI components when needed
      features/             # Add only approved product features
      services/             # Add API clients when an API is approved
  backend/
    package.json
    src/
      server.js
      routes/               # Add routes only for approved API contracts
      services/             # Add application services when needed
      integrations/         # Add approved external-system adapters
      db/                   # Add database code only after persistence is defined
```

The `components/`, `features/`, `services/`, `routes/`, `integrations/`, and `db/` entries are organizational guidance, not a requirement to create directories or implement functionality now. Keep frontend presentation, backend request handling, external-system access, and persistence concerns separated as the project grows. Do not introduce a shared package or additional service without a demonstrated need and an approved scope.

## 5. Coding standards, naming, and file organization

- Use JavaScript and JSX for the requested stack unless a later decision explicitly selects another language.
- Keep modules focused and small. Prefer React function components and hooks; keep UI rendering separate from API access and data transformation.
- Use `PascalCase` for React component names and component files, `camelCase` for functions and variables, and `UPPER_SNAKE_CASE` for module-level constants that are genuinely constant.
- Use descriptive, lowercase kebab-case for non-component module and directory names. Keep tests next to their subject or in a clearly named test directory, using a consistent `*.test.js` or `*.test.jsx` suffix.
- Use explicit imports, consistent formatting, and avoid duplicated validation or error-handling logic. Adopt formatter and lint rules consistently when tooling is selected; no specific formatter or linter is established by the inspected requirements.
- Do not place credentials, personal data, or environment-specific secrets in source files or frontend assets.

## 6. API design and error handling

The requirements do not define an API or its endpoints. No route or business capability is approved by this constitution. If an API is approved:

- Define and document its contract before implementation. Prefer a versioned, resource-oriented HTTP API with JSON request and response bodies; confirm the version prefix and resource names as part of that contract.
- Validate inputs at the boundary and return appropriate HTTP status codes with a stable, machine-readable error code and a safe message.
- Do not return stack traces, raw upstream Jira/Confluence responses, tokens, or other sensitive details to clients. Log actionable diagnostics without credential values or unnecessary issue/person data.
- Handle authorization failures, validation failures, upstream service failures, and unexpected server errors distinctly. Do not silently substitute empty or success-shaped results for failures.
- Keep Jira/Confluence credentials and privileged upstream calls on the server side; never send credentials to the browser.

## 7. Security principles

- Preserve Jira's existing project and issue permissions. Do not broaden dashboard visibility or infer access from membership in the Accelerators team.
- Apply least privilege to any approved integration identity. The authentication model and whether the prototype may call Jira directly are unresolved.
- Never hard-code credentials or commit them to source control. Do not include secrets in frontend bundles, container images, checked-in Compose values, logs, test fixtures, screenshots, or error messages.
- Supply secrets only through an approved runtime secret mechanism. Keep local secret files out of version control and provide examples with placeholders only. The exact secret-management mechanism remains unresolved.
- Do not collect or store Confluence credentials unless a Confluence use case and its authorization requirements are explicitly approved.
- Minimize stored Jira data. Do not copy data into PostgreSQL or retain cached issue details until the need, permitted fields, retention period, and access controls are defined.
- Use secure transport for remote connections, validate untrusted input, keep dependencies maintained, and review access-control changes before release.

## 8. Testing and documentation expectations

- Add focused unit tests for deterministic transformations and validation, and component/API tests for behavior that is actually approved and implemented.
- Use synthetic or sanitized fixtures; do not place real credentials or unnecessary employee/issue data in tests.
- Test authorization boundaries and safe error responses for any approved integration. Add integration tests against Jira or Confluence only with an approved test environment and non-production credentials.
- Document setup, supported configuration, API contracts, security-sensitive operations, and known limitations in the prototype README or focused specification documents.
- Keep documentation aligned with confirmed requirements and label assumptions and unresolved decisions; do not present scaffold placeholders as working capabilities.

## 9. Constraints and non-negotiable principles

1. The intended user-facing product is a private **native Jira dashboard**. The exploratory training scaffold is not a separate user-facing web application or a replacement for it.
2. Limit reporting to the current active sprint on the dedicated Accelerators Scrum board; do not add historical comparisons.
3. Use Story Points, identify blocked work by Jira status `Blocked`, and respect existing Jira permissions.
4. Keep dashboard visibility private to the requesting user unless sharing is explicitly changed.
5. Do not invent business capabilities, data, or authorization. The ECRM backlog is a separate workflow.
6. Do not implement Confluence integration without approved requirements.
7. React 18/Vite, Node.js/Express, PostgreSQL 15, Docker, and Compose are mandated for the exploratory training scaffold only; they do not override the native-Jira requirement or imply a need to persist Jira data.

## 10. Assumptions and unresolved requirements

### Unresolved

- The exact Accelerators board name or numeric board ID must be confirmed before configuring dashboard content.
- Whether any Confluence capability is required, and if so, its users, data, actions, and permissions.
- Whether the backend is authorized to call Jira, which authentication model it should use, and what test environment is available.
- PostgreSQL's role in the exploratory training scaffold, including whether any data should be stored and, if so, its schema, retention, and access policy.
- Whether Jira's available gadgets can aggregate remaining Story Points by assignee, and which fallback is acceptable if they cannot.
- The approved API resources, routes, and response contract, if an API is needed.
