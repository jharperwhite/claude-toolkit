# Deck profile: <COMPANY> (<TICKER>), <LONG or SHORT>

Copy this file to `.claude/deck-profile.md` in the pitch folder and fill it in from the user's master .pptx before the first slide. Keep it current: it is the only place this deck's facts live.

## Pitch

- Competition and team line: <e.g. UT Austin | Cowboy Capital: names>
- One-sentence thesis: <...>
- Theses / sections: <Thesis 1 ..., Thesis 2 ...>
- Where the research lives: <folder paths, CLAUDE.md rules for reading it>
- The model: <path; which cells hold consensus, our numbers, EPS; read live in build scripts and assert>

## Files

- Master (never written to): <path to master .pptx>
- The user's own working deck, if he sends one: <path>; build on a copy saved as `<date>_<topic>_input.pptx`
- Build scripts, renders and decks: <artifacts folder>
- Image assets: <dated assets folder>
- Kit: <path to deck_kit.py and render.py, or "plugin skill folder">

## Deck spec (read from the master)

- Page size:
- Layouts and their names (pass the content layout to `kit.configure(layout=...)`):
- Title placeholder (position, font, size); subtitle placeholder:
- Header element for sections, if any (slide index for `header_slide=`):
- Logo position; header rule; footer rule:
- Body font (theme minor font):
- Usable body area:
- Source line: position, size, colour. Wording is always short: "Sources: Company Filings, Earnings Calls" (no dates or caveats)

## Palette (theme colours)

| Slot | Hex | Use on this deck |
|---|---|---|
| dk2 | | dark contrast blocks |
| accent1 | | main series, header fills |
| accent2 | | key phrases |
| accent3 | | highlights |
| accent4 | | secondary series |
| accent5 | | positive numbers |
| accent6 | | negative numbers |

How the palette was chosen (from the master's theme, or picked by him from proposed options): <...>
Colours to avoid on this deck: <...>

## Conventions for this deck

- Units: always $mm, $bn, $k
- Names and shorthand: <ticker, product names, how he writes them>
- Numbers that must match across slides (one basis per quantity): <e.g. price per unit basis, consensus source and date>

## Finished slides and the device each uses

Update after every slide so devices are not repeated.

- <Slide>: <status (shown / accepted / his own edit)>; <devices used>

## Corrections for this deck

Newest at the bottom, in his words, with the slide they came from. General taste rules go to the skill's `taste-rules.md` instead.

## Open decisions for the user

- <...>
