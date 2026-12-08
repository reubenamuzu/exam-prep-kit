<!-- <img src="plugins/exam-prep-kit/icon.png" width="96" alt="Exam Prep Kit icon"> -->

![Exam Prep Kit demo](assets/exam-prep-kit-demo.gif)

# Exam Prep Kit 📚

**Practice questions that don't give the answer away.**

When you upload slides to Claude and ask for questions, the right answer is usually the longest one, the wrong options are silly, and the answer keeps landing on B or C. You score high but don't learn much.

Exam Prep Kit makes Claude write questions that feel like your lecturer set them:

- **12 question types:** MCQ, multiple select, true/false, fill-in, matching, ordering, short answer, calculation, code tracing, error spotting, case study and essay
- **You choose** which types you want and how many
- **Tricky but fair options** built from mistakes students actually make
- **Reads like a real exam paper:** no "according to the lecture" or "in the example from the slides"; every question stands on its own
- **Answer key at the end** with the slide each answer came from
- **Quiz mode, interactive quiz page, or printable PDF**, whichever you prefer

---

## Setup (pick one)

> **Do the setup on a computer:** either [claude.ai](https://claude.ai) in a browser or the Claude desktop app. It takes about 2 minutes.

### Option A: Claude Pro or Max → install the plugin (recommended)

**1. Turn on file creation** (so the answer-checker can run)
- Click your name (bottom left) → **Settings** → **Capabilities**
- Turn on **Code execution and file creation** (in newer versions it's called **Create and edit files**)

**2. Add this repo as a marketplace**
- Click **Customize** in the left sidebar (or go to [claude.ai/customize](https://claude.ai/customize))
- Open the **Plugins** tab
- Click **Add** → **Add marketplace** → **Add from a repository**
- Paste this and confirm:
  ```
  reubenamuzu/exam-prep-kit
  ```

**3. Install the plugin**
- Still in **Plugins**, open the **Discover** tab
- Find **exam-prep-kit** and click **Add**

Done ✅

### Option B: Free plan (or if Option A doesn't work for you) → upload the skill

**1. Download the skill:** [organic-exam-questions.zip](https://github.com/reubenamuzu/exam-prep-kit/releases/latest/download/organic-exam-questions.zip)
⚠️❗ **Don't unzip it.** Claude needs the zip file itself.

**2. Turn on file creation**
- **Settings** → **Capabilities** → turn on **Code execution and file creation** (or **Create and edit files**)

**3. Upload it**
- Click **Customize** in the left sidebar → **Skills**
- Click **+** → **Create skill** → **Upload a skill**
- Choose `organic-exam-questions.zip`
- Make sure the skill's toggle is **on**

Done ✅

### Option C: Claude Code

```bash
claude plugin marketplace add reubenamuzu/exam-prep-kit
claude plugin install exam-prep-kit@cbc-knust
```

---

## How to use it

1. Start a **new chat**
2. Upload your slides (PDF or PowerPoint)
3. Ask for questions. Some examples:

| You want | Type this |
|---|---|
| A mix of everything | `Give me 20 midsem practice questions from these slides` |
| Only one type | `Only MCQs, 30 questions` · `Just fill-in-the-blank, 15 questions` |
| Your own mix | `10 MCQs, 5 true/false and 2 short answer questions` |
| Questions one by one | `Quiz me one question at a time on these slides` |
| A clickable quiz | `Make it an interactive quiz` |
| Something to print | `Give me the questions as a printable PDF` |
| Your lecturer's style | Upload a past paper too, and say `Make questions in the same style as this past paper` |
| Code questions | `Only code tracing and error spotting questions from this Java lecture` |

If you don't say how you want the quiz, Claude will ask you to pick: **in the chat**, **quiz mode** (one question at a time), **interactive quiz page**, or **printable PDF**. Say it upfront to skip the question, for example `30 MCQs as a printable PDF`.

---

## Not working?

| Problem | Fix |
|---|---|
| Questions look like normal AI questions | Start your message with `Use the organic exam questions skill`. With the plugin you can also type `/` and pick it from the list. |
| "Upload failed" | Upload the original zip. Don't unzip it and zip it again. |
| I can't see **Plugins** or **Add marketplace** | Plugins need a paid plan. Use **Option B** instead. |
| I can't see **Skills** in Customize | Turn on **Code execution and file creation** in Settings → Capabilities first. |
| It works on my laptop but I want it on my phone | Do the setup on a computer first. Skills and plugins are saved to your Claude account. |
| I installed both the plugin and the zip | Keep just one, so Claude doesn't get two copies. |

---

## For people who want to contribute

```
.claude-plugin/marketplace.json            # the catalog (lists our plugins)
plugins/exam-prep-kit/
  .claude-plugin/plugin.json               # plugin name + version
  skills/organic-exam-questions/
    SKILL.md                               # main instructions
    references/question-types.md           # rules for each question type
    scripts/check_quiz.py                  # checks quizzes for giveaways
```

**To add a new skill:**
1. Make a folder: `plugins/exam-prep-kit/skills/<skill-name>/` with a `SKILL.md` inside
2. Increase `version` in `plugins/exam-prep-kit/.claude-plugin/plugin.json`
3. Run `claude plugin validate .`
4. Test it on real slides, then open a pull request saying what you tested

**When releasing a new version:** zip the `organic-exam-questions` folder (the folder itself, not just its contents), name it exactly `organic-exam-questions.zip`, and attach it to a new GitHub Release. The download link above always points to the newest release.

**Coming next:** Lecturer Style · Exam Mode · Explain My Mistakes · Hot Topics · Cram Sheet · And more

---

MIT License © 2026 Reuben Korsi Amuzu. See [LICENSE](LICENSE).
