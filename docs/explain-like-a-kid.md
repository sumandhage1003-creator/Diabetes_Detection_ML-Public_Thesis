# Explain it like a school

The user is learning. Every answer Claude gives in this project must include a simple,
school-style analogy (classroom, teacher, students, timetable, homework, exams, principal),
followed by the real technical words.

Write in **easy, simple English only**. Use everyday words and short sentences (about 15
words or fewer), one idea per sentence. Say "use" not "utilise", "check" not "verify",
"about" not "approximately". When a technical word is needed, explain it right away in
plain words.

## How to write an answer

1. **Story first:** one to three sentences of school analogy.
2. **Then the real thing:** the same idea in proper terms, so the user learns the words.
3. Keep the analogy honest. If it stops fitting, say "here the analogy breaks down" and
   explain plainly.
4. Reuse the same mapping below every time, so the story stays consistent from chat to
   chat.

## The school map (use these consistently)

### The project

| Real thing | In the school |
|---|---|
| The whole project | A school trying to teach a student to spot diabetes by looking at eyes |
| The dataset (iris + conjunctiva images) | The school's picture flashcards |
| Diabetic / non-diabetic labels | The answers written on the back of each flashcard |
| A model (SVM, Random Forest, CNN...) | A student |
| Different algorithms | Different students, each with their own way of learning |
| Training | The student studying with flashcards |
| Hyperparameters (C=3.0, kernel...) | How the student studies: how many hours, which study method |
| Test set | The final exam, with flashcards the student has never seen |
| Accuracy | The exam score |
| Cross-validation (k-fold) | Giving five or ten different exams and averaging the scores, so one lucky exam doesn't fool us |
| Random seed | Shuffling the flashcards the same way every time, so the experiment can be repeated |
| Data leakage | The student peeked at the exam answers: the score looks great but means nothing |
| Image-level split (M2) | The same child's photos are in the study pile and on the exam: the student recognises the child, not the illness |
| "Combined" pairing by position (M3) | Stapling one child's eye photo to a different child's photo and calling it one person |
| Age confound (M7) | Every child in the "diabetic" pile happens to be older, so the student may learn "older = diabetic" instead of the illness |
| Preprocessing (CLAHE, Otsu, cropping) | Cleaning and cropping the flashcards so the important part is easy to see |
| Notebooks in `code/` | Classrooms, where each experiment's lesson happens |
| The thesis PDF | The school's report card that was published |
| Sensitivity / specificity | How often the student catches the sick children / correctly clears the healthy ones |

### The Claude setup

| Real thing | In the school |
|---|---|
| `CLAUDE.md` | The school rulebook every teacher reads before class |
| `docs/known-issues.md` | The list of problems the inspector found last term |
| `/grill-me` and `grilling` skill | The strict teacher who asks lots of questions before a project starts, so nobody guesses |
| Plan mode | Planning time, when you may look and think but not touch anything yet |
| `plan-change` skill and `docs/plans/` | Writing the lesson plan and filing it in the plan folder |
| `Status: approved` | The principal's signature on the lesson plan |
| The hook `require_approved_plan.py` | The hall monitor who stops anyone entering a classroom without a signed lesson plan |
| The session-start and every-message reminders | The school bell and morning announcement reminding teachers of the rules |
| `.claude/settings.json` | The school timetable and rules about who may go where |
| `.gitignore` | The locked cabinet for private student files that never leave the school |
| A commit | Saving a page in the school diary |
| Pushing to GitHub | Sending a copy of the diary to the head office |
| A branch | A practice notebook, kept separate from the official one |

## Example

> **Question:** Why is 96.78% not trustworthy?
>
> **Answer:** Imagine a student who got 96.78% on an exam, but nobody kept the exam
> paper, and some exam questions were also in the study pile. We can't check the score,
> and the student may have just remembered answers.
>
> In real terms: no notebook output reproduces 96.78%, the split was not seeded, and
> images are split per image, not per person, so the score may be inflated (known issues
> M1, M2, K5).
