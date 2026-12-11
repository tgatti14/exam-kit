# exam-kit

A [Claude Code](https://claude.com/claude-code) skill that turns a course's own material (the case,
slides, theory notes, past exams) into an **exam-prep kit**:

- **An interactive study page:** flashcard decks you rate as you go, multiple-choice quizzes, a timed
  written mock, and Claude built in, so you can highlight anything and ask "✦ Explain this" or
  "? Ask about this".
- **A Word case report** for case-based exams: the case on one page, the theory explained for every
  framework, model answers sized to the exam's minutes, options and a recommendation, key facts, and
  a page-by-page highlighting guide.

![The study page: deck cards in a sidebar, a gradient header and the open flashcard deck](docs/screenshot.jpg)

## What the study page can do

| Study | Practice | Claude in the page* |
|---|---|---|
| Dashboard and exam countdown; Light / Dark / Auto switch | MCQ quizzes with explanations, options shuffled and length-balanced so the answer never gives itself away | Highlight → Explain this / Ask about this, with follow-ups (no spoilers on unanswered quiz questions) |
| Study plan to exam day | Mocks scored like the real exam (penalties, grade scale); redraws bring the least-seen questions | One-click "explain this card / this answer / how to tackle this question" |
| Topics ranked by exam weight | Typed-answer practice | Claude marks your written answers against a model answer |
| Flashcard decks: theory, facts, apply, model answers; cards you missed come back first | Timed written mock with autosaved drafts | Claude writes new fictional practice cases |
| Explained formula sheet, worked notes, case cards | Self-check against the model outline | Attempts saved in the cloud |

\*The Claude features need the page to run as a [claude.ai artifact](https://claude.ai). Opened
anywhere else, they hide themselves and the rest of the page still works.

The skill keeps to a few content rules: course files only, no invented facts, later events kept out
of the answers, plain English, and theory explained wherever it is used.

## Install

**As a plugin** (Claude Code):
```
/plugin marketplace add tgatti14/exam-kit
/plugin install exam-kit@exam-kit
```

**As a plain skill:** copy `skills/exam-kit` into `~/.claude/skills/` (Windows:
`%USERPROFILE%\.claude\skills\`).

## Use

**Work in the course folder.** Put all the course material (case, slides, your notes, past exams,
exam rules) in one folder and start Claude Code there: the skill reads everything from it. Its
first question checks that you are in that folder.

Ask Claude Code something like *"Build an exam kit for my Strategy exam; the case and slides are in
this folder"*, or type `/exam-kit`. It asks once about you and the exam (date, length, format), reads
the course files, then builds the report and the page, tests the page locally and publishes it.

Want to see it first? Open `skills/exam-kit/assets/trainer-template.html` in a browser. It holds a
small **fictional** sample course (Halden Cycles, an e-bike maker). To make one by hand, edit the
`EXAM` settings block at the top of its script and replace the `CARDS`, `QUIZ` and `MOCK` data.

## What's inside

```
skills/exam-kit/
  SKILL.md                     the workflow Claude follows
  references/content-rules.md  how answers and facts are written
  references/features.md       every feature and its data format
  references/claude-prompts.md tutor, marker and case-generator prompts
  references/design.md         the look
  references/report.md         the Word report's structure and layout check
  references/checks.md         build, test and publish steps
  assets/trainer-template.html the study page, with a fictional sample course
  assets/claude-stub.html      a stand-in for Claude, for local testing
  assets/docx_lib.py           python-docx helpers for the report
```

## Notes

- Bring your own course material. Keep copyrighted cases and slides out of public repos and shared links.
- The report needs Python with `python-docx`; the layout check uses Microsoft Word (Windows) and `pypdfium2`.

## License

MIT, see [LICENSE](LICENSE).
