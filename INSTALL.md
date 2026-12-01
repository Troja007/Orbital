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
- `project-entry` (the project instructions require its routed Wiki startup workflow)

First stage and audit the selected shared prerequisites and six Orbital skills
in a temporary directory. This uses Codex's built-in `skill-installer`; the
public and private skills are not installed globally until the staged audit
passes.

```bash
set -e
SKILL_HOME="${CODEX_HOME:-$HOME/.codex}/skills"
SKILL_AUDIT_DIR="$(mktemp -d)"
trap 'rm -rf "$SKILL_AUDIT_DIR"' EXIT
python3 "$SKILL_HOME/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo Troja007/ai_projects \
  --path .agents/skills/skill-bootstrap \
        .agents/skills/cisco-security-api-access \
        .agents/skills/secure-endpoint-edr-xdr-credential-management \
        .agents/skills/llm-wiki \
        .agents/skills/personal-knowledge-base \
        .agents/skills/task-memory \
        .agents/skills/project-entry \
  --dest "$SKILL_AUDIT_DIR"
python3 tools-and-memory/install_project_skills.py \
  --dest "$SKILL_AUDIT_DIR" --apply
for required in skill-bootstrap cisco-security-api-access \
  secure-endpoint-edr-xdr-credential-management llm-wiki \
  personal-knowledge-base task-memory project-entry github-sync-workflow \
  orbital-api-access orbital-catalog-result-profiles \
  orbital-query-method-memory orbital-run-endpoint-operation \
  orbital-update-catalog; do
  test -f "$SKILL_AUDIT_DIR/$required/SKILL.md"
done
python3 "$SKILL_AUDIT_DIR/skill-bootstrap/scripts/bootstrap_skills.py" \
  --audit-skills-dir "$SKILL_AUDIT_DIR"
```

After the staged audit passes, install the same selected skills once into the
new Codex skill directory. Install `skill-bootstrap` first, then the remaining
private shared skills, then the six project skills:

```bash
SKILL_HOME="${CODEX_HOME:-$HOME/.codex}/skills"
python3 "$SKILL_HOME/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo Troja007/ai_projects \
  --path .agents/skills/skill-bootstrap \
  --dest "$SKILL_HOME"

python3 "$SKILL_HOME/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo Troja007/ai_projects \
  --path \
    .agents/skills/cisco-security-api-access \
    .agents/skills/secure-endpoint-edr-xdr-credential-management \
    .agents/skills/llm-wiki \
    .agents/skills/personal-knowledge-base \
    .agents/skills/task-memory \
    .agents/skills/project-entry \
  --dest "$SKILL_HOME"

python3 tools-and-memory/install_project_skills.py \
  --dest "$SKILL_HOME" --apply

for required in skill-bootstrap cisco-security-api-access \
  secure-endpoint-edr-xdr-credential-management llm-wiki \
  personal-knowledge-base task-memory project-entry github-sync-workflow \
  orbital-api-access orbital-catalog-result-profiles \
  orbital-query-method-memory orbital-run-endpoint-operation \
  orbital-update-catalog; do
  test -f "$SKILL_HOME/$required/SKILL.md" || exit 1
done
```

The audit checks skill contracts and portability; it does not prove that
dependencies are present. The Orbital API, catalog result profile,
query-memory, endpoint operation, and catalog update skills declare
`cisco-security-api-access` as a dependency. The `llm-wiki` skill requires
`personal-knowledge-base`, and the project instructions require `project-entry`
for startup routing.

If the private repository or one of these skills is unavailable, the full
integrated Wiki/API workflow is not installed; report that dependency as
missing. Do not copy credentials, Wiki files, or local profile data from
another environment.

## Knowledge And Local Environment Setup

This repository provides the portable, sanitized Orbital execution package. It
does not contain the complete Corporate project memory. For full Corporate
context, the target environment must have authorized access to the Corporate
LLM-Wiki and route this project to vault `company-work` using its own local
environment profile. Keep that profile, local paths, and Corporate Wiki files
out of this repository.

1. Ensure the new instance can access the already approved Corporate Wiki
   storage through its normal company mount or connector. Do not guess or create
   a replacement Wiki root.
2. Configure exactly one portable profile entry point: `AI_ENVIRONMENT_PROFILE`
   pointing to the new instance's own profile, or `AI_WORKBENCH_HOME` pointing
   to its own workbench root. For a new portable installation, do not use the
   legacy `CODEX_*` profile variables.
3. In the profile, enable the existing Corporate vault with its existing stable
   vault ID and locally approved Wiki root. Set
   `knowledge.routing.onedrive_scope` to `corporate`. Set
   `task_memory.scope` to `corporate` and `task_memory.root` to a local
   task-memory directory approved for the new instance. If that chosen directory
   does not exist, create it with `mkdir -p "$TASK_MEMORY_ROOT"` after setting
   that variable to the exact profile-resolved path; never guess a root.
   Do not copy the old task-memory folder. Preserve the Orbital
   project record in that vault's `04_INDEX/project-defaults.json`, keyed by
   `https://github.com/Troja007/Orbital.git`, with `route_status: active`,
   `scope: corporate`, and the same vault ID. Never derive scope from a
   repository name or local path.
4. Validate the new profile and the selected Wiki with the installed shared
   tools. The profile report must show a valid Corporate task-memory root.
   Resolve both paths from the new instance:

```bash
python3 <skill-bootstrap>/scripts/bootstrap_skills.py \
  --validate-environment-profile <resolved-environment-profile.json>

python3 <skill-bootstrap>/scripts/bootstrap_skills.py \
  --post-update-knowledge-check <installed-llm-wiki-skill> \
  --environment-profile <resolved-environment-profile.json> \
  --active-vault-id company-work \
  --active-scope corporate
```

5. With task memory enabled by the `task-memory` skill, use `llm-wiki` to
   search the selected Corporate vault for `Orbital` and open
   `02_WIKI/okf/topics/orbital-project-migration.md`. Confirm that the project
   route resolves and the migration Topic, source map, and inventory are
   readable before treating Wiki knowledge as available.
6. Keep local runtime databases, caches, and credentials on their documented
   local setup path. Create only non-secret local state declared by the skill
   contracts. Provision credentials separately through the approved secret
   management workflow; live API and endpoint operations are a separate task.

A successful skill audit alone does not establish that the Corporate Wiki is
mounted, the profile is valid, the project route resolves, or every declared
shared dependency is present. Report these checks separately. If the Corporate
Wiki is unavailable in a new environment, the sanitized repository context
remains usable, but the Corporate project memory is not connected.

## Prompt For A New Codex Chat

```text
Install and initialize the Cisco Orbital Codex project from GitHub.

Repository:
https://github.com/Troja007/Orbital

Goal:
Set up this repository as the active Codex project workspace and connect its portable definitions to the authorized Corporate LLM-Wiki route.

Required steps:
1. Clone or open the repository as the active project and read README.md, AGENTS.md, and INSTALL.md.
2. Confirm project-context/, product-context/, notes-and-memory/decisions/, tools-and-memory/query-method-memory/, queries_and_scripts/catalog_snapshot/, queries_and_scripts/catalog_result_profiles/, and skills/ exist.
3. Install skill-bootstrap first, then the private shared prerequisites: cisco-security-api-access, secure-endpoint-edr-xdr-credential-management, llm-wiki, personal-knowledge-base, task-memory, and project-entry.
4. Stage those prerequisites plus the six Orbital skills in an isolated temporary skills folder. Run the bootstrap audit there, then install the same set into the new Codex skill directory. Explicitly verify all declared dependencies are present; the portability audit alone does not do that.
5. Configure this instance's own environment profile to the already approved Corporate Wiki mount and existing company-work vault. Set task_memory.scope to corporate and task_memory.root to a local directory approved for this instance. If that selected directory is absent, create it only after resolving the exact path from the profile. Do not copy another profile or task-memory folder.
6. Validate the profile and selected Wiki with the commands in INSTALL.md. Confirm the Orbital remote route resolves and search for the project migration Topic.
7. Recreate only non-secret local state declared by the skill contracts. Keep caches, databases, logs, and endpoint/API result data local or regenerate them through their documented helper when needed.
8. Do not create, request, print, or store credential values. Provision credentials separately through the approved local secret-management flow.
9. Do not run Orbital API or endpoint operations during installation.
10. Report installed versions, the active Wiki route, validation findings, and any unconfigured local prerequisites.

The repository is the portable, sanitized Orbital execution package. Corporate Wiki data and local environment profiles remain in their approved private locations.
```

## Skill Install Command

From the cloned repository, preview the current project skill installation:

```bash
SKILL_HOME="${CODEX_HOME:-$HOME/.codex}/skills"
python3 tools-and-memory/install_project_skills.py --dest "$SKILL_HOME"
```

Then install the six current skill trees:

```bash
SKILL_HOME="${CODEX_HOME:-$HOME/.codex}/skills"
python3 tools-and-memory/install_project_skills.py --dest "$SKILL_HOME" --apply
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

## Recreate Local Runtime State

Local runtime data is created for the new instance; it is not part of the portable GitHub package. The existing source machine's Codex SQLite/session state, local task-memory folder, catalog/API caches, operational logs, run ledgers, and raw Endpoint/Catalog results are not copied during installation.

| Local state | New-instance action |
| --- | --- |
| Environment profile, Corporate Wiki mount, and credentials | Configure from the new instance's approved profile and secret-management workflow. Never copy profile paths or credential values from another machine. |
| Task memory | Create a fresh root at the exact `task_memory.root` resolved from that profile; do not copy the prior task folder. |
| Codex runtime databases and session state | Let the new Codex instance create its own local state. |
| Project activity logs and run ledgers | Start new local-only logs and ledgers. Keep them out of GitHub. |
| Orbital catalog/API cache | Leave absent during installation. If later needed, rebuild in a separately authorized catalog-import task with `tools-and-memory/import_orbital_catalog.py` after approved credential provisioning. Do not fetch organization exports during installation. |
| Raw Endpoint/Catalog operation results | Keep them in their authorized protected operational storage. They are not bootstrap inputs and are not copied into the Wiki or repository. |

The repository includes helpers and documented workflows for these operations; their presence does not authorize API or Endpoint activity during installation.

## First Verification Checklist

After import and skill installation:

1. Confirm the repository is the active workspace.
2. Confirm `README.md`, `AGENTS.md`, and this `INSTALL.md` were read.
3. Confirm the six project skills and all declared shared dependencies are installed.
4. Confirm the repository context folders exist.
5. Confirm the new environment profile validates, task memory has an approved existing root, and the selected Corporate Wiki check has no findings.
6. Confirm the Orbital remote resolves to the active Corporate project route and the migration Topic is searchable/readable.
7. Confirm no credentials were created or committed.
8. Confirm no Orbital API calls were run during installation.
9. Report missing local-only items only as prerequisites, not as errors.
