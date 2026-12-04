# Beginner's guide: the project, Claude, and how to use them together

Each part starts with a **school story** 🏫, then gives the **real technical terms** 🔧.
The school words always mean the same thing (see `docs/explain-like-a-kid.md`).

---

## 1. What is this project?

🏫 **School story.** Imagine a school that wants to teach a student a special skill:
looking at a photo of someone's eye and guessing whether that person has diabetes. The
school has a big box of **flashcards**. Each card has an eye photo on the front and the
answer ("diabetic" or "not diabetic") on the back. The student **studies** most of the
cards, then sits a **final exam** with cards they have never seen. The **exam score** tells
us how well the student learned.

The school tried many different students (some quick learners, some careful ones) and
wrote down their scores in a **report card** (the thesis).

🔧 **Technical terms.**

- **Machine learning (ML):** teaching a computer program to find patterns from examples
  instead of writing the rules by hand.
- **Dataset:** the collection of examples. Here: 800 iris images and 572 conjunctiva
  images from JNMCH, each labelled diabetic or non-diabetic.
  - **Iris:** the coloured ring of the eye. **Conjunctiva:** the thin clear layer over
    the white of the eye.
- **Label:** the correct answer attached to each example.
- **Model:** the program that learns. This project tries SVM (Support Vector Machine),
  Random Forest, Decision Tree, KNN, Naive Bayes, Gradient Boosting, a small CNN
  (Convolutional Neural Network) and ResNet50 (a big pre-trained image network).
- **Training:** the model learns from the training set (studying).
- **Test set:** examples kept aside to check the model (the final exam).
- **Accuracy:** the percentage of test examples the model got right (exam score).
- **Preprocessing:** cleaning images before learning: resizing to 150×150 pixels,
  cropping the eye region (Otsu thresholding, contours, masks), boosting contrast (CLAHE).
- **Jupyter notebook (`.ipynb`):** a file that mixes code, results and notes. Each
  notebook in `code/` is one **classroom** where one experiment's lesson happens.

### Where things are

| Folder / file | School story | What it really is |
|---|---|---|
| `code/*.ipynb` | Classrooms | The experiments (iris, combined, ResNet, preprocessing demos) |
| `ML Tech For Diabetes Detection.pdf` | Published report card | Thesis slides with the reported numbers |
| `README.md` | The school brochure | The public description on GitHub |
| `images/` | Posters on the wall | Figures used in the README/thesis |
| `Data/` (not in the repo) | Locked cabinet of student photos | The patient images; private, never uploaded |

### Problems the "inspector" found

🏫 When an inspector checked the classrooms, they found some exams may have been unfair:

| Problem | School story | Technical term |
|---|---|---|
| 96.78% can't be re-checked | The exam paper for the best score was lost | No saved output reproduces the headline number (M1) |
| Same person in study pile and exam | The student recognises the child's face, not the illness | Image-level split instead of subject-level split (M2) |
| Test set used to pick the best version | The student was allowed to see the exam while practising | Data leakage / model selection on the test set (M5, M6) |
| Diabetic group is older | Student may learn "older = sick" | Confounding variable: age (M7) |
| "Combined" photos from different people | Stapling two different children's photos together | Pairing by position, not by patient ID (M3) |
| Shuffles not fixed | Each time you shuffle the cards, the exam changes | No random seed: results not reproducible (K5) |

The full list is in `docs/known-issues.md`. These matter because a fair exam gives a
score you can trust.

---

## 2. What is Claude, and what is Claude Code?

🏫 **School story.** Claude is like a very well-read **teaching assistant** who joins your
school. The assistant can read every classroom's work, explain it, and help you redo
lessons. But the assistant arrives each morning **with no memory of yesterday**. So the
school keeps a **rulebook** on the front desk, and the assistant reads it first thing every
day.

🔧 **Technical terms.**

- **Claude:** an AI model (a Large Language Model, or LLM) made by Anthropic. It reads and
  writes text and code.
- **Claude Code:** a program that lets Claude work directly in a project folder. It can
  read files, run commands and edit code. You can use it in a terminal (`claude`), the
  desktop app, an IDE (VS Code, JetBrains) or on the web (claude.ai/code).
- **Session:** one conversation with Claude Code. A new session starts fresh: Claude
  only knows what it reads in that session.
- **Context:** everything Claude has read in the current session. When it gets very
  long, older parts get summarised.

---

## 3. What I set up, and how Claude uses each piece

🏫 **School story: the whole setup in one picture.**

> Every morning the **bell** rings and the **morning announcement** reminds the assistant
> to explain things simply. The assistant reads the **school rulebook**. When you ask
> for a change, the **strict teacher** asks questions until everyone understands. Then
> the assistant writes a **lesson plan**. You, the **principal**, sign it. A **hall
> monitor** stands at every classroom door and only lets the assistant in with a signed
> lesson plan. After the lesson, the result is written in the **school diary**.

| File | School story | Technical role | How Claude uses it |
|---|---|---|---|
| `CLAUDE.md` | School rulebook | Project instructions, loaded automatically at the start of every session | Learns what the project is, where things are, the rules and the change process |
| `docs/known-issues.md` | Inspector's report | List of reproducibility and methodology problems | Checks it before changing code or quoting a number |
| `docs/explain-like-a-kid.md` | The school dictionary | Fixed analogy map | Uses the same analogies every time |
| `docs/beginners-guide.md` | This guide | Human-readable overview | For you to read |
| `.claude/skills/grill-me/` | Button to call the strict teacher | A **skill** you start by typing `/grill-me` | Starts the questioning |
| `.claude/skills/grilling/` | The strict teacher | A skill with instructions for asking questions in rounds, each with a recommended answer | Interviews you until every decision is settled |
| `.claude/skills/plan-change/` | Writing the lesson plan | A skill that writes `docs/plans/NNNN-name.md` from a template | Writes the plan and asks for your approval |
| `docs/plans/` | The lesson plan folder | One Markdown plan per change, with `Status:` draft → approved → done | Its record of decisions and results |
| `.claude/hooks/require_approved_plan.py` | Hall monitor | A **hook**: a script that runs automatically before every file edit | Blocks code/notebook edits until a plan says `Status: approved` |
| `.claude/hooks/explain_like_a_kid.py` | Bell and morning announcement | Hooks on **SessionStart** and **UserPromptSubmit** (every message) | Reminds Claude to use school analogies |
| `.claude/settings.json` | Timetable and school rules | Project settings: permission mode, allowed/denied commands, hooks | Starts in **plan mode**; asks before `git push`, `git commit`, `pip install` |
| `.gitignore` | Locked cabinet | Tells git which files never to save | Keeps patient images, model weights and secrets out of GitHub |

🔧 **Key words.**

- **Skill:** a folder with a `SKILL.md` file of instructions. Claude loads it when it is
  needed, or when you type `/skill-name`.
- **Hook:** a small program that Claude Code runs automatically at a certain moment
  (before an edit, when a session starts, when you send a message). Hooks can add
  reminders or block an action.
- **Plan mode:** a permission mode where Claude may read and think, but not edit files
  or run changing commands, until you accept its plan.
- **Permissions:** rules for which commands Claude may run without asking (`allow`),
  must ask about (`ask`), or may never run (`deny`).
- **Git, commit, branch, push:** git is the project's diary. A **commit** saves a page,
  a **branch** is a practice notebook, and **push** sends the pages to GitHub (head
  office). `main` is the official notebook.

---

## 4. How a change flows (the school day)

```
You ask for a change
   │
   ▼
1. Grill        strict teacher asks questions in rounds          (grilling skill)
   ▼
2. Plan         assistant writes the lesson plan                 (plan-change skill → docs/plans/)
   ▼
3. Approve      YOU sign it: "approved"                          (Status: approved)
   ▼
4. Implement    hall monitor now lets the assistant into class   (hook allows edits)
   ▼
5. Verify       run it, check the exam scores, write the outcome (Status: done)
```

Changes to documents only (`docs/`, `README.md`, `CLAUDE.md`) skip steps 1–3.

---

## 5. How to use Claude on this project, step by step

🏫 **School story.** You walk into school, the assistant has already read the rulebook,
and you tell them what you want to learn or fix today.

🔧 **Steps.**

1. **Install Claude Code** (once) by following the official guide:
   https://code.claude.com/docs
2. **Get the project** on your computer:

   ```bash
   git clone https://github.com/sumandhage1003-creator/Diabetes_Detection_ML-Public_Thesis.git
   ```

3. **Put the dataset** (not in GitHub) in a `Data/` folder next to `code/`, with
   `Conjuctiva/`, `Iris - Small/` and `IrisCrop/`, each holding `diabetic/` and
   `non_diabetic/`.
4. **Start Claude** in the project folder:

   ```bash
   cd Diabetes_Detection_ML-Public_Thesis
   ```

   ```bash
   claude
   ```

   The first time, Claude Code asks whether you trust this folder. Say yes, so the
   project settings and hooks can run. Python must be installed for the hooks.
5. **Ask questions freely.** For example: "Explain what the iris notebook does" or "Why
   might 96.78% be too high?"
6. **To change something, type `/grill-me` and describe it.** For example:
   `/grill-me make the combined experiment reproducible with 10-fold cross-validation`.
   Answer each round of questions. Disagree when you disagree: it's your project.
7. **Read the plan** Claude writes in `docs/plans/`. Say "approved" if you agree, or say
   what to change.
8. **Let Claude implement it,** then read the outcome it writes in the plan.
9. **Save to GitHub** only when you ask: "commit and push this".

Useful keys and commands:

- **Shift+Tab** switches modes (normal, auto-accept edits, plan mode).
- **`/help`** lists commands.
- **`/clear`** starts a fresh conversation.
- **Esc** stops Claude mid-answer.

---

## 6. Tiny glossary

| Word | School story | Meaning |
|---|---|---|
| Model | Student | Program that learns from examples |
| Dataset | Box of flashcards | All the labelled images |
| Training | Studying | The model learning from examples |
| Test set | Final exam | Held-out examples for checking |
| Cross-validation | Several exams, averaged | Repeating train/test on different splits |
| Random seed | Shuffling the same way every time | Number that makes randomness repeatable |
| Data leakage | Peeking at exam answers | Test information sneaking into training |
| Sensitivity | Catching the sick children | Share of diabetic cases found |
| Specificity | Clearing the healthy children | Share of non-diabetic cases correctly cleared |
| Hyperparameter | How the student studies | Settings chosen before training (e.g. SVM `C`) |
| Claude Code | Teaching assistant in the building | Claude working inside your project folder |
| CLAUDE.md | Rulebook | Instructions Claude reads every session |
| Skill | A special lesson the assistant knows | Reusable instructions in `.claude/skills/` |
| Hook | Hall monitor or bell | Script run automatically at set moments |
| Plan mode | Planning time, hands off | Claude may look but not change |
| Commit / push | Diary page / send to head office | Save changes / upload to GitHub |
