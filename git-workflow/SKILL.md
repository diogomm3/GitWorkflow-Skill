---
name: git-workflow
description: Rules for branching, grouping changes, commit messages, pushing and GitHub pull requests. Use this skill whenever a task will change files in a git repository (read it BEFORE the first edit), and whenever the user mentions commits, branches, pushing, PRs, merging, rebasing or conflicts, even if they do not ask for "the workflow".
---

# Git workflow

The goal is a history that someone can read, search and revert months later. That is why every field below is mandatory.

## Precedence
Check `CONTRIBUTING.md`, `AGENTS.md`/`CLAUDE.md`, PR templates and `git log --oneline -20` first. Where the repository's rules conflict with this skill, follow the repository and tell the user. Otherwise this skill applies in full.

## Permissions
| Action | Rule |
|---|---|
| Inspect, create a branch, commit | Do it |
| Push, open or edit a PR, merge | Ask first. Approval covers only what was asked |
| Force push, rewrite history, delete a branch, discard changes | Say what will be lost, then ask |

Never discard, overwrite or commit changes you did not make without asking. They may be the user's unfinished work.

## 1. Branch before editing
```bash
git status
git branch --show-current
git fetch origin
git switch -c <type>/<description> origin/<default-branch>
```
Find the default branch with `git symbolic-ref --short refs/remotes/origin/HEAD`. With no remote, branch from the local default branch.
Never commit on `main`, `master` or `develop`. The only exception is the first commit of an empty repository, after the user agrees.
If there are uncommitted changes, stop and ask where they belong. Naming, updating and conflicts: read `references/branching.md`.

## 2. Group changes
One commit is one complete, revertible change. One branch and PR is one purpose.
- Logic and its tests go together.
- Refactors and formatting go apart from features and fixes.
- Dependency changes go with the code that needs them, lockfile included. Upgrades alone get their own commit.
- If the subject needs "and", split it.

## 3. Stage and check
```bash
git diff                 # review
git add <path> ...       # name the files; no `git add -A` or `git add .`
git diff --staged        # review exactly what will be committed
```
Never commit secrets, `.env` files, keys, personal or patient data, datasets, model weights, logs or build output. If a secret was already committed, tell the user at once: it must be revoked, deleting the file is not enough.
Run the relevant tests and linters before committing. Never claim a check passed unless you ran it.

## 4. Commit
Every commit has all of these:
```
<type>(<scope>): <description>

<body: what changed and why>

Refs: <#issue | none>
```
- **Type**: `feat` `fix` `docs` `style` `refactor` `perf` `test` `build` `ci` `chore` `revert`
- **Scope**: mandatory. The module or area, lowercase. `repo` for repository-wide changes.
- **Description**: imperative ("add", not "added"), starts lowercase, no final period. Whole first line at most 72 characters.
- **Body**: mandatory, wrapped at about 72. Explain the reason and effect; do not restate the diff.
- **Refs**: mandatory. Never invent an issue number. For `revert`, list the reverted SHAs.
- **Breaking change**: `!` after the scope AND a `BREAKING CHANGE: <what to do>` footer. Never one without the other.

Write the message to a file outside the repository, validate it, then commit:
```bash
python <skill-dir>/scripts/check_commit.py /tmp/msg.txt && git commit -F /tmp/msg.txt
```
Type choice and examples: read `references/commits.md`.

## 5. Push and open a PR
Ask first. Then read `references/pull-requests.md` and use its template with every section filled.
```bash
git push -u origin HEAD
gh pr create --base <default-branch> --title "<type>(<scope>): <description>" --body-file /tmp/pr.md
```

## 6. Report
State the branch, the commits made, what was tested, and anything not pushed or left uncommitted.
