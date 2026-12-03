#!/usr/bin/env python3
"""PreToolUse hook: block edits to code, notebooks and dependencies unless a plan in
docs/plans/ has `Status: approved`.

Claude Code passes the tool call as JSON on stdin. Exit code 2 blocks the call and
shows stderr to Claude. Any other failure exits 0 so a broken hook never locks you out.
"""
import json
import os
import re
import sys

# Paths Claude may always edit (relative to the project root, forward slashes).
ALWAYS_ALLOWED_PREFIXES = ("docs/", ".claude/")
ALWAYS_ALLOWED_FILES = {"CLAUDE.md", "README.md", ".gitignore"}

STATUS_RE = re.compile(r"^Status:\s*approved\s*$", re.IGNORECASE | re.MULTILINE)


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0

    tool_input = event.get("tool_input") or {}
    target = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not target:
        return 0

    root = os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or os.getcwd()
    root = os.path.realpath(root)
    path = os.path.realpath(os.path.join(root, target))
    rel = os.path.relpath(path, root).replace(os.sep, "/")

    # Outside the project (scratch files etc.): not our business.
    if rel.startswith("../") or rel == "..":
        return 0
    if rel in ALWAYS_ALLOWED_FILES or rel.startswith(ALWAYS_ALLOWED_PREFIXES):
        return 0

    plans_dir = os.path.join(root, "docs", "plans")
    approved = []
    if os.path.isdir(plans_dir):
        for name in sorted(os.listdir(plans_dir)):
            if not name.endswith(".md") or name in ("README.md", "TEMPLATE.md"):
                continue
            try:
                with open(os.path.join(plans_dir, name), encoding="utf-8") as fh:
                    if STATUS_RE.search(fh.read()):
                        approved.append(name)
            except OSError:
                continue

    if approved:
        return 0

    sys.stderr.write(
        f"Blocked edit to {rel}: no approved plan in docs/plans/.\n"
        "Follow 'How to make a change' in CLAUDE.md: run the `grilling` skill on the "
        "change, then the `plan-change` skill, and wait for the user to approve the plan "
        "(Status: approved) before editing code or notebooks.\n"
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
