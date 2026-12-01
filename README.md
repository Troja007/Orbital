# Orbital Project Workspace

This repository is the portable, sanitized source and execution package for Cisco Orbital
queries, scripts, catalog/API research, and project-specific skills. The Corporate
LLM-Wiki holds the complete Corporate memory and provenance layer.

The project is not only a collection of SQL snippets. It now contains:

- Orbital product, query, script, catalog, API, and target-selector context.
- Source copies of Cisco-managed catalog queries/scripts and user-owned custom work.
- Reusable query-method memory that explains when to use which query.
- Reusable query-method memory for Secure Endpoint, Secure Client, Orbital
  health, networking, catalog validation, and endpoint inventory.
- Local helper scripts for Orbital API authentication, catalog import, query
  execution, and catalog validation.
- Codex skill working copies for Orbital API access, query-method memory, live or
  scheduled osquery execution, and catalog update work.

## Storage and Install Boundary

Thorsten clarified on 2026-12-01 that a new AI workspace should be able to
obtain and install the Orbital project definitions and executable workflows
from this public repository. This repository is the portable, sanitized
Orbital project package: reusable query methods, catalog context and profiles,
project-specific skills, helper scripts, and install instructions.

The Corporate LLM-Wiki remains the authoritative and comprehensive location for
Corporate Orbital memory, source provenance, decisions, and curated project
context. This public repository contains only the reusable, shareable subset;
it is not a full export of the Corporate Wiki. Existing retention rules still
keep credentials, raw endpoint results, tenant exports, and local execution
state outside this public repository.

The project-specific skills in `skills/` are installed from this repository
using `INSTALL.md`. Shared knowledge-management skills such as `llm-wiki` and
`personal-knowledge-base` are separate prerequisites supplied by the target AI
installation. A new workspace must connect to the Corporate Wiki through its
own approved local environment profile; no profile or Corporate Wiki data is
included here.

## Table Of Contents

- [Storage and Install Boundary](#storage-and-install-boundary)
- [Continuous Improvement Model](#continuous-improvement-model)
- [Project Knowledge Model](#project-knowledge-model)
  - [Diagram Box Descriptions](#diagram-box-descriptions)
  - [How Source Cross-Links Work](#how-source-cross-links-work)
- [Start Here](#start-here)
- [Directory Map](#directory-map)
- [Local Logs](#local-logs)
- [Query-Method Memory](#query-method-memory)
- [Orbital Query Work](#orbital-query-work)
  - [Hostname Resolution](#hostname-resolution)
- [Orbital Script Work](#orbital-script-work)
- [Orbital API And Catalog Data](#orbital-api-and-catalog-data)
- [Credentials](#credentials)
- [Local Helpers](#local-helpers)
- [Current Investigation Focus](#current-investigation-focus)
- [SQL Result Helpers](#sql-result-helpers)
- [Git And Sync Notes](#git-and-sync-notes)
- [Install In A New Codex Workspace](#install-in-a-new-codex-workspace)

## Continuous Improvement Model

The project is designed to improve query quality and investigation speed over time.

Each useful query, script, catalog comparison, endpoint investigation, context import, and analyst correction should improve future work when it produces reusable knowledge. Store that reusable knowledge as sanitized project context, product context, query-method memory, catalog result profiles, notes, or skills.

The repository should contain enough sanitized reusable method knowledge and executable project content for a new Codex workspace to operate the supported Orbital workflows. Full Corporate memory and source provenance remain in the Corporate LLM-Wiki.

Do not sync raw endpoint evidence. The reusable outcome is the method: what question was asked, which table/query/script pattern helped, when it applies, what assumptions or caveats matter, and how to interpret the result shape safely.

## Project Knowledge Model

The project is organized around a reusable knowledge layer. Inputs such as the
Orbital Catalog, osquery schema, validation results, analyst feedback, and
context files are normalized into source cross-links, query-method memory,
result profiles, and project decisions. Codex skills consume this knowledge to
query, explain, script, update catalog assets, and improve future work.

Other skills can be added to the skill layer as needed. The model is not limited
to the currently listed skills; any skill can be adopted when it can consume the
same sanitized knowledge, respect the local-only evidence boundary, and improve
Orbital work without storing raw endpoint data.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 75, "rankSpacing": 80}, "themeVariables": {"fontSize": "18px"}} }%%
flowchart LR

  subgraph Inputs["Input and reference sources"]
    Catalog["Orbital Catalog"]
    Osquery["osquery schema"]
    Validation["Validation results"]
    Analyst["Analyst feedback"]
  end

  subgraph Context["Context files"]
    OrbitalCtx["Orbital API / catalog / target context"]
    ProductCtx["Secure Client / Secure Endpoint context"]
    ProductCtxMore["Additional product context files"]
    RepoCtx["Repository and memory rules"]
  end

  subgraph Knowledge["Knowledge layer"]
    Crosslinks["Source cross-links"]
    Methods["Query method memory"]
    Profiles["Result profiles"]
    Decisions["Project decisions"]
  end

  subgraph Skills["Skill layer"]
    Core["Orbital core skills"]
    Support["Cisco / XDR / Secure Endpoint skills"]
    Sync["GitHub / global skill sync skills"]
  end

  Local["Local-only evidence and credentials"]

  Catalog --> Crosslinks
  Osquery --> Crosslinks
  Validation --> Profiles
  Validation --> Methods
  Analyst --> Methods
  Analyst --> Decisions

  OrbitalCtx --> Crosslinks
  ProductCtx --> Crosslinks
  ProductCtxMore --> Crosslinks
  ProductCtx --> Methods
  ProductCtxMore --> Methods
  ProductCtx --> Profiles
  ProductCtxMore --> Profiles
  RepoCtx --> Decisions

  Crosslinks --> Methods
  Crosslinks --> Profiles

  Local -. sanitized lessons only .-> Methods
  Local -. sanitized validation shape only .-> Profiles

  Methods --> Core
  Profiles --> Core
  Crosslinks --> Core
  Decisions --> Sync

  Methods --> Support
  Profiles --> Support
  ProductCtx --> Support
  ProductCtxMore --> Support

  Core --> Use["Query, explain, script, update catalog"]
  Support --> Use
  Sync --> Use

  classDef externalSkill fill:#dbeafe,stroke:#2563eb,color:#0f172a;
  class Support externalSkill;
```

### How Each Box Is Maintained

Use `Maintained by` instead of `mandatory skill` because some boxes are source
files or generated artifacts rather than actions. Skills and helpers can evolve,
but the project boundary and output locations should stay stable.

| Box | Maintained by | Uses | Output |
| --- | --- | --- | --- |
| Orbital Catalog | `orbital-api-access`, `orbital-update-catalog`, `import_orbital_catalog.py` | Orbital Catalog API such as `/v0/stock`, authenticated catalog context | `queries_and_scripts/catalog_snapshot/`, catalog query/script source snapshots |
| osquery schema | manual/project context maintenance | upstream osquery schema | `product-context/osquery/` |
| Source cross-links | `orbital-query-method-memory`, `orbital-catalog-result-profiles`, catalog source-map logic | Catalog `ID`, catalog SQL/script content, osquery tables and columns, catalog metadata, product/API context | query-method memory, result profiles, source-map context |
| Result profiles | `orbital-catalog-result-profiles`, `generate_catalog_result_profiles.py` | local validation results, catalog metadata, returned labels and columns, sanitized sample shape | `queries_and_scripts/catalog_result_profiles/` |
| Query method memory | `orbital-query-method-memory` | analyst feedback, catalog entries, osquery schema, result profiles, validated lessons | `tools-and-memory/query-method-memory/` |
| Context files | relevant product/API skills and manual project context maintenance | product/API research, source maps, validated lessons, repository rules | `project-context/`, `product-context/` |
| Skill layer | GitHub sync and global skill sync workflows | GitHub skill folders, global skill installation, workspace-specific skills | `skills/`, global Codex skill locations such as `~/.codex/skills/` |

### Diagram Box Descriptions

- `Input and reference sources`: source material that feeds the reusable
  knowledge model.
- `Orbital Catalog`: Cisco-managed and organization-managed query/script
  definitions, including Catalog `ID`, name, SQL or script content, OS,
  category, and MITRE metadata.
- `osquery schema`: upstream table and column structure used to validate SQL
  table names, column names, and platform assumptions.
- `Validation results`: controlled execution observations used to learn result
  shape and caveats after sanitization.
- `Analyst feedback`: user-approved corrections, interpretation notes, and
  reusable lessons from investigations.
- `Context files`: durable documentation that explains how to interpret sources
  and where project knowledge belongs.
- `Orbital API / catalog / target context`: API behavior, catalog source
  mapping, target selector terminology, and Orbital-specific query rules.
- `Secure Client / Secure Endpoint context`: product knowledge for Cisco Secure
  Client, Cisco Secure Endpoint, EVM, NVM, drivers, services, registry paths,
  files, logs, and related endpoint artifacts.
- `Additional product context files`: other product-specific context that can be
  added when investigations expand beyond the current Secure Client / Secure
  Endpoint focus.
- `Repository and memory rules`: rules for source ownership, privacy boundaries,
  GitHub-synced memory, local-only logs, and generated artifacts.
- `Knowledge layer`: the central reusable project intelligence built from
  sources, context, validation, and analyst feedback.
- `Source cross-links`: relationships that connect Catalog IDs, names, SQL or
  scripts, osquery tables, osquery columns, result profiles, query-method
  memory, and product/API context.
- `Query method memory`: sanitized reusable methods that explain when to use a
  query or stock script, when not to use it, target assumptions, SQL patterns,
  caveats, and validation status.
- `Result profiles`: sanitized per-catalog interpretation artifacts that explain
  expected columns, row-count behavior, no-response handling, caveats, and
  incident-responder reading guidance.
- `Project decisions`: durable decisions about project behavior, memory model,
  privacy boundaries, source ownership, and skill responsibility.
- `Skill layer`: Codex skills and adjacent capabilities that consume the
  knowledge layer.
- `Orbital core skills`: GitHub-available project skills for Orbital API access,
  endpoint query/script execution, query-method memory, catalog result profiles,
  and catalog update work.
- `Cisco / XDR / Secure Endpoint skills`: supporting skills used in this
  workspace for Cisco Security, XDR, and Secure Endpoint context. This box is
  light blue because these skills are relevant to the model but are not
  necessarily available from this GitHub repository.
- `GitHub / global skill sync skills`: skills used to synchronize reusable
  project skills or GitHub-synced knowledge to other workspaces.
- `Local-only evidence and credentials`: raw endpoint evidence, run ledgers,
  credentials, org mappings, Job IDs, query IDs, host identifiers, IP addresses,
  GUIDs, and other sensitive runtime material that must not be committed.
- `Query, explain, script, update catalog`: the operational work enabled by the
  skills after they consume the reusable knowledge layer.

### How Source Cross-Links Work

Source cross-links are the project's translation layer. They connect information
that lives in different places but describes the same investigation capability.

For example, an Orbital Catalog query can provide:

- Catalog `Name`
- Catalog `ID`
- SQL content
- OS/platform metadata
- category
- MITRE mapping

The SQL then links the catalog item to osquery tables and columns. A query such
as a running-process hash query may link to the `processes` and `hash` tables
and to columns such as `pid`, `name`, `path`, `cmdline`, `state`, and `sha256`.

The Catalog `ID` becomes the stable connector between:

- the catalog item and its metadata;
- the SQL or script content;
- the osquery tables and columns used by the query;
- the result profile that explains returned rows;
- query-method memory that says when to use or adapt the query;
- product and API context that adds Orbital-specific or Secure
  Client / Secure Endpoint meaning.

This matters because each source answers a different question:

- `osquery_schema_5_23_0.json` validates table and column structure.
- The Orbital Catalog identifies Cisco-managed and organization-managed query or
  script definitions.
- Context files explain API behavior, target selectors, catalog terminology,
  repository rules, and product-specific evidence.
- Catalog result profiles explain expected result shape, row-count behavior,
  no-response handling, caveats, and incident-responder interpretation.
- Query-method memory explains when an analyst should use a query, when not to
  use it, and what follow-up or caveat matters.

Without cross-links, the project only has separate files. With cross-links,
Codex can answer which query to use, why it fits, which tables it touches, and
how the result should be explained.

## Start Here

For Codex or human review, read these files first:

- `INSTALL.md`: how to install the full project from GitHub in a new Codex
  workspace. Use this before installing skills.
- `AGENTS.md`: project-specific rules and terminology.
- `project-context/README.md`: index of durable Orbital context files.
- `project-context/Orbital_Query_Catalog_Source_Map.md`: how to combine
  osquery schema, Orbital Catalog API, and authenticated UI context.
- `project-context/Orbital_Target_Node_Selectors.md`: target/device/endpoint
  terminology and API `nodes` selector rules.
- `project-context/Orbital_Source_Repository_Model.md`: source ownership model
  for catalog templates versus user-owned custom query/script repository files.
- `tools-and-memory/query-method-memory/README.md`: reusable query-method memory.
- `product-context/Cisco_Secure_Client_Endpoint_Context.md`:
  Secure Client / Secure Endpoint investigation context.

## Directory Map

- `project-context/`: durable project context, source maps, terminology, API
  notes, catalog notes, target selector notes, and osquery schema summaries.
- `queries_and_scripts/catalog_queries/`: Cisco-managed catalog
  query source snapshots/templates. Do not edit in place.
- `queries_and_scripts/catalog_scripts/`: Cisco-managed catalog
  script source snapshots/templates. Do not edit in place.
- `queries_and_scripts/catalog_snapshot/`: full offline Cisco-managed stock
  catalog JSON snapshot used for query/script decision support and periodic
  refreshes.
- `queries_and_scripts/catalog_result_profiles/`: GitHub-synced sanitized
  catalog result profiles used to explain expected query outcomes, row-count
  behavior, returned columns, no-response handling, caveats, and
  incident-responder assumptions. The `windows/` subfolder contains one
  analyst-facing Markdown file per Windows stock Catalog ID.
- `queries_and_scripts/Generated_Queries/`: generated SQL/JSON query artifacts.
  Existing tracked files are retained for project continuity; new generated
  scratch files are ignored by default unless explicitly promoted.
- `queries_and_scripts/draft_queries/`: draft, test, validation, adapted, and
  investigation-specific query files that are not yet promoted to custom query
  work.
- `queries_and_scripts/draft_scripts/`: draft, test, validation, adapted, and
  investigation-specific script files that are not yet promoted to custom script
  work.
- `queries_and_scripts/custom_queries/`: user-owned custom query
  repository content. Store a query here only when the user explicitly asks to
  save that query as a custom query.
- `queries_and_scripts/custom_scripts/`: user-owned custom script
  repository content. Edit only when intentionally updating personal custom work.
- `tools-and-memory/`: legacy working area for active helpers, project skills,
  query-method memory, and investigation support files. Query and script files
  should live under `queries_and_scripts/`.
- Generated query artifacts are temporary by default. Do not add new generated
  SQL/JSON files to GitHub unless the user explicitly asks to promote a specific
  query into `queries_and_scripts/custom_queries/`.
- `product-context/`: portable schema and investigation context. Full Corporate
  context may be represented by an `outcomes://company-work/...` pointer; the
  referenced outcome remains in the Corporate LLM-Wiki.
- `tools-and-memory/query-method-memory/`: reusable query-method memory. These records
  store query design and lessons, not endpoint result rows.
- `skills/`: installable Orbital Codex skills for use from GitHub.
- `notes-and-memory/`: decision logs, learning notes, and query-memory summaries.
- `local/orbital-catalog-api-cache/`: ignored local raw Orbital catalog API
  cache, including organization catalog exports that must not be committed.
- `local/`, `.codex/`, `tmp/`, `.tmp/`, SQLite files, and real credential files:
  local runtime state only. Do not commit.

## Local Logs

Local traceability that should be visible to future Codex work but not synced to
GitHub lives under `local/`.

Use `local/project-change-log.md` for durable project-scope changes:

- File and folder structure changes.
- Scope changes.
- Main behavior changes.
- Durable project rules.
- Project/product context changes.
- Notes, memory model, skill, or helper-script changes that affect how the
  project is used.

Use `local/sync-activity-log.md` for useful operational traceability:

- GitHub push/pull runs when the result or issue is worth remembering.
- Workspace skill to global skill syncs.
- Skill installation or update events.
- Authentication, permission, or sync troubleshooting notes.
- Dates when a skill was synced.

Do not store credentials, endpoint results, tenant data, raw API responses,
hostnames, IP addresses, GUIDs, or customer-identifying values in either log.
Both files are local-only and must not be staged or pushed.

After writing a local log entry, check whether it contains a reusable lesson.
If yes, promote the sanitized lesson into the GitHub-synced project memory:

- `notes-and-memory/decisions/` for durable decisions.
- `tools-and-memory/query-method-memory/` for reusable query methods.
- `project-context/` or `product-context/` for durable context.
- `queries_and_scripts/catalog_result_profiles/` for catalog result
  interpretation.
- `skills/` for reusable workflow behavior.

Local logs explain what happened in this workspace. GitHub-synced memory
explains what future imported workspaces should learn from it.

## Query-Method Memory

Query-method memory lives under `tools-and-memory/query-method-memory/`.

It is used to answer: "Which Orbital query should I use now?"

This memory is the main mechanism for improving quality and speed as more endpoint work is performed. After useful query design, endpoint testing, catalog validation, result interpretation, or analyst feedback, update memory only with reusable and sanitized lessons. Never store raw endpoint rows or identifying values.

Method records may store:

- Investigation intent and sanitized input patterns.
- Query goal, when to use it, and when not to use it.
- Tables, columns, joins, SQL patterns, and platform assumptions.
- Orbital Catalog `Name` and `ID` context.
- Targeting guidance, query type, `allowOS`, and broad-targeting cautions.
- Validation status and lessons learned.

Method records must not store endpoint result rows, hostnames, usernames, IP
addresses, GUIDs, tenant names, bearer tokens, client secrets, raw API responses,
or raw investigation output.

## Orbital Query Work

Orbital queries use SQL syntax and osquery tables to inspect endpoint state. Before
finalizing query work:

- Validate table and column names against
  `product-context/osquery/osquery_schema_5_23_0.json`.
- Check Orbital-specific availability, catalog examples, and platform assumptions.
- Decide whether the query should be a catalog query, live/custom query, or
  scheduled query.
- Use explicit target selectors in the API `nodes` array.
- Use broad selectors such as `all` only with caution and explicit scope.
- Use `allowOS` or OS selector guidance for platform-specific queries.
- Preserve the distinction between Catalog `ID`, Orbital endpoint ID, Secure
  Endpoint GUID, Secure Client GUID, AnyConnect UDID, `queryId:<id>`, and
  `orbital_queryID` / Job ID.
- Do not persist generated SQL by default. Keep generated queries in chat, pass
  them directly to helper scripts, or use local-only scratch files. Store a query
  in `queries_and_scripts/custom_queries/` only when explicitly asked to save it
  as a custom query.

### Hostname Resolution

For a read-only named-host operation, start with the exact selector
`host:NAME`. If no endpoint answers and there is no API, SQL, or endpoint
error, use the narrow FQDN fallback `host:NAME%`; never use a contains selector
such as `host:%NAME%`. When exactly one endpoint answers, re-run against its
returned `orb:NODE_ID` for a stable single-device result. If the wildcard
fallback returns multiple endpoints, report all returned results and require a
device clarification before selecting one. The `re-do` flow resolves candidates
through Secure Endpoint and XDR Assets. The complete contract is in
[`project-context/Orbital_Target_Node_Selectors.md`](project-context/Orbital_Target_Node_Selectors.md).

Exact single-host probes use interactive execution. The FQDN fallback is a
bounded broad target and uses a short-lived scheduled job so its results can be
retrieved through `/v0/jobs/{id}` and `/v0/jobs/{id}/results`.

Default query interaction should stay compact but traceable. Codex should still
use the full project capability stack internally: project/product context,
query-method memory, catalog snapshots, catalog result profiles, osquery schema
validation, target-safety checks, and relevant skills. The visible answer should
show what happened: target selector, query purpose, execution mode, SQL summary
or exact SQL when it affects approval/safety, Job ID/status, answered endpoint
count, row count, compact result summary, key caveats, and whether
memory/context should be updated. Full row tables, raw helper output, long
reasoning, and detailed source traces should be shown only when needed for
approval, troubleshooting, safety, or when requested.

## Orbital Script Work

Orbital scripts run in an independent Python runtime on endpoints. Keep scripts
safe, explicit, and platform-aware.

Key script constraints:

- Python 3.10 or later in the Orbital endpoint runtime.
- 64 KB script size limit.
- 10 minute execution timeout.
- 16 MB stdout cap and 16 MB stderr cap.
- Customer exit codes should be `0` through `199`; `200` and higher are reserved
  by Orbital.
- Devices run only one script at a time.
- Ad hoc scripts sent to a busy node can be ignored; scheduled scripts are queued.

## Orbital API And Catalog Data

Use `project-context/Orbital_API_DevNet.md` as the project API entry point.
Verify individual API operation pages before implementing request bodies, response
handling, server region, or authentication.

Catalog context comes from three source types:

- Upstream osquery schema for table and column structure.
- Orbital Catalog API data, including `/v0/stock`.
- Authenticated Orbital UI context for labels, filters, route behavior, and
  user-facing terminology.

Use `project-context/Orbital_Query_Catalog_Source_Map.md` when comparing these
sources. Preserve catalog `Name` and `ID` exactly.

## Credentials

Use the global Codex credential mapping by default. Orbital helpers read the
active mapping from:

```text
~/.codex/state/cisco-security-api-access/current_org_mapping.json
```

The mapping points to a global credential env file through `source_env_file`.
That global file is the preferred source for Orbital bearer tokens or OAuth
client credentials. Use `ORBITAL_ENV_FILE=/absolute/path/to/credential.env` or a
helper `--env-file` argument only as an explicit override.

`tools-and-memory/orbital_credentials.env` is legacy fallback only. Avoid using
it for normal workflows.

Never commit bearer tokens, client IDs, client secrets, raw API responses with
tenant data, or local runtime state.

Supported credential fields include:

- `ORBITAL_REGION=eu|na|us|apjc` or `SECURE_ENDPOINT_REGION`
- `ORBITAL_API_TOKEN`, `SECURE_ENDPOINT_BEARER_TOKEN`, `AMP_BEARER_TOKEN`, or `BEARER_TOKEN`
- `ORBITAL_CLIENT_ID` plus `ORBITAL_CLIENT_SECRET`
- `SECURE_ENDPOINT_V3_OAUTH_CLIENT_ID` plus `SECURE_ENDPOINT_V3_OAUTH_CLIENT_SECRET`
- `ORBITAL_TOKEN_URL` or `SECURE_ENDPOINT_V3_VISIBILITY_TOKEN_URL`

## Local Helpers

Useful helper files in the project:

- `check_orbital_api_auth.py`: validate Orbital API authentication.
- `import_orbital_catalog.py`: import or refresh Orbital catalog data.
- `generate_catalog_result_profiles.py`: regenerate sanitized GitHub-synced
  catalog result profiles from local validation output.
- `run_orbital_catalog_import.sh`: wrapper for catalog import.
- `run_windows_catalog_query_validation.py`: validate Windows catalog query
  assumptions.
- `skills/orbital-run-endpoint-operation/scripts/run_live_query.py`: run
  host-targeted scheduled queries or explicit live queries and record operational
  Job ID metadata locally.

Operational run metadata is local-only and should stay under `local/`.

## Current Investigation Focus

Current reusable work is strongest around:

- Cisco Secure Endpoint and Cisco Secure Client inventory.
- Secure Endpoint Host Based Firewall event analysis.
- Secure Endpoint Exploit Prevention protected-process checks.
- Secure Client module detection, including NVM/EVM/Cloud Management context.
- Orbital health and endpoint OS/computer-name inventory.
- Network evidence such as DNS cache, hosts file entries, current sockets, and
  Cisco/cloud connectivity troubleshooting.
- Orbital catalog validation, result explanation profiles, and multi-SQL
  catalog/API request structure.

## SQL Result Helpers

Common SQL snippets used in Orbital query output shaping:

```sql
datetime(table_column_name, 'unixepoch', 'UTC')
round((table_column_name / 1024 / 1024), 0) AS displayed_column_name
select substr(table_column_name, 42, 10)
case table_column_name when 'bs.json' then 'CM config exists' when 'cm_config.json' then 'CM config exists' end
order by "Cloud Management Config" ASC
where hostnames not in ('localhost', '::1', 'fe00::0', 'ff00::0', 'ff02::1', 'ff02::2')
JSON_EXTRACT(json(data), '$.EventData.LocalPort') AS source_port
SPLIT(message, ',', 1) AS protocol
```

## Git And Sync Notes

Before syncing to GitHub:

- Review `git status --short`.
- Exclude real credentials, local runtime state, `.DS_Store`, local SQLite files,
  raw tenant snapshots, and generated endpoint result data.
- Commit reusable method/context/source changes only after checking privacy rules.
- Run `python3 tools-and-memory/check_publish_safety.py` before every push or
  share. It scans tracked file names and contents for user paths, e-mail
  addresses, private IPs, GUIDs, and secrets, plus the literals in the local-only
  deny list `local/publish-denylist.txt` (lab hostnames, test host names,
  usernames; one per line, never committed). The same check runs in GitHub
  Actions without the deny list. Documented example values go into
  `.publish-check-allow.txt`. Use placeholders such as `lab-host-01` for lab
  hosts in file names, examples, and notes.
- Sync global Codex skills only when workspace skill folders with `SKILL.md`
  differ from their global copies.

## Install In A New Codex Workspace

Use `INSTALL.md` for the full onboarding flow.

The correct model is:

1. Clone or open this GitHub repository as the active Codex workspace.
2. Install the project skills from `skills/`.

Installing only the skills is insufficient because the skills depend on the
GitHub-synced repository content for project context, product context,
query-method memory, catalog snapshots, catalog result profiles, helper scripts,
and decision records.
