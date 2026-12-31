#!/usr/bin/env python3
"""Validate a commit message. Usage: check_commit.py <message-file>"""
import re
import sys

HEADER = re.compile(
    r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)"
    r"\(([a-z0-9][a-z0-9._/-]*)\)(!)?: (\S.*)$")


def check(message):
    lines = []
    for line in message.splitlines():
        if line.startswith("# ------------------------ >8"):
            break
        if not line.startswith("# "):
            lines.append(line.rstrip())
    text = "\n".join(lines).strip()
    lines = text.split("\n")
    if lines[0].startswith("Merge "):
        return []
    errors = []
    match = HEADER.match(lines[0])
    if not match:
        errors.append("header must be '<type>(<scope>): <description>'")
    else:
        desc = match.group(4)
        if desc[0].isupper():
            errors.append("description must start lowercase")
        if desc.endswith("."):
            errors.append("description must not end with a period")
    if len(lines[0]) > 72:
        errors.append("header is longer than 72 characters")
    if len(lines) > 1 and lines[1]:
        errors.append("second line must be blank")
    footer = re.compile(r"^(BREAKING[ -]CHANGE|[A-Za-z][A-Za-z-]*): ")
    body = []
    for line in lines[2:]:
        if footer.match(line):
            break
        body.append(line)
    if not "".join(body).strip():
        errors.append("body is missing")
    if not re.search(r"^Refs: (none|#\d+|[0-9a-f]{7,40})(, (#\d+|[0-9a-f]{7,40}))*$", text, re.M):
        errors.append("footer 'Refs: #123' or 'Refs: none' is missing or invalid")
    has_footer = bool(re.search(r"^BREAKING[ -]CHANGE: \S", text, re.M))
    if match and bool(match.group(3)) != has_footer:
        errors.append("breaking changes need both '!' and a 'BREAKING CHANGE:' footer")
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        problems = check(f.read())
    for problem in problems:
        print(f"commit message: {problem}", file=sys.stderr)
    sys.exit(1 if problems else 0)
