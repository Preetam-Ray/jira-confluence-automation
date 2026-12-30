# Specification Review: Clarifications

**Review scope:** `constitution.md` and `specification.md`
**Product boundary:** The native Jira dashboard is the intended user-facing product. React/Node.js/PostgreSQL are for the exploratory training scaffold only. The findings below do not authorize new product capabilities.

## Consistency check

No material contradiction was found between the two documents. Both preserve the native Jira dashboard as the user-facing product, describe the React 18/Vite, Node.js/Express, PostgreSQL 15, Docker, and Compose stack as a training scaffold, leave PostgreSQL's role unresolved, and keep Confluence outside confirmed scope. Their security principles also align: retain Jira permissions, use least privilege, keep credentials server-side, and do not persist Jira data without approval.

The Jira requirements provide the confirmed product scope. See [constitution.md](./constitution.md) §§2–3, 7, 9; [specification.md](./specification.md) §§1–2, 6–9.

## Missing requirements

### M-01 — Training scaffold behavior

- **Description:** The stack is mandated, but no behavior beyond the scaffold's structure is approved. It is not clear whether the training exercise expects only placeholders or specific non-product demonstrations.
- **Why clarification is needed:** Implementing a Jira connection, screens, API routes, or data storage would add behavior not currently specified and could blur the boundary with the native dashboard.
- **Recommended resolution:** Confirm whether the scaffold remains structure-only. If demonstrations are expected, list each allowed demonstration and explicitly state that it is not the user-facing dashboard. Until then, keep it nonfunctional.
- **References:** [constitution.md](./constitution.md) §§2, 4, 9; [specification.md](./specification.md) §§1.1, 4.2, 5, 10.3.

### M-02 — Confluence use case

- **Description:** The documents mention Confluence in the project context but define no user task, content scope, or operation for it.
- **Why clarification is needed:** An integration cannot be specified or secured without knowing what data or actions are intended and which permissions apply.
- **Recommended resolution:** Keep Confluence out of product scope. Add a concrete, approved user scenario and data/permission boundaries before considering any Confluence integration or credentials.
- **References:** [constitution.md](./constitution.md) §§1, 3, 9; [specification.md](./specification.md) §§2.1, 7.2, 10.3.

### M-03 — PostgreSQL purpose and data handling

- **Description:** PostgreSQL 15 is mandated for the exploratory scaffold, but its intended role is unresolved. No persistence, caching, synchronization, or schema is approved.
- **Why clarification is needed:** Choosing entities or storing Jira data would introduce data handling, access, retention, and deletion obligations not defined by the product requirements.
- **Recommended resolution:** Decide whether PostgreSQL is only a training-stack placeholder or has an approved scaffold-only purpose. If storage is proposed, specify fields, purpose, access controls, retention/deletion, and source-of-truth behavior before designing a schema.
- **References:** [constitution.md](./constitution.md) §§2, 7, 10; [specification.md](./specification.md) §6.2 and §10.3.

## Unclear requirements

### U-01 — Exact Accelerators board

- **Description:** The requirements identify the team's dedicated Scrum board but do not provide its exact name or numeric board ID.
- **Why clarification is needed:** Dashboard gadgets and filters cannot be reliably scoped until the intended board is unambiguous.
- **Recommended resolution:** Have the Jira board owner confirm the board name or ID before configuration.
- **References:** [constitution.md](./constitution.md) §10; [specification.md](./specification.md) §§2.1, 7.1, 10.3; [JIRA_DASHBOARD_REQUIREMENTS.md](../../JIRA_DASHBOARD_REQUIREMENTS.md) “Open item”.

### U-02 — Sprint health and scope changes

- **Description:** The dashboard must show sprint health and scope changes, but neither term has a defined metric, source field, calculation, or visual representation.
- **Why clarification is needed:** Different interpretations could produce materially different dashboard content while all appearing to satisfy the wording.
- **Recommended resolution:** The product owner should define the intended health indicator(s) and scope-change information, or select the Jira gadget(s) whose documented output is acceptable. Do not invent calculations.
- **References:** [constitution.md](./constitution.md) §3; [specification.md](./specification.md) §§2.1, 4.1, 9 AC-03, 10.3; [JIRA_DASHBOARD_REQUIREMENTS.md](../../JIRA_DASHBOARD_REQUIREMENTS.md) “Dashboard content”.

### U-03 — Status-count mapping

- **Description:** Counts are required for To Do, In Progress, and Done, but the handling of other Jira statuses and the mapping of statuses into those named groups are unspecified.
- **Why clarification is needed:** Counts may be incomplete, overlapping, or inconsistent if workflows use additional statuses or custom status names.
- **Recommended resolution:** Confirm whether the dashboard should use Jira status categories or exact statuses, and decide how statuses outside the three named groups are handled. Preserve `Blocked` as the separately specified exact-status identification.
- **References:** [specification.md](./specification.md) §§2.1, 3 UC-03, 6.1, 9 AC-04 and §10.3.

### U-04 — Story Point completeness and assignee aggregation

- **Description:** The source says nearly all sprint issues are estimated, but does not state how unestimated issues affect burndown or counts. Remaining Story Points per assignee are conditional on gadget support; the fallback and meaning of the `Story Points` column are not selected.
- **Why clarification is needed:** “Remaining” may not be equivalent to an issue's estimate, and missing estimates can affect totals. A generic issue list might not meet the intended remaining-work view.
- **Recommended resolution:** Verify available Jira gadget behavior in the target instance. Confirm how unestimated issues are treated and whether the fallback column must show remaining points or the configured Story Points field. Select the fallback; use a marketplace gadget only with approval.
- **References:** [specification.md](./specification.md) §§2.1 FR-08–FR-09, 6.1, 9 AC-06, 10.3; [JIRA_DASHBOARD_REQUIREMENTS.md](../../JIRA_DASHBOARD_REQUIREMENTS.md) “Estimation”, “Dashboard content”, and “Implementation constraints”.

### U-05 — Dashboard administration and sharing

- **Description:** The dashboard is private to the requesting user, but the documents do not identify who configures it, who can change sharing, or who approves a marketplace gadget.
- **Why clarification is needed:** Configuration and sharing changes can affect privacy, while marketplace approval may involve separate organizational authority.
- **Recommended resolution:** Identify the dashboard owner/configurator and the authorized approver for any sharing change or marketplace gadget. Keep default visibility private and preserve Jira's existing permissions.
- **References:** [constitution.md](./constitution.md) §§1, 7, 9; [specification.md](./specification.md) §§1.3, 4.1, 9 AC-01 and AC-06.

## Technical dependencies and risks

### T-01 — Jira access and identity boundary

- **Description:** The native dashboard depends on the Jira instance, the confirmed board, available gadgets, and the requesting user's Jira permissions. Direct Jira API access from the training scaffold is not approved; its authentication model and test environment are unresolved.
- **Why clarification is needed:** A scaffold integration could expose data or act with broader permissions if it does not preserve the intended user's access. Credentials must not enter frontend assets or logs.
- **Recommended resolution:** Keep the native product on Jira's existing permission model. Do not connect the scaffold to Jira until a stakeholder approves the need, test environment, identity/authorization flow, least-privilege model, and runtime secret handling.
- **References:** [constitution.md](./constitution.md) §§6–7, 10; [specification.md](./specification.md) §§5, 7.1, 8, 10.2–10.3.

### T-02 — Gadget and marketplace availability

- **Description:** Required views depend on Jira gadget capabilities; the requirements explicitly warn that remaining Story Points per assignee may not be supported by standard gadgets.
- **Why clarification is needed:** Gadget availability and aggregation behavior vary by Jira environment; marketplace options may require approval and can add operational or security dependencies.
- **Recommended resolution:** Validate the required views in the target Jira instance. Record the chosen supported gadget or approved fallback before treating the related acceptance criterion as implementable.
- **References:** [constitution.md](./constitution.md) §3 and §10; [specification.md](./specification.md) §§4.1, 7.1, 9 AC-06.

### T-03 — Operational and usability targets

- **Description:** No measurable refresh/freshness, performance, availability, accessibility, browser-support, or recovery targets are defined.
- **Why clarification is needed:** These affect gadget selection and whether the result is usable and reliable, but no thresholds can be tested from the current wording.
- **Recommended resolution:** Decide which targets are necessary for the native dashboard and, separately, for any training-scaffold demonstration. Record measurable targets only where stakeholders require them; do not infer service-level objectives.
- **References:** [specification.md](./specification.md) §§4.1, 8, 10.3.

## Stakeholder decisions

The following decisions should be closed before implementing beyond the native dashboard's confirmed content:

1. Confirm the Accelerators board name or numeric ID.
2. Define sprint-health and scope-change meaning and presentation.
3. Decide status mapping and behavior for statuses outside the named groups.
4. Verify remaining-Story-Points gadget support and select the approved fallback, including treatment of unestimated issues.
5. Identify dashboard configuration/sharing and marketplace-gadget approvers.
6. Confirm whether the training scaffold is structure-only or may demonstrate explicitly listed behavior; keep it separate from the user-facing product.
7. Decide PostgreSQL's training-scaffold role before creating database entities or storing data.
8. Keep Confluence out of scope unless a concrete use case, permissions, and data boundaries are approved.
