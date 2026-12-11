# Features: how each one works

All views live in the template's router (`location.hash`): the sidebar lists one colourful card per
view, the page shows it under a gradient hero. Add a view = add a sidebar card + a render function +
a hash name. Browser state is one localStorage object (`KEY`, try/catch, page works without it).

## Study

**Dashboard (home on desktop when no hash).** Gradient hero with the exam line (date, time, length,
format), the countdown (`countdown()`), and three frosted stats (known cards, best quiz, mocks done).
Below: "Learn first" list (3–5 items) and the plan.

**Study path / plan to exam day.** One row per day until the exam (white grouped list, a coloured tag
per day): what to study, which deck, which mock. Tick boxes saved locally. For example: "Plan to Saturday".

**Topics ranked by exam weight.** One row per topic with a High / Medium / Low tag, a one-line
"why it matters for this exam", the cards in it (link to a filtered deck) and the known share.

**Flashcards (the core).** Data: `CARDS=[[deck, tag, front, back], ...]`, decks
`theory | facts | apply | answers` (rename per course, e.g. `formulas`). Back may hold `<b>`, `<ul>`,
`<ol>`. Aim for 80–120 cards: every framework/formula (theory), the key numbers with pages (facts),
each framework applied to the case (apply), the 5-line outline of each likely question (answers).
Flip with tap or space; rate 1/2/3 (Didn't know / Unsure / Knew it); filters All / Not yet known /
Never rated; shuffle; reset per deck. Rating key = deck + front text, so keep fronts stable when
editing, or old ratings are lost.
Order: every deck opens sorted by rating (Didn't know, then never rated, then Unsure, then Knew it);
Shuffle mixes the cards inside each group, and going past the last card starts a new round re-sorted
by the latest ratings.

**Explained formula / theory sheet.** Searchable list (a text input filters rows); each row: name,
the formula (rendered with KaTeX from cdnjs when there are equations), a plain-English explanation,
the slide or lecture reference. Each row is a `data-dive` block so it can be explained.

**Worked notes and a worked example.** Long-form notes per topic in grouped cards; one fully worked
example (e.g. an accounting course: one company reformulated end to end) with every step and the judgement calls.

**Case cards.** One card per class case: the question asked, the theory used, key facts with
numbers, the takeaway, and the link to the exam case ("use it to argue…").

## Practice

**MCQ quiz.** Data: `QUIZ=[[question, [A,B,C,D], correctIndex, explanation], ...]`. Shuffled question
order, and the four options are shuffled again on every attempt, so the right answer is not always in
the same position. Instant feedback, explanation card, score and best score. A balance check runs at
load and warns in the console when the right answer is strictly the longest option in more than 35% of the
questions, or is much longer than every wrong option (over 20% and 8 characters longer). Explanations say why the right option is
right and the trap in the wrong ones. No spoilers: before the student answers, "Explain this" and "Ask about this" on the
question explain the terms and the reasoning but never say or hint which option is right (the prompt
adds a NO SPOILERS note while `CTX[qk].open` is true). Explanations asked after answering are marked
`reveals` and stay hidden the next time the question comes up unanswered.

**Mock exams marked like the real one.** Same data per mock, fixed order, a timer, answers locked on
submit, then the real exam's scoring: e.g. +1 right, −0.25 wrong, blank 0, then
`grade = points × 20 / max`. Show the grade and each question's explanation. Allow "leave blank".
Drawing a new set picks the questions seen least often (ties at random), never repeats the current set,
and shuffles their order (`drawSet`). Write at least three times as many mock questions as one mock
uses, so redraws bring new ones.

**Typed-answer practice set.** A question with a number or short text answer, an input, "Check",
tolerance for rounding, then the worked solution line by line.

**Timed written mock.** Data: `MOCK=[{q, k: "Diagnose"|"Recommend"|..., o: outlineHtml}]`, the
exam's number of questions drawn at random (`S.set`), one countdown for the whole paper (stored as
an end time so it survives reloads), autosaved drafts per question, a word counter (or a line
counter when the exam limits lines, e.g. essays of at most 20 lines), "Show the model outline", and a
self-check list of switches (`RUBRIC`).

## Claude (see claude-prompts.md for the prompts)

**Explain this / Ask about this.** Any element with `data-dive="<key>"` is explainable; `CTX[key]`
holds `{title, block}` (the text Claude gets as context: card front and back, question + options +
correct answer + their choice + feedback, mock question + outline). Selecting text inside it shows the
floating bar. Answers render under the block in `.dives[data-key=key]`, with follow-ups, Remove,
Try again, and are saved in localStorage (`<course>-dives-v1`).

**One-click explain buttons.** "✦ Explain this card", "✦ Explain this answer step by step" (after a
quiz answer), "✦ How to tackle this question" (mock: frameworks, answer shape, the 4–5 points with
facts, the trap; not the full answer). Each calls `startDive(key, quote, extra)`.

**Claude marks written answers.** Button "Mark my answer" under each mock answer: `sample.json` with
the marker prompt → `{score, reasoning, earned[], missing[], advice}`, clamp the score to the
question's maximum, show "Earned marks for / Missing or weak / To reach full marks", total at the top.
Use the exam's own scale (e.g. 12 per case question, 20 per essay).

**Claude generates practice material.** "Generate a new case" with an optional focus: `sample.json`
with the generator prompt (`modelTier:"complex"`) → `{name, tag, story[], exhibits[], facts[],
qs[{q, m, g}]}`. Validate it (`normCase`: right shape, 5 questions, non-empty) before showing; keep
generated cases locally and in db.

## Cloud (attempts across devices)
Declare `{sample:{}, db:{rules:[{path:"", read:"owner", write:"owner"}]}, user:{}}` (owner-only:
the student's attempts are private). `const db = await claude.use("db")`; save one document per attempt:
`db.collection("attempts").doc(id).set({kind, set, name, at, minutes, total, marked, questions:[...]})`;
list with `.orderBy("at","desc").limit(50).get()`; generated cases in `db.collection("cases")`.
Never write starter data on load; handle `db === null` (signed out) by keeping everything local.
Show a "Your attempts" list (date, case, score) in the sidebar or dashboard.
