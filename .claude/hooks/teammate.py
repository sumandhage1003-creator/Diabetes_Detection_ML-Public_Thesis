#!/usr/bin/env python3
"""Teammate hook for a beginner developer.

  teammate.py session   SessionStart: remind Claude how to work with the user, and show
                        the project's current state (branch, uncommitted files, open plans).
  teammate.py prompt    UserPromptSubmit: short reminder, plus a warning when the session's
                        context is getting large, so Claude tells the user to start fresh.

For these two events, whatever this script prints is added to Claude's context.
Any error exits 0 silently, so a broken hook never blocks the user.
"""
import json
import os
import re
import subprocess
import sys

# Context size (tokens) at which Claude should suggest a fresh session.
WARN_TOKENS = 100_000
STRONG_TOKENS = 150_000

SESSION_TEXT = """\
Teammate mode (see CLAUDE.md, "Working with the user"):
- The user is a complete beginner (no programming background). Be a patient teammate.
- Plain, simple English. No analogies. Define every technical word the first time.
- Say what you are about to do and why, before doing it. After, say what changed.
- End each answer with the next small step she can take.
- Teach Claude Code habits as they come up: /clear, /context, plan mode, Esc.
- Tell her to start a new session (/clear) when a task is finished or the session is long.
"""

PROMPT_TEXT = (
    "Reminder: teammate mode. Plain simple English, no analogies, define new words, "
    "end with the next small step."
)


def run(cmd, cwd):
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                              timeout=5).stdout.strip()
    except Exception:
        return ""


def project_state(root):
    lines = []
    branch = run(["git", "branch", "--show-current"], root)
    if branch:
        lines.append(f"Git branch: {branch}")
    changed = run(["git", "status", "--short"], root).splitlines()
    if changed:
        lines.append(f"Uncommitted files: {len(changed)} (mention this to the user)")
    plans_dir = os.path.join(root, "docs", "plans")
    open_plans = []
    if os.path.isdir(plans_dir):
        for name in sorted(os.listdir(plans_dir)):
            if name in ("README.md", "TEMPLATE.md") or not name.endswith(".md"):
                continue
            try:
                text = open(os.path.join(plans_dir, name), encoding="utf-8").read()
            except OSError:
                continue
            m = re.search(r"^Status:\s*(\w+)", text, re.MULTILINE)
            status = m.group(1).lower() if m else "unknown"
            if status in ("draft", "approved"):
                open_plans.append(f"{name} ({status})")
    lines.append("Open plans: " + (", ".join(open_plans) if open_plans else "none"))
    return "\n".join(lines)


def context_tokens(transcript_path):
    """Tokens used by the latest model call, read from the session transcript."""
    if not transcript_path or not os.path.isfile(transcript_path):
        return None
    last = None
    try:
        with open(transcript_path, encoding="utf-8") as fh:
            for line in fh:
                if '"usage"' not in line:
                    continue
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                msg = entry.get("message")
                if entry.get("type") == "assistant" and isinstance(msg, dict):
                    usage = msg.get("usage")
                    if isinstance(usage, dict):
                        last = usage
    except OSError:
        return None
    if not last:
        return None
    return sum(int(last.get(k) or 0) for k in
               ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "prompt"
    try:
        event = json.load(sys.stdin)
    except Exception:
        event = {}
    root = os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or os.getcwd()

    out = []
    if mode == "session":
        out.append(SESSION_TEXT)
        out.append(project_state(root))
        out.append("Start by greeting the user, summarising the state above in two or "
                   "three plain sentences, and suggesting one next step.")
    else:
        out.append(PROMPT_TEXT)
        tokens = context_tokens(event.get("transcript_path"))
        if tokens and tokens >= STRONG_TOKENS:
            out.append(
                f"Context is about {tokens:,} tokens: too long. Answers get slower and "
                "worse. Before anything else, tell the user plainly: save or commit the "
                "work, then type /clear (or open a new session) and continue there. Offer "
                "a short summary she can paste into the new session.")
        elif tokens and tokens >= WARN_TOKENS:
            out.append(
                f"Context is about {tokens:,} tokens. At the end of this answer, suggest "
                "starting a new session (/clear) once the current task is finished.")
    sys.stdout.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
