---
name: plan-change
description: Write the implementation plan for a change to this project (code, notebooks, dependencies, experiments) and get the user's approval before any edit. Use after a grilling session, or whenever a change is requested and no approved plan exists in docs/plans/.
---

You are writing a plan, not code. Do not edit anything outside `docs/plans/` until the
user approves the plan. A PreToolUse hook blocks edits to code and notebooks while no
plan has `Status: approved`.

## 1. Make sure the change has been grilled

If this conversation has not already run the `grilling` skill on this change, call the
Skill tool with "grilling" first and finish the session (frontier empty, user confirms
shared understanding). Trivial changes still get a short grilling round: the user may
answer it in one line.

## 2. Gather facts yourself

Read the notebooks and files the change touches. Re-read `docs/known-issues.md` and say
which known issues the change touches, fixes or could make worse. Never ask the user for
a fact you can look up.

## 3. Write the plan

Copy `docs/plans/TEMPLATE.md` to `docs/plans/NNNN-short-slug.md`, where NNNN is the next
free four-digit number. Fill in every section. Keep `Status: draft`.

For anything that produces or changes a reported number, the plan must name:

- the dataset(s) and exact folder paths used,
- the split method (subject-level or image-level, stratified or not, k, seed),
- the metrics (at least accuracy, sensitivity, specificity, F1, ROC-AUC where the model
  gives scores, plus the confusion matrix),
- where results are written (`results/...`) and how they are compared with the thesis
  numbers.

## 4. Get approval

Show the user the plan (summarise it and give the path). Ask them to approve, change or
reject it. Only after they explicitly approve:

- set `Status: approved` and fill `Approved:` with the date and "by user in chat",
- then enter implementation.

If the user asks for changes, edit the plan and ask again. Never mark a plan approved on
your own judgement.

## 5. After implementing

Run the verification steps listed in the plan and record what actually happened under
`## Outcome` (numbers, failures, anything skipped). Then set `Status: done`. A new change
needs a new plan.

Only one plan should be `approved` at a time. If an approved plan is abandoned, set it to
`Status: abandoned` with a one-line reason.
