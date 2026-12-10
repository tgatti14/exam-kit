# Build, test, publish

## Build
- Copy `assets/trainer-template.html` to a scratch folder as `index.html`. Its script is in four
  parts, in order: the `EXAM` settings block, the data (`CARDS`, `CATS`, `QUIZ`, `MOCK`, `RUBRIC`),
  the Claude "deep dive" code, and the views and router. Edit `EXAM` and replace the data; add new
  views in the last part.
- `EXAM` sets the titles, the exam line, the countdown (`examISO`), the mock length and question
  count, the tutor prompt's context and the localStorage prefix (`key`: one per course).
- Update `<title>` and the `claude:search` meta (what the page is and does).
- Inside JS strings built from Python or shell, never write `\n` through two layers of escaping:
  use `NL` (defined in the template as `String.fromCharCode(10)`) or edit with an editor tool.

## Check
1. `node --check` on the extracted script.
2. Count the data: cards per deck, unique fronts, quiz answers in range. Open the console: no
   "Quiz balance" warning. If there is one, rewrite the options of the questions it lists (content
   rule 10).
3. Serve the folder: `python -m http.server <port> --bind 127.0.0.1` in the background (pick a free
   port: 8765 may be taken). Open `http://127.0.0.1:<port>/index.html#<view>` in the browser pane.
4. Desktop 1280×800 and the mobile preset: sidebar, each view, flip and rate (keys space, 1–3,
   arrows), filters, quiz feedback, mock timer and drafts, self-check switches.
5. Claude features: make `test.html` = index.html with `assets/claude-stub.html` inserted right after
   `<body>`. It records every prompt in `window.__prompts`. Check: buttons appear, the answer card
   renders with the labels, follow-ups send the whole conversation, the prompt carries the right
   CTX block, answers survive a re-render, marking JSON fills the score card.
6. Read console errors (`read_console_messages` with onlyErrors).
7. Clear localStorage, reset the viewport to desktop, stop the server.

## Publish
- New artifact: `publish_files` with title and a one-word icon, then `declare_capabilities`.
- Existing artifact gaining a capability: `read_declaration`, `declare_capabilities` (whole
  declaration), then `publish_files` with the new `base_version`.
- Keep it private (the default). The student shares it themselves.
- The claude.ai link asks for a sign-in in the browser pane, so the published page is not checked
  directly: say that the local copy was tested.
