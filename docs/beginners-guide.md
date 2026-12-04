# Beginner's guide

This guide is for someone with no programming background. It explains the tools this
project uses, how Claude and Claude Code work, and how to work safely and well.

Read it in order the first time. Later, use it as a reference: each section stands on
its own.

Contents:

1. Basic computer words
2. Python
3. Git and GitHub
4. This project
5. Anthropic and Claude
6. Claude Code: what it is and how it works
7. Project memory: CLAUDE.md and settings
8. Commands and skills
9. Hooks
10. Subagents
11. Connectors (MCP)
12. Sessions, context and when to start fresh
13. How we make changes in this project
14. Your first day, step by step
15. Good habits and common mistakes
16. Glossary

---

## 1. Basic computer words

- **File:** one document on your computer, such as `CLAUDE.md` or a photo.
- **Folder (directory):** a container for files and other folders.
- **Path:** the address of a file, such as `docs/plans/README.md`. Each `/` goes one
  folder deeper.
- **Terminal:** a window where you type commands instead of clicking. On Mac it is
  called "Terminal"; on Windows, "PowerShell" or "Terminal".
- **Command:** a line of text you type in the terminal and run with Enter, such as `cd docs`.
- **Working directory:** the folder the terminal is "in" right now. `cd folder-name`
  moves into a folder; `cd ..` moves up one level.
- **Text file vs. binary file:** text files (`.md`, `.py`, `.json`) can be read as
  plain text. Binary files (images, `.pdf`, `.pptx`) need a special program.
- **Markdown (`.md`):** plain text with simple formatting. `#` makes a heading, `-` makes
  a list item, and `**bold**` makes bold text.

---

## 2. Python

**What it is.** Python is a programming language: a way to write instructions a computer
can follow. It is the most common language for data science and machine learning.

**Python version.** Python has versions such as 3.10, 3.11 and 3.12. Code written for
one version usually works on nearby versions, but not always. This project was first run
on Python 3.9; we recommend 3.10.

**Packages.** A package (or library) is code other people wrote that you can reuse. This
project uses:

- `numpy`: works with large tables of numbers (images are tables of numbers).
- `pandas`: works with tables of data, like a spreadsheet.
- `opencv-python` (`cv2`): reads, resizes and edits images.
- `scikit-learn` (`sklearn`): classical machine learning models and scoring tools.
- `tensorflow` / `keras`: deep learning (neural networks such as CNN and ResNet).
- `matplotlib` and `seaborn`: draw charts.
- `lime`: explains which parts of an image a model looked at.

**pip.** pip is the tool that installs packages: `pip install numpy`.

**Virtual environment (`.venv`).** A separate, private set of packages for one project.
It stops projects from breaking each other when they need different versions. Always
use one. Create it once per project:

```bash
python -m venv .venv
```

Then turn it on each time you open a terminal. On Mac/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

**Jupyter notebook (`.ipynb`).** A file that mixes code, its results and notes. Code is
split into "cells" that you run one at a time. Notebooks are good for exploring, but
risky for results: if cells run out of order, the saved output may not match the code.
Before trusting a notebook, use "Restart kernel and run all cells".

**Python best practices for this project:**

- Use a virtual environment.
- Fix random seeds (`random_state=42`) so results can be repeated.
- Use file paths that work on every computer (`os.path.join`, not `"Data\\Iris\\"`).
- Read error messages from the bottom up. The last line says what went wrong.

---

## 3. Git and GitHub

**Git** records the history of a project's files. You can see every change, when it was
made, and go back to any earlier version.

**GitHub** is a website that stores Git projects online, so they are backed up and can
be shared. This project lives at
`github.com/sumandhage1003-creator/Diabetes_Detection_ML-Public_Thesis`.

Key words:

- **Repository (repo):** one project tracked by Git.
- **Commit:** a saved snapshot of the project's files, with a message saying what
  changed. Small, frequent commits are best.
- **Branch:** a separate line of work. `main` is the official version. Other branches
  (such as `claude/project-setup`) hold work in progress.
- **Push:** send your commits to GitHub. **Pull:** get new commits from GitHub.
- **Pull request (PR):** a request on GitHub to merge one branch into another, so changes
  can be reviewed first.
- **`.gitignore`:** a list of files Git must never save. Here it blocks patient images
  (`Data/`), model files, feature CSVs and secrets (`.env`).

**Git best practices:**

- Never commit passwords, keys, tokens or patient data. Once pushed, assume they are
  public forever.
- One commit = one logical change, with a clear message.
- Pull before you start work; commit before you stop.

---

## 4. This project

**Goal.** Research whether a computer can tell diabetic from non-diabetic people using
photos of their eyes.

**Data.** From JNMCH: 800 iris photos (the coloured ring of the eye) and 572 conjunctiva
photos (the clear layer over the white of the eye). Each photo has a **label**: diabetic
or non-diabetic. The photos are private and are not in the repository.

**Machine learning (ML).** Instead of writing rules by hand, you give a program many
labelled examples and it finds patterns. The program that learns is a **model**. This
project tries SVM, Random Forest, Decision Tree, KNN, Naive Bayes, Gradient Boosting, a
small CNN and ResNet50.

**Training and testing.** Data is split into a **training set** (the model learns from
it) and a **test set** (kept aside to check the model on photos it has not seen).
**Accuracy** is the share of test photos the model labels correctly.
**Cross-validation** repeats the split several times (5 or 10 "folds") and averages the
scores, so one lucky split does not mislead you.

**Other useful scores.** **Sensitivity**: of the diabetic people, how many did the model
catch? **Specificity**: of the non-diabetic people, how many did it correctly clear? For
medical work these matter more than accuracy.

**Files.** `code/` holds the notebooks. The thesis PDF holds the published numbers.
`docs/known-issues.md` lists problems found in the code.

**Main problems found** (details in `docs/known-issues.md`):

- The headline 96.78% result cannot be reproduced from any saved notebook output.
- Splits are by photo, not by person. If one person has several photos, the same person
  can appear in both training and test data, which inflates scores.
- In some notebooks the test set was used to choose the model. This is called **data
  leakage**: information from the test set leaks into training, so scores look better
  than they really are.
- The diabetic group is about 13 years older on average. The model may be learning age,
  not diabetes. This is called a **confounder**.
- Random splits have no fixed seed, so results change every run.

---

## 5. Anthropic and Claude

**Anthropic** is an AI company. It makes Claude.

**Claude** is a **large language model (LLM)**: a computer program trained on a very
large amount of text. Given some text, it predicts useful text to write next. That is
how it answers questions, writes code and explains things.

Important facts about how Claude works:

- **It reads and writes tokens.** A token is a small piece of text, about three quarters
  of a word. Limits and costs are counted in tokens.
- **It has a context window.** This is the amount of text Claude can "see" at once: your
  messages, its answers, files it read, command outputs and instructions. It is large
  (around 200,000 tokens for most models) but limited.
- **It has no memory between sessions.** A new session starts empty. Anything it must
  know every time has to be written in a file it reads, such as `CLAUDE.md`.
- **It can be wrong.** It can state wrong things confidently. This is called
  **hallucination**. Check important facts, and run code to see if it works.
- **Text it reads is not automatically trusted.** A file or web page can contain text
  that tries to give Claude instructions. This is called **prompt injection**. Claude
  should treat such text as data.

**Ways to use Claude:**

- **claude.ai** (website and apps): chat with Claude.
- **Claude Code**: Claude working inside your project folder (see next section).
- **The Claude API**: programs call Claude directly. This needs an **API key** (a secret
  password for programs) and is paid per token. You do not need it to use Claude Code
  with a Claude subscription.

---

## 6. Claude Code: what it is and how it works

**What it is.** Claude Code is a program that lets Claude work directly in your project.
It can read files, search code, run commands, edit files and use Git. You can use it in a
terminal (type `claude`), in the Claude desktop app, in VS Code or JetBrains, or on the
web at claude.ai/code. Install and setup: https://code.claude.com/docs

**How it works: the agent loop.** When you send a message:

1. Claude reads your message plus everything already in the session.
2. It decides what to do next. Often that means using a **tool**.
3. Claude Code runs the tool and gives Claude the result.
4. Claude looks at the result and decides the next step.
5. This repeats until the task is done, then Claude answers you.

An **agent** is an AI that works in this loop: it chooses actions, sees results, and
keeps going. A plain chatbot only answers.

**Tools Claude Code uses:**

- **Read:** open a file.
- **Grep / Glob:** search inside files / find files by name.
- **Edit / Write:** change a file / create or replace a file.
- **Bash:** run a terminal command (for example `git status` or `python script.py`).
- **Web fetch / search:** read a web page / search the web.
- **Agent:** start a subagent (see section 10).

**Permissions.** Claude Code asks before risky actions. You can answer "yes", "yes, and
don't ask again for this", or "no". Rules about what is allowed live in settings
(section 7).

**Modes.** Press **Shift+Tab** to switch:

- **Normal:** Claude asks before edits and most commands.
- **Accept edits:** Claude edits files without asking each time.
- **Plan mode:** Claude may read and think, but not change anything. It ends by showing
  a plan for you to accept. This project starts every session in plan mode.

**Keys:** **Esc** stops Claude mid-answer. **Esc twice** lets you go back to an earlier
message. **@** followed by a file name points Claude at that file.

---

## 7. Project memory: CLAUDE.md and settings

**`CLAUDE.md`** is a file Claude Code reads automatically at the start of every session.
It is how a project "remembers" things: what the project is, where things are, the rules.
Keep it short and accurate, because it uses context in every session.

- `CLAUDE.md` in the project folder: shared with everyone on the project.
- `~/.claude/CLAUDE.md` in your home folder: your personal rules for all projects.
- `/memory` opens these files; `/init` writes a first `CLAUDE.md` for a new project.

**`.claude/settings.json`** holds project settings, saved in Git and shared:

- `permissions.allow`: commands Claude may run without asking.
- `permissions.ask`: commands that always need your yes (here: commit, push, install).
- `permissions.deny`: things Claude may never do (here: add `Data/`, force-push, read `.env`).
- `defaultMode`: the mode a session starts in (here: plan mode).
- `hooks`: scripts that run automatically (section 9).

**`.claude/settings.local.json`** holds your personal settings for this project. It is
ignored by Git.

---

## 8. Commands and skills

**Slash commands** are typed at the start of a message:

| Command | What it does |
|---|---|
| `/help` | Lists commands |
| `/clear` | Starts a fresh, empty session |
| `/compact` | Shrinks the session by replacing old messages with a summary |
| `/context` | Shows how full the context window is |
| `/resume` | Reopens an earlier session |
| `/model` | Chooses which Claude model to use |
| `/memory` | Opens the CLAUDE.md files |
| `/init` | Writes a first CLAUDE.md for a project |
| `/hooks` | Shows and edits hooks |
| `/agents` | Shows and creates subagents |

**Skills.** A skill is a folder with a `SKILL.md` file of instructions for one kind of
task. Claude loads a skill when it is relevant, or when you type `/skill-name`. Project
skills live in `.claude/skills/`. This project has:

- **`grill-me` / `grilling`:** Claude asks you questions in rounds, each with a
  recommended answer, until every decision about a change is clear. Copied from
  github.com/mattpocock/skills (MIT license).
- **`plan-change`:** Claude writes a plan in `docs/plans/` and waits for your approval.

---

## 9. Hooks

**What a hook is.** A hook is a small script that Claude Code runs automatically at a
certain moment. It runs every time, whether or not Claude remembers to. Use a hook when
something must always happen; use `CLAUDE.md` when something is guidance.

Hooks are set in `.claude/settings.json` under `"hooks"`, or with `/hooks`. A hook gets
details of the event as JSON (a structured text format), and replies through its output
and its **exit code** (the number a program returns when it ends: `0` means OK, `2`
means "block").

**Hook events and when to use them:**

| Event | When it runs | Typical use |
|---|---|---|
| `SessionStart` | A session starts or resumes | Add context: project state, reminders |
| `UserPromptSubmit` | You send a message, before Claude sees it | Add a reminder; block messages containing secrets |
| `PreToolUse` | Before Claude uses a tool | Block unsafe actions (exit code 2), e.g. editing code without a plan |
| `PostToolUse` | After a tool succeeds | Check or tidy the result, e.g. run a formatter or tests after an edit |
| `Notification` | Claude needs your attention | Send a desktop or phone alert |
| `Stop` | Claude finishes its answer | Check work is done, e.g. "uncommitted changes, please commit" |
| `SubagentStop` | A subagent finishes | Check the subagent's result |
| `PreCompact` | Before the session is compacted | Save notes before old messages are summarised |
| `SessionEnd` | The session ends | Clean up, write a log |

A **matcher** limits a tool hook to certain tools. For example, `"Edit|Write"` runs only
for edits.

**PreToolUse vs PostToolUse.** PreToolUse runs *before* the action and can stop it. Use it
for rules ("never do X"). PostToolUse runs *after* the action and cannot undo it. Use it
for checks and clean-up ("after editing, run the tests").

**Hooks in this project:**

- `require_approved_plan.py` (**PreToolUse** on Edit/Write/NotebookEdit): blocks changes
  to code and notebooks until a plan in `docs/plans/` says `Status: approved`.
- `teammate.py` (**SessionStart** and **UserPromptSubmit**): reminds Claude you are a
  beginner, shows the project state at the start, and warns when the session gets too
  long.

**Hook best practices:**

- Keep hooks fast and simple. They run very often.
- If a hook breaks, it should let work continue, not lock you out.
- Hooks run commands with your computer's permissions. Only use hooks you have read
  and trust.
- A hook only checks what it can see. For example, the plan hook does not see edits made
  by terminal commands. The rule in `CLAUDE.md` covers those.

---

## 10. Subagents

**What a subagent is.** A helper Claude that the main Claude starts for one job. It has
its **own, empty context window**. It works alone, then returns only a short report. The
long file contents and search results it read stay out of your main session.

**When to use one:**

- Searching through many files ("where is the image resizing done?").
- Reviewing code or a plan with fresh eyes.
- Research that reads a lot but needs only a short answer.
- Several independent jobs that can run at the same time.

**When not to:** small tasks you can do in one or two steps. Each subagent starts from
zero, so it costs extra time and tokens to get up to speed.

**Types.** Claude Code has built-in subagents, such as **Explore** (searches code without
changing it), **Plan** (designs an approach) and **general-purpose**. You can create your
own with `/agents`. They are saved as files in `.claude/agents/`.

You can simply ask: "Use a subagent to find every place the test split is made."

---

## 11. Connectors (MCP)

**MCP (Model Context Protocol)** is a standard way to connect Claude to outside tools and
data, such as GitHub, Gmail, Google Drive or a database. Each connection is an **MCP
server**. Once connected, Claude can use it like any other tool. Only connect services
you trust, and give the smallest access needed.

---

## 12. Sessions, context and when to start fresh

**Why long sessions get worse.** Everything in a session (messages, files read, command
output) fills the context window. When it is very full:

- Claude becomes slower.
- It forgets or mixes up details from earlier in the session.
- Claude Code may **auto-compact**: it replaces old messages with a summary, and details
  are lost.

**Start a new session when:**

- you finished a task or a plan,
- you are switching to a different task,
- `/context` shows the window is more than about half full,
- the `teammate.py` hook warns about the size (at about 100,000 and 150,000 tokens),
- Claude starts repeating itself, forgetting decisions or making odd mistakes.

**How to restart cleanly (at about 50–60% context):**

1. Ask Claude to save the work: finish the plan's `Outcome`, then commit.
2. Type `/handoff`. Claude writes a summary for the next session. Add what the next
   session is for, e.g. `/handoff fix the random seeds in the iris notebook`.
3. Copy the handoff. Start a new session in this project (`/clear`, or a new conversation).
4. Paste the handoff. `CLAUDE.md` and the plans in `docs/plans/` carry the rest.

`/compact` is a middle option: you keep working in the same session, with old messages
replaced by a summary. `claude --continue` or `/resume` reopens an earlier session.

**One task per session** is the simplest rule that avoids most problems.

---

## 13. How we make changes in this project

Every change to code, notebooks, dependencies or results follows five steps. Changes
only to documentation (`docs/`, `README.md`, `CLAUDE.md`) skip steps 1–3.

1. **Grill.** Type `/grill-me` and describe the change. Claude asks questions in rounds.
   Answer them, push back, or say "I don't know".
2. **Plan.** Claude writes `docs/plans/NNNN-name.md`: goal, steps, how results will be
   measured, how to check it worked.
3. **Approve.** You read the plan and reply "approved" (or ask for changes). Until then,
   the plan hook blocks code changes.
4. **Implement.** Claude makes exactly the approved changes.
5. **Verify and record.** Claude runs the checks, writes the real results in the plan's
   `Outcome`, and marks it `done`.

Plans stay in the repository, so anyone can later see why each change was made.

---

## 14. Your first day, step by step

1. **Install Claude Code** and log in: https://code.claude.com/docs
2. **Install Git and Python 3.10.**
3. **Download the project:**

   ```bash
   git clone https://github.com/sumandhage1003-creator/Diabetes_Detection_ML-Public_Thesis.git
   ```

4. **Go into the folder:**

   ```bash
   cd Diabetes_Detection_ML-Public_Thesis
   ```

5. **Create and turn on a virtual environment** (section 2).
6. **Put the dataset** in a `Data/` folder next to `code/`, with `Conjuctiva/`,
   `Iris - Small/` and `IrisCrop/`, each holding `diabetic/` and `non_diabetic/`. Never
   commit it.
7. **Start Claude Code:**

   ```bash
   claude
   ```

   When asked whether you trust the folder, say yes, so the project's hooks can run.
   Python must be installed for the hooks to work.
8. **Ask questions first.** For example: "Explain what the iris notebook does, step by step."
9. **When ready to change something,** type `/grill-me` and follow section 13.
10. **When the task is done,** commit, then `/clear` before the next task.

---

## 15. Good habits and common mistakes

Good habits:

- One task per session. Start fresh after each task.
- Use plan mode for anything bigger than a small fix.
- Read Claude's plan before approving it. Ask "why?" about anything unclear.
- Run the code yourself. Don't trust that it works until you see it work.
- Commit small, working steps with clear messages.
- Keep secrets in `.env` (ignored by Git), never in code or chat.
- Ask Claude to explain any error message in plain English.

Common mistakes:

- Very long sessions that mix many tasks.
- Saying "approved" without reading the plan.
- Running notebook cells out of order and trusting the saved output.
- Committing data, keys or large model files.
- Changing reported numbers without recording how they were produced.

---

## 16. Glossary

| Word | Meaning |
|---|---|
| Agent | An AI that works in a loop: chooses actions, uses tools, sees results, continues |
| API key | A secret password that lets a program use a paid service |
| Branch | A separate line of work in Git; `main` is the official one |
| CLAUDE.md | Instructions Claude Code reads at the start of every session |
| Commit | A saved snapshot of the project's files |
| Compaction | Replacing old messages with a summary to free up context |
| Confounder | Something linked to both input and label that can fake a pattern (here: age) |
| Context window | The amount of text Claude can see at once |
| Cross-validation | Repeating train/test splits and averaging the scores |
| Data leakage | Test information getting into training, which makes scores look too good |
| Hallucination | Claude stating something wrong as if it were true |
| Hook | A script Claude Code runs automatically at a set moment |
| LLM | Large language model: AI trained on text to predict useful text |
| MCP | A standard way to connect Claude to outside tools and data |
| Model (ML) | A program that learns patterns from labelled examples |
| Plan mode | A mode where Claude can read and plan but not change anything |
| Prompt injection | Text in a file or web page that tries to give Claude orders |
| Push / pull | Send commits to GitHub / get commits from GitHub |
| Random seed | A number that makes "random" steps repeat the same way every time |
| Sensitivity / specificity | Share of diabetic people caught / non-diabetic people correctly cleared |
| Session | One conversation with Claude Code |
| Skill | A saved set of instructions for one kind of task |
| Subagent | A helper Claude with its own context, started for one job |
| Test set | Data kept aside to check a model on examples it has not seen |
| Token | A small piece of text, about three quarters of a word |
| Virtual environment | A private set of Python packages for one project |
