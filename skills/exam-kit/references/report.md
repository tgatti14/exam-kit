# The Word companion report (case exams)

A typical report runs 20–25 A4 pages. Built with python-docx using `assets/docx_lib.py` (helpers: `new_doc`, `h1` with a
page break, `h2`, `h3`, `para`, `bullets`, `numbered`, `table` with shaded header, repeated header
rows and rows that never split, `box` for one-cell shaded callouts; `**bold**` and `_italic_` markup).
Copy it to a build folder in the scratchpad, write `part1.py…part3.py` and a `main.py out.docx`.
Set `HEADER_TEXT` in docx_lib.py to the course and exam. A THEORY box is `box(d, "THEORY · <framework> (<session>)", lines, fill="EEF0F8", size=8.5)`.

Save to the course folder as `<Course> - <Case> case report.docx`. Never overwrite the student's own files
without reading them first.

## Sections
0. **Cover:** title, course, case id and decision date, exam line, a "How to use this report" box
   (learn first; page references; case facts only; argue from the case date; theory = their notes),
   contents.
1. **The case in one page:** the story (2 short paragraphs), a timeline (only dates the case gives,
   with pages), the players table, a red box with the central decision, the obstacle in one line,
   and what is at stake. Must fit one page: check it.
2. **Theory map:** every course framework (with session) rated HIGH / Medium / Low for this case,
   why it fits, case pages. Rating cells shaded red / yellow / grey.
3. **The frameworks applied:** one block per framework, in this order: a lilac **THEORY** box
   (what it is, its parts, how to use it, the class example, from their theory notes),
   then ▶ the verdict sentence to write first, then the evidence table or bullets with pages, then the
   so what.
4. **Comparables:** the class cases (link + "use it to argue…"), class examples, comparables inside
   the case, a blue box for outside-the-course facts before the case date, a red **Hindsight** box.
5. **The 4–6 most likely questions:** a ranking table, then per question: type and why likely, a
   lilac box "the theory to show in this answer", a model answer of about 450 words (20 minutes),
   and a grey 5-line memory outline.
6. **Options and recommendation:** a criteria theory box, the options table (fit with VRIO,
   attractiveness, cost, risk, reversibility; recommended column green), the kernel theory box, then
   Diagnosis (red), Guiding policy (orange), Coherent actions (green, sequenced), risks table,
   why the alternatives lose.
7. **Key facts and highlighting guide:** one page of facts and numbers with pages; then a table by
   page with columns in the highlighting colours (yellow numbers, green resources, pink problems, blue players,
   orange options) naming the words to highlight; a 30-second pre-hand-in check box.

## Layout check (always)
Export with Word and look at every page:
```powershell
$w = New-Object -ComObject Word.Application; $w.Visible = $false
$d = $w.Documents.Open($src, $false, $true); $n = $d.ComputeStatistics(2)
$d.ExportAsFixedFormat($pdf, 17); $d.Close($false); $w.Quit(); "pages: $n"
```
Render pages with pypdfium2 into 4×2 contact sheets and read them. Fix: boxes split across pages
(rows are unsplittable; shrink text), orphaned headings (set `keep_with_next` on the line before a
box), section 1 spilling past one page, cramped rating columns.
