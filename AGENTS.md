# Orbital Project Guidance

This project is for working on Cisco Orbital queries and scripts.

The project is a GitHub-synced knowledge and memory system, not just a file store. Each useful query, script, catalog comparison, endpoint investigation, context import, or analyst correction should improve future quality and speed when it produces reusable knowledge. Store reusable knowledge in sanitized project context, product context, query-method memory, catalog result profiles, notes, or skills so a new Codex workspace importing this repository can immediately benefit from prior outcomes.

## Knowledge And Storage Boundary

This public repository is the portable, sanitized Orbital project package. The
Corporate LLM-Wiki is the comprehensive source for Corporate project memory,
provenance, decisions, and curated source context. The repository is a
reusable operational subset, not a copy of the complete Wiki. Use the active
project route when Corporate Wiki context is needed; if the Wiki is unavailable,
state that limitation instead of treating this repository as complete memory.

Shared knowledge-management skills and the local environment profile are
installed and configured by the target AI environment. Do not copy Wiki data,
local profiles, runtime state, credentials, or raw endpoint results into this
public repository.

## Cross-Skill Continuous Improvement

For recurring work, use a single unambiguous `tested` or `validated` stored method as the direct path when it matches the request, platform, and target scope. For an exact read-only task, execute it without repeating catalog discovery, broad research, or a proposal step. Use deeper reasoning only when the stored method is missing, ambiguous, stale, parameter-incomplete, risky, or the first attempt fails.

For state-changing work, stored methods speed selection but never bypass explicit approval, one narrow target, precondition checks, or independent verification. A successful empty result is a valid outcome, not a retry trigger. Classify real failures and make only a clear, bounded, same-scope corrective retry. Save only user-approved, sanitized reusable method knowledge; never save raw endpoint evidence, identifiers, tenant data, credentials, or user-specific results.

Do not store raw endpoint evidence in GitHub. The durable memory is the reusable method: the investigation question, table/query/script pattern, catalog and osquery context, target-selection guidance, validation status, caveats, and safe result interpretation.

Orbital queries use SQL syntax and osquery tables to inspect endpoint information. Verify table names, columns, platform assumptions, and expected result shape before finalizing query work.

For Orbital query work, keep user-facing responses short but traceable by default while still using the full project capability stack internally. Use existing context, query-method memory, catalog snapshots, catalog result profiles, osquery schema validation, target-safety checks, and relevant skills even when the user does not explicitly ask for them. Default query responses should show what happened on screen: exact target selector, query purpose, execution mode, SQL summary or exact SQL when it affects approval/safety, `orbital_queryID` / Job ID, status/progress, answered endpoint count, row count, compact result summary, key caveat, and whether reusable memory/context should be updated. Provide full row tables, raw helper output, long reasoning, or detailed source traces only when needed for approval, troubleshooting, safety, or when the user asks.

For Orbital query work, account for query type and targeting behavior. Custom queries, also called live queries or probes, run immediately and return immediate results. Scheduled queries run over a defined time window and frequency. Query prefixes control target devices and can be special, dynamic, or static. Use the `all` prefix with caution because broad targeting can affect endpoint performance. Check whether `allowos` or an operating system filter is required for platform-specific queries.

For Orbital target selection terminology, use `project-context/Orbital_Target_Node_Selectors.md`. Customer-facing wording may say targets, devices, endpoints, or hosts, while the Query API uses `nodes` and the `Specifying Nodes` section. In API request bodies, target selectors belong in the `nodes` array. Preserve the distinction between endpoint selector IDs, Catalog `ID`, Orbital ID, Secure Endpoint computer GUID, Secure Client computer GUID, AnyConnect UDID, and `queryId`.

For osquery table and column lookup, use `product-context/osquery/osquery_schema_5_23_0.json` as the upstream osquery 5.23.0 schema reference. Orbital is based on osquery but can include additional capabilities, disabled tables, or platform-specific differences; verify Orbital availability before treating an upstream osquery table as usable in Orbital.

For query catalog analysis, link three sources: upstream osquery schema for table/column structure, Orbital Catalog API for programmatic catalog data such as `/v0/stock`, and authenticated Orbital UI analysis for Cisco-managed query metadata and user-facing terms. Use `project-context/Orbital_Query_Catalog_Source_Map.md` as the cross-reference.

For explaining Orbital catalog query results, use `queries_and_scripts/catalog_result_profiles/` as GitHub-synced sanitized result-profile context. Use the per-Catalog-ID Markdown files under the matching platform folder, such as `queries_and_scripts/catalog_result_profiles/windows/` or `queries_and_scripts/catalog_result_profiles/linux/`, and the corresponding platform JSONL file as the machine-readable index. These profiles describe expected result shape, row-count behavior, returned columns, caveats, no-response handling, and incident-responder reading guidance per Catalog `ID`. They must not contain endpoint result rows, hostnames, target selectors, Job IDs, raw API responses, tenant data, credentials, IP addresses, GUIDs, usernames, or customer-identifying values. Raw validation run files stay local-only under `local/`.

Orbital scripts run in an independent Python environment on endpoints and can be used as response actions. Treat scripts as endpoint automation: keep changes safe, idempotent where possible, explicit about output, and aware of platform differences.

For Orbital script work, account for endpoint execution behavior. Devices run only one script at a time. Ad hoc scripts sent to a busy node are ignored with a busy message; scheduled scripts are queued. If scripting is disabled, running scripts finish, but no new scripts can run and pending scheduled scripts are canceled. Scripts can be linked to existing queries and then act only on devices matching the linked query criteria.

For Python script work, account for the Orbital endpoint runtime: Python 3.10 or later, independent from other endpoint Python installations, 64 KB script size limit, 10 minute execution timeout, 16 MB stdout cap, and 16 MB stderr cap. Use customer exit codes in the range `0` to `199`; codes `200` and higher are reserved by Orbital.

For Orbital API work, use `project-context/Orbital_API_DevNet.md` as the project API entry point. Verify individual API operation pages before implementing request bodies, response handling, server region, or authentication. Never store bearer tokens or API credentials in the project files.

Maintain two local-only logs. Use `local/project-change-log.md` for durable project-scope changes: file/folder structure, scope, main behavior, durable project rules, project context, product context, notes/memory model, skills, helper scripts, or other artifacts that change how the project should be understood or used. Do not log routine GitHub sync runs, workspace-to-global skill sync runs, normal helper execution, or operational housekeeping there unless they also changed project scope or behavior. Use `local/sync-activity-log.md` for useful operational traceability: GitHub push/pull runs, workspace skill to global skill syncs, skill installation/update events, authentication or permission issues, sync troubleshooting, and dates when a skill was synced. Both files are local-only, ignored by Git, and must not be staged, committed, pushed, or contain secrets, credentials, endpoint results, tenant data, raw API responses, hostnames, IP addresses, GUIDs, or customer-identifying values.

After adding a local log entry, check whether the event produced reusable knowledge that should improve future work. If yes, promote the sanitized lesson into the appropriate GitHub-synced artifact: `notes-and-memory/decisions/` for durable decisions, `tools-and-memory/query-method-memory/` for reusable query methods, `project-context/` or `product-context/` for context, `queries_and_scripts/catalog_result_profiles/` for catalog result interpretation, or `skills/` for reusable workflow behavior. Local logs explain what happened in this workspace; GitHub-synced artifacts explain what future imported workspaces should learn from it.

When adding new project context, check whether cross-references need to be created or updated. Generate or update a cross-reference when the new context changes terminology, API fields, identifiers, source priority, folder ownership, catalog mapping, target selection, query behavior, script behavior, or links between UI, API, catalog, osquery, and local source files.

When generating context from chat messages or the user's personal input, check whether the user may be using a project term in the wrong or ambiguous context. If a term could reasonably refer to multiple project concepts, or could conflict with established Orbital terminology, ask for clarification before executing commands, editing files, generating context, or encoding the assumption in project artifacts.

When creating reusable project assets, keep names generic unless the user explicitly requests a specific name. This applies to generated skills, tools, scripts, helper modules, templates, folders, documentation sections, and any similar reusable artifacts. Prefer names that describe the capability or workflow rather than names tied to a single customer, incident, one-off task, person, or temporary context.

Use existing Orbital catalog templates where available before creating new queries or scripts from scratch. The Orbital Catalog includes stock queries and scripts created by the Orbital team and Cisco Talos, plus custom user-created queries and scripts. Preserve and document any fields that affect the product UI.

The Orbital Catalog is available through both the authenticated product UI and the Orbital API. Use UI context for user-facing labels, filters, table columns, detail drawers, and route behavior. Use API context for automation, schemas, and programmatic catalog access. When comparing the two, map both `Name` and `ID`.

For Orbital Catalog UI terminology, use `project-context/Orbital_Catalog_UI_Terms.md`. Treat `ID` as the product/catalog reference key for a query or script. Preserve catalog IDs exactly, including prefixes such as `org:`, and record both `Name` and `ID` when documenting catalog entries.

The folders `queries_and_scripts/catalog_queries` and `queries_and_scripts/catalog_scripts` are 1:1 copies from the Orbital product catalog. Treat them as read-only source material. Do not edit these files directly; copy or reference catalog query material in `queries_and_scripts/draft_queries` and catalog script material in `queries_and_scripts/draft_scripts` before adapting it.

The folders `queries_and_scripts/custom_queries` and `queries_and_scripts/custom_scripts` contain the user's personal Orbital work maintained through VS Code and GitHub. Treat them as user-owned source material. Do not modify them unless the user explicitly asks to update the GitHub-tracked work. Do not store generated, temporary, validation, lab-specific, host-specific, or investigation-specific queries there unless the user explicitly asks to store that exact query as a custom query. By default, generated SQL should stay in chat, an execution helper input, or a local-only scratch path.

Query and script files with any status should live under `queries_and_scripts/`. Use `queries_and_scripts/draft_queries` and `queries_and_scripts/draft_scripts` for draft, test, validation, adapted, or investigation-specific files that should be retained but are not yet personal reusable custom work.

For source ownership and folder separation, use `project-context/Orbital_Source_Repository_Model.md`. Keep Cisco-managed catalog query/script templates separated from draft/test work and user-owned custom query/script repository content. Catalog folders are stable source snapshots/templates to avoid constant live catalog refreshes; custom folders are the user's personal reusable repository for work created manually, with Codex, or with other tools.

When using files as sources, prefer explicit content dates or validity dates over upload or modification dates. If source freshness conflicts and cannot be resolved, state the conflict.
