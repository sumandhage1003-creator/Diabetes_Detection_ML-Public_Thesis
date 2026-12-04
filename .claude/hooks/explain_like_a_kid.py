#!/usr/bin/env python3
"""SessionStart and UserPromptSubmit hook: remind Claude to explain with a school analogy.

For these events, whatever this script prints to stdout is added to Claude's context.
Usage: explain_like_a_kid.py session   (once, at session start: full reminder)
       explain_like_a_kid.py prompt    (every user message: one-line reminder)
"""
import sys

# Marathi text must print correctly on Windows consoles too.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SESSION = """\
Explain-like-a-kid mode is ON for this project (see CLAUDE.md and docs/explain-like-a-kid.md).
The user is a beginner. In every answer:
1. Start with a short school analogy (classroom, teacher, students, timetable, homework,
   exams, principal), using the school map in docs/explain-like-a-kid.md.
2. Give the same school analogy in Marathi right after it (label it "🏫 मराठी"), using
   the Marathi column of the school map. Keep technical words in English.
3. Then explain the same thing in real technical terms, defining each new word.
4. Use short sentences. If the analogy stops fitting, say so and explain plainly.
Quick map: model = student, dataset = flashcards, training = studying, test set = final exam,
accuracy = exam score, data leakage = peeking at exam answers, CLAUDE.md = school rulebook,
grill-me = strict questioning teacher, plan = lesson plan, approval = principal's signature,
hook = hall monitor.
"""

PROMPT = (
    "Reminder: answer for a beginner. Start with a school/classroom analogy in English, "
    "then the same analogy in Marathi (see docs/explain-like-a-kid.md), then give the "
    "real technical explanation."
)


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "prompt"
    sys.stdout.write(SESSION if mode == "session" else PROMPT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
