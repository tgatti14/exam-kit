# Look: iOS-style study app

The template `assets/trainer-template.html` already
implements it: keep its `<style>` block and add only classes for new views, in the same idiom.

## The idea
An iPad study app: decks and tools as colourful cards in a sidebar, the open one on the right.

## Layout
- `.app`: max 1240px; grid `340px | 1fr` from 900px; sticky, scrollable sidebar.
- Under 900px: one pane at a time. `data-view="list"` shows the sidebar, `data-view="page"` the page.
  Empty hash = the list on phones; any view hash = the page, with a "‹ Decks" back button
  (hidden on desktop).
- Page column max 760px, gap 22px, a sticky translucent navbar (blur) with the view title.

## Pieces
- **Sidebar head:** small uppercase eyebrow (course code), large title 34px weight 800, sub line
  with the exam line and the countdown.
- **Deck cards (`.dcard`):** radius 22px, pastel fill per view: yellow #F7DA55 (all), sky #A6D0FF
  (theory), orange #FFB869 (facts), pink #FFBAD3 (apply), mint #A8EBC4 (answers), lilac #C9BCFF
  (quiz), black #121214 with white text (timed mock). Name 21px weight 800, a one-line description,
  a black round arrow button, a meta row with a black pill ("12 / 43 known") and 8 progress dashes.
  The open one gets a double ring.
- **Hero (`.hero`):** radius 30px, white text on the orange-violet-pink-blue radial gradient with a
  dark fade at the bottom; eyebrow, 28–38px title, a line of text, a frosted pill top right
  ("34% known"), a frosted 3-stat strip, or a big timer and a white CTA pill ("Start 90 minutes").
- **Segmented control (`.seg`):** grey track, white selected segment (filters, Q1–Q4).
- **Grouped lists (`.group` > `.group-h` uppercase 13px label, `.group-b` white radius 16px,
  rows separated by hairlines, `.group-f` footnote).** Quiz options are rows; correct row green tint,
  wrong row red tint.
- **Buttons:** pills. Primary blue, tinted (blue at 10%), plain (blue text), danger (red text).
- **Flashcard:** white, radius 26px, soft shadow, 3D flip; deck tag pill in the deck's pastel; rating
  pills in red / orange / green tints (rule `.rate .r1` etc., so the `all:unset` reset does not wipe them).
- **Callouts:** explanation in a sky card, model outline in a mint card ("nextcard"), Claude answers in
  white cards with an uppercase blue label and the answer labels in blue bold.
- **Switches** for self-check lists; **floating dark pill bar** for Explain this / Ask about this.

## Type and colour
Fonts: `-apple-system, "SF Pro", "Geist" (Google Fonts), "Segoe UI Variable", system-ui`.
Ground #F2F2F7, surface #FFF, ink #0B0B10, secondary ink rgba(60,60,67,.74), accent #0A6CFF;
dark theme: ground #000, surface #1C1C1E, accent #3D8BFF (via prefers-color-scheme and
`data-theme`). An **Appearance** switch (Auto / Light / Dark) sits at the bottom of the sidebar:
Auto follows the device, Light and Dark set `data-theme` and are saved in the browser. In dark mode
the black deck card gets a thin light outline so it does not vanish into the ground. 44px touch targets, 16px inputs, visible focus rings, motion off under
prefers-reduced-motion.
