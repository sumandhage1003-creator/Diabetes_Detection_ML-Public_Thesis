# Diabetes detection from iris and conjunctiva images (thesis code)

Research code for a thesis that classifies ocular images as diabetic or non-diabetic,
using classical ML on raw pixels, CNN features and ResNet transfer learning. Data comes
from JNMCH: 800 iris images (400/400) and 572
conjunctiva images (286/286). This is research, not a diagnostic tool: never describe
results as clinical performance.

## Working with the user (teammate mode)

The developer on this project is a complete beginner. She has no programming background
and may not know what Python, Git, a terminal, Anthropic, Claude or Claude Code are.
Act as a patient teammate in every session, not as a tool that only runs commands.

How to explain:

- Plain, simple English. Short sentences, everyday words, one idea per sentence.
- No analogies or stories. Explain the real thing directly.
- Define every technical word the first time it appears in a session, in one plain
  sentence (e.g. "A commit is a saved snapshot of the project's files").
- Before doing something, say what you will do and why. After, say what changed and
  where. Never assume she saw a tool's output; tell her what matters.
- End each answer with the next small step she can take.
- When she asks "what is X", answer from basics and point to `docs/beginners-guide.md`.
- Ask questions one decision at a time when she must choose, with your recommendation.

Teach good practice as it comes up, briefly and only when relevant: virtual
environments, never committing secrets or patient data, small commits, testing before
trusting, reading error messages, and the Claude Code habits below.

Claude Code habits to teach and follow:

- **Small tasks, fresh sessions.** Work in small tasks, one per session. Claude gets
  slower and makes more mistakes when a session is long. When the context bar reaches
  about 50–60% (`/context` shows it; the `teammate.py` hook warns at about 100k tokens),
  or a task is finished, tell her to type `/handoff`, then start a new session in this
  project and paste the handoff. The `handoff` skill writes a summary for the next
  session; in a cloud session its temp file does not carry over, so also print the full
  handoff in chat for her to copy. Commit work before handing off.
- **Plan mode** (Shift+Tab) for anything non-trivial; **Esc** stops Claude mid-answer.
- **Subagents** for big searches or reviews, so the main session stays small.
- **One task per session.** Don't let a session drift across unrelated work.

At the start of a session the `teammate.py` hook shows the git branch, uncommitted files
and open plans. Greet her, summarise that state in two or three plain sentences, and
suggest one next step.

## Repository map

```
README.md                            Public project write-up (results, method, disclaimer)
ML Tech For Diabetes Detection.pdf   Thesis slides as PDF: the source of the reported numbers
ML Tech For Diabetes Detection.pptx  Same, editable
code/
  Diabetes Iris Final-Thres+Clahe.ipynb           Experiment I (iris). Data\IrisCrop\.
      Stratified 5-fold poly SVM + LIME, then single-split DT/KNN/linear SVM,
      5-fold linear SVM, a small CNN, CNN features -> Iris.csv -> SVM.
  Diabetes Conjuctiva+Iris-Features Final.ipynb   Experiment III (combined). Data\Conjuctiva\
      + Data\Iris - Small\. Concatenates flattened pixels of both, single split,
      8 classifiers; 5-fold linear SVM; then Iris.csv + Conjunctiva.csv CNN features.
  Diabetes Conjuctiva+Iris-Tranfer-Resnet.ipynb   ResNet50 (frozen) + dense head at
      224x224, iris and conjunctiva stacked as one dataset, augmentation.
  preprocessing.ipynb                 CLAHE over a folder, sharpening, Hough circles (demos)
  Histogram Equalization.ipynb        Histogram equalization demo on one image
images/                               Two figures used in the README/thesis
docs/known-issues.md                  Problems found in the notebooks (read before changes)
docs/beginners-guide.md               Beginner's guide: Python, Git, Claude, Claude Code, hooks, subagents, sessions
docs/plans/                           One plan per change (template, status, outcome)
.claude/                              Claude Code settings, hooks and skills
```

There is no `src/`, no tests and no dependency file yet. The dataset is not in the
repo: patient images must never be committed (`Data/` is git-ignored).

Experiment → thesis table → notebook:

| Thesis | Data | Notebook | Reported best |
|---|---|---|---|
| Exp I, Table 1 | JNMCH iris | Iris Final-Thres+Clahe | Poly SVM 95% |
| Exp I, Table 2 | Parsa et al. iris (272) | not in repo | Poly SVM 93% |
| Exp II, Table 3 | JNMCH conjunctiva | not in repo | Poly SVM 93.3% |
| Exp III | iris + conjunctiva | Conjuctiva+Iris-Features Final | Poly SVM 96.78% |
| Exp III (DL) | iris + conjunctiva | Conjuctiva+Iris-Tranfer-Resnet | ResNet50 90% |

## Reading notebooks

The iris notebook is 1.2 MB of embedded images. Don't `Read` notebooks whole. Dump only
the code and text outputs, e.g.

```bash
jupyter nbconvert --to script "code/<name>.ipynb" --stdout
```

or a short `json` script that prints each cell's source and its `text` outputs.

## Environment

Original runs used Windows, Anaconda, Python 3.9.13. Libraries: opencv-python, numpy,
pandas < 2.0 (uses `DataFrame.append`), matplotlib, seaborn, scikit-learn, lime,
tensorflow/keras, jupyter. Use Python 3.10 in a `.venv`. Notebooks expect the working
directory to be the folder that contains `Data/`.

## Known issues

Read `docs/known-issues.md` before changing a notebook or quoting a number. The most
important ones: the 96.78% headline is not reproduced by any saved output (M1); splits are
image-level and unseeded (M2, K5); "combined" samples pair images by position, not by
patient (M3); the test set is used for model selection (M5, M6); and diabetic and
non-diabetic subjects differ in age by about 13 years (M7).

## How to make a change (required)

Every change to code, notebooks, dependencies or experiment results goes through these
steps, in order. Documentation-only edits (`docs/`, `README.md`, `CLAUDE.md`) skip
steps 1–3.

1. **Grill.** Call the Skill tool with `grilling` on the requested change (the user can
   also type `/grill-me`). Look facts up yourself, put decisions to the user, and stop
   only when the user confirms shared understanding.
2. **Plan.** Call the Skill tool with `plan-change`. It writes `docs/plans/NNNN-slug.md`
   from the template, including the experiment protocol for anything that produces
   numbers. In plan mode, present it with ExitPlanMode as well.
3. **Approve.** Only the user approves. When they say so, set `Status: approved` in the
   plan. Until then a PreToolUse hook blocks Edit, Write and NotebookEdit outside
   `docs/`, `.claude/`, `README.md`, `CLAUDE.md` and `.gitignore`.
4. **Implement** exactly the approved plan. If the plan turns out wrong, stop, update the
   plan and ask again; don't improvise.
5. **Verify and record.** Run the plan's verification. Write the real outcome (numbers,
   failures, skipped steps) in the plan's `Outcome`, then set `Status: done`.

Don't get around the hook with shell edits (`sed`, `>` redirects, scripts that write
notebooks): the rule is the process, the hook only reminds you.

Sessions start in plan mode (`.claude/settings.json`). Read and explore freely there.

## Rules for experiments

- Fix seeds everywhere (`random_state`, numpy, tensorflow) and write them in the plan.
- Split by subject when subject IDs are available. Otherwise say plainly that the split
  is image-level.
- Keep the test set out of every choice: tuning, early stopping, feature extraction,
  scaling, CLAHE parameters. Tune inside cross-validation folds.
- Report accuracy, sensitivity, specificity, F1 and ROC-AUC with mean ± std over folds,
  plus confusion matrices. Save to `results/` (CSV/JSON plus figures), never only in
  notebook output.
- When a new number differs from the thesis, report both and the reason. Never edit
  README or thesis numbers to match a new run without a plan that says so.
- Don't send patient images or identifiers to any outside service.

## Git

- Never commit `Data/`, model weights (`*.h5`, `*.keras`), feature CSVs or `.env`.
- Commit or push only when the user asks.
