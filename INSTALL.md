# Install This Orbital Codex Project

Use this when starting a new Codex workspace from the GitHub repository.

Repository:

```text
https://github.com/Troja007/Orbital
```

## Required Model

The project must be installed in two parts:

1. Clone or open the full GitHub repository as the active Codex project workspace.
2. Install the project skills from the repository.

The skills alone are not enough. They depend on the repository content for project context, product context, query-method memory, catalog snapshots, catalog result profiles, helper scripts, and decision records.

The six Orbital project skills are installed from this repository's `skills/`
folder. Their shared prerequisites are maintained in the private
`Troja007/ai_projects` repository under `.agents/skills/`; they are not copied
into this public project repository. A new environment needs access to that
private source for full Wiki and live API workflows.

## Shared Skill Prerequisites

Install `skill-bootstrap` first, then the shared skills used by Orbital:

- `cisco-security-api-access`
- `secure-endpoint-edr-xdr-credential-management`
- `llm-wiki`
- `personal-knowledge-base`
- `task-memory` (the user's requested task-local memory behavior)

In a Codex shell, set the skill destination and install `skill-bootstrap` from
the private canonical repository:

```bash
SKILL_HOME="${CODEX_HOME:-$HOME/.codex}/skills"
python3 "$SKILL_HOME/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo Troja007/ai_projects \
  --path .agents/skills/skill-bootstrap \
  --dest "$SKILL_HOME"
```

Then use the same `skill-installer` helper to install the remaining shared skills:

```bash
python3 "$SKILL_HOME/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo Troja007/ai_projects \
  --path .agents/skills/cisco-security-api-access \
  --path .agents/skills/secure-endpoint-edr-xdr-credential-management \
  --path .agents/skills/llm-wiki \
  --path .agents/skills/personal-knowledge-base \
  --path .agents/skills/task-memory \
  --dest "$SKILL_HOME"
```

After the Orbital skills are installed, audit the selected skill directory and
validate the new environment profile with the installed `skill-bootstrap`
workflow before using Wiki or API integrations.

If the private repository or one of these skills is unavailable, the full
integrated Wiki/API workflow is not installed; report that dependency as
missing. Do not copy credentials, Wiki files, or local profile data from
another environment.

## Knowledge And Local Environment Setup

This repository provides the portable, sanitized Orbital execution package. It
does not contain the complete Corporate project memory. For full Corporate
context, the target environment must have authorized access to the Corporate
LLM-Wiki and route this project to vault `company-work` using its local
environment profile. Keep that profile, local paths, and Corporate Wiki files
out of this repository.

After installing the shared prerequisites and six project skills:

1. Configure the active local profile with the user's approved Corporate Wiki
   location and verify that the Orbital project route resolves to `company-work`.
2. Validate the profile and audit the installed skill set with `skill-bootstrap`.
   Create only non-secret local directories or templates declared by the skill
   contracts; rebuild caches and runtime state from documented sources.
3. Keep task-local memory enabled through the installed `task-memory` workflow,
   using a new local task-memory root for the new environment.
4. Provision Orbital credentials only through the approved local secret
   management flow. Never place credential values in chat, the Wiki, or GitHub.
5. Verify the repository skills, required context folders, Wiki route, and local
   prerequisites. Do not make Orbital API calls during installation.

If the Corporate Wiki is not available in a new environment, the sanitized
repository context remains usable, but that environment must report that its
complete Corporate memory layer has not been connected.

## Prompt For A New Codex Chat

```text
Install and initialize the Cisco Orbital Codex project from GitHub.

Repository:
https://github.com/Troja007/Orbital

Goal:
Set up this repository as the active Codex project workspace, then install all project skills from the repo so Codex can use the Orbital context, query-method memory, catalog snapshots, result profiles, and helper workflows.

Required steps:
1. Clone or open the GitHub repository as the active workspace.
2. Read `README.md`, `AGENTS.md`, and `INSTALL.md`.
3. Confirm the following folders/files exist:
   - `project-context/`
   - `product-context/`
   - `notes-and-memory/decisions/`
   - `tools-and-memory/query-method-memory/`
   - `queries_and_scripts/catalog_snapshot/`
   - `queries_and_scripts/catalog_result_profiles/`
   - `skills/`
4. Install `skill-bootstrap` first, then the shared `ai_projects` prerequisites listed in this guide: Cisco API access, credential management, LLM-Wiki, personal knowledge base, and task memory.
5. Preview the six Orbital project skills with `python3 tools-and-memory/install_project_skills.py`; after reviewing the preview, install them with `--apply`.
6. Configure the local Corporate Wiki profile and verify that the Orbital repository route resolves to `company-work`; keep task-local memory enabled.
7. Use `skill-bootstrap` to validate the profile and audit the installed skill set; create only non-secret local state declared by contracts.
8. Do not create, request, print, or store credentials in the repository or chat. Provision them only through the approved local secret-management flow.
9. Do not run Orbital API calls during installation.
10. Report installed versions, the active Wiki route, and any unconfigured local prerequisites.

Use the repository as the portable, sanitized Orbital execution package. For complete Corporate project memory, also connect the authorized Corporate LLM-Wiki through the active environment profile; the repository alone is not a full export of that Wiki.
```

## Skill Install Command

From the cloned repository, preview the current project skill installation:

```bash
python3 tools-and-memory/install_project_skills.py
```

Then install the six current skill trees:

```bash
python3 tools-and-memory/install_project_skills.py --apply
```

The installer refuses to overwrite an existing skill folder and excludes
nested `versions/` history so only one active `SKILL.md` per skill is
installed. Review an existing installation before choosing a different target.
Restart Codex after installing or updating skills.

## Expected GitHub-Synced Content

A correct full project import should include:

- `AGENTS.md`: project rules and terminology.
- `README.md`: project overview and working model.
- `project-context/`: Orbital API, catalog, target selector, query, and script context.
- `product-context/`: osquery schema and product investigation context.
- `notes-and-memory/decisions/`: durable project decisions.
- `tools-and-memory/query-method-memory/`: reusable query-method knowledge.
- `queries_and_scripts/catalog_snapshot/`: offline stock catalog JSON snapshots.
- `queries_and_scripts/catalog_result_profiles/`: sanitized catalog result interpretation profiles.
- `queries_and_scripts/catalog_queries/` and `queries_and_scripts/catalog_scripts/`: Cisco-managed catalog source templates.
- `queries_and_scripts/custom_queries/` and `queries_and_scripts/custom_scripts/`: user-owned custom repository content.
- `skills/`: project skill packages.

## Expected Local-Only Content

These items are intentionally not included from GitHub and must stay local:

- Real Orbital credentials.
- `tools-and-memory/orbital_credentials.env`.
- `local/project-change-log.md`.
- `local/sync-activity-log.md`.
- Raw Orbital API cache files.
- Organization catalog exports.
- Endpoint query run ledgers.
- Raw endpoint validation results.
- Tenant, customer, hostname, IP, GUID, username, token, or raw API response data.

## First Verification Checklist

After import and skill installation:

1. Confirm the repository is the active workspace.
2. Confirm `README.md`, `AGENTS.md`, and this `INSTALL.md` were read.
3. Confirm the six project skills are installed.
4. Confirm the repository context folders exist.
5. Confirm no credentials were created or committed.
6. Confirm no Orbital API calls were run during installation.
7. Report missing local-only items only as prerequisites, not as errors.
