# Plans

Every change to code, notebooks, dependencies or experiments gets a plan here before it is
implemented. See "How to make a change" in `CLAUDE.md`.

- Name: `NNNN-short-slug.md`, numbered in order (`0001-...`, `0002-...`).
- Start from `TEMPLATE.md`.
- Status moves `draft` → `approved` (by the user only) → `done` (or `abandoned`).
- At most one plan is `approved` at a time. While none is, the hook in
  `.claude/hooks/require_approved_plan.py` blocks Claude's edits to code and notebooks.

Plans are the project's decision log: keep them, including the `Outcome` section, so the
thesis numbers can be traced to the run that produced them.
