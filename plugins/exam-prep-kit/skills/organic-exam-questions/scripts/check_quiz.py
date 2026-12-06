#!/usr/bin/env python3
"""Check a practice quiz for the giveaways that make AI-written questions easy to game.

Usage: python check_quiz.py quiz.json

Prints ERRORS (must fix) and WARNINGS (review and fix if fair), plus a summary.
Exit code 1 if there are errors, 0 otherwise. Schema: references/question-types.md.
"""
import json
import re
import sys
from collections import Counter

LETTERS = "ABCDEFGH"
ABSOLUTES = {"always", "never", "only", "all", "none", "must", "every", "cannot", "impossible", "completely"}
STOPWORDS = {
    "which", "following", "about", "their", "there", "these", "those", "would", "could", "should",
    "where", "while", "being", "other", "between", "because", "before", "after", "under", "above",
    "using", "within", "without", "student", "statement", "correct", "true", "false", "answer",
}
AOTA = re.compile(r"\b(all|none|both|neither) of the (above|options|these)\b", re.I)

# Questions must stand alone, like a printed exam paper: no pointing back to the course materials.
MATERIAL_REFS = [
    r"\b(the|this|our|today'?s|your|previous|last) (lectures?|lessons?|class|course|module|notes|handouts?|presentation|slides?|slide ?deck|deck|reading)\b",
    r"\b(lecture|lesson|slide|page)s? ?#?\d+",
    r"\b(the|your|our) lecturer\b",
    r"\baccording to (the|your|our)\b",
    r"\bas (discussed|explained|shown|mentioned|seen|covered|taught|described|defined|stated|presented)\b",
    r"\b(in|during|from) (class|the lecture|the slides|the notes)\b",
    r"\bwe (saw|discussed|learned|learnt|covered|studied|looked at)\b",
    r"\b(provided|given|uploaded) (material|notes|slides|content)\b",
]
MATERIAL_RE = re.compile("|".join(MATERIAL_REFS), re.I)
# A slide example referred to by nickname, e.g. "using the cow example", "in the bank scenario"
NICKNAME_RE = re.compile(
    r"\b(using|in|from|recall|consider|remember|based on|revisit|for) the [a-z][\w\-]*( [a-z][\w\-]*)? (example|scenario|case study|illustration|analogy|demo)\b",
    re.I,
)


def question_texts(q):
    """Text a student sees when sitting the question (not the answer key)."""
    texts = [q.get("stem", "")]
    for key in ("options", "items", "left", "right"):
        texts += [str(t) for t in (q.get(key) or [])]
    return [t for t in texts if t]


def check_standalone(q, qid):
    for t in question_texts(q):
        m = MATERIAL_RE.search(t)
        if m:
            err(qid, f"points back to the course materials ('{m.group(0)}'); rewrite so it stands alone like an exam question")
            return
        n = NICKNAME_RE.search(t)
        if n:
            warn(qid, f"refers to an example by name ('{n.group(0)}'); describe the situation in full inside the question")
            return

errors, warnings = [], []


def err(qid, msg):
    errors.append(f"Q{qid}: {msg}")


def warn(qid, msg):
    warnings.append(f"Q{qid}: {msg}")


def words(text):
    return re.findall(r"[a-zA-Z][a-zA-Z\-']+", str(text).lower())


def content_words(text):
    return {w for w in words(text) if len(w) > 4 and w not in STOPWORDS}


def as_list(ans):
    return ans if isinstance(ans, list) else [ans]


def check_choice(q, qid, stats, multi=False):
    opts = q.get("options") or []
    ans = as_list(q.get("answer"))
    if len(opts) < (4 if not multi else 4):
        err(qid, f"only {len(opts)} options; use at least 4" + (" (5-6 for multiple select)" if multi else ""))
    if not ans or any(not isinstance(a, int) or a < 0 or a >= len(opts) for a in ans):
        err(qid, "answer index missing or out of range (indexes start at 0)")
        return
    if len(set(o.strip().lower() for o in opts)) < len(opts):
        err(qid, "duplicate options")

    correct = [opts[a] for a in ans]
    wrong = [o for i, o in enumerate(opts) if i not in ans]
    if not wrong:
        err(qid, "every option is correct; include wrong options")
        return

    for c in correct:
        if AOTA.search(c):
            err(qid, f"'{c}' is the answer; all/none-of-the-above answers are a giveaway")

    # Length giveaway
    lens = [len(o) for o in opts]
    mean_wrong = sum(len(w) for w in wrong) / len(wrong)
    max_wrong = max(len(w) for w in wrong)
    longest_correct = max(len(c) for c in correct)
    if not multi:
        stats["mcq_total"] += 1
        if longest_correct == max(lens) and lens.count(max(lens)) == 1:
            stats["correct_longest"] += 1
        if mean_wrong > 0 and longest_correct > 1.4 * mean_wrong and longest_correct > max_wrong:
            warn(qid, f"correct option is much longer than the others ({longest_correct} vs avg {mean_wrong:.0f} chars); balance lengths")
        if not q.get("numeric"):
            stats["positions"].append(ans[0])
    else:
        stats["ms_counts"].append(len(ans))
        mean_c = sum(len(c) for c in correct) / len(correct)
        if mean_wrong > 0 and mean_c > 1.35 * mean_wrong:
            warn(qid, "correct options are noticeably longer than the wrong ones")

    # Absolute words only in wrong options
    abs_wrong = any(ABSOLUTES & set(words(w)) for w in wrong)
    abs_right = any(ABSOLUTES & set(words(c)) for c in correct)
    if abs_wrong:
        stats["abs_q"] += 1
        if not abs_right:
            stats["abs_only_wrong"] += 1

    # Word echo: distinctive stem word shared only with the correct option
    stem_w = content_words(q.get("stem", ""))
    for c in correct:
        shared = stem_w & content_words(c)
        if shared:
            in_wrong = set().union(*(content_words(w) for w in wrong))
            echo = shared - in_wrong
            if echo:
                warn(qid, f"correct option repeats stem word(s) {sorted(echo)} that no wrong option uses")


def check_question(q, stats, qid=None):
    qid = qid if qid is not None else q.get("id", "?")
    t = q.get("type")
    stats["types"][t] += 1
    if q.get("level"):
        stats["levels"][str(q["level"]).lower()] += 1
    if not q.get("stem") and t not in ("ordering", "matching"):
        err(qid, "missing stem")
    check_standalone(q, qid)

    if t == "mcq":
        check_choice(q, qid, stats)
    elif t == "multi_select":
        if len(q.get("options") or []) < 5:
            warn(qid, "multiple select works better with 5-6 options")
        check_choice(q, qid, stats, multi=True)
    elif t == "true_false":
        if not isinstance(q.get("answer"), bool):
            err(qid, "true_false answer must be true or false")
        else:
            stats["tf"].append(q["answer"])
            if q["answer"] is False and not q.get("correction"):
                warn(qid, "false statement has no correction in the key")
    elif t == "fill_blank":
        if "__" not in q.get("stem", ""):
            err(qid, "no blank (____) in the stem")
        a = str(q.get("answer", "")).strip()
        if not a:
            err(qid, "missing answer")
        elif len(a.split()) > 4:
            warn(qid, "blank answer is long; blank a key term instead")
    elif t == "matching":
        left, right, ans = q.get("left") or [], q.get("right") or [], q.get("answer") or {}
        if len(right) <= len(left):
            warn(qid, "right column should have extra options so the last match isn't free")
        if len(ans) != len(left):
            err(qid, "answer must map every left item")
    elif t == "ordering":
        items, ans = q.get("items") or [], q.get("answer") or []
        if sorted(ans) != list(range(len(items))):
            err(qid, "ordering answer must list every item index exactly once")
        elif ans == list(range(len(items))):
            err(qid, "items are already shown in the correct order; shuffle them")
        elif ans == list(reversed(range(len(items)))):
            warn(qid, "items are shown in exactly reversed order; shuffle them")
    elif t in ("short_answer", "calculation", "essay"):
        if not q.get("marking_scheme"):
            warn(qid, "no marking scheme; add marks per point")
        if t != "essay" and not q.get("answer"):
            err(qid, "missing model answer")
    elif t in ("code_output", "error_spotting"):
        if not q.get("answer"):
            err(qid, "missing answer")
        if t == "code_output" and not q.get("code"):
            err(qid, "code_output question has no code")
    elif t == "case_study":
        parts = q.get("parts") or []
        if len(parts) < 2:
            warn(qid, "case study should have 2-4 sub-questions")
        for i, p in enumerate(parts):
            check_question(p, stats, qid=f"{qid}{'abcdefgh'[i] if i < 8 else i}")
    else:
        err(qid, f"unknown type '{t}'")


def main(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    qs = data.get("questions", data if isinstance(data, list) else [])
    stats = {
        "types": Counter(), "levels": Counter(), "positions": [], "mcq_total": 0, "correct_longest": 0,
        "ms_counts": [], "tf": [], "abs_q": 0, "abs_only_wrong": 0,
    }
    for q in qs:
        check_question(q, stats)

    # Quiz-wide checks
    n = stats["mcq_total"]
    if n >= 5 and stats["correct_longest"] / n > 0.35:
        errors.append(f"QUIZ: correct answer is the longest option in {stats['correct_longest']}/{n} MCQs; a student could guess 'longest' and pass")
    pos = stats["positions"]
    if len(pos) >= 6:
        c = Counter(pos)
        top_letter, top = c.most_common(1)[0]
        if top / len(pos) > 0.40:
            errors.append(f"QUIZ: {top}/{len(pos)} MCQ answers are {LETTERS[top_letter]}; spread answers across letters")
        if len(pos) >= 8:
            unused = [LETTERS[i] for i in range(4) if c[i] == 0]
            if unused:
                warnings.append(f"QUIZ: letter(s) {', '.join(unused)} are never the answer")
        run = 1
        for a, b in zip(pos, pos[1:]):
            run = run + 1 if a == b else 1
            if run == 4:
                warnings.append(f"QUIZ: four MCQs in a row have the same answer letter ({LETTERS[b]})")
                break
    ms = stats["ms_counts"]
    if len(ms) >= 3 and len(set(ms)) == 1:
        warnings.append(f"QUIZ: every multiple-select question has exactly {ms[0]} correct options; vary it")
    tf = stats["tf"]
    if len(tf) >= 4:
        share = sum(tf) / len(tf)
        if not 0.35 <= share <= 0.65:
            warnings.append(f"QUIZ: {sum(tf)}/{len(tf)} true/false answers are True; aim for roughly half")
    if stats["abs_q"] >= 3 and stats["abs_only_wrong"] / stats["abs_q"] > 0.7:
        warnings.append("QUIZ: words like 'always/never/only' appear almost only in wrong options; students learn to eliminate them")

    # Report
    total = len(qs)
    print(f"Checked {total} question(s): " + ", ".join(f"{t} x{k}" for t, k in stats["types"].most_common()))
    if stats["levels"]:
        print("Levels: " + ", ".join(f"{l} x{k}" for l, k in stats["levels"].most_common()))
    if pos:
        c = Counter(pos)
        print("MCQ answer letters: " + ", ".join(f"{LETTERS[i]}={c[i]}" for i in range(max(4, max(pos) + 1))))
    print()
    for label, items in (("ERRORS", errors), ("WARNINGS", warnings)):
        print(f"{label} ({len(items)})")
        for i in items:
            print(f"  - {i}")
        print()
    print("RESULT: " + ("FIX ERRORS AND RE-RUN" if errors else "PASS" + (" (review warnings)" if warnings else "")))
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
