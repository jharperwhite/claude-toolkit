---
name: pitch-deck-slides
description: How to build, edit or critique slides for any of the user's stock-pitch decks (long or short pitches for student investment competitions), to the standard of his three sample decks (CLBT, SPHR, BLBD). Use it before making any slide or slide skeleton, when adding to a pitch deck's .pptx, when the user shares a slide screenshot for feedback, when he asks for earnings-update or right/wrong slides, and whenever he says a slide looks like Claude, generic, blippy, shoehorned, too small, slop, or the same as the others. Works on any deck: each pitch folder keeps its own deck profile.
---

# Pitch-deck slides

The goal is slides that look as if the people who made the three sample decks had made them for this pitch: confident, simple, varied, easy to read, full of real evidence, and nothing like a machine's default output. The user judges every slide first on whether it looks like Claude made it.

This skill carries the user's taste to every pitch. What belongs to one pitch (its master, palette, finished slides, its own corrections) lives in that pitch's **deck profile**, not here.

## Files

In this skill (read them; they are the user's taste):
- `references/sample-deck-notes.md`: the user's own notes on what makes each sample slide good. **Read it in full before the first slide of a session.**
- `references/samples/`: the three sample decks (CLBT, SPHR, BLBD) as PDF, and `user-notes-on-sample-decks.pdf` (his final notes beside each slide image, including a section on a dense deck from another team). Render pages to PNG with PyMuPDF and look at them; do not rely on extracted text.
- `references/taste-rules.md`: every general correction he has given, by topic. **Read it before building.** It wins over anything older in this file when they conflict.
- `references/measurements.md`: type sizes, colours and words per slide measured from the samples.
- `references/build-notes.md`: python-pptx, rendering and data lessons.
- `references/llm-tics.md`: his table of LLM tics, with his examples. **Check every line of slide text against it before showing a slide.**
- `references/ai-writing-tropes.md`: a longer list of AI writing tropes he sent on 7 Dec 2026 with "avoid these". **Read it with the tics table and check every line, header and label against both.** Headers built on What, Where, Why, Who or How, counted headers ("The Three Questions") and "The first... The second..." prose are in it.
- `references/user-examples/`: a slide he rebuilt himself (the best evidence of a finished slide) and graphics he rejected.
- `references/gold-examples/`: `final/` holds 30 slides from his finished first deck (his own edits of Claude's drafts, the best evidence of his taste); `claude-drafts/` holds Claude's earlier versions. `gold-examples.md` says what each final slide does and, most important, **what he changed from Claude's drafts and the lessons from those edits**. Read that section before building. Learn the method, never copy a device.
- `references/review-prompts.md`: ready-made prompts for the design reviewer, the fact-checker and the section contradiction read.
- `references/deck-profile-template.md`: the template for a new pitch's profile.
- `kit/deck_kit.py`: shared slide helpers (text measuring, charts, tables, boxes, tags, braces, logos). `kit/render.py`: renders slides to PNG and merges one-slide files, on Windows or macOS.

In each pitch folder:
- `.claude/deck-profile.md`: that deck's spec, palette, finished slides and the devices each uses, that pitch's own corrections, and where its model, evidence and outputs live.

## Where the reference material is

Everything the skill needs ships inside it: the three sample decks, his notes PDF, the taste rules and the gold examples, under this skill's `references/` folder. Do not ask the user to copy them into a project. Also check the project folder for extra or newer references (a `samples/`, `reference-decks/` or `examples/` folder, or PDFs of other pitch decks he drops in): use them as well, prefer a newer copy of his notes if one is there, and offer to save new material into the skill (then push it).

## The top rules (his own words; read before anything else)

- "Top thing: less is more."
- Quarters are "1Q26". "That's law."
- No long axis, data or bar labels.
- Never small grey italic notes. One short source line only ("Sources: Company Filings, Earnings Calls, Broker Research"): no dates, bases or caveats, ever.
- Titles casual and plain. Never try to be punchy: "when you try to be punchy it sounds awful and stupid and like AI."
- Money is always $mm and $bn ($k for thousands).
- Do not add lead-in labels like "Our View:" (he adds those himself) and do not build right/wrong or scorecard pages unless he asks.
- Variation on every slide; never four perfect quadrants; never a slide built only from stock PowerPoint elements.
- Every graphic must pass: would this be in CLBT, SPHR or BLBD?
- Keyboard characters only. "(x)", "(/)", "(+)", "(-)" for operators, as the sample model tables do. Never "×", "÷", "∆", "≈", arrows, en dashes or any symbol a person would not type.
- "yoy" and "qoq", never "y/y" or "q/q".
- One presenter: "My" and "I" ("My FY29E revenue", "I think"), never "Our", "We" or the fund's name, unless he says the pitch has a team.
- Colour and look vary from slide to slide, with logos, as on his overview slides (a mix of APPF, SPHR and BLBD). Not one pair of colours on every slide, and no "weird soft claude colors".
- Every table and every back-of-the-envelope build on a slide is built in the Excel model first (new tabs, side builds), then put on the deck. Never a table that exists only in a script.
- Tables are for numbers: no commentary column, no sentence in a cell. Commentary goes beside the table, APPF's way (dotted box, numbered circle, numbered line of text).
- No quippy or tagline headers, and no colon-and-tagline block headers. No buy-side-sounding phrases ("the Street needs").
- Clear does not mean short: explain in full, in a normal person's sentences.
- No exhibit may contradict the pitch.
- Ship fast: about 45 minutes for a redo, one look yourself, no rounds of reviewers unless he asks.
- Never a bold quip followed by its explanation, in any box, bullet or takeaway. It is his number one tic. Write the way a person explains things.
- Numbers go in tables and charts. Sentences carry the logic and say "higher" or "lower".
- Chart value labels are real data labels and keys are real legends, not text boxes.
- Tables come from the model and stay editable in the slide.
- "~" for approximately. Parentheses, not commas, in labels: "Revenue (Street)".
- Red is FF0000. Text a little larger than feels necessary.
- A quote is set large as a quotation, with its speaker, next to what it supports.
- Every slide tells one story in order, each part following from the one before. No scattered, unrelated pieces.
- A thesis argument is structural and logical: what the Street underwrites, two or three structural problems with it, my own cut of the numbers, and the figure the Street implies shown to be implausible (APPF, `references/samples/APPF_short_vF.pdf` pages 6 to 10). Never "the guide is right", "management says so" or "past trends continue".
- Subtitles never try to sound clever: one ordinary sentence, at most one figure, no paired clauses, no punchline.
- Table row labels are terse model shorthand ("% px uplift"), and a paragraph that does no work is deleted.
- No small rounded pill labels. "I take variance here." once per deck. The three variant supports are listed on the executive summary and the conclusion only.
- A thesis is never "they miss an out-year by a few percent". It states what the Street expects, what I think, why, and what the stock is worth if I am right.

## Start of every session

1. **Find the deck profile** at `.claude/deck-profile.md` in the pitch folder. If there is none, make one: copy `references/deck-profile-template.md`, find the user's master .pptx (ask if it is not in the folder), read it with python-pptx (page size, layouts, title and subtitle placeholders, fonts, theme colours, logo, rules, footer, any header element) and fill the profile in. Show the user the spec in a few lines before the first slide.
2. **Read** `sample-deck-notes.md`, `taste-rules.md` and the profile. Look at the sample pages as images.
3. **Know the pitch.** Slides come after the argument. Follow the pitch folder's CLAUDE.md for reading the research. For each section, search all of the evidence (notes, filings, calls, expert calls, broker research, the model, outputs) and go beyond the folder when it helps (company sites, filings, product pages), saying in chat what came from outside. Use agents for wide reading. For each slide, write down the one thing the reader must believe and the questions a skeptic would ask, before any layout.
4. **Set up the kit** in build scripts:
   ```python
   import sys; sys.path.insert(0, KIT_DIR)        # this skill's kit folder, or a copy next to the scripts
   import deck_kit as kit
   kit.configure(master=MASTER_PPTX, assets=ASSETS_DIR)   # palette and font come from the master's theme
   prs, header_tpl, layout = kit.open_deck()
   ```
   Read colours as `kit.NAVY` etc. after `configure()`. If the skill's folder is not at a known path, copy `deck_kit.py` and `render.py` into the pitch's artifacts folder and record that in the profile.

## What is fixed and what is free

**Fixed by the deck's master:** page size, fonts, title and subtitle treatment, the rule under the title, logo placement, the footer rule. These are in the profile.

**Fixed by the user, on every deck:** colours from the deck's palette in small touches; green for positive numbers and red for negative ones, as the samples do; the amount of saturated colour varied from slide to slide; one small source line under the footer rule on every content slide, and no other small notes anywhere.

**Free, and expected to change on every slide:** layout, the central graphic, kinds of boxes, chart types, where images go, type sizes within the readable range, how sections are divided and labelled. "Humans are high variation and make things work, they do not work backwards from a mould."

## The anchors

- **Colour and texture from SPHR:** clean high-pop logos used generously, no fear of green and red for changes. **The colour theme is decided per deck**, not fixed by this skill: read it from the deck's master theme; if the deck has none or the user has not chosen, research colour theory and propose two or three palettes (a dark base, one or two accents, a pale tint, green and red for changes) with a one-line reason each, and let him pick. Record the choice in the deck profile.
- **Design from CLBT first, with BLBD and SPHR close behind:** flow, invented graphics, brutalist tables, big readable type, contrast blocks used once.
- **Density about the samples' own level:** roughly 180 to 240 words on a typical content slide, carried by graphics and boxes, not paragraphs.
- **Images from the internet:** the user has given standing permission to download logos and product images for his decks. Prefer press kits, official product pages and Wikimedia Commons; convert to PNG; check for white boxes and outdated marks; save them in the pitch's dated assets folder; leave a labelled placeholder when a good one cannot be found.
- **CLBT's visual vocabulary, recoloured to the deck's palette:** rounded-corner boxes, dashed tinted boxes, dark boxes with a big number, callouts inside charts, dashed frames around key bars, arrows carrying a multiple, quotes in tinted rounded boxes. What stays new is the argument, the chart and how the pieces lock together.
- **The test for every graphic: would this be in CLBT, SPHR or BLBD?** Ask before building and again on the render. No concept pictures or metaphors drawn from big shapes.
- **Clarity first.** "Hard vocab is chill, hard logic and flow is NOT okay." Write in ASD-STE100 style. When a device makes a point harder than a plain sentence would, use the plain sentence.
- **Several interacting graphics per slide.** "Start big and build details in." Compose the two or three large pieces and how one feeds the next, then build detail inside each.
- **Every slide ends on the stock.** What the Street assumes, what we assume, what the difference is worth. "It's a stock pitch competition."
- **Defensible beats damning when they conflict.** Force comes from the kind of fact (management's own sentence, a filed contract, a public price page), not from stronger words. An estimate is labelled an estimate on the face of the slide.
- **"Literally copy" is an instruction only for the slides he names** (as he did for earnings-update slides). The no-shoehorning rule stands everywhere else.

## The principles, from the user's notes

**Variation is the first rule.** No two sections of a slide alike, no two slides sharing a skeleton. Vary box types and colours. Let one slide be dense and the next a single large graphic.

**Flow, not quadrants.** Four equal quadrants look like a template. Prefer a flow down one side with something striking on the other, sections of unequal size, and parts that cross into each other (a table row that runs into the sentence that concludes from it, a brace that ties a chart to its meaning).

**Build graphics from normal charts and the company's real things.** A normal chart made rich with small overlays, or a bespoke arrangement of real things (product images, logos, a table with one metric column). Never an abstract diagram whose encoding has to be explained.

**A chart must be necessary and obvious.** If it is not clear at once what a chart shows, cut it. Give it a title that states the claim. One idea per chart. Everything to scale: no cut axes, no break marks. Keep charts small with thin bars.

**Not everything needs a chart.** Two logos side by side with a few lines under each can beat a graph.

**When you chart, vary the type and make it rich.** Never several bar charts on one slide (unless he asked for a copy of a sample page that has them). Waterfalls, pies with clean labels, lines, ranges, bridges, with brackets, dashed outlines for projected or missing amounts, arrows, short labels.

**Colour in small areas.** Most of each page is black text on white. No giant fat rectangles in bright colours. Vary saturation across slides. Large bars take the pale colour and small ones the dark colour. A dark block with white text once in a section.

**Tags and number boxes:** a white box with a thin black or dark outline, colour only on the number inside.

**Section labels vary:** the master's header element, plain bold text, a claim-style chart title, a bold italic lead-in, or nothing.

**Text at a normal size:** body and bullets 11 to 12 pt on a 10-inch page, chart labels 10 to 11 pt, only a key number or short key statement larger.

**Real images:** logos, product photos, document crops with the key fact framed, faces beside quotes. Each kind sparingly.

**Simple, confident writing:** like a clear textbook for a bright 13-year-old. Good enough to read aloud, clear enough for a judge who stops listening and just reads. His finance shorthand is welcome in headers and labels (tickers, ~, $1mm, $2bn, mgmt, y/y, HSD, 27E).

**Prove one argument several ways:** product, data and a primary-research quote, then a takeaway that sums up and sets up the next slide.

**Show the method** in a few numbered lines when numbers come from a model or a scrape.

**Tables:** brutalist and tight, no banded rows, low padding, first column left and the rest centred, no commentary in cells, the concluding row emphasised and tied to a stated conclusion.

**Quotes** that prove something, key phrases in the accent colour, a face for management.

**Accuracy:** every claim true and defensible. For a short, do not be positive by reflex. He does not want dedicated right/wrong pages.

**Placeholders:** for anything you cannot make well, a grey box saying what goes there and what argument it makes.

## What the user hates

- Small grey italic notes anywhere ("that is the enemy"). The one source line is the exception.
- Invented abstract diagrams ("modern art looking rectangles"), concept pictures, metaphors.
- Any graphic or sentence whose logic takes work to follow.
- Cut axes and break marks.
- Tag outlines in the same loud colour as the text inside.
- Big blocks of saturated colour; the same high-contrast treatment on every slide.
- A device used because it is easy (a dark number box, a big coloured percentage).
- Unit pictograms (rows of little squares) and progress-bar rows with a tick for an old value.
- Thin bars beside tiny rounded chips; "perfect" tables with plus and minus signs on every number.
- Slides mostly of plain black text, and text much larger than the samples'.
- Small text, and text sized to fit a box instead of the reader.
- Number spam.
- Rhetorical flourishes, neat paired clauses, short punchy sentences, "not just X, but Y".
- A short bold lead-in (with or without a colon) followed by a plain sentence that explains it.
- Bolding that is uniform or random.
- Labels with comma glosses or long uneven wording; ellipsis headers.
- Several bar charts on one slide; one chart type again and again.
- Banded table rows and default table formatting.
- Perfect quadrants, equal thirds, "chart, text under it" repeated.
- Weak grey as a default colour.
- Shoehorning: a sample slide's layout refilled with new content.
- Repeating a device because it worked or was praised once.
- Empty space left because an element stopped early.
- A bloated chart: big coloured dots, thick arrows, tinted boxes and large statements together ("bubbly and consulty"); dots where logos would do; multiples on mixed bases.
- A bar chart where a table, two panels or large numbers would say it; valuation cases on a risks or catalyst slide.
- A reward-to-risk ratio far above 3x, or a short that still makes money in its bull case.
- One device on everything (every sentence in a rounded rectangle): each kind of statement gets its own form.
- Rebuilding over his edits: diff his copy first and keep what he changed.
- Text boxes laid over a rectangle: the words go inside the shape.
- Straight quotes and apostrophes; the word "against" for a comparison; subtitles packed with numbers.
- Red frames and red numbered circles; numbered circles on a table that makes one point.
- Loose sentences under charts where a rounded box would hold them; chart titles that are not the master's header.
- Grey italic text anywhere, tables included.
- A chart drawn from PowerPoint shapes instead of a real chart.
- Pale rounded rectangles with a big dark number ("textbook claude slides").
- Thesis arguments that overlap (not MECE), or a thesis that only explains how the stock is valued.
- Slides with too little on them.
- Changing little when asked to start over.
- Line charts with hollow dot markers and a label on every point (banned outright; `user-examples/rejected-dot-line-chart.png`).
- A chart covered in little text boxes, tags and coloured labels (`user-examples/rejected-chart-with-many-small-boxes.png`).
- Arial (or any second font) in model tables. Model tables are in the deck's font.
- Model tables on every corner of a slide. They are for demonstration builds and back-of-the-envelope maths.
- A table made in a build script instead of pasted from the model.
- Commentary, "notes" or "argued in" columns in a table; a context line in a header row; labels strung out with commas and qualifiers.
- Every slide in one skeleton and one pair of colours ("table spam and random bar chart spam").
- Loose lines of text floating between elements.
- Hours of checking before he sees anything.
- Numbered circles on everything; a note under every table that repeats its numbers in a sentence.
- A header bar over every block; small text in tinted boxes; slides that are all rectangles.
- A good quote buried at small size inside a takeaway box.
- Phrases such as "comes in at", "the Street needs", "takes $Xmm off", "what the price pays for".
- Sentences that are strings of figures ("98% renewed, and 680 customers pay over $5mm, up 23% yoy"); openers such as "Against the Street's ..." or "On a ... base"; semicolons.
- A bold question or phrase heading a plain paragraph (the bold quip in another form).
- Thin vertical rules or leader lines beside a table or its notes; rows of logo-plus-sentence drawn as a list.
- Chart category labels that carry figures or run to three lines; dark marker bars laid over columns.
- Slides that are black text and hairlines on white. Model tables in any format but APPF's (navy header band, underlined column labels, black body text, indents, italics, boxed bold total, no fills): no pale blue or yellow fills, no blue input font.
- A source in parentheses anywhere in the body of a slide ("(IDC)", "(mgmt)", "(UBS)").
- A deck that is a reskin of his previous deck: the same skeleton slide for slide with new content. Each slide gets its own structure.
- Big-number callouts: a large coloured figure with a small line of explanation beside it, a strip of stat tags, a dark band of large figures with small labels. No figure is set larger than its sentence.
- Vague sentences that try to sound impressive ("auraful", corny). Every sentence names a specific thing a reader could check; the sample decks never write the other kind.

## Quality gates

**Pace comes first (his instruction of 29 Nov 2026, late):** a redo should reach him in about 45 minutes. Gates 1 to 6 and 9 still hold. Gate 7 (independent review) is now one look of your own unless he asks for reviewers; he would rather fix small things himself than wait.

These are what made the best slides of the first deck good. A slide is not shown to the user until it has passed every gate. If time is short, show fewer slides, never weaker ones.

1. **Taste loaded.** `sample-deck-notes.md`, `taste-rules.md`, the deck profile and 2-3 files from `references/gold-examples/` (with `gold-examples.md`) are read this session.
2. **Samples seen as images.** Render 3-4 relevant sample pages from `references/samples/` to PNG (PyMuPDF, about 150 dpi) and look at them before designing, and again beside the render before showing.
3. **Evidence first, from all of it.** Before any layout, send reading agents across the whole research base (and the web where useful) for the strongest true, specific facts for this section: management's own words, filings, contracts, scrapes, document crops, the model. Generic facts make generic slides. Say in chat what came from outside the folder.
4. **Argument written down.** For each slide: the one sentence the judge must believe, the skeptic's three questions, and how the slide ends on the stock (what consensus assumes, what we assume, what the gap is worth). Then 2-3 composition ideas in words; drop any that copy a sample layout or repeat a device from the profile.
5. **Native and measured.** Run `kit.check_house_rules(slide)` on every slide before saving. Real charts and tables. Every text box sized from `kit.text_w` / `kit.line_count_runs`, never shrunk to fit; numbers read live from the model with assertions; every figure on the slide traceable to a line in the script's top comment.
6. **Render and look, repeatedly.** Render with `kit/render.py` after every change and look at the PNG at full size. Expect 5 to 10 rounds per slide. Fix orphans, overlaps, gaps, empty corners, weak or loud colour.
7. **Independent review.** Send the design reviewer and the fact-checker from `references/review-prompts.md` (fresh agents, no conclusions given), and the section contradiction read before a section is shown. Fix what they find.
8. **The bar.** Put the render beside the best sample page of its kind and a gold example. If the honest answer is not "level with or better", rebuild. When two attempts at something clever fail, build the plain, clear version in the samples' vocabulary.
9. **Honest hand-off.** In chat: placeholders, estimates, anything unverified, what the reviewers raised that was not changed, and the open decisions.
10. **Learn.** File every correction the same day (taste to `taste-rules.md`, deck facts to the profile), update the profile's device list, and push the toolkit.

## Working loop

1. Read `taste-rules.md`, the sample notes and the deck profile.
2. Settle the slide's argument in one sentence, and the skeptic's questions.
3. Sketch two or three graphic ideas in words. Drop any that match a sample slide's layout or a slide already in this deck (check the profile's device list). Pick the one that explains most.
4. Build with native objects (real charts, real tables, text inside its shape) in a dated script in the pitch's artifacts folder. Never write to the user's master or to any .pptx he sent; build on a copy.
5. Render with `kit/render.py` and look at the slide beside two sample pages at the same size: type as large, page as full, colour no greater, every graphic obvious at once, nothing copied.
6. Send a fresh reviewer agent the render, the sample pages, "What the user hates" and `taste-rules.md`; for numbers-heavy slides also a fact-checker that recomputes every figure against the sources. Fix what they find before the user sees the slide.
7. Show one slide at a time where possible. In chat, list each placeholder, each estimate, and what the slides do not settle.
8. **After feedback, file every correction in his terms, the same day:** a rule about his taste goes into `references/taste-rules.md` in this skill (marked [user]); a fact about this pitch goes into the deck profile. Update the profile's finished-slides and devices list. Then save the toolkit change to GitHub (see the user's global CLAUDE.md).

## Images from the web

Standing permission (given by the user) to download logos and images for his decks; no need to ask each time. Not PDFs or documents. Respect bot-detection blocks: never work around them.
