# Commits

## Choosing the type
| Type | Use for | Not for |
|---|---|---|
| feat | New behaviour a user or caller can use | Internal restructuring |
| fix | Correcting wrong behaviour | Typos in docs (`docs`) |
| docs | Documentation only | |
| style | Formatting only, no logic change | CSS changes that alter the look (`feat`/`fix`) |
| refactor | Restructuring, same behaviour | Bug fixes |
| perf | Faster or lighter, same behaviour | |
| test | Adding or correcting tests only | Tests shipped with a feature or fix |
| build | Build system, packaging, dependencies | |
| ci | CI pipelines and their config | |
| chore | Maintenance that fits nothing above | A catch-all for unclear work |
| revert | Undoing earlier commits | |

## Examples
```
feat(auth): add token refresh endpoint

Sessions expired during long uploads and users lost their work. Clients
can now renew a token without logging in again.

Refs: #42
```
```
fix(loader): skip empty volumes during preprocessing

An empty volume caused a division by zero in intensity normalisation and
stopped the whole run. Such volumes are now logged and skipped.

Refs: none
```
```
refactor(api)!: rename user_id field to account_id

The field identifies an account, and the old name caused wrong joins.

BREAKING CHANGE: clients must send account_id instead of user_id.
Refs: #57
```
```
revert(cache): restore synchronous writes

Asynchronous writes lost entries on shutdown.

Refs: 676104e
```

## Bad messages
- `fix bug`: no scope, no reason.
- `feat(api): Added login.`: past tense, capital, period.
- `chore(repo): update stuff`: says nothing.

## Splitting one file into two commits
`git add -p` is interactive. Without a terminal, save `git diff <file>` to a patch, keep only the hunks for this commit, and run `git apply --cached <patch>`.

## Optional enforcement as a hook
Copy `scripts/check_commit.py` to `.git/hooks/commit-msg` and `chmod +x` it. Ask before installing it.
