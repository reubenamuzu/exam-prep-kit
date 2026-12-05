# Exam Prep Kit

Study tools for Claude, built by the **KNUST Claude Builder Club (CBC)**.

Most AI-generated practice questions are easy to game: the right answer is the longest one, the wrong options are silly, and the answer is nearly always B or C. This kit makes Claude write **organic** questions that feel like a real lecturer set them, so students only score well if they understand the material.

## What's inside

| Skill | What it does |
|---|---|
| `organic-exam-questions` | Turns slides, notes or PDFs into practice questions across 12 types (MCQ, multiple select, true/false, fill-in, matching, ordering, short answer, calculation, code tracing, error spotting, case study, essay), checks them for giveaways with a script, and gives an answer key with slide references. Also has a one-question-at-a-time quiz mode. |

More skills are coming (Lecturer Style, Exam Mode, Explain My Mistakes, Hot Topics, Cram Sheet).

## Install

### In Claude Code (as a plugin)

```bash
claude plugin marketplace add <github-username>/<repo-name>
claude plugin install exam-prep-kit@cbc-knust
```

Then upload your slides and ask for practice questions, or run `/exam-prep-kit:organic-exam-questions`.

### In the Claude app (as a skill)

1. Download `organic-exam-questions.zip` from this repo's **Releases** page.
2. In Claude, make sure **Code execution and file creation** is turned on in Settings > Capabilities.
3. Go to **Customize > Skills**, upload the zip and switch it on.
4. Upload your slides and ask: "Give me 30 midsem practice questions from these slides."

## Example prompts

- "Make 20 mixed questions from these slides for my midsem."
- "Here's last year's past paper. Make 10 new questions in the same style from these lecture slides."
- "Quiz me one question at a time on chapter 3."
- "Only code tracing and error spotting questions from this Java lecture."

## Repo layout

```
.claude-plugin/marketplace.json          # marketplace catalog (lists the plugins)
plugins/exam-prep-kit/
  .claude-plugin/plugin.json             # plugin manifest
  skills/organic-exam-questions/
    SKILL.md                             # main instructions
    references/question-types.md         # rules for each question type + JSON schema
    scripts/check_quiz.py                # anti-giveaway checker
```

## Contributing (CBC members)

1. Add a new skill as a folder under `plugins/exam-prep-kit/skills/<skill-name>/` with a `SKILL.md`.
2. Bump `version` in `plugins/exam-prep-kit/.claude-plugin/plugin.json`.
3. Run `claude plugin validate .` before opening a pull request.
4. Test it on real course slides and note what you tried in the PR.

To test the checker on its own:

```bash
python plugins/exam-prep-kit/skills/organic-exam-questions/scripts/check_quiz.py quiz.json
```
