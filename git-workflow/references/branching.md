# Branching

## Names: `<type>/<description>`
| Prefix | Use for |
|---|---|
| feature/ | `feat` work |
| bugfix/ | `fix` work |
| hotfix/ | Urgent production fix |
| release/ | Preparing a release, e.g. `release/v1.2.0` |
| chore/ | Everything else: docs, refactor, ci, build, tests |

Lowercase letters, numbers, single hyphens; dots for versions. Add the ticket number when one exists: `bugfix/123-empty-volume`. Name the prefix after the work, not after the agent.

## Keeping up to date
- Branch not pushed, or pushed and used only by you: `git fetch origin && git rebase origin/<default>`.
- Shared branch: `git merge origin/<default>`. Rebasing it breaks other people's copies.
- After rebasing a pushed branch, ask, then `git push --force-with-lease`. Never plain `--force`.

## Conflicts
Read both sides and understand why each changed. Do not blindly take "ours" or "theirs" (their meaning swaps during a rebase). Run tests afterwards. If the intent is unclear, run `git rebase --abort` or `git merge --abort` and ask.

## Mistakes
- Committed on the default branch, not pushed: `git switch -c <new-branch>` keeps the commits. Ask before moving the default branch back.
- Wrong message on the last unpushed commit: `git commit --amend -F <file>`.
- Bad commit already shared: `git revert <sha>`, then rewrite the message to the required format. Do not rewrite shared history.
