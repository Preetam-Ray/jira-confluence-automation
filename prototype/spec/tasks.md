# Exploratory Training Scaffold Tasks

**Scope boundary:** The native Jira dashboard remains the intended user-facing product. These tasks are only for the React/Node.js training scaffold. They do not authorize implementing dashboard features, live Jira or Confluence integrations, or PostgreSQL persistence.

Tasks marked **BLOCKED** require the listed decision before implementation. Jira dashboard decisions that are not scaffold tasks remain in the open-dependencies section.

## Phase 0: Project scaffold

### P0-01 — Verify the existing scaffold boundary

- **Phase:** Phase 0 — Project scaffold
- **Description:** Inventory the existing `prototype/` tree and verify that the React/Vite and Node/Express files are placeholders. Confirm that docs distinguish the exploratory scaffold from the native Jira product.
- **Acceptance criteria:**
  - The existing frontend package manifest and `src/App.jsx`/`src/main.jsx` are identified.
  - The existing backend package manifest and `src/server.js` are identified.
  - `docker-compose.yml`, `README.md`, and the four specification documents are present.
  - The inventory records that no product feature, live integration, or persistence is approved.
- **Dependencies:** None.

## Phase 1: Backend setup

### P1-01 — Configure the Express package

- **Phase:** Phase 1 — Backend setup
- **Description:** Update the existing backend package manifest for the Node.js/Express scaffold and provide a start command. Do not add Jira, Confluence, or database clients.
- **Acceptance criteria:**
  - The backend manifest is valid JSON and declares Express.
  - A documented npm command starts the backend entry point.
  - No Jira/Confluence client or PostgreSQL dependency is added.
- **Dependencies:** P0-01.

### P1-02 — Create the Express server skeleton

- **Phase:** Phase 1 — Backend setup
- **Description:** Replace the backend placeholder with a minimal Express bootstrap that starts using local configuration.
- **Acceptance criteria:**
  - The server starts with the documented command.
  - It contains no product endpoints, Jira/Confluence calls, credentials, or database connection.
  - Configuration does not embed secrets in source.
- **Dependencies:** P1-01.

### P1-03 — Add an empty API routing boundary

- **Phase:** Phase 1 — Backend setup
- **Description:** Organize route registration so approved routes could be added later; do not define endpoint names, payloads, or business behavior.
- **Acceptance criteria:**
  - The server has a distinct route-registration boundary.
  - No application endpoint or resource contract is introduced.
  - The server still starts successfully.
- **Dependencies:** P1-02.

### P1-04 — Mark PostgreSQL as an unused placeholder

- **Phase:** Phase 1 — Backend setup
- **Description:** Clearly label PostgreSQL 15 as a training-stack placeholder in the Compose/development setup without enabling persistence or making it a backend dependency.
- **Acceptance criteria:**
  - The placeholder is explicitly marked as unused and its role unresolved.
  - No database schema, migration, volume, credential, connection, or persisted data is added.
  - The backend starts without PostgreSQL.
- **Dependencies:** P0-01.

## Phase 2: Frontend setup

### P2-01 — Configure the React 18/Vite package

- **Phase:** Phase 2 — Frontend setup
- **Description:** Update the existing frontend package manifest for React 18 and Vite with local development and build commands.
- **Acceptance criteria:**
  - The manifest is valid JSON and declares React 18, React DOM, and Vite.
  - Documented npm commands start and build the scaffold.
  - No Jira/Confluence client, credential, or product data dependency is added.
- **Dependencies:** P0-01.

### P2-02 — Initialize the neutral React shell

- **Phase:** Phase 2 — Frontend setup
- **Description:** Wire the existing `src/main.jsx` entry point to `src/App.jsx` and render only a neutral training placeholder.
- **Acceptance criteria:**
  - The Vite app starts and renders the placeholder.
  - No Jira dashboard, login, settings, or other product screen is presented as implemented.
  - No external API request or credential is used.
- **Dependencies:** P2-01.

### P2-03 — Add basic scaffold routing

- **Phase:** Phase 2 — Frontend setup
- **Description:** Add a minimal routing structure for the training shell. Select and record a routing approach as an implementation choice; do not infer product routes from Jira requirements.
- **Acceptance criteria:**
  - The route structure is separate from the app entry point.
  - It renders only neutral scaffold content and does not add product screens or behavior.
  - The routing dependency/approach is recorded in the frontend package or its setup documentation.
- **Dependencies:** P2-02.

## Phase 3: Feature implementation

### P3-01 — Resolve the scaffold feature boundary

- **Phase:** Phase 3 — Feature implementation
- **Description:** Obtain a decision on whether the training scaffold is structure-only or may demonstrate explicitly approved behavior. No feature implementation is included in this task.
- **Acceptance criteria:**
  - The decision is recorded as either structure-only or a list of individually approved scaffold behaviors.
  - Any approved behavior has its own scope and verifiable acceptance criteria before implementation tasks are created.
  - The decision confirms that the scaffold does not replace the native Jira dashboard.
- **Dependencies:** **BLOCKED** by stakeholder decision M-01 in `clarify.md`.

No application-feature implementation task is currently authorized. Native dashboard requirements and unresolved dashboard decisions do not become React application tasks.

## Phase 4: Integration and testing

### P4-01 — Add backend scaffold smoke tests

- **Phase:** Phase 4 — Integration and testing
- **Description:** Add automated checks for backend startup and the empty route-registration structure.
- **Acceptance criteria:**
  - The documented backend test command completes successfully.
  - Tests verify the server bootstrap and confirm no product route is registered.
  - Tests require no Jira, Confluence, or PostgreSQL service.
- **Dependencies:** P1-02, P1-03.

### P4-02 — Add frontend scaffold smoke tests

- **Phase:** Phase 4 — Integration and testing
- **Description:** Add automated checks for the React shell and basic routing.
- **Acceptance criteria:**
  - The documented frontend test command completes successfully.
  - Tests verify the neutral placeholder renders through the scaffold route.
  - Tests do not assert or implement Jira dashboard behavior.
- **Dependencies:** P2-02, P2-03.

### P4-03 — Integrate frontend and backend only under an approved contract

- **Phase:** Phase 4 — Integration and testing
- **Description:** Connect the scaffold UI to the backend only if an internal API contract is explicitly approved. This task excludes live Jira and Confluence integrations.
- **Acceptance criteria:**
  - If no API contract is approved, the task is marked not applicable and no frontend/backend data integration is added.
  - If a contract is approved, the integration and tests cover only its specified endpoints and data.
  - No Jira/Confluence call, credential, or database persistence is introduced.
- **Dependencies:** **BLOCKED** pending scaffold behavior approval (M-01) and an approved internal API contract (specification §5); no endpoints are currently approved.

### P4-04 — Run final scaffold verification

- **Phase:** Phase 4 — Integration and testing
- **Description:** Run the frontend/backend startup, build, and automated test checks, then verify the scaffold remains within its approved boundary.
- **Acceptance criteria:**
  - All documented startup/build checks and applicable automated tests pass.
  - No live Jira/Confluence integration, unapproved product feature, secret, PostgreSQL schema, connection, or persistence is present.
  - PostgreSQL remains clearly labeled as an unused placeholder.
  - The deliverable is identified as the exploratory training scaffold, not the user-facing Jira dashboard.
- **Dependencies:** P4-01, P4-02; P4-03 only if an API contract is approved.

## Open dependencies for native dashboard scope

These are not application implementation tasks. They remain decision gates for the separate native Jira dashboard and must not be used to infer scaffold features:

- **U-01:** Confirm the Accelerators board name or numeric ID.
- **U-02:** Define sprint-health and scope-change indicators.
- **U-03:** Decide status mapping and treatment of other Jira statuses.
- **U-04 / T-02:** Verify gadget support; select the remaining-Story-Points fallback and clarify unestimated-issue handling.
- **U-05:** Identify dashboard configurator, sharing authority, and marketplace-gadget approver.
- **M-02:** Keep Confluence out of scope unless a concrete use case is approved.
- **M-03:** Decide PostgreSQL's role before any database behavior or persistence is considered.
- **T-03:** Define measurable non-functional targets only if stakeholders require them.
