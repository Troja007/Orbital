---
name: github-sync-workflow
description: Support approved transition and migration GitHub changes in the legacy codex_projects repository. For current repository and sharing work, follow Troja007/ai_projects/collab/SCOPE.md.
---

# GitHub Sync Workflow

> **Transition override (2026-11-03):** The owner has retired
> `wwwin-github.cisco.com`. Never connect, sync, or fall back to that host.
> `codex_projects` is a legacy source under inventory and migration; use
> `Troja007/ai_projects/collab/SCOPE.md` for new repository and sharing
> decisions. The legacy Corporate availability columns below are historical
> only and do not authorize publication.

For current GitHub work, use `Troja007/ai_projects/collab/SCOPE.md` and the approved target repository. This legacy skill may guide only approved retirement and migration work in `codex_projects`; the Personal/Corporate route rows in this file and in `docs/repository-scope.md` are historical records. Do not use them to select targets.

Use this skill to move content between a local Codex workspace and GitHub without losing files, leaking credentials, or confusing local Git state.

## Core Rules

- Inspect the repository before changing anything: current branch, remote URL, status, recent commits, and ignored files.
- For the configured `codex_projects` repository, resolve the canonical local checkout from `CODEX_PROJECTS_REPOSITORY` when set. Otherwise discover a writable checkout by its configured `origin` and `docs/repository-scope.md` before searching caches, temporary copies, or unrelated task folders.
- Treat VS Code RemoteHub cache paths under `Library/Application Support/Code/User/globalStorage/github.remotehub/` as read-only cache/export views unless `git status --short --branch` proves they are real writable Git checkouts.
- Treat a dirty working tree as user-owned until proven otherwise. Do not discard changes unless the user explicitly asks and the effect is clear.
- Never commit secrets, `.env` files, local Codex runtime state, local Git metadata backups, generated tenant-specific API snapshots, or machine-local files.
- For a public project repository, publish tracked, sanitized reusable content by default. This includes documentation, product context, schemas, reusable methods, generic queries and scripts, result profiles, and installable project skills. Do not exclude an artifact merely because it is detailed technical context or a reusable skill.
- Keep credentials, tokens, sensitive infrastructure hostnames and usernames,
  IP addresses, GUIDs, tenant identifiers, raw endpoint evidence, raw API
  responses, organization-specific exports, and local execution logs out of
  GitHub. Approved repository URLs, account names, and branches intentionally
  declared in `docs/repository-scope.md` are routing metadata, not accidental
  environment leakage.
- Use `rg`, `git status --short --branch`, `git log --oneline --decorate -5`, `git remote -v`, and `git check-ignore` to understand the sync surface.
- Prefer normal Git operations when local credentials work. Use the GitHub connector when terminal push fails or when the user wants to avoid local credentials.
- After connector-based publishing, reconcile local metadata because local Git may still think it is ahead, behind, or diverged.
- Before starting any sync that changes local files or GitHub, list the exact files expected to be uploaded, downloaded, deleted, or modified.

## Skill Lifecycle Check

For every GitHub operation that pulls or installs global skills, read the
small repository-published registry
`global_skills/skill-bootstrap/references/skill-status.json` after fetching
the branch and before resolving a requested skill folder. Do not scan every
skill definition merely to determine whether a requested name changed.

- A missing registry entry means `active`: resolve the requested canonical
  folder normally.
- `renamed`: report the mapping and pass `current` to
  `$sync-codex-skill-to-global`.
- `deprecated`: retain the requested name only when its source folder exists;
  display the registry message and replacement when present.
- `removed`: stop before download or installation; display the registry
  message and replacement when present.

When bootstrapping a fresh instance, install or refresh `skill-bootstrap`
first because it packages this registry. Then use the resolved current names
to install the requested skills. Never create an old-name alias folder: Codex
would discover it as a duplicate global skill. The human-readable lifecycle
inventory is `docs/skill-status.md`.

## Fresh Published Routing Source

Before every GitHub target selection, resolve the routing policy from the latest
published Personal `codex_projects` `main` branch. Do this before choosing
repositories, branches, or content subsets:

1. Verify that `origin` is the Personal repository declared by the published
   repository registry, then fetch `origin main`.
2. Read `docs/repository-scope.md` from `origin/main` (for example,
   `git show origin/main:docs/repository-scope.md`) and record the commit hash
   used for the decision.
3. Use that fetched file as the single routing authority for this operation.
   Do not select targets from a dirty, stale, divergent, or Corporate copy.
   Fetching must not overwrite or reset local user changes.
4. If the Personal source cannot be verified or fetched, or the required exact
   route is missing, duplicated, or ambiguous, stop before any remote mutation
   and report the blocker. A proposed local routing-table edit cannot authorize
   its own publication; apply the currently published route until the user has
   explicitly selected and published the policy change.

## Target Resolution And Completion

Treat `push`, `publish`, `upload`, `back up`, `mirror`, `update GitHub`, and
`sync to GitHub` as equivalent synchronization intent. Resolve what changed
from the current task, repository paths, and Git status; do not require the
user to repeat a fixed command phrase.

### Immediate publication of approved Global definition changes

This repository remains the legacy definition source only until migration is accepted. New canonical definitions and sharing decisions belong to `Troja007/ai_projects` and its owner-selected shared repo, as specified in `collab/SCOPE.md`.

During transition, this immediate-publication rule applies only to approved
retirement fixes and migration work in the legacy source. New definitions and
all sharing decisions belong in `Troja007/ai_projects` under
`collab/SCOPE.md`. Do not publish to Cisco Enterprise GitHub. For approved
transition fixes, preview, validate, version/tag a changed skill when required,
and verify the Personal source update.

This standing authorization covers only exact user-approved Global definition
changes. It does not cover unrelated dirty files, project/task data or
outcomes, Wiki content, local profiles/runtime state, or credentials. Project
content routing remains binding: publish a definition only to the targets
selected for its exact project row.

An informational question such as `how does GitHub sync work?` invokes this
skill for explanation but does not authorize a remote mutation. A direct
state-changing request authorizes only the content unit and mapped targets
resolved below; unrelated dirty files and repositories remain out of scope.

Before mutation:

1. Identify the content unit: repository, global skill, executable agent
   definition, project skill, Codex project, project definition, or dedicated
   public project.
2. Complete **Fresh Published Routing Source** before choosing any target. Read
   `docs/repository-scope.md` from the verified Personal `origin/main`; its
   repository target table, skill matrix, Agent Availability table, project
   matrix, and project-specific rules are authoritative for this operation.
3. During transition, the Personal `codex_projects` repository receives only
   approved retirement fixes and migration work. The former Corporate target
   is retired; do not select it even where historical rows say `Yes`. For new
   definitions and sharing, follow `Troja007/ai_projects/collab/SCOPE.md`.
   Do not infer targets from the current checkout's `origin`.
4. Resolve the exact host and branch for each selected target. Run read-only
   connectivity and remote-head checks before preparing a state-changing sync.
5. For a project content unit, read **Project Content Routing** in
   `docs/repository-scope.md` and require exactly one row for the exact project
   folder. Verify its `private`, `corporate`, or `per-task` content scope
   against the selected project route before preparing a publish. For a
   `per-task` project, the user must state the content scope of each synced
   unit; do not derive it from the row or the active-instance default. This classification
   controls content boundaries; the local environment profile remains the
   location registry.
6. Run
   `scripts/validate_project_content_routing.py --repo-root <canonical-repository> --project <project-path-relative-to-projects>`
   before staging a project release. A missing, duplicate, invalid, or
   scope-incompatible row is a release blocker.
7. Historical skill and agent availability rows do not authorize publication
   to any target. Do not apply the former Personal/Cisco checks below.
8. For approved transition or migration work, use the exact destination
   selected by `Troja007/ai_projects/collab/SCOPE.md`. If the target or
   permitted file set is unclear, stop before staging.
9. Never connect, sync, clone, or push to `wwwin-github.cisco.com`.
10. Do not infer an additional target from the current checkout's `origin`,
    historical matrices, or a previous sync.
11. Preview and validate only the exact approved files for the selected
    destination, then verify the resulting remote branch and files.

### Scope And One-Time Content Sharing (Historical Distribution)

`docs/repository-scope.md` describes the former Personal/Cisco routing
model. It is retained as inventory context only. Current repository and
sharing decisions follow `Troja007/ai_projects/collab/SCOPE.md`.

Project work data and outcomes remain outside `codex_projects` by default.
The user may explicitly authorize a one-time GitHub share to move selected
content between their own Private and Corporate environments. Before any
remote write, resolve and preview the exact artifact(s), source scope,
destination repository and path, intended audience, and sanitization. Record
the explicit authorization, selected file list, target, exclusions, and
resulting commit/artifact reference in sync evidence. This transaction does
not change project scope, standing repository routes, or future syncs, and
does not make a Personal-only definition team-shareable. Never publish
credentials, secrets, restricted customer or tenant data, raw endpoint
evidence, or content prohibited by company policy. Stop when a cross-boundary
transfer is not clearly policy-compatible. A repository URL or general
request to share does not authorize unrelated files in the checkout.

Keep these decisions separate when handling an agent: its definition source,
any sharing selected by Thorsten, local installation, and its task-output
destination. Historical Personal/Cisco rows do not determine sharing.
The user's task classification or user-confirmed project scope controls
eligible data destinations; otherwise use the user's configured default for
the active Codex instance. An agent cannot classify content or override that
choice. Resolve exact data locations from the active profile. A destination
default does not itself authorize durable capture; follow the save-intent rules.

The one-time sharing procedure below documents the former Personal/Cisco
model. It does not authorize content to be sent to another repository under
the current scope.

Apply the mandatory file preview to every target expressly selected under
`ai_projects/collab/SCOPE.md`. Do not infer another target or reverse
propagation from matching names.

Do not report the overall sync as complete until every selected target has the
expected branch head, representative files and versions, and every required
skill release tag. If an approved target is blocked by authentication,
authorization, missing checkout, or unavailable connector coverage, report
`partially synchronized`, name the pending target and prerequisite, and retain
the verified status of successful targets.

## Mandatory File Preview

Before running a pull, push, connector publish, temporary-clone publish, rebase, merge, reset, or any other sync step that changes local files or GitHub, show a concise file preview.

For each target, state the owner-approved selection under
`ai_projects/collab/SCOPE.md`. Include the approved content unit, intended
audience, and named destination in the preview.

For uploads to GitHub, list files by status from local Git:

```bash
git status --short
git diff --name-status
git diff --cached --name-status
git ls-files --others --exclude-standard
```

Group the preview as:

- `Upload/new`: untracked or newly staged files that will be added to GitHub.
- `Upload/modified`: tracked files that will be changed on GitHub.
- `Upload/deleted`: tracked files that will be removed from GitHub.
- `Local-only ignored`: relevant ignored files that will not be uploaded, especially credentials, local runtime state, raw tenant snapshots, or Git metadata.

For downloads from GitHub, fetch first when network access is available, then list incoming remote changes before merging, rebasing, resetting, or pulling:

```bash
git fetch origin <branch>
git diff --name-status HEAD..origin/<branch>
```

Group the preview as:

- `Download/new`: files that will appear locally.
- `Download/modified`: local files that will be changed by the remote.
- `Download/deleted`: local files that will be removed by the remote.

For operations that both download and upload, show both previews before making changes. If a preview includes generated files, large reference files, public context, or reusable skills, still list them explicitly. If any file looks private or ambiguous, pause and inspect or ask before syncing.

## Standard Pull

1. Confirm the working tree state with `git status --short --branch`.
2. Fetch the tracked branch.
3. Show the mandatory download preview with `git diff --name-status HEAD..origin/<branch>`.
4. If clean, pull, merge, or fast-forward the tracked branch.
5. If dirty, identify changed files and protect user edits before pulling.
6. After pulling, report the new branch state and any visible content moves.

Use exact dates or commit hashes when explaining what changed.

## Standard Commit And Push

1. Review pending changes with `git status --short`, `git diff --stat`, and targeted diffs.
2. Check ignored/secret-sensitive paths before staging.
3. Show the mandatory upload preview before staging or committing. Include untracked files that will be added.
4. Stage only intended files.
5. Show the staged upload preview with `git diff --cached --name-status`.
6. Commit with a clear message.
7. Push the current branch.
8. Verify GitHub contains the expected files using the GitHub connector or a fetch.

If the push fails with `Permission denied (publickey)`, `could not read Username`, token prompts, or similar credential errors, do not keep retrying blindly. Switch to the connector fallback if available.

## Codex Projects Canonical Checkout

Use `CODEX_PROJECTS_REPOSITORY` when it names a writable checkout with the
configured personal `origin`; otherwise locate that checkout by the repository
scope file and verify its remote before modifying it. For global skill
releases, edit `global_skills/<skill-name>/` below that verified checkout.

After the commit and required skill-specific tag are published to every target
selected by `docs/repository-scope.md`, install the current tree into
`${CODEX_HOME:-$HOME/.codex}/skills/<skill-name>/`. Import from the installed
copy only when it contains a reviewed newer change that has not yet reached
Git, and never import `versions/`, credentials, or runtime state.

Before using the canonical checkout:

1. Verify it is a Git repository with `git status --short --branch`.
2. Verify `origin` matches the personal repository target declared in `docs/repository-scope.md`.
3. Verify terminal GitHub auth with `gh auth status` when a push is expected.
4. Verify a commit author is available with `git config user.name` and `git config user.email`; this checkout may use repo-local identity instead of global Git identity.
5. Fetch `origin main` and preview incoming changes before editing or importing skill files.

If no verified checkout is available, clone the repository into a user-approved
workspace location. Configure repo-local author identity if absent:

```bash
git config user.name "<configured-author-name>"
git config user.email "<configured-author-email>"
```

Use a temporary clone under a user-approved temporary workspace only when the canonical checkout is missing and cannot be created, is dirty with unrelated user-owned changes, has broken Git metadata, or the user explicitly asks for an isolated push. In a temporary clone, use repository-local `user.name` and `user.email`, or ask the user to configure them, if no author identity is configured.

The former Cisco Enterprise target is retired. Do not test its VPN/DNS, clone, or push to `wwwin-github.cisco.com`.

## macOS Prerequisites For Terminal GitHub Access

Use these checks before restoring HTTPS Git access on macOS:

```bash
git --version
brew --version
gh --version
git credential-manager --version
```

Required tools:

- Git, usually provided by Apple Command Line Tools or Homebrew.
- Homebrew, when installing missing CLI tools.
- GitHub CLI, installed with `brew install gh`.
- Git Credential Manager, installed with `brew install --cask git-credential-manager`.
- A browser session that can open `https://github.com/login/device` for GitHub CLI device-code authentication.

Recommended macOS install commands:

```bash
xcode-select --install
brew install gh
brew install --cask git-credential-manager
```

Check credential helper state:

```bash
git config --global --get-regexp 'credential|gh' || true
git config --system --get-regexp 'credential|gh' || true
```

Common macOS credential helpers include `osxkeychain`, Git Credential Manager, and the GitHub CLI helper. VS Code can push with its own GitHub login even when terminal Git has no valid credential, so verify terminal auth separately with `gh auth status` and a real `git push` or read-only `git ls-remote`.

If `gh auth status` is invalid but Git Credential Manager is configured, test
that existing credential path before starting a new login. A host-specific
GitHub CLI helper can override a valid global GCM credential. Use a read-only
check first:

```bash
GIT_TERMINAL_PROMPT=0 git \
  -c credential.https://github.com.helper= \
  -c credential.https://github.com.helper=/usr/local/share/gcm-core/git-credential-manager \
  ls-remote origin HEAD
```

If this succeeds, use the same narrow per-command helper override for the
required fetch or push. Do not rewrite global credential configuration merely
to complete one synchronization.

## Restore GitHub CLI HTTPS Access

Use this workflow when HTTPS push fails because password authentication is not supported, Git cannot read a username, SSH public key authentication fails, or the GitHub CLI is installed but not logged in.

1. Check tools and auth state:

```bash
gh --version
gh auth status || true
git credential-manager --version || true
git config --global --get-regexp 'credential|gh' || true
```

2. Start GitHub CLI browser login for HTTPS Git operations:

```bash
gh auth login --hostname github.com --web --git-protocol https
```

3. When prompted, answer yes to authenticating Git with GitHub credentials. In non-interactive shells, preselect yes:

```bash
printf 'Y\n' | gh auth login --hostname github.com --web --git-protocol https
```

4. Have the user open `https://github.com/login/device`, enter the one-time device code printed by the CLI, and approve the login.

5. Verify the login:

```bash
gh auth status
```

Expected result: logged in to `github.com`, active account set, Git operations protocol `https`, and token scopes that include `repo` for private or write operations.

6. Configure Git to use GitHub CLI as the credential helper:

```bash
gh auth setup-git
git config --global --get-regexp 'credential|gh' || true
```

Expected GitHub helper entries include:

```text
credential.https://github.com.helper !.../gh auth git-credential
credential.https://gist.github.com.helper !.../gh auth git-credential
```

7. Retry the push:

```bash
git push origin <branch>
```

Important handling notes:

- GitHub does not support account passwords for Git operations. If Git prompts for a password over HTTPS, use a personal access token or configure `gh`/Git Credential Manager instead.
- Do not ask the user to paste tokens into chat.
- `gh auth login` may need write access to `~/.config/gh` to store `hosts.yml`.
- `gh auth setup-git` may need write access to `~/.gitconfig` and the temporary `~/.gitconfig.lock` file.
- If the CLI reports that credentials were saved in plain text, keep `~/.config/gh/hosts.yml` out of the project and never commit it.
- If terminal Git has no credential but VS Code can push, VS Code is using its own authentication session. Terminal access still needs `gh`, Git Credential Manager, SSH, or a personal access token.

## Temporary Clone Push Recovery

Use this when the main workspace has restricted Git metadata, for example a redirected `.git` file pointing to a local metadata backup that the sandbox cannot write.

1. Create a temporary clone under `/tmp`.
2. Before copying, list every file that will be copied into the temporary clone and every ignored/local file that will be excluded.
3. Copy only the intended, sanitized files into the temporary clone.
4. In the temporary clone, show `git status --short` and `git diff --name-status` before committing.
5. Commit there with the repo's existing author identity if needed.
6. Push from the temporary clone after `gh` HTTPS authentication is working.
7. Verify the remote branch moved with:

```bash
git ls-remote https://github.com/<owner>/<repo>.git refs/heads/<branch>
```

8. Check the commit through GitHub or fetch it locally.

After a temporary-clone push, the main project folder can still show the same files as uncommitted because its local metadata did not create the pushed commit. Reconcile the main workspace carefully after confirming GitHub has the expected commit.

## Connector Fallback Publishing

Use the GitHub connector when local push cannot authenticate but the connector has access.

1. Confirm the remote repository and current remote branch head.
2. Show the mandatory upload preview for the files that will be represented in the connector tree.
3. Build the intended GitHub tree from the local tracked content only.
4. Exclude ignored local content such as `.env`, `.codex/`, `skills/.system/`, `local/`, `.DS_Store`, SQLite files, and generated tenant-specific snapshots. Keep tracked installable project skills under `skills/` in the connector tree.
5. Before creating the commit, list connector-tree file paths that will be added, modified, deleted, or moved relative to the remote branch head.
6. Create blobs or tree entries through the connector.
7. Create a commit whose parent is the current remote branch head.
8. Update the branch ref without force unless the user explicitly approved force-push behavior.
9. Verify representative files on GitHub after the update.
10. Publish every required skill release tag on each selected repository:
    - Derive the tag name from the skill and its `VERSION`; target the verified
      release commit on that repository.
    - Read `GET /repos/{owner}/{repo}/git/ref/tags/{tag}` first. If it exists,
      resolve the tag object and accept it only when it points to the expected
      release commit. Never move an existing tag to a different commit.
    - For an annotated tag, create the tag object with
      `POST /repos/{owner}/{repo}/git/tags`, setting `tag`, `message`,
      `object` to the verified commit SHA, `type` to `commit`, and `tagger`.
      Creating this object alone does not create the tag reference.
    - Create the reference with `POST /repos/{owner}/{repo}/git/refs`, using
      `ref: "refs/tags/<tag>"` and `sha: <tag-object-sha>`. Do not force-update
      an existing reference. If creation reports a conflict, read it again and
      accept only an exact match to the expected commit.
    - If the connector cannot perform both authenticated write calls, use
      `gh api` with the user's existing GitHub CLI login, or push the exact tag
      with `git push origin refs/tags/<tag>` after connectivity is restored.
      Never request or expose a token in chat. If no tag-capable path is
      available, report the sync as partially complete and name the missing
      tag.
    - Read the tag reference and tag object back. Confirm the reference points
      to an annotated tag object whose target commit is the verified release
      commit.

For large file sets, create trees in chunks and carry the returned tree SHA into the next chunk. Report the final commit link.

## Local Metadata Reconciliation

After connector-based publishing, local Git may still show old remote metadata. If the local working tree is clean and the remote tree is the intended content, tell the user to run or run with permission:

```bash
git fetch origin main
git reset --hard origin/main
git status
```

Explain that this aligns local history with GitHub and does not remove project content when the working tree is clean and GitHub already has the intended files.

If the user wants to preserve local commit history, avoid hard reset and discuss the tradeoff before rebasing or merging.

## Content Location Checks

When the user says content is missing on GitHub:

1. Check whether the content was moved into a new folder structure.
2. Verify representative files directly on GitHub.
3. Provide direct GitHub links to the new locations.
4. Explain root-level folder changes plainly.

Use the repository's current `README.md`, `AGENTS.md`, and tracked folder layout to identify moved content. Do not infer an obsolete path from a prior workspace structure.

## Credential Handling

- Do not ask the user to paste tokens into chat.
- Keep real credentials in ignored local files only.
- Commit `.env.example` templates when useful, not real `.env` files.
- If terminal push should work long term, recommend configuring either HTTPS with a GitHub token in the user's credential manager or an SSH key registered in GitHub.
- If Codex can use the GitHub connector, prefer it for publishing when the user wants to avoid local terminal credentials.

## Release Governance

Apply `$skill-governance-guardrail` to every material change of this skill,
including scripts, references, assets, triggering behavior, and dependencies.
Keep the canonical skill in `Troja007/ai_projects` under
`.agents/skills/<skill-name>/` and use Git commits plus a skill-specific tag for
release history. A client's global skill folder holds only an installed copy of
the current tree; never create or restore a nested `versions/` directory there
because clients discover nested `SKILL.md` files as duplicate skills.
