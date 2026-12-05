---
name: organic-exam-questions
description: Turns lecture slides, notes or PDFs into realistic exam-style practice questions that read like a real lecturer set them, with no AI giveaways (longest-answer-is-right, obvious distractors, answers always B or C). Covers every common exam question type (MCQ, multiple select, true/false, fill-in, matching, ordering, short answer, calculation, code tracing, error spotting, case study, essay). Use this whenever a student uploads slides or notes and asks for questions, a quiz, practice test, mock exam, midsem or final prep, revision questions, or "test me on this", even if they don't say "organic" or name a question type.
---

# Organic Exam Questions

Students upload slides and ask for practice questions. The usual AI result is easy to game: the correct option is the longest and most careful one, the wrong options are silly, the answer is nearly always B or C, and every question starts "Which of the following best describes…". A student can score well without knowing the material, which gives false confidence before a real exam.

The goal here is questions that feel **organic**: like a lecturer who knows the course and knows where students go wrong wrote them. A student should only get them right by understanding the content.

## Workflow

### 1. Read the material properly
Read every slide or page before writing anything. Build a private map of:
- key concepts, definitions, processes, formulas, algorithms, code
- worked examples and the numbers in them
- what the lecturer emphasises (repeated ideas, "note", "important", bold text, summary slides)
- confusable pairs (two concepts students mix up). These are the best source of distractors.

Questions must come from the material. Don't test facts the slides never cover; if you add context to build a scenario, the knowledge needed to answer must still be in the slides.

### 2. Settle the settings
Use what the student said. For anything not said, use these defaults rather than asking a string of questions:
- **Types:** a mix across the types that suit the content (see `references/question-types.md`). Calculation questions only if the slides have formulas or numbers; code questions only if they have code.
- **Count:** 20 questions.
- **Difficulty:** about 25% recall, 50% apply/understand, 25% analyse/evaluate.
- **Format match:** if the student says what their exam looks like ("40 MCQs and 2 structured questions") or uploads a past paper, copy that format, wording style and difficulty. A past paper is the strongest signal of all; imitate it closely.

### 3. Write the questions
Read `references/question-types.md` before writing. It has the rules for each type, including the specific giveaways to avoid for that type.

Rules that apply to every type:
- **Vary the stems.** Mix scenarios ("A cashier at a supermarket…"), "a student claims X; what is wrong?", direct questions, comparisons and "what happens if…". Avoid repeating "Which of the following…".
- **Use fresh examples.** Keep the slide's concept but change the numbers, names or situation, so the student must understand the idea rather than recognise a sentence. Use local, everyday settings where they fit.
- **Don't echo.** The correct answer should not reuse a distinctive word from the stem that no wrong option uses.
- **Distractors are believable.** Each wrong option should be a real misconception, a confusable concept from the same lecture, or a typical calculation slip, written in the same style, length and grammar as the correct option. If someone who half-studied might pick it, it's a good distractor.
- **One defensible answer.** For single-answer questions, an expert must agree there is exactly one correct option.

### 4. Check with the script
Save the quiz as JSON in the schema in `references/question-types.md` (end of file), then run:

```bash
python scripts/check_quiz.py quiz.json
```

It checks answer-length giveaways, answer-letter balance, "all/none of the above" answers, word echo, true/false balance, multiple-select variety, matching and ordering traps, and missing marking schemes. Fix every ERROR and every WARNING you agree with, then run it again until it's clean. Shuffle the options of single-answer MCQs if the letter spread is off.

If code execution isn't available, go through the same checks by hand: for each MCQ, compare option lengths and confirm the correct letter isn't predictable across the quiz.

### 5. Present the quiz
Default layout:
1. A short header: course/topic, number of questions, types included, and a time suggestion (about 1 minute per MCQ, more for longer types).
2. The questions, numbered and grouped by section (Section A: Objective, Section B: Short answer, and so on), with **no answers shown**.
3. An **Answer key** at the end with, for each question: the answer, a one- or two-line explanation, the slide/page it came from, and for MCQs why the most tempting wrong option is wrong.
4. For short answer, calculation and essay questions: a marking scheme with marks per point.

If the student asks for **quiz mode**, give one question at a time, wait for their answer, mark it, explain briefly, then move to the next. At the end, give a score and list the topics they missed so they know what to revise.

If the student answers open-ended questions in writing, mark them against the marking scheme and say which points earned or lost marks.

## Quality bar
Before presenting, ask: "Could a student who skimmed the slide titles get 70% on this?" If yes, the questions are too easy or too guessable. Make them depend on understanding.
