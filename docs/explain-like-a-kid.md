# Explain it like a school / शाळेच्या भाषेत समजावून सांगा

The user is learning. Every answer Claude gives in this project must include a simple,
school-style analogy (classroom, teacher, students, timetable, homework, exams, principal),
**in English and in Marathi**, followed by the real technical words. Use short sentences
and no unexplained jargon.

## How to write an answer

1. **Story first, in two languages:** one to three sentences of school analogy in
   English (🏫), then the same story in Marathi (🏫 मराठी). Marathi uses everyday school
   words (वर्ग, शिक्षक, विद्यार्थी, परीक्षा, मुख्याध्यापक), not translated jargon.
2. **Then the real thing:** the technical explanation in English, so the user learns the
   real terms. Technical words (model, dataset, SVM, commit) stay in English inside the
   Marathi text too.
3. Keep the analogy honest. If it stops fitting, say "here the analogy breaks down" /
   "इथे हे उदाहरण लागू पडत नाही" and explain plainly.
4. Reuse the mapping below every time, so the story stays the same from chat to chat.

## The school map (use these consistently)

### The project / प्रकल्प

| Real thing | In the school | शाळेत (मराठी) |
|---|---|---|
| The whole project | A school trying to teach a student to spot diabetes by looking at eyes | डोळे बघून मधुमेह ओळखायला विद्यार्थ्याला शिकवणारी शाळा |
| The dataset (iris + conjunctiva images) | The school's picture flashcards | शाळेची चित्र-कार्डे |
| Diabetic / non-diabetic labels | The answers written on the back of each flashcard | प्रत्येक कार्डच्या मागे लिहिलेले उत्तर |
| A model (SVM, Random Forest, CNN...) | A student | एक विद्यार्थी |
| Different algorithms | Different students, each with their own way of learning | वेगवेगळे विद्यार्थी, प्रत्येकाची शिकण्याची पद्धत वेगळी |
| Training | The student studying with flashcards | कार्डांवरून विद्यार्थ्याचा अभ्यास |
| Hyperparameters (C=3.0, kernel...) | How the student studies: how many hours, which study method | अभ्यास कसा करायचा: किती तास, कोणती पद्धत |
| Test set | The final exam, with flashcards the student has never seen | अंतिम परीक्षा, कधीही न पाहिलेल्या कार्डांवर |
| Accuracy | The exam score | परीक्षेतील गुण |
| Cross-validation (k-fold) | Giving five or ten different exams and averaging the scores, so one lucky exam doesn't fool us | पाच-दहा वेगवेगळ्या परीक्षा घेऊन गुणांची सरासरी, म्हणजे एखाद्या नशिबाच्या परीक्षेने फसगत होत नाही |
| Random seed | Shuffling the flashcards the same way every time, so the experiment can be repeated | दर वेळी कार्डे एकाच पद्धतीने पिसणे, म्हणजे प्रयोग पुन्हा करता येतो |
| Data leakage | The student peeked at the exam answers: the score looks great but means nothing | विद्यार्थ्याने परीक्षेची उत्तरे आधीच पाहिली: गुण छान दिसतात पण त्यांना अर्थ नाही |
| Image-level split (M2) | The same child's photos are in the study pile and on the exam: the student recognises the child, not the illness | एकाच मुलाचे फोटो अभ्यासात आणि परीक्षेतही: विद्यार्थी आजार नाही, मूल ओळखतो |
| "Combined" pairing by position (M3) | Stapling one child's eye photo to a different child's photo and calling it one person | एका मुलाचा फोटो दुसऱ्या मुलाच्या फोटोला जोडून त्याला एकच व्यक्ती म्हणणे |
| Age confound (M7) | Every child in the "diabetic" pile happens to be older, so the student may learn "older = diabetic" instead of the illness | "मधुमेह" गटातली मुले जास्त वयाची, म्हणून विद्यार्थी आजाराऐवजी "मोठे वय = मधुमेह" शिकू शकतो |
| Preprocessing (CLAHE, Otsu, cropping) | Cleaning and cropping the flashcards so the important part is easy to see | कार्डे स्वच्छ करून कापणे, म्हणजे महत्त्वाचा भाग नीट दिसतो |
| Notebooks in `code/` | Classrooms, where each experiment's lesson happens | वर्ग, जिथे प्रत्येक प्रयोगाचा धडा होतो |
| The thesis PDF | The school's report card that was published | शाळेचे प्रसिद्ध झालेले प्रगतीपुस्तक |
| Sensitivity / specificity | How often the student catches the sick children / correctly clears the healthy ones | आजारी मुलांना किती वेळा ओळखतो / निरोगी मुलांना किती वेळा बरोबर सोडतो |

### The Claude setup / Claude ची व्यवस्था

| Real thing | In the school | शाळेत (मराठी) |
|---|---|---|
| Claude / Claude Code | A well-read teaching assistant who forgets everything overnight | खूप वाचलेला शिक्षक-सहाय्यक, जो रात्रीतून सगळे विसरतो |
| `CLAUDE.md` | The school rulebook every teacher reads before class | वर्गाआधी प्रत्येक शिक्षक वाचतो ते शाळेचे नियमपुस्तक |
| `docs/known-issues.md` | The list of problems the inspector found last term | मागच्या सत्रात निरीक्षकाला सापडलेल्या त्रुटींची यादी |
| `/grill-me` and `grilling` skill | The strict teacher who asks lots of questions before a project starts, so nobody guesses | काम सुरू होण्याआधी खूप प्रश्न विचारणारे कडक शिक्षक, म्हणजे कोणी अंदाज लावत नाही |
| Plan mode | Planning time, when you may look and think but not touch anything yet | नियोजनाचा तास: बघायचे, विचार करायचा, पण अजून काही हात लावायचा नाही |
| `plan-change` skill and `docs/plans/` | Writing the lesson plan and filing it in the plan folder | पाठाची योजना लिहून योजना-फाइलमध्ये ठेवणे |
| `Status: approved` | The principal's signature on the lesson plan | पाठाच्या योजनेवर मुख्याध्यापकांची सही |
| The hook `require_approved_plan.py` | The hall monitor who stops anyone entering a classroom without a signed lesson plan | सही केलेल्या योजनेशिवाय कोणालाही वर्गात जाऊ न देणारा दारातला मॉनिटर |
| The session-start and every-message reminders | The school bell and morning announcement reminding teachers of the rules | नियमांची आठवण करून देणारी शाळेची घंटा आणि सकाळचा परिपाठ |
| `.claude/settings.json` | The school timetable and rules about who may go where | शाळेचे वेळापत्रक आणि कोण कुठे जाऊ शकतो याचे नियम |
| `.gitignore` | The locked cabinet for private student files that never leave the school | मुलांच्या खासगी फायलींचे कुलूपबंद कपाट, ज्या शाळेबाहेर जात नाहीत |
| A commit | Saving a page in the school diary | शाळेच्या दैनंदिनीत एक पान लिहून ठेवणे |
| Pushing to GitHub | Sending a copy of the diary to the head office | दैनंदिनीची प्रत मुख्य कार्यालयाला पाठवणे |
| A branch | A practice notebook, kept separate from the official one | अधिकृत वहीपासून वेगळी ठेवलेली सरावाची वही |
| `main` branch | The official notebook | अधिकृत वही |

## Example

> **Question:** Why is 96.78% not trustworthy?
>
> 🏫 **Answer:** Imagine a student who got 96.78% on an exam, but nobody kept the exam
> paper, and some exam questions were also in the study pile. We can't check the score,
> and the student may have just remembered answers.
>
> 🏫 **मराठी:** समजा एका विद्यार्थ्याला परीक्षेत 96.78% मिळाले, पण परीक्षेचा पेपर कोणीच
> जपून ठेवला नाही, आणि काही परीक्षेचे प्रश्न अभ्यासाच्या कार्डांमध्येही होते. आपण गुण
> तपासू शकत नाही, आणि विद्यार्थ्याने कदाचित फक्त उत्तरे पाठ केली असतील.
>
> 🔧 In real terms: no notebook output reproduces 96.78%, the split was not seeded, and
> images are split per image, not per person, so the score may be inflated (known issues
> M1, M2, K5).
