# Pull requests

Before opening: rebase or merge the latest default branch, run tests, read `git diff origin/<default>...HEAD`. Keep one self-contained change; split large ones.

**Title** follows the commit header format, `!` included. Use `--draft` when work is unfinished.

If the repository has a PR template, use it. Otherwise use this one. Every section is mandatory; write "None" with a reason when it does not apply.

```markdown
## Summary
What this PR changes, in two or three sentences.

## Why
The problem or need.

## Changes
- One bullet per meaningful change

## Testing
Commands run and their results, or "Not run" and why.

## Breaking changes
What breaks and how to migrate, or "None" and why.

## Risks and review notes
Where to look closely, side effects, how to roll back.

## Screenshots
Before/after for visual changes, or "None, no visual change".

## Related issues
Closes #123, or "None".
```
`Closes #123` only closes the issue when the PR targets the default branch.

## Review
Fix feedback in new commits (same format) so reviewers can see what changed. Reply to each comment. Do not resolve a reviewer's thread without addressing it.

## Merging (only when asked)
Require passing checks and required approvals; never bypass branch protection.
- **Squash** (default): one logical change with fixup commits. The squash message must follow the full commit format, pass the check, and keep any breaking-change footer.
- **Merge commit**: the individual commits are meaningful, or the branch lives on.

After merging, ask before deleting the branch.
