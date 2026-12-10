---
name: exam-kit
description: Build an exam-prep kit for a university course from the course's own files - an interactive study page (flashcard decks, quizzes, timed mocks marked by Claude, "Explain this / Ask about this" on any highlighted text) in an iOS-style design, plus a companion Word case report with the theory explained and a highlighting guide. Use when someone asks for an exam kit, exam center, study or training page, flashcards, a mock exam, case practice or a case report to prepare an exam, or types /exam-kit.
---

# Exam kit

Turns a course's own material (case, slides, theory notes, past exams) into an exam kit.
Skill folder: the folder holding this file (below: `<skill>`).

Two deliverables, built in this order:
1. **The Word companion report** (when the exam is on a case or a set of cases): `references/report.md`.
2. **The study page**: start from `<skill>/assets/trainer-template.html`, a working page with a
   fictional sample course. Edit its `EXAM` settings block and replace its data.

If only one is asked for, build that one.

## Step 0 · Set up (ask once, then remember)
**First task, before anything else:** check that the session is running in the folder that holds
all the course material (case, slides, notes, past exams). Ask: "Are we in the folder with all your
course files? If not, which folder are they in?" If the files are elsewhere, ask the student to
open the session in that folder (or move the files there) before going on. Everything after this
reads from that folder.

Then ask only what the files do not answer, in one short message:
- **The student:** name (for the Claude prompts), school and programme, whether English is their
  first language (sets how plain the writing is), their highlighting colours if they bring a printed case.
- **Where to save the Word report** (default: the course folder).
- **The exam:** date and time with time zone, length, platform, open or closed book, number and
  type of questions, penalties, weight in the grade, what may be brought. Unknown → leave it blank
  and say so; never guess.

If the environment has a memory, offer to save the student's answers so the next course skips this step.

## Step 1 · Read everything first
Read the course material in full before writing: the case (every page and exhibit; render chart
exhibits to images), slides, the student's theory notes, past exams and mocks, exam rules from the
course forum. List any earlier study pages for the course so the new kit does not contradict them.

## Step 2 · Content rules (apply everywhere)
Read `references/content-rules.md`. In short: course files only; never invent facts (say "the case
does not say"); mark numbers *(computed)* or *(inference)*; argue from the case date and keep later
events in a separate "do not use in the exam" box; plain, tight English; explain the theory
wherever it is used; answers shaped for the exam (conclusion first, framework, a fact per point,
so what); model answers sized to the minutes per question, each with a 5-line memory outline.

## Step 3 · Features
Read `references/features.md` for how each one works and its data format.

| Group | Features |
|---|---|
| Study | Dashboard with countdown and progress · study plan to exam day · topics ranked by exam weight · flashcard decks (theory, facts, apply, model answers) rated Didn't know / Unsure / Knew it, with filters · explained formula or theory sheet (searchable) · worked notes and a worked example · one card per class case |
| Practice | MCQ quizzes with instant feedback and per-option explanations · mock exams scored like the real one (penalty, conversion to the grade scale) · typed-answer practice set · timed written mock (countdown, random draw, autosaved drafts, word/line counter) · self-check against the model outline |
| Claude | Highlight → "✦ Explain this" / "? Ask about this" with follow-ups, saved · one-click explain buttons (card, quiz answer, "how to tackle this question") · Claude marks written answers against the model answer · Claude generates new practice cases · attempts saved in the cloud |

Pick what the exam needs: an MCQ exam leans on quizzes, scored mocks and the formula sheet; an
open-question case exam leans on flashcards, the timed written mock and Claude marking. Say in one
line which features were left out and why.

## Step 4 · Look
Read `references/design.md`: an iOS-style split view (colourful deck cards in a sidebar, gradient
hero, white grouped lists, pill buttons). The template implements it: keep its CSS.

## Step 5 · Claude inside the page
Read `references/claude-prompts.md` for the tutor, marker and case-generator prompts. In the
template the tutor prompt is built from the `EXAM` block (`student`, `language`, `examFormat`,
`conventions`, `caseName`, `caseDate`). These features need the page to run as a **claude.ai
artifact** with the `sample` capability (plus `db` and `user` for cloud attempts); anywhere else
they hide themselves and the rest of the page still works.

## Step 6 · Build, test, publish
Follow `references/checks.md`: build in a scratch folder, `node --check` the script, serve it
locally and test desktop and phone sizes with `assets/claude-stub.html` standing in for Claude,
then publish. On claude.ai: publish the artifact private, then declare its capabilities (for an
existing artifact gaining Claude: declare first, then publish). Elsewhere: deliver the HTML file.

## Step 7 · Deliver
The link or file, the Word report's path, what is inside in a few bullets, what could not be
verified, the top things to learn first, and an offer to run a timed mock.
