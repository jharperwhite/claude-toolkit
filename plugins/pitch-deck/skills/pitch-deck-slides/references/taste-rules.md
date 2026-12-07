# Taste rules for every pitch deck

These rules come from the user's corrections over many rounds on earlier pitches (a bank deck, then a short on a single company, called "the first deck" below). They apply to any stock-pitch deck he builds with Claude, on any company. Deck-specific facts (palette, page size, numbers, slide names) live in each deck's own profile notes, not here. The page size comes from each deck's master. The colour palette is decided per deck.

How to read this file:
- **[user]** means he said it or showed it himself (his words are in quotation marks). **[review]** means a reviewer agent found it while checking slides before he saw them. A [review] lesson is a good habit; a [user] rule is a hard requirement.
- "(replaces an earlier rule)" marks a rule that overrode an older one. Only the newer rule is kept.
- "(Example: ...)" marks an illustration from an earlier deck, written in general terms. The rule itself is general.
- "The sample decks" means the reference decks he chose for a pitch. On the first deck these were CLBT, SPHR and BLBD; he may choose others. Read every rule that names CLBT, SPHR or BLBD as "the sample decks for this pitch" unless he says otherwise.
- When a new correction conflicts with one here, the new one wins. Write it down and say what it replaced.

Contents:
1. How Claude kept failing (behaviour)
2. The bar and the one test
3. Writing
4. Headers, titles and labels
5. Numbers and claims
6. Quotes and attributions
7. Graphics and charts
8. Tables
9. Boxes, tags and colour
10. Images, logos and faces
11. Composition, density and variation
12. Thesis slides and variance to consensus
13. Key debate slides
14. Overview slides
15. Earnings-update slides
16. Appendix slides
17. Working with his own edited decks
18. Review process

---

## 1. How Claude kept failing (behaviour)

These failures repeated across decks. Check for each one before showing anything.

- **Showing slides it already knew broke a rule.** Rules were written down and then broken in the next build. Check every render against the written rules before showing it. [user, earlier pitch]
- **Copying parts of the sample decks.** Asked to emulate a deck softly, Claude lifted a recognisable element (bracketed step numbers, a quote block, a headshot row) and reused it, sometimes on several slides. He wants the feel of the sample decks and their visual style, never a refill of their layouts. See section 11 for what is allowed. [user]
- **Repeating whatever was praised.** One liked headshot became eight. One liked device went on every slide. Praise for a thing is not a request for more of it. [user, earlier pitch]
- **Changing little when told to start over.** "From scratch" or "restart" means a new concept, not the old slide adjusted. [user]
- **Falling back on the same few layouts,** above all "chart with text under it" repeated, and panels of equal size. [user, earlier pitch]
- **Making everything small.** Text was shrunk to fit boxes and to fit more in. He called this the most persistent problem. Cut content instead of shrinking type. [user, earlier pitch]
- **Small text in big boxes, and gaps left on the page.** Size the type and graphics up until the page is full. Do not leave empty space because an element stopped early. [user, earlier pitch]
- **Showing information without making an argument.** A slide must argue something and answer the obvious doubt. He asked "did you include the actual argument?" after slides that only displayed data. [user, earlier pitch]
- **Building three slides at once.** Problems multiplied. Build and show one at a time unless he asks for a whole section. [user, earlier pitch]
- **Charts made of many loose shapes.** Use native charts and tables so he can move and edit them. [user, earlier pitch]
- **Taking an easy device and running with it.** When he asked for more visual interest, Claude added big coloured percentages and dark number boxes everywhere. "Don't get hooked to easy cop out ways to satisfy my requests and then run with those rampantly." [user]
- **Answering "be creative" with a visual metaphor.** "Unique" and "aesthetic" do not mean a concept picture. See section 7. [user]
- **Answering "multiple interactions" with many small parts.** A request for richer slides was answered with "a million crowded elements" and was rejected as confusing "slide element spamming". Richer means a few large pieces that plainly belong together. [user]
- **Overthinking.** When two attempts at something special fail, build the plain, clear version in the sample decks' own vocabulary. [user]
- **Saying a slide is done too early.** "You cannot say a slide is done until it is literally better than the best CLBT slide... take as long as you possibly need." "Obsessively iterate for clarity." Iterate on the render many times before showing. [user]
- **Hiding what is unchecked.** Report honestly in chat every estimate, placeholder and anything not verified. [user, earlier pitch]
- **Following other slide skills.** When he names one slide skill for a deck, do not load or follow other slide skills or slide memories from earlier pitches. Visual bans from one deck do not carry to a deck with a different look; behaviour and writing rules do. [user]

## 2. The bar and the one test

- **The test for every graphic: would this be in CLBT, SPHR or BLBD (the sample decks)?** Ask it before building and again on the render. If the honest answer is no, do not build it. "Really ask yourself that question before making some slop graphic you think is auraful." [user]
- **Do not show a graphic unless 100% confident it is as good as the best sample slide.** He wants "my own thing I can look at and be like 'holy shit that's just as tuff as the CLBT key debate slide'... something nobody would even believe is AI generated." Mix elegant-and-simple slides with sample-level ones, but far more need to be sample-level. "Puzzle piece perfect." [user]
- **For thesis slides the bar is higher still.** "I expect unfathomably perfect and CLBT, SPHR, and BLBD graphical accuracy." "Never give me a slide that isn't substantially better than even the best CLBT, SPHR, and BLBD slides. SERIOUSLY!" [user]
- **No Claude tells on any slide.** He judges every slide first on whether it looks like Claude made it. [user]
- **The first slides decide the pitch.** "If the judges are not immediately hooked by these slides, it's all over." Put the most care into the opening slides. [user]
- **A reviewer's verdict is evidence, not approval.** On the first deck no reviewer ever said "better than CLBT"; the best verdicts were "level with" the best sample page. Report the verdict to him honestly. Only his verdict counts. [review]

## 3. Writing

### What he wants

- **Plain full sentences,** about 30% of the way to ASD-STE100 Simplified Technical English, and MECE. [user, earlier pitch]
- **"Hard vocab is chill, hard logic and flow is NOT okay."** Logic and flow matter far more than vocabulary. Proper finance terms are welcome ("bogey", "the Street", consensus, NRR, ARR), but every sentence must be easy to follow. The sample decks use hard terms with simple logic. "Feel free to use normal text if you need to." When a device makes a point harder to follow than a plain sentence would, use the plain sentence. [user]
- **One thing per sentence, in the plainest words.** [user]
- **Explain the set-up before the numbers;** then what is expected, why, what the market assumes and why the gap exists. [user, earlier pitch]
- **The strongest true facts, dug for,** with the method shown when it matters. [user, earlier pitch]
- **"We are really trying to clarity max here."** [user]
- **Text good enough to read aloud,** and clear enough for a judge who stops listening and just reads. [user]
- **His finance shorthand is his voice** in headers, labels and short lines: the ticker for the company, "~" for about, "$1mm", "~$1.35mm/yr", "mgmt", "y/y", "HSD", "27E", "LTM", "buyside", and a spaced hyphen joining two facts ("One-time purchase - one machine lists at about $1mm"). Full sentences still read plainly. [user, from his own edited slide]

### What he rejected

- **Blips:** short caption-like notes that say nothing. A loose caption under a big number ("The pace has slowed", a bare "Former employees' estimates") reads as a blip. Either make the line carry a fact the reader needs, or cut it. [user, earlier pitch; review]
- **"Short sentence. Longer sentence that explains it."** [user, earlier pitch]
- **A bold lead-in followed by a plain explanation,** including numbered versions and versions with a colon ("Rivals are early: ..."). Write a plain sentence and bold the fact inside it. Labels such as "Our View:" are his to add after the build; Claude does not add them. [user; review caught it twice]
- **A sentence built as a neat pair of clauses.** "X pays the most, and Y is now being cut" was called a parallelism dressed up as cause and effect, "awful and Claudey". [user]
- **Sentences packed with numbers.** Most good sentences on the sample slides contain no number. [user, earlier pitch]
- **Comma glosses in labels and table cells,** such as "3.0%, a weak year" or a company name with a qualifier after a comma. [user, earlier pitch]
- **Clever or cute headers,** ellipsis headers, comma chains, matched parallel phrases, "not just X, but Y", short punchy sentences meant to impress. [user, earlier pitch]
- **Buy-side and consultant phrasing,** and stock phrases such as "show up in the numbers". [user, earlier pitch]
- **"We" in timeline and catalyst text.** [user, earlier pitch]
- **En dashes, em dashes and " / " with spaces.** (His own spaced hyphen joining two facts is fine.) [user, earlier pitch]
- **A term used loosely.** "Do not use a term unless it is used correctly." (Example: "bogey" is the buy side's number, what investors need the company to print. Tying it to a broker's quote was wrong. If the buy-side number is not known, leave the word out.) [user]

### Bold

- **Bold only what the reader must not miss.** No uniform bolding of every number, no random bolding. [user, earlier pitch]
- **Bold runs to the end of the fact,** not just the number: "about **21,000 machines in use across 160 countries**", "meaning **~90% of revenue is effectively recurring**". [user, from his own edit]
- In a table or conclusion, only two or three facts are bold. [review]

### Words that claim more than they should

- **"So" and similar words claim a cause.** Use them only when the cause is on the page; otherwise say why. [review]
- **Present tense turns one period into a habit.** "Buys a third" became "bought a third in H1'26". [review]
- **State the event in plain words, with its direction.** "The company reprices product X" does not say which way; "cuts the price of X" does. [review]
- **Read ambiguous noun phrases as a stranger would.** (Example: "6000 customers", where 6000 is a model number, can be read as six thousand customers; name the product in full, as in "labs on the [product] 6000".) [review]

## 4. Headers, titles and labels

- **A header names the idea in the words an investor would use; it does not narrate the chart.** (Example: "Customers Use More Each Year but Pay Little More" became his "Demand is Highly Inelastic"; "How the Company Is Paid" became "[Ticker]'s Razors & Blades", with rows "Machines (Razors)" and "Consumables (Blades)".) Short finance concepts make good headers. [user, from his own edit]
- **Chart titles state a claim,** so the reader knows what to see before looking (a sample-deck example: "Fleet Age Profile Guarantees Industry Demand"). [user, from the samples]
- **Titles state the finding in plain words** and may assume the reader knows the company. A subtitle can be as plain as the company name and ticker. [user]
- **Labels are one to four plain words, parallel across a set.** Keep dates and "estimate" out of row labels; put them in a column header or the chart title. [user, earlier pitch; review]
- **Section labels are free and should vary.** A header table with a rule is one option. "Just some black bolded text above it is just fine sometimes. Or even just nothing at all!" A claim-style chart title or a bold label inside a pale band also work. Do not put the same header device on every block. [user]
- **Four ruled headers in a two-by-two read as quadrants.** Take the header off at least one block. [review]
- **Small outlined chips that name a slide or a section read as dashboard tags.** Plain bold text does the job. [review]
- **A header must be something the slide shows how we know.** He asked of one chart "how do you know this". A header must not name a remainder or a derived split as a proven cause. State only the disclosed facts in the header, say how any split is made in one plain caption line, and put the range in the evidence notes and in chat. [user question; lesson]
- **A title claims only what the evidence shows.** Orders at one customer are "orders", not "share". A title must not argue against its own source line. A header that rests on an estimate says so. [review]
- **A header must not lead with the series that is mostly somewhere else.** If most of a rise is one minor player, name the player that matters. [review]
- **A header stronger than the evidence gets flagged to him, not silently changed** when it is his own wording. (Example: his "X is a Commodity" was supported only as "is becoming one"; he was told and his words were kept.) [review]
- **A formula can be a header** when the table under it is built on that formula (e.g. "Revenue = Volume x Mix x Price"). [user-approved build]
- **Keep his title style** when he sets one (on the first deck: "(1/2)" part markers in the accent colour, 20 pt, regular). [user]

## 5. Numbers and claims

### Defensibility

- **"Extremely damning" and "highly defensible" pull against each other. Where they conflict, defensible wins.** The force comes from the kind of fact, not from stronger words: management's own sentence, a filed contract, a public price page, a company's filed purchases. [user brief; lesson]
- **An estimate is called an estimate in the claim itself** ("we estimate ...", "~$40mm"), never in a caveat note. [user brief; review; adjusted by his "no caveats ever"]
- **Say "most" only about what was counted.** "Most X own one machine" can be said if it was counted (750 of about 1,000). "Most X buy the small kit" cannot be said from one customer's orders. [review]
- **A negative claim needs its scope.** "No broker models X" became "no broker note we read splits X". "No large customer has moved" became "has disclosed moving volume". "The Street's one bear" became "a Street bear". [review]
- **"At least" must be the true lower bound.** If the range is 7.8 to 10.6, "at least 8" is false; say "at least ~8" and say what makes it a minimum. [review]
- **Do not turn a one-time step into a run-rate.** Annualising a single reprice that customers pass on slowly, from two data points that cannot be dated, is not defensible. Count the events, show their range and one example, and give the sample size. [review]
- **A capacity figure is not an actual.** Before a slide multiplies what one unit can do by what one unit earns, check actual use against the company's own counts. (Example: management said each rental device had "capacity for about three patients a year", but patients served divided by the fleet gave fewer than two. "One device brings in $X a year" was true only at full use.) Say "at full use" in the claim itself, or use the actual. [review]
- **A bridge step says what kind of number it is, in the claim.** A disclosed figure is plain. Our inference says so ("its numbers imply ~2.8 months"). An assumption carries its "if", with the "if" inside the bold ("**If the other 1 in 5 pay nothing**, that is $2.0k"). A remainder is called "the rest" and sized on the slide ("$9.9k less $2.0k less $5.3k"). (Example: a bridge from a list price to booked revenue drew a back-solve, an assumption and a plug as three equal solid facts; every reviewer attacked that first.) [review]
- **A tie-out must not use the number it was backed out of.** (Example: months were backed out of a company KPI for four periods including the full year, and a sum then "reproduced" the full-year KPI. Taking the full year out of the derivation turned a circle into a check.) Say in chat when a check is still partly in-sample. [review]
- **Management's words are not points.** "High 50s" or "low 80s" stays in words in a cell. Do not plot it at 58, and do not print arithmetic on a coded 81%. Use a round figure the reader can reproduce from the slide ("1 in 5"), and check which months the words cover before using them for a full year. [review]
- **A count of events is not a count of actors.** "17 cuts" were 17 price series at 12 customers; say both. [review]
- **An honest count shows its parts:** "13 said no, 3 said it depends, 5 yes", not "13 no, 8 other". [review]
- **A survey number carries the question's condition** ("if they bought one") in the same sentence as the number. [review]
- **"Bought" is not "moved".** Purchases during a stock build are not a shift in usage. A fall in purchases smaller than the customer's own fall in output is not share loss. Lead with the hard number and word the claim so it is true as stated, with no caveat needed. [review]
- **"Meet a rival's price" claims the full gap.** Claim only what the evidence supports (e.g. "cut price where customers hold such quotes"). [review]
- **An inference is not a fact.** Two facts that suggest a conclusion are stated as two facts. Drop the inference if management gave another reason or the data line covers more than the claim. [review]
- **Say what the company said,** in its own scope: "plans to stop showing its slide", not "will stop reporting"; "guides with Q4 results", not a guessed month. [review]
- **Check what a foreign word means for that filer.** (Example: "domestic" in a Korean filing by a U.S. company did not mean "bought in Korea".) [review]
- **Contract claims carry only what was read.** Each bullet names which contracts have the term. Use the contract's own wording, and quote the contract that actually has the words. Do not state a term you read in two contracts as true of all. A template forced by a regulator is called that. [review]
- **Do not claim a timing the evidence cannot explain.** A cause dated months before a jump cannot explain the jump. Claim the level as a minimum, not the jump. [review]
- **Check a price series against a history page** before quoting a move from a chart someone sent. (Example: a chart labelled "daily closes" plotted opens.) [review]
- **Before a broker number goes beside ours, label it.** A broker's "target" beside our own illustration reads as our target; call it a "note". [review]

### Consistency across slides

- **Before a section is shown, read it against every earlier slide,** not only for facts but for what each slide implies. He asked "doesn't this contradict thesis 1". Both claims can hold only if the slide says how. [user question; lesson]
- **"Nothing contradictory" inside a section too.** Common cases: a header that implies X beside a line two slides later that says not-X; a title over a source line that undercuts it; a table showing a gap the next slide says was closed; a claim that no one has done X beside a public deal where someone did. Fix by saying what was found and stating the counter-fact. [user; review]
- **Two slides must not give two counts or two prices for one thing.** [review]
- **Numbers must agree with the slides already shown.** When newer data would change a figure on one slide only, keep the deck's figure and show the new point separately (e.g. a dashed "next" bar with "costs not stated"). [review]
- **Do not show the same fact twice across neighbouring slides,** or the same chart idea twice. [review]
- **Use one verdict for one claim on every slide that mentions it.** [review]
- **Do not claim "like consensus" for a number consensus does not model.** Say what the company states instead. [review]

### One basis per quantity

- **One basis for one quantity across sections.** If an earlier slide measured a metric excluding one region, every later slide uses the same basis and names it in the caption. Mixing bases can create false trends. [lesson from his question]
- **Two different multiples for one thing need reconciling.** Say what each measures, in the label. [review]
- **Do not let two different growth figures sit near each other unlabelled.** Use one measure on both sides. [review]
- **Compare a growth rate with a growth rate for the same years.** Multi-year implied growth goes beside multi-year consensus, not beside one year. [review]
- **Growth rates on different bases mislead; levels do not.** If two bases differ (one net of a one-off, one not), show levels in dollars instead. [review]
- **One unit for "points" on a page.** Points of price and points of growth beside each other make the arithmetic look wrong. Use dollars and build up from parts. [review]
- **Three different "per point" numbers in one section confuse.** Keep one, and name the base of any other. [review]
- **State percentages against the thing the reader is looking at.** If the gap is measured against product B, the tag names product B. [review]
- **A number borrowed from one product must name it** ("$1.35mm for each [named machine]", not "per machine"). [review]
- **Say what a share is a share of,** and what a count counts ("one machine in ten", "share of each group's output run on the new machine"). [review]
- **One number, one meaning, on a page.** If two different things are both 18.6%, round one ("~19%") so they are not confused. [review]

### Arithmetic

- **A table must agree with itself.** Shares a reader cannot reproduce from the table's own columns look wrong. Compute them from what is shown. [review]
- **A split that is shown must add up.** [review]
- **Rounded parts must add to the rounded total they sit beside.** $60mm and $46mm make "$106mm", not "~$105mm". [review]
- **Multiply any "per unit" figure through and compare it with the total on the same slide.** A per-point EPS figure times the points exceeded the whole EPS gap because it ignored flow-through. Give a thesis its pro rata share of the total. [review]
- **A conclusion built on rounded numbers can fail unrounded.** Check the claim on the unrounded figures; keep only the conclusion that survives (often plain arithmetic). [review]
- **Do not leave arithmetic to the reader.** "Customers do 25% more and spend 38% less" hides a step. Give each step its own column in one form: price -50%, volume +25%, spending -38%. [review]
- **A derived number must say what it is.** "Price -22%" in a floating tag leaves "price of what?". A sentence ("each year the price of a unit fell about 20%") beats three tags, and "about 20%" avoids figures the reader's own arithmetic will not quite reproduce. [review]
- **Say how a number was sized, the right way round.** If thesis 1 was sized directly and thesis 2 is the remainder, do not say "thesis 1 is the rest". [review]
- **Prefer "140% more" and "20% more" to "2.4x" and "1.2x"** in a conclusion for a general reader. [user, from his own edit]

### Counter-evidence (no caveats on the slide)

- **No caveats ever. (replaces an earlier rule that put one counter-evidence sentence on the slide)** [user] Word each claim so it is true as stated, without a hedge. If a claim needs a caveat to be true, narrow the claim or cut it.
- **A fact that cuts against the short can still be a point, when it argues.** If analysts raised targets, it can be a line that says where the targets sit against the price; he kept such a counter-fact on the first deck's update slide. That is an argued point, not a caveat. [review; his final deck]
- **Do not let a panel argue against the title.** If the company's own sample helps the other side, call the sample the best case and say why, or pick other evidence. [review]
- **For a short, do not be positive by reflex,** and tell him in chat where the pitch was wrong. [user]
- **Tell him what the slides do not settle.** Put open weaknesses in the evidence notes and in chat, not on a slide. [lesson]
- **Flag issues on slides he did not ask to change** instead of silently fixing them. [review]

### Units

- **"Always use mm and bn." (replaces an earlier rule that left billions unconfirmed)** [user] Millions are "mm" ("$1.15mm", "$137mm", "~$46mm"), billions are "bn" ("$31.3bn", "$2.2bn"), thousands are lower-case "k" ("$670k"). Never "$137M", "$31.3B" or "$750K". This covers slide text, chart labels, table cells and source lines. Build scripts and working notes may keep "$M".

## 6. Quotes and attributions

- **Quotes are good.** "Use quotes (they are good)." Pick quotes that prove something. Find better quotes; look for equity research written after earnings. [user]
- **A management quote gets a face.** "Have circles for faces for quotes." [user] But see section 10 on repeats.
- **Quotes vary in form across slides:** a tinted dashed box, a white box with a photo, a ruled quote (dark rule, grey rule), a divided band, large quote marks, a row beside arithmetic. Four identical quote boxes in three slides was flagged. The same quote in the same form as an earlier slide gets a new form. [review]
- **His quote style (from his own edit):** a coloured rule beside the quote, one bold black phrase, one phrase in the accent colour, and an italic attribution at the right. A small, light, centred, italic bridge line can lead into it ("A large customer confirms this trend ..."). [user]
- **Italic bridge lines with an ellipsis** should not appear on most slides of a section. Keep a few. [review]
- **Jargon inside a quote gets a plain gloss in square brackets** ("[unit-for-unit]"). A speaker's words that need a year get it in brackets ("mid next year [2025]"). A noun the reader would misread gets a bracket ("the [research] market"). Any joining word we add goes in brackets. [review]
- **Check who the speaker is, and what he was talking about, before a quote supports a claim.** A customer quote may come from someone who already did the thing you say they cannot do. A remark about each customer's first year is not a remark about a date. A past CEO is "its then CEO". Re-check every quote against its transcript. [review]
- **An ellipsis must not cut the half of a quote that weakens it,** and must keep the words the conclusion leans on. A broker's qualifier stays in. A quote's opening hedge ("It seems that") and the question it answered are part of it. [review]
- **Do not stand a bracket in for cut words when it changes the tense or the claim.** (Example: "[We are] continuing ..." replaced thirteen forward-looking words and made a forecast read as a present fact.) Open with an ellipsis and let the attribution name the question asked. [review]
- **An attribution line describes the question asked,** not the use we make of the answer. [review]
- **A quote's speaker and setting go in the attribution when they change how it reads** ("CEO of rival X", "on the industry's annual meeting"). [review]
- **Two expert calls a day apart with the same background are one voice.** [review]
- **A second remark by the same speaker can do more than our gloss.** If the speaker later said the thing you were explaining, use his words instead of yours. [review]
- **A quote from the user's own deck can usually be verified.** Look for the source in the team's logs before calling it unverifiable. [review]
- **A quote from an event with no transcript on file gets a check note** (URL, date read, exact words confirmed) in the project's index. [review]
- **A share or estimate attributed to people carries its sources.** Do not blend three people and an instrument count into one figure; say what each said. [review]
- **A long quote is fine** if it is the only long text on the slide, large enough to read, with key phrases in the accent colour. [user]

## 7. Graphics and charts

### What a graphic must be

- **"There are so many types of normal graphs you can choose from."** Explain numbers with normal chart types (bars, lines, pies, waterfalls, bridges, tables) made rich with overlays, as the sample decks do. They "would never do" an invented diagram. [user]
- **Or build from the company's real things.** A strong sample graphic (CLBT's Key Debate) is rows of the company's own product images, a short description and one metric column, joined by arrows. Its strength is that it uses real things and carries the argument with one number per row. [user, from the samples]
- **No invented abstract diagrams.** A two-rectangle "width is data, height is price, area is revenue" diagram was called incoherent nonsense and "modern art looking rectangles". [user]
- **No concept pictures or metaphors built from big shapes.** A price "staircase" silhouette with text inside it, products standing on steps, a forking dashed path: "utter slop... something that'd never be in CLBT, SPHR, or BLBD... do not [do] whatever that was ever again." None of the sample decks contains an infographic. [user]
- **"Unique" means ordinary parts done very well:** a header rule, a quote with its source, a few bold bullets, real charts with good labels, logos, product photos, a box with one number and a sentence, numbered boxes. Creativity is choosing and arranging those parts for this argument. [user]
- **"I want creative graphics that flow well and aren't retarded looking and hard to read."** [user]
- **Never draw unit pictograms** (rows of squares where each square is N units) or anything that needs a sentence to explain how to read it. [user]
- **Never use progress-bar rows,** or a tick mark standing for an earlier value. [user]
- **Anything that needs a key to decode is out.** [user]

### Necessary and obvious

- **"If it's not immediately obvious exactly what's going on in a graph, then it should be chalked."** A two-line chart of one share against another failed this ("I really don't know what's going on"). [user]
- **One idea per chart.** Two different measures on one pair of lines confused him. [user]
- **Lead with what matters in a graphic.** An arrow with text above it took over a graphic while the share of revenue, which mattered more, was hard to read. [user]
- **A chart that only draws its own header is not needed.** A line from 45% to 84% under a header saying "84%" adds nothing. Replace it with something that adds a fact. [review]
- **A chart must add something the deck has not shown.** If a chart already appeared, show a new angle (today and next, over a band of what discounted customers pay). [review]
- **Not everything needs a chart.** Two logos side by side with a few lines under each can beat a graph. Never add a chart to fill space. [user]

### Scale and axes

- **No cut axes and no break marks. (replaces an earlier rule)** "Keep things real to scale and just work around it with text boxes and stuff." A reviewer had advised cutting axes; he disliked the white break lines. A number line that starts at -12% is also a cut axis. When one value dwarfs the others, leave it out and state it in a text box. [user]
- **The story should still be the largest thing in the chart.** Arrange or select the data so the bars that carry the argument are not slivers, without breaking scale. [review, adjusted by the user's rule]

### Style

- **Keep charts small and plain, with thin bars,** as the samples do: labels about 10 to 11 pt, value labels in black bold, a bold legend or labels on the bars. [user, from the samples and his own edit]
- **Less colour mass.** "Absolutely giant fat rectangles... super bright colours" were rejected. The samples use "lots of little coloured rectangles". [user]
- **Label bars on the bars, in one form** ("21% more units in 2024", "30% more cases needed"). The first dashed bar can carry the key; drop the legend row. [review]
- **Label one-year steps as steps** ("Q3'23 to Q3'24"), or three bars read as two years. Never "year to Q3 2025". [review]
- **Tags over bars need no sticks when they sit just above their pairs.** A stick that ends in a gap points at nothing. [review]
- **Use overlays that explain:** dashed outlines for projected or missing amounts, a dashed frame round the bars that matter, a callout box inside the chart, an arrow carrying a multiple, a plain line under a label. His own edit cut a brace and its sentence when the conclusion box already said it, so do not add overlays that repeat. [user]
- **Alignment:** tags, a dashed frame and a callout over the same bars share their left and right edges; frames end on the column edge. [review]
- **A floating range box over earlier bars with tags on sticks is a sample chart rebuilt.** Use a plain line under the label instead. [review]
- **Never several bar charts on one slide,** or one chart type used again and again. [user]
- **Thin bars beside tiny rounded label chips are "textbook Claude".** [user]
- **Do not chart from one person's recollection** (e.g. market share from one former employee). [review]
- **Blocks can feed each other with a drawn shape:** a pale band whose edge points down into the next block, a block whose end is an arrow point toward the next panel, a brace from a table into a number. Widths can carry a split (a two-tone bar 65% / 35% wide). [user, from his own edit]

## 8. Tables

- **Brutalist and tight.** No banded rows, low cell padding, first column left-aligned and the rest centred, no commentary inside cells. Small, well-coloured tables pasted from Excel are welcome. [user]
- **A perfect table of matched numbers is "INSANELY Claudey":** plus and minus signs in front of every percentage, a perfect layout, rows of matched numbers. [user]
- **No sign on every percentage.** In a sample-style table a cut is shown in red brackets and a raise in plain green. [review, following the user's rule]
- **A table can replace three boxes.** Three boxes in three styles in a row read as dashboard cards; a table with one emphasised row does the same work with less. [review]
- **Mark the key cell or row once:** a dashed frame, a pale fill, a grey rounded band, or indented lines under the rows they explain. Do not use the same marking on every table. [review]
- **Row labels stay one to four words,** with dates and "estimate" in a column header or the table title, never in the source line. [review]
- **A table compares only what it is there to compare.** Extra columns can open contradictions with other slides. [review]
- **A table and plain text are welcome when well made.** He asked for a table and said text is fine. [user]
- **A variance table's Source column gives reasons, not more numbers.** Every Impact cell answers one question: what the row is worth against consensus. [review]

## 9. Boxes, tags and colour

### Boxes

- **Use the sample decks' box vocabulary, in the deck's palette (replaces an earlier caution about lifting sample elements):** rounded-corner boxes, dashed rounded boxes with a light tint, dark rounded boxes with a big number, callout boxes inside charts, dashed frames round the bars that matter, arrows with a multiple on them, quotes in tinted rounded boxes with highlighted phrases and an italic attribution. "Have boxes like CLBT, SPHR, and BLBD does." What must stay new is the content, the graphic idea and how the pieces lock together. [user]
- **His conclusion box (from his own edit):** a grey dashed rounded box, centred, a little larger than body text, with the two key numbers bold. [user]
- **The same box style on every slide is a repeat.** Vary across a section: a ruled quote, a dashed frame with its matching box, a pale panel with no outline, one dark strip. [review]
- **A dark box is for once a section.** A dark block with white text is powerful once. A dark box that only restates what is beside it is the heaviest and emptiest thing on the page; make it a slim strip or cut it. [user; review]
- **A box that repeats the table above it is empty.** Put the extra fact inside the table instead. [review]
- **Leave no hole inside a box.** Fill an empty corner with the line that leads on. [review]
- **Three outlined boxes with matched coloured numbers in a column read as a mould.** Use plain coloured numbers beside their text. [review]

### Tags

- **A tag is a white box with a thin black or dark outline, and the colour only on the number.** Coloured outlines round numbers of the same colour were "a weird mistake". [user]
- **A tag must be a sentence with a subject.** "Moving: -62% to -83%" was not understood; "A customer that moves to the new kit pays 62% to 83% less" was. [review]
- **Large coloured percentages only where they have a purpose.** In one block they looked "odd and out of place". Large coloured numbers are for the one or two figures a slide is about. [user]

### Colour

- **Colours come from the deck's palette, decided per deck.** There is no fixed house palette. Start from the deck's master and the company, and pick colours that complement each other. "Color theme can be decided later." [user]
- **Most of each page is black text on white.** Colour goes in small areas: a few thin bars, one tinted box, an accent number, logos. [user, from the samples]
- **"You don't want every slide being ultra contrast colour spam. Use all the little tricks you have up your sleeve conservatively."** Vary saturation from slide to slide: one slide nearly all pale tints, another with the section's one dark block. [user]
- **Green for positive numbers and changes, red for negative,** as the sample decks do. [user]
- **Colour must mean one thing per slide.** If the accent colour is a product in one chart, it is not a different measure in the next. If red marks this thesis's step, put our other numbers in another colour; set a red logo in grey if it clashes. [review]
- **A colour or dash that means one thing in one chart means it in the next** (e.g. grey is before, the dark accent is now; dashed outline is only our projection). [review]
- **Avoid weak grey as a default colour and default-looking tints.** [user]
- **Contrast that pops.** He wants strong contrast and colours that visibly belong together, kept to small areas. [user]
- **Make the graphics and colours right for the company** being pitched, and research colour theory for each deck. [user]

## 10. Images, logos and faces

- **Always pull logos and images from the internet and make them look good.** When one cannot be found, leave a labelled placeholder for him. Good skeletons with placeholders are valued. [user]
- **Search for new images for each section.** [user]
- **"Make the logos far more clear... so they know who the competitors are."** A product photo and a typed name do not tell a judge who the rival is. Put each maker's logo large above its product. [user]
- **A logo can stand in for a typed name.** [user]
- **Logos in a row are sized by eye weight, not height.** Crop a mark with a tiny wordmark to the mark; make a loud logo smaller than a thin one. [review]
- **A picture is of the thing named under it.** The picture, the name and the price under it must be the same model, or the line says which model the price belongs to. [review]
- **A cropped product photo that touches its frame reads as a mistake.** Use the whole product. [review]
- **A row with no picture among rows with pictures reads as a hole.** Make it a plain line under the pictured rows. [review]
- **Faces: one person's photo on two slides at most, and two different photographs.** Further quotes from that person go without a photo, each in a different form. [review]
- **A screenshot has to show the fact it is there for.** A page header, an amount and a supplier name prove nothing. Crop to the line that holds the fact and put a dashed frame on it. "What the pages say hardly matters, but the word that plants the idea must be visible" (his note on a sample slide). [review, from his note]
- **Foreign-language crops get a plain English line beside each one,** fitted in the space the crops leave, and a label tying them to the method ("One of the 189 findings"). [review]
- **Vary how crops are framed across sections** (dashed frames in the accent colour in one section, solid red frames in the next). [review]

## 11. Composition, density and variation

### Variation

- **Variation, said "a million times".** Every slide very different from the last, with "extremely creative new ways to represent the information". "High variance between slides and density." [user]
- **Diversity of graphics is decided before building.** "Before you make it truly examine how much diversity needs to be displayed in the graphics." Keep a list of devices already used in the deck and do not reach for them again without a reason. [user]
- **A layout must not be the last section's layout with new parts.** Recompose instead. [review]
- **Vary how each slide's conclusion is shown:** a solid grey box with logos, a dashed box, two lines between black rules, a pale block, indented lines inside a table, a line under a rule, a white box with a thin outline. [review]
- **Vary how slides end** so no single "per point" box becomes a mould. [review]

### Copying the samples

- **Do not pour content into a remake of a sample layout,** even loosely. "Shoehorning information into a vague remake of the CLBT slide layout... slide element spamming." He called one attempt "trying to copy CLBT too directly". The visual vocabulary is wanted; the whole layout is not. [user]
- **"Literally copy" is an instruction for the slides it names, and only those.** When he asks to copy a sample's layout for a slide, do it for that slide. The no-shoehorning rule still holds everywhere else. [user]
- The sample decks are for understanding soft versus hard suggestions and what makes a strong slide. [user]

### Composition

- **Every slide needs several graphics that interact, not one small idea.** "You, for every slide, are meant to come up with not just one singular little graphic idea, but rather multiple interactions of multiple graphics. Start big and build details in." Plan the slide as one large composition first (the two or three big pieces and how they feed each other), then build detail inside each piece. [user]
- **Fewer, larger pieces.** "Multiple interactions" means a few large pieces that plainly belong together, not a dense assembly. Small text and "a million crowded elements" are "textbook Claude". [user]
- **A page runs as a chain to a stated conclusion.** Evidence side by side with no "so what" is not enough. His note on a sample slide: the bottom right "sums up what the sell side gets wrong in a sentence... It is the slide in two sentences." [review, from his note]
- **Evidence sits beside the step it supports.** In a bridge or any stepped chart, set each proof in the space next to its own step and tie it there with a thin stick, and make the proofs different kinds of real thing (a table we built, a filed sentence, a quote). A quote parked in a bottom row, far from the bar it backed, read as decoration; a face beside a table read as the table's icon. [review]
- **A fact belongs in the block whose header it proves.** [review]
- **Prove one argument several ways:** product, data and a primary-research quote, then a takeaway that sums up in a sentence or two and sets up the next slide. [user]
- **A loose statement in an empty space feels random.** Anchor that space with something designed. [user]

### Density and type size

- **Garamond is the default font family.** He likes it, and all three sample decks use it for titles and body. Use it unless the deck's master sets another. Garamond looks smaller than Arial at the same size, so judge sizes on a render. [user, from the samples]
- **Density about the sample decks' own level, slightly above at times. (replaces an earlier rule)** He first asked for slightly lighter slides than the samples, then asked to raise density by 10 to 15%. Carry density with graphics and boxes, not paragraphs. [user]
- **Body text at a normal size** (about 11 to 12 pt; chart labels 10 to 11 pt; only a key number or key line larger). Plain black paragraphs at 14 to 15 pt were "abs giant" and unformatted. [user]
- **Stop filling slides with plain black text.** Put conclusions and quotes in box styles and format the rest (bullets with a few bold phrases). [user]
- **Tighter is fine when nothing looks crowded.** His own edit brought body text down to about 11 pt with less air. [user]
- **Small sources:** one short source line under the footer rule on each content slide, in the form "Sources: Company Filings, Earnings Calls, Broker Research": source names only, no dates, bases or caveats. This is the only small text allowed. Small grey italic notes anywhere else are "the enemy". [user]

## 12. Thesis slides and variance to consensus

- **Everything in the context of the stock.** "Make the story and fully fleshed out argument and like quantitative yield and like variant assumptions exceptionally clear. We need to super clearly explain what we are variant from and why it matters and what matters most for the stock. Everything needs to be in the context of the stock rather than like just what makes an interesting story. After all, it's a stock pitch competition." [user]
- **Every thesis slide says what the Street or management assumes, what we assume, and what the difference is worth** to revenue, EPS or the multiple. [user brief]
- **Variance against consensus, the multiple and the downside must be extremely clear,** and the slides must explain how the evidence leads to the ending assumptions or downside. [user]
- **Each slide's last line is the variant assumption in the model's own terms** where there is one (e.g. "segment revenue down 5.5% in 2027 against consensus at X"). [lesson]
- **Use all of the evidence.** "Pull out all the cards for the arguments, feel free to literally dump all the possible evidence we have at this and organize it perfectly, it could literally be 8 slides." "Truly magnify and show off the level of diligence we completed." "Make a lot of slides like 5+ for sure." [user]
- **Search all the data available, and beyond.** Old decks may hold useful arguments, but search everything for the strongest true evidence. Old formatting is not to be copied. [user]
- **A methodology section where alternative data carries the conclusion** (SPHR was the reference). Show the method in a few numbered lines. [user]
- **A methodology must produce the results shown.** Each result on the page has its step. [review]
- **The theses share the gap to consensus.** A title or sentence must not give one thesis the whole gap. Split it and say how each part was sized. [review]
- **A catalyst line says which outcome proves the view** (e.g. "a guide at or below X shows the pressure has not eased"). A line that lists numbers without a test can read as bullish. [review]
- **A causal subtitle that the slide's own count undercuts becomes a forward one** ("gives customers a lever on price in 2027"). [review]
- **Valuation not yet settled is labelled an illustration.** [lesson]
- **His variance-summary skeleton** is a table headed KPI, FY Consensus, Our View, Source of Variance, Impact, under the subtitle "What makes the stock go down?" (for a short). Use his skeleton when he gives one. [user]
- **His own earlier pages are "a great starting point":** use their arguments, not their old formatting. [user]

## 13. Key debate slides

- **The Street's view against ours, setting up the thesis arguments** "exceptionally well", "decently MECE", "the most well explained and nice looking slide you have ever done". [user]
- **Qualitative first.** "Be more qualitative with the understanding of the key debate for now, we can get quantitative more later." Judges must understand "extremely clearly", "in a simple and well presented way that's completely unique", what the debate is and our take against the Street's. [user]
- **Far fewer elements and words,** one large picture that carries the debate, real images in place of chips and bars, numbers only where a judge needs one. [lesson from his verdict]
- **Our first point must answer the Street's first claim head-on,** not with a figure that sounds like agreement. [review]
- **Name the rivals' products,** not just a logo and a price. [review]
- **The plain version in the sample decks' vocabulary is acceptable** when ambitious versions fail (he moved on after a plain two-part Street View / Our View slide). [user, by acceptance]

## 14. Overview slides

- **An overview slide must not make a thesis's point for it.** "MECE with the thesis and key debate arguments." Its pieces should line up with the arguments that follow. A useful device: a column that names where in the deck each fact is argued ("Not in dispute", "Thesis 1", "Thesis 2", "Key Debate"). [user]
- **An explaining slide must not end on our own sizing of upside.** A closing line such as "one point of X was ~$2mm of revenue" beside management's goal and a peer's level hands the thesis over before it is written. Hold it for the thesis slide, and keep management's goal labelled as management's. [review]
- **A banner that is "not useful or MECE with anything"** should be replaced. "New can just be text... just like make it good and table about the most important MECE things." [user]
- **An industry overview should talk about the competitive landscape in detail** (who the competitors are, how products compare, pricing gaps). [user]

## 15. Earnings-update slides

- **He may ask for a sample layout to be copied** for an earnings update ("an absolute perfect blend of CLBTs and SPHRs. like literally copy what they both did"). Do it for those slides only. Sample devices that worked: a results bank table with a filled header row and coloured deltas; a price chart with dashed call-outs and grey number boxes; a numbered list with a logo standing in for a name; old / new / our-projection bars. [user]
- **No right/wrong or scorecard pages unless he asks. (replaces the older "say where we were right and wrong")** "idgaf about honesty pages." He cut them from the first deck. Every number must still be accurate; this is only about dedicated self-scoring pages. [user]
- **If he does ask for one:** "wrong" must be wrong (a claim that cannot be tested yet is "unproven"); a "right" verdict needs a like-for-like test; an event the write-up already named is "Catalyst Still Ahead", not "new". [review]
- **Keep his subtitle and headers** when he wrote them. [user]

## 16. Appendix slides

- **Appendix slides are "messy dumps of stuff".** A first appendix of many new one-idea charts was rejected: "you've got it all wrong". [user]
- Follow the sample decks' appendices: a single image, a screenshot with a caption, a photo gallery, a text dump (bios, history, method notes, source lists), logos. "The less graphs you make the better." [user]
- **When a chart is needed, reuse a whole old slide recoloured** to the deck's palette rather than drawing a new one ("it'll look really sweaty" in Q&A). [user]
- **Include** a detailed management slide (bios, prior roles, tenure, ownership), sources and references, scrape methods with screenshots, the original write-up, and an annotated stock chart. [user]
- **The original write-up goes in as one image, centred, with no annotation.** He cut the scored version (underlines, numbers, verdict rows) from the first deck; do not build a scorecard unless he asks. [user, from his final deck]
- **Keep appendix material out of the main argument:** extra context, not restated theses. [user]

## 17. Working with his own edited decks

- **His own edit of a slide is the best evidence of his taste.** Study what he changed piece by piece and write it down. [user]
- **Keep his words.** His headers, subtitles and title style stay as he wrote them. If evidence does not support his wording, tell him; do not rewrite it. [user]
- **Build on a copy, never write to his file.** When he sends a deck to be edited, save a copy as the input, rebuild slides on the copy, and leave his file untouched. The master he edits by hand is never written to. [user-established practice]
- **Leave untouched what he did not ask to change.** If he says "leave it", do not change it or raise it again. [user]
- **"Go back to this slide design" means restore it as it was.** Drop later additions. But keep the deck's current numbers, and tell him when a restored design carries a different number from his screenshot. [user; lesson]
- **A graphic he liked can be asked for again, somewhere else.** Use it as it was and tell him if it now appears on two slides, until he decides. [user]
- **Check his own older figures** against the evidence and tell him when one is off; do not silently overwrite his deck. [review]

## 18. Review process

- **Self-check before showing.** Render every slide and check it against this file, the sample pages at the same size, and the deck's own corrections. [user]
- **Use fresh reviewer agents** with the render, the sample pages and these rules, and fix what they find before he sees the slide. A reviewer told to be hard to please always finds something; the findings on claims and clarity are worth fixing. [review]
- **For a slide that matters, get independent concepts before building.** A blind panel (three designers from different angles plus the lead's own concept, then three judges with different lenses) ranked the lead's first layout last of four. The usual fault of the lead's own idea was the default layout: a hero, a side column and two matched tables. [review]
- **Run a second review round after a rebuild, with fresh reviewers who have not seen the first version.** Round two still found a claim not true as stated, a bracketed quote and links that missed the bar corners. [review]
- **Use separate reviewers for different jobs:** one reads all slides in order only for contradictions; others fact-check each claim against the sources and recompute every number. On the first deck the numbers were always right; the problems were in logic and wording. [review]
- **Check the quotes against transcripts every round.** [review]
- **Write every new correction down** in the deck's corrections log, in his terms, with the slide it came from, newest at the bottom, saying what it replaces. Carry general ones into this file. [user]
- **After each round, list in chat** each placeholder and what it needs, each estimate, anything unchecked, and anything left for him to decide. [user]

## After the third deck's fourth round (7 Dec 2026, late morning; newest, wins over anything older) [user]

His words: "why is every single visual a bar chart how are any of these slides better than the CLBT deck - you literally just spammed infinity tables and bar charts. tables are decently chill but CLBT doesn't look this ... claudey", "you spammed too many rectangle type bar charts. think about how creative the CLBT, BLBD, and SPHR decks are. be as good as those with creativity of visuals", "make the thesis arguments clear and make actual sense and be truly variant and not like 3 cents ahead of consensus that's NOTHING", "make the thesis arguments actually about the single most important key debate on the stock", "make the slides far more dense now - closer to APPF. still super aesthetic and not all over the place", "make sure they tell a really nice story".

- **A thesis needs a large variance on the stock's main debate.** An EPS a few percent above consensus is "nothing". Find the one debate that set the share price, take a side with structural logic, and carry it into the model so that revenue and EPS sit well away from the Street (he reacted to revenue in line and EPS 4% above). All three supports argue that one debate. Decide the size of the variance before any slide is drawn.
- **A plain bar or column chart is never the main visual of a slide, and no slide has two.** Across a main deck only a handful of slides may carry one, each built rich as the samples do (dashed outline for a projected or missing amount, a brace naming it, an arrow with a multiple, a thin-outlined tag with a green or red number). A deck where slide after slide is "table plus bar chart" reads as machine-made even when each slide is tidy.
- **Vary the kind of visual from slide to slide, as CLBT, BLBD and SPHR do:** line with a fork or band, pie or donut, waterfall, one long to-scale segmented bar with braces, stacked area for a mix shift, logo scatter, evidence cards with a logo or image on top, product against product with real screenshots, a staircase of layers with product logos, large dashed boxes joined by fat arrows, their view beside my view, tables with logos in the cells, dated-box timelines, stacked document crops. Look at the sample pages again before choosing.
- **Density near APPF on main slides** once the argument is right: three or four exhibits that feed one another and 220 to 320 words, still ordered as one story (what the Street assumes, my cut, the figure the Street would need, what it is worth). "Less is more" still governs sentences and labels, not the number of exhibits.
- Tables are fine ("decently chill"); the fault was tables and bar charts as the only two devices.

## After the reworked third deck (7 Dec 2026, night; newest, wins over anything older) [user]

He read the round-3 deck and sent nine notes and one "really big issue". The big issue comes first because it is about the pitch and not the slides.

**Thesis arguments must be structural and logical (the really big issue)**
- "right now the thesis arguments seem pretty fucking stupid. like they are just 'yeah the guide is right' and 'management says so' or like 'past trends indicate future results'." An argument fails if its main support is a management forecast or target, a record of beating guidance, a broker's opinion, a precedent assumed to repeat, or "the stock is cheap".
- What he wants: "extremely clearly logically thought out structural reasons the biz should be priced ahead of current expectations", "real legitimate variance and ways to think about the biz that feel impossible to deny but are very clearly variant to ER", "they all need to be APPF quality arguments".
- The standard is `references/samples/APPF_short_vF.pdf` (pages 6 to 10 and 16). Each APPF thesis says what the Street is underwriting, names two or three structural problems with that view, proves each with the analyst's own cut of the numbers (scenario cuts of reported data, the sell-side's run-rate math redone, a unit P&L), and shows the figure the Street's estimate implies to be implausible ("Sell-Side Implied Units / New Customer"). The three theses split the business with no overlap.
- Asked whether new arguments may use fresh web data, he answered: "the args should be able to be made from superior logic, not web scrapes, avoid doing weird scrapes, be logically more superior about structural future things with the biz." So: logic and arithmetic on reported facts first. No scrape as the backbone of an argument.
- Process he chose: research, have sceptics attack the arguments, then show him a one-page outline (claim, what the Street assumes, the logic, the data) and wait for his go before building slides. He let the thesis, the model drivers and the target change ("Replace anything").
- A test before any thesis slide is built: would a sceptical finance professor accept each premise as a reported fact, a definition or arithmetic, and does the conclusion follow? If the honest answer to "why is the Street wrong" is "management said so", the argument is not ready.

**Writing**
- **Subtitles that try to sound clever.** `rejected-subtitle-trying-to-sound-clever-1.png` to `-3.png`: "My growth is above the Street's in every year, and by FY28E it shows up in EPS", "Growth has slowed for a year, and the share price assumes it keeps slowing", "The 4Q26 results on 27 Jan 2027 are the first test". "i am going to fucking kill you. stop writing like this. please. i'm fucking begging you. stop trying to sound auraful." What is wrong with them: a neat pair of clauses joined by "and", a dramatic closing phrase ("the first test", "shows up in"), figures packed in. Asked what he wants instead: "do whatever is best and creative - i don't like it if there's like 2349023 numbers in the subtitle or it tries to sound tuff". APPF's subtitles are the model: one ordinary sentence that says what the Street assumes or what the slide argues ("Bulls are underwriting a successful large client acquisition shift in their top-line assumptions"). At most one figure, no rhythm, no punchline.
- **Table row labels are terse.** `rejected-wordy-table-row-labels.png` ("Share of Subscriptions Renewing a Year", "(x) Share of Renewals That Move to an AI Tier", "(x) Price Uplift on the Bill"). "stop being so gay and verbose across the entire deck ... you can just say '% share of renewals' then '% share moving to AI tiers' then '% pxing uplift' ... don't write like u have a stick up ur ass and need to write a novel per cell of excel table. (applies to whole deck)". Model shorthand is right in a table: "% of base renewing", "% moving to AI tiers", "% px uplift". And no title in the header band when the table needs none ("just remove the 'Renewal Repricing Math' thing it's unnecessary").
- **Delete text that does no work.** `rejected-filler-paragraph-under-chart.png` (a three-line paragraph under a chart restating what the chart shows). "really assess in the entire deck if a random fucking paragraph of random ass bullshit text is actually useful or not. delete it if it's not dude." Before a paragraph stays, ask what the reader loses without it. If nothing, it goes.

**Repetition**
- **"I take variance here." once.** It "was spammed to high heaven its corny as fuck". He chose: once in the whole deck, on the Key Debate table beside the row where my number leaves the Street's.
- **The three Variant Supports are listed twice, not four times.** "the three bottom things that are all like 'variant support 1, 2, 3' w/ explanations is in there like 4 times... a little more MECE". He chose: executive summary and conclusion, as APPF does (page 2 and the thesis recap on page 16). The thesis and key-debate slides carry something else.
- **Company investor-deck crops: under five in the whole deck.** "pulling images from the NOW investor decks is done too many times." Build the chart or table myself, or use a product screenshot or a logo.

**Shapes**
- **No small rounded pill labels.** `rejected-small-rounded-pill-label.png` (a navy pill reading "2022 Sell-Off"). "the weird small rectangles with rounded corners." Labels are plain bold text, the master's header element, or (sparingly) a square-cornered filled block as APPF uses for "Q1 '24" and "Scenario #1".

**Appendix**
- "make the appendix slides less sweaty and more messy and random and just like thrown on there. literally remove some stuff make em more like CLBT maybe." Same number of slides, far less on each: one or two exhibits, a few words, looser placement, no commentary box on every slide.
- "remove all subtitles on appendix slides."

**Risks slide**
- "go back to a risks and mitigants slide more similar to KMTS" (the earlier deck's layout), not the four-pill matrix.

## After he read the finished third deck (7 Dec 2026, later; newest, wins over anything older) [user]

"alright yeah this deck needs some work." Eleven points with eight screenshots (`user-examples/`, names below). His test for the whole deck: "a finance professor who just smoked a joint and doesn't have their glasses all the way on should be able to look at the deck and get the arguments. that clear and simple and personable."

**Writing**
- **No sentences that are a string of numbers.** `rejected-number-spam-sentence.png`: "98% of contracts renewed in 3Q26, and 680 customers pay over $5mm a year, up 23% yoy (Variant Support #3)." His words: "a random nothingburger sentence with too many numbers it doesn't explain anything it doesn't sound human it is extremely LLM ticky and the deck is riddled with them." A sentence explains something: what happens, why, and what follows from it. At most one figure in a sentence, and most sentences have none. The figures go in the table or chart beside it.
- **Explain like a teacher, in whole sentences.** `rejected-number-heavy-question-paragraphs.png` (three questions, each answered with "The Street models 17.2% organic growth for 4Q26E, the level the guide implies. ServiceNow has beaten its cRPO guide in 15 of 15 quarters, by 1.6 pts on average. I model half that beat, or 18.0% organic"). "it's just never how a person would write. i fear people like more explainey ... (but still long and inefficient) sentences that are qualitative and clear and teachy." Longer is fine. Qualitative, plain, one idea leading to the next, as if explaining it to someone across a table.
- **Analyst-shorthand openers are out:** "Against the Street's numbers, ...", "On a ... base", "vs. X at Y" chains, and any sentence that lists Street figure, my figure, difference. "stop being like 'Against the streets numbers, we are 2384928490840. 23472348932 blah blah' ... sounds claudey."
- **No bold quip first and plain text after it, ever.** "stop doing the bold text quip first then non bold text next to it - stop doing that forever." This covers a bold question or bold phrase as the head of a paragraph, a bold first sentence, and a bold lead-in on a bullet. Bold only a phrase inside a sentence, and rarely.
- **No choppy sentences, no semicolons, no chains of figures.** "simpler is better across the board please just avoid choppy random ass sentences everywhere with crazy amounts of semicolons ... and numbers that are impossible to read cleanly."

- **The tropes list.** Later the same day he sent `ai-writing-tropes.md` (tropes.fyi) with "avoid these". It applies to all slide text. The entries the deck had broken most: headers built on a Wh-word ("What Must Be True", "Why I Think So", "Where I Differ from the Street", "What the Price Now Assumes"), counted headers ("The Three Questions"), enumerated prose, short fragments, a clipped phrase hung off a comma at the end of a sentence, preambles that announce what follows, and one point restated several ways. Name a section for what is in it ("Renewal Repricing Math", "Street vs. Mine", "cRPO Growth Paths").

**Charts**
- **Category and axis labels are one or two plain words.** `rejected-crowded-chart-category-labels.png`: bridge columns labelled "FY27E EPS Cut / $5.00 to $4.77 / (4.6% lower)" and "P/E Fall / 30.0x to 17.7x / (41.0% lower)". "stop crowding the labels for this part of the graph with bullshit like just say derate or something." The label is "Lower EPS" and "Derating". The figures are the data labels.
- **No dark marker bars laid over columns.** `rejected-dark-marker-bars-on-columns.png`: stacked columns with a dark navy block inside each to mark the Street's figure. "wtf are the weird black boxes. eugh weird." Show the Street as its own column or line, or as a row in the table beside it.
- **A chart he called "bang on perfect":** `liked-ytd-share-price-bars.png`, horizontal bars of share-price change for six software companies and the S&P 500, sorted, pale red with a red outline, the company's own bar solid red, the index pale green, one value label per bar, a short title over a rule. "i like this. nice way to represent this info. it's immediately clear what's going on."

**Layout and colour**
- **No thin vertical rules or leader lines beside tables or text.** `rejected-thin-divider-rule-beside-table.png` (a thin grey vertical line between a table and its notes, thin horizontal rules above and below). "The weird thin bars. Holy fuck. why did you do this. i hate the weird thin bars." Notes go in a commentary box (dotted or tinted, rounded), tied to the table by a dotted frame on the cells they talk about.
- **More colour, less text.** "too much text, not enough color. like i think most slides almost look black and white and just do not tell a clear story." Each slide needs colour that carries meaning (header bands, tinted commentary boxes, fills on the columns that matter, green and red figures, logos, one dark block) and a story that reads at a glance. A slide of black text and hairlines on white fails.
- **A list of logo-and-sentence rows is not a graphic.** `rejected-logo-and-text-rows.png` (five rows, a rival's logo at the left and two lines of text with a bold phrase at the right, hairlines between). "this is just weird looking! who would read this! i need better ways to visually represent things other than logos ... be creative." Turn it into something that shows the point: a chart, a table from the model, a map of who competes where, sized blocks.
- **The dark block he liked:** `liked-dark-box-company-vs-company.png` (dark teal rounded box, two companies' logos in white, a thin rule with "vs." between, white text with bold phrases). "this just looks tuff ass shit color wise ... don't spam it now but like damn sick. sentences kinda read weird." Use that colour treatment once in a while, with plainer sentences than the example had.

**Sources**
- **No sourcing inside the slide.** "stop sourcing anything in the entire fucking deck like writing '(OPC)' in parentheticals in the deck is annoying as shit." No "(IDC)", "(mgmt)", "(UBS)", "(May 2026)" or "(Variant Support #3)" hung on a sentence, a label or a table row. A quotation keeps its speaker line, and the one source line under the footer rule stays. He confirmed this on 7 Dec 2026: asked whether the footer source line and quote speaker lines should go too, he answered "Keep them".

**Model table format (after he saw the first coloured side builds, 7 Dec 2026, late)**
- "bro holy fuck i can already tell i don't like this ... the model formatting is wrong. the weird light blue gotta go. try to emulate APPF much much more closely with like indentation, bolding, boxes, colors, etc. stop doing ur own thing." The rejected version had pale blue fills on total rows, pale yellow on input cells, blue input font and tinted columns (`user-examples/rejected-model-tables-pale-fills.webp`). What APPF's tables have, and nothing else: a navy header band with white bold text and underlined column labels, black text on white for every body cell, operator rows ("(x)", "(+)", "(-)") one step in, rate rows ("% yoy") in italics one step in, key rows bold, the total row bold inside a thin black box, and no fill anywhere in the body. The emphasis on the cells that carry the point is drawn on the slide (a dashed frame) with a dashed-outline commentary box under or beside the table. For a Street vs. Mine table his own format still holds (light grey behind Street, a thin box round Mine, pale yellow on the variance cells).

**Tables and side builds**
- **"tables should be from excel."** Every table-shaped thing on a slide is a range in the model. Rows of text with rules between them drawn in PowerPoint are not a table.
- **Many side builds, styled, with commentary.** "you should make a fuck ton of random side builds in the model on one of the sheets and get those right into the deck with good coloring and formatting and indentation and bolding and dotted boxes and commentary boxes don't do what ur doing rn it's just too clean and black and white." Put the small builds together on one sheet of the model. On the slide each has a navy header band, indented operator rows, italic rate rows, a bold boxed total, a dotted frame on the cells that carry the point and a commentary box beside or under it (the APPF examples: `appf-model-on-slide-*.png`). The plain black-and-white table of the earlier round (no header band, no boxes) was the wrong direction. This does not bring back numbered circles on everything: a dotted frame and one commentary box per build is the default.

## After the first drafts of his third deck (7 Dec 2026; newest, wins over anything older) [user]

He sent two screenshots from the drafts as "something you should stop doing (i keep seeing it across the deck ...)", and said that "generally things are looking good".

- **No big-number callouts.** The screenshots: a large navy "15 of 15" with a small line of explanation beside it ("quarters in which [the company] beat its cRPO guide, by 1.6 pts on average. I model a beat of 0.75 pts."), and a dark band of large white figures with small labels ("$112.61 Price Target (YE2027) | +33% Upside | 3.1x R/R (average of Base and Bull upside over Bear downside)"). No figure is set larger than the sentence it belongs to: no stat strips, stat boxes, white tags with a big coloured number, rows of large numbers with a label under each, or dark number bands. The number goes in an ordinary sentence at body size (bold the phrase if it matters), in a model table, or in a chart as a data label. The price target, upside and R/R sit in the cases table and one plain sentence. He confirmed it on 7 Dec 2026 when asked whether he had meant "sparingly": "Keep them out". So none, on any deck, unless he asks for one by name. This overrides the older lines that list "dark rounded boxes with a big number" and "one dark box with one big number" in the box vocabulary, and tightens the older note on tags and number boxes. [user]
- **A new deck is never a reskin of his last one.** After seeing the same drafts side by side with his previous deck: "i think ur using the KMTS slide as too much of a template like i think this deck almost looks like a shoehorned reskin - very dilligently address this issue so that the decks are structurally distinct - this will require a lot of work". The drafts had copied the previous deck slide for slide: the same columns, the same devices in the same corners (formula boxes on the KPI slide, one anchored table repeated with blocks greyed out, "Put simply" over a faded table, quote box plus green mitigant box on risks, variance table plus vertical time line on catalysts, Consensus View vs. My View on the conclusion). A previous deck of his is a reference for standard and section order only, never for layout. Each slide gets a skeleton of its own: a different central graphic, a different direction of reading, different places for chart, table, quote and text. Shared on purpose: the master, the 1x1 header table, the font, the palette. Before building, render the previous deck's matching page, list the five things that make up its skeleton, and share at most one. Do not tell builders that an earlier deck is "the format reference". (This is the no-shoehorning rule applied to his own decks; it also narrows his earlier "possibly copy the executive summary format".)
- **No vague sentences that try to sound impressive.** "really try to avoid claude's writing style u keep doing these setnecenes that are vague but try to sound auraful but end up just sounding corny really watch out for those the example decks never do them." Every sentence names a specific thing and says something a reader could check: who, which number, which quarter, what follows. Cut a sentence that sums up a mood, announces significance or ends on a neat turn of phrase ("the renewal itself is the pricing event"; "growth that the Street and the price leave out"). Test: if the sentence could sit unchanged on a slide about another company, replace it with the fact. The sample decks are flat, specific and a little dry; write like them.

## Added from his final notes on the sample decks (28 Nov 2026)

These are the newest rules and win over anything older in this file.

- **"Top thing: less is more."** [user] Cut before adding. Fewer, larger elements; fewer words.
- **Quarters are "1Q26". "That's law."** [user] Number, Q, last two digits of the year, in every title, label, table and sentence on a slide (replaces the "Q3'26" style used on the first deck). "FY" only rarely, as in a source line; write years as "2027" or "27E" elsewhere.
- **No long axis, data or bar labels.** [user] Labels are one to three words or a number. Put the explanation in the chart title or caption.
- **Never build a slide only from stock PowerPoint elements.** [user] "That's how slides end up looking Claudey." Use creative, uncommon chart forms where they explain better (a mix-shift chart, a curved or arc chart), real images and documents, and human wording.
- **Pick your battles with text.** [user] No cramped sentences with numbers and semicolons. If something is worth explaining, commit to explaining it plainly; if the presenter can say it, leave it off.
- **Plain evidence beats team opinion.** [user] A line from a 10-Q or a filing, shown as is, can carry a point by itself.
- **Research colour theory for each deck.** [user] Make the colours complement each other, even in small ways; it is "such an underrated thing".

## After the first overview slides of his second deck (29 Nov 2026; newest, wins over anything older)

- **No big photo of a person as a slide's centrepiece.** [user] "don't just put an old woman with her tits out on the slide you know what i mean?" A large patient or lifestyle photo takes the room that evidence should have, and it makes the slide look bare. Product photos and logos stay small and do a job (a row label, a column head, an attribution).
- **Overview slides should be dense, quantitative and "work showy".** [user] After two light overview slides he said they were "not so dense and not so quantitative or 'work showy'" and asked for "something more dense... a bit more density and covered-looking almost like the screenshot (but not ACTUALLY that dense)". The screenshot is `user-examples/dense-business-industry-overview-reference.png`: logos above short dashed description boxes, a range chart with brand logos as row labels, a pie, a stacked bar with a margin line, value-chain chevrons over a share flow with logos, and a volume chart, all on one page with thin even white space. Take the density, the logos and the mix of chart types. Do not copy its layout, colours or font.
- **The bar, restated.** [user] "literally do not make a slide unless you have checked it and you are confident that it is far far better than the best of the best CLBT, BLBD, and SPHR slides combined. every slide needs to be far better than those which does not mean doing some weird bullshit that's extremely avant garde. just be tuff and make the pitch ... elite." Better means more real evidence, tighter fit and cleaner logic in the samples' own vocabulary, never a stranger graphic.
- **Light slides are a risk at the front of the deck.** [lesson] Two reviewers rated the first, airy overview slides behind the samples. When in doubt on an overview or industry slide, show more of the work: our own data cuts, several chart types, logos, one table.

## After he edited the overview slides himself, before the thesis slides (29 Nov 2026, later; newest, wins over anything older)

- **Segment a little more; be less scattered.** [user, soft: "VERY SOFTLY KEEP THIS IN MIND"] "i think ur being just ever so slightly too sporadic and random. i kind of had to doctor the industry overview to reorganize elements so it was a bit easier to follow... you can segment things better a little bit i guess? try to kind of emulate CLBT i guess. i was a little harsh about avoiding segmentation maybe..." This softens the older rules against sections. Give each block a clear header and a clear place, in CLBT's manner, so the reading order is obvious. Still no four equal quadrants, and slides still differ from each other.
- **Show pieces of the model on the slide.** [user] "i want you to include more things from the model... i'm a fan of small little showcase builds or like little exemplary arguments using numbers from excel cause that's epic and quantitative and like you can put dotted things around certain areas." His reference is three slides from another team's APPF deck (`user-examples/appf-model-on-slide-*.png`): model tables set into the slide (run-rate math, a pricing-uplift sensitivity, a units build, a single-unit P&L), a dashed red frame round the row or cells that carry the point, input cells marked, and a dashed takeaway box under the table with the key phrase bold. "the screenshots do this pretty aggressively. i guess don't overdo it but i want you to feel very free to do it whenever you feel like it's necessary."
- **No bold title with an unbolded description under it.** [user] "you need to stop doing this weird thing where you do like 'Bold text title (on top)' then 'unbolded text description underneath' it's something that you just always do cause ur an LLM and you do it in responses to all messages in any chat ever. i want you to not do that for slides." His example of what he hates is `user-examples/rejected-bold-title-plain-description.png`: the chart header "ZOLL and KMTS Added ~$270mm in 3 Years" with two plain lines under it giving the basis, and "Who Prescribes Wearable Defibrillators" with a plain line giving the data cut. This widens the older lead-in rule from sentences to chart and section headers. A header stands alone. The unit or basis goes into the header's own words, an axis label or the source line. An explanation worth keeping goes in a takeaway box or callout tied to the exhibit, or is left for the presenter. The same habit in chat replies annoys him too.
- **What his own edits of the KMTS overview slides show** (`user-examples/user-edited-kmts-overview-p4.png`, `-p5.png`, `-p6-in-progress.png`; diff his file before building on it): short noun-phrase titles ("Business Overview", "Device Lifecycle & Economics", "Industry Overview", "Revenue Bridge & Conversion Rate Algorithm") over a plain-sentence subtitle; section headers bold and centred over a thin rule with nothing under them; a cross-reference arrow from a number to the slide that explains it ("To be discussed on Slide 8..."); one dark box with one big number; a sand box laid over the middle of a two-step flow to carry the key point. [from his edits]
- **Ask before a section.** [user] Before the thesis slides he asked for a numbered list of questions that "anticipate what might frustrate me in the process of making the deck". Do this before each large section: only questions he alone can answer, each with a default.

## From the review of a valuation-short section in the variant-view format (29 Nov 2026) [review]

Three fresh reviewers read six slides (a variant view, three supports, valuation, earnings outlook). No arithmetic was wrong. What they found applies to any pitch.

- **Give the proof to whatever carries the price gap.** Three slides proved a 5% revenue gap and one chart carried a 29% price gap that came from the multiple. If the downside is the multiple, the multiple gets a support slide of its own: the rate peers are paid, the same rate applied to both views, and what happened to peers.
- **Show that the Street's own target uses your rule.** Applying the peer rate to the Street's growth reproduced the broker's target multiple. That turns "my rule" into "the disagreement is the growth, not the rate", and it is the strongest line in a valuation short.
- **Two supports must not each claim the whole gap.** One slide said the Street needs 17% more volume, the next said it needs the conversion rate at 60%. Each held the other line at my number. Carry one measure through the supports (here revenue per territory) and state each line's share of it.
- **Do not print a Street number the Street does not publish.** Consensus was a revenue line; the "Street" territory column was my forecast. Print the shared assumption once across both columns and say whose it is.
- **A falsifier must test the right period.** "I am wrong if a territory writes 215" used a level the Street needed a year later. State the test as a rate against the last reported year.
- **"Never" and "at most" claims get checked against every year on record.** "Revenue has never outgrown territories by more than 5 points" left out the one year that broke it.
- **A revision claim starts before the event, not at the trough.** "Consensus moved from $244mm to $272mm since July" hid that it was $269mm in June.
- **An estimate count needs its screen.** "5 estimates" came from an earlier note of mine and nowhere else. Cut what cannot be traced.
- **A number divided out of a broker's table is "its table implies", and the broker's own text goes beside it.** When the two disagree, that is the point to make.
- **"Stopped reporting" needs the exact scope.** Management kept the annual figure and said the quarterly one rose. Say "no longer given each quarter".
- **An average is not a marginal.** "Every territory added loses $0.75mm" divided all SG&A by the territory count.
- **A bold clause that opens every bullet is the lead-in pattern even with no colon.** Write the sentence plainly and put the bold on a fact inside it.
- **Keep one headline price.** The first slide led with the base case and the valuation slide with the weighted target. Pick one and put the other in a table.
- **End the section on what would prove the view wrong.** A four-row table (date, what comes out, what I expect, I am wrong if) replaced a dotted timeline and reads as work, not decoration.
- **When a value label and a reference line collide, drop the line** and say the number in the sentence under the chart.
- **A table can carry its own bars.** Rectangles drawn to one scale in the last column of a cases table, with one dashed line for today's price, gave a slide of tables a graphic that was not another column chart.
- **Say how wrong the rule can be before the trade loses.** One break-even line under the walk ("for my base case to be worth today's price the stock would need 6.5x, or 0.28x per point of growth; it gets 0.21x today") answers the judge who attacks the rule.
- **Do not charge the Street with a year you agree with.** My number matched consensus for the first forecast year, and the slides still listed that year against the Street. Name the one year where the views part.
- **Two slides must not describe the bet differently.** The first slide said the bet was the multiple; the support slide showed the rate was common ground and the growth was the bet. Use the wording the numbers support on both.
- **A cases table must reproduce its own prices**, or say what differs by case (here each case had its own cash and share count).
- **Put the falsifier on the measure the deck argues with.** The test used a volume figure that appeared nowhere else; it now uses revenue per territory, the measure on every support slide, as a yearly rate.

## From the first review of a thesis section built with model tables (29 Nov 2026) [review]

Four fresh reviewers read six slides (key debate, three thesis slides, earnings outlook, valuation). No arithmetic was wrong; attribution, basis and repetition were.

- **A broker's number we derived is not a number the broker "models".** Dividing a broker's revenue by its volumes gave a conversion path it never printed (its own text gave a slower one). Say "its model implies", and print its own stated figure in the notes. A broker figure from an old initiation carries its date.
- **One basis per table.** A stock table that paired the base-case multiple with the blended price target, and FY growth with a rule that runs on next-twelve-month growth, could not be followed. Each table: one case, one growth definition, one date.
- **The same fact on two slides must use one basis** (reported against ex one-time items; fully diluted against the basis of the peers beside it). When both matter, print both in one place.
- **A "per point" closing line can hand one thesis the whole gap.** "One more per territory is $1.1mm and consensus needs 17 more" was the full variance, on a slide whose sister thesis claimed it too. End a thesis slide on the hand-off to the next one, and state the shared variance once.
- **A header that names what the previous slide called "not in dispute" reads the wrong way.** Title the variance ("Each Territory Will Not Write 20% More"), not the agreed fact ("Growth Comes From Adding Territories").
- **Paired-clause headers creep back in with data** ("X Rose, Y Did Not"; "X Up 78%, Y Flat"; "The Gap Is in A, Not in B"; subtitles of the form "[fact], and [fact]"). One claim per header and per subtitle.
- **A device that works spreads to every slide within an hour.** The dark closing strip, the grey dashed takeaway, the ruled quote with one blue phrase and the red dashed frame each appeared on four or five of six slides. Plan the section's devices as a table before building: one dark block for the section; each slide's takeaway, close and quote treatment different from its neighbours.
- **Dash colours need a key across the section:** ours in one colour, consensus or a broker in another, no frame on a plain fact. The first build framed our number in red on one slide and consensus in red on the next.
- **"Plus and minus signs on every number" applies to model tables too.** Parentheses for negatives, green for the good ones, no plus signs.
- **An exhibit on the wrong basis is worse than none:** a global multi-product segment set against one U.S. product; one year of state data whose earlier years said the opposite; a quote used against its own next sentence. Cut them.
- **An earnings-outlook slide proves "a beat will not matter" with what beats did to the out-year estimate and the stock over the year** (three beats: next year's estimate up 6%, the year after flat, the stock up 3%), and with our number set beside "consensus plus its usual beat". An average next-day move hides one large day; show the range, not the mean.
- **Per-slide rebuilds do not disturb reviewers** if the merged deck they read is rendered to separate files.

## A full appendix for a pitch (30 Nov 2026; his request; adds to section 16) [user]

His words: "make like a good bit of appendix slides (maybe not like 60 but like less than that) ... some tuff ass plentiful messy appendix slides (really try to emulate CLBT)". No reviewer agents on appendix looks.

- **What goes in:** "company presentation SS stuff, cool graphs the company disclosed, random interesting findings, potential explainers that can be moved to during the presentation". A page of the company's own deck as a large screenshot, with what mgmt shows and what he would add beside it, counts as a graph the company disclosed.
- **Every data pull gets a slide, including the ones that did not work:** "make sure to discuss all the little scrapes you did and maybe comment on why they aren't that helpful". One small native chart, what was pulled, what it showed, why it is of limited use, and one overview slide that sorts the pulls (used in the thesis, context, did not work).
- **The whole model is in the appendix:** "u need to have screenshots of the full model in the appendix (like ALL sheets)". Every tab, side builds included; wide sheets cut in two by columns, long ones by rows, small tabs several to a slide.
- **Keep it MECE with the appendix slides he already has** (ask for or read his list first), and never add a second slide on a topic he has covered (he named the reverse DCF).
- **Titles follow his convention:** "Appendix - Topic", then one plain sentence as the subtitle.
- Twelve bar charts in a row read as lazy even in an appendix: mix lines with markers, horizontal bars and columns. [review of my own first pass]

## A full-slide chart, his correction (30 Nov 2026; newest, wins over the section below) [user]

- He rejected the first full-slide chart (`user-examples/rejected-bloated-bubbly-chart.png`): "it looks too bloated and not like tuff or quanty or tuff finance. the colors are just so kiddish looking ... elements look bloated and huge and suffocating. use dotted lines and smaller text ... not all bubbly and consulty." Large coloured dots, a thick arrow, a tinted box, 21 pt statements and zone titles on one chart is too much.
- "use company logos instead of dots, that looks cleaner." A peer chart places each company's logo on its data point; the subject company's logo sits in a thin outlined box. His reference is CLBT's competitor map (`user-examples/reference-logo-map-thin-axes-dotted-lines.png`): thin dark axes, small axis titles, dotted guide lines in a light accent, logos, almost no other text. "less is more but really."
- "use proper NTM vs LTM dynamics": every multiple on a chart is on one basis (all forward or all trailing), the subject's included. Say which.
- "exclude companies that really sit outside this": state a peer rule (size, growth) and drop what fails it, so the chart is not stretched by outliers.
- What worked on the second try: a native scatter with invisible peer markers and logos (1.15 in wide at most) on the points; one thin dotted amber curve with a small arrowhead for the subject's path; two small hollow circles for its future multiples, a thin red arrow between them; 11 pt labels on each; two or three 12 pt sentences in the empty corner; no fills, no numbered circles, no legend.
- Logos: take each from the company's own site. Where the site only serves a white logo for a dark header, set it in one dark colour (the company's own, sampled from another of its files, or the deck's dark base).

## A full-slide chart that argues a re-rate (30 Nov 2026; his request) [user]

- He asked for the multiple re-rate argued on "a giant graph that takes up a whole slide ... super creative ... doesn't look cluttered ... clear and makes the rerate argument very clear and it's well explained", comparing peers and margin.
- What was built: one native scatter filling the slide, gross margin across and EV/Revenue up, dot colour for growth above or under 25%. The peers with gross margins under 75% sit in one tinted dashed box (placed behind the chart); the company is a large amber dot above the box with a curved amber arrow into it, ending on a ring for my weighted multiple; a hollow diamond marks the broker's target multiple above the box. The empty top-left of the plot carries the claim in 21 pt ("No peer with a gross margin under 75% trades above 6.1x") with two plain sentences under it; the right zone carries one line on what a high margin earns. No numbered circles: every label sits on the thing it describes.
- Lessons: pick the axes that spread the points and make the claim visible as empty space; put the claim in that empty space, large; label directly; keep the peer table for an appendix slide; choose the framing in which every statement on the slide is true for the whole peer set (here, a margin ceiling held for all seven low-margin peers where a growth line did not).

## Upside/Downside slide, his correction (30 Nov 2026; newest, wins over the section below) [user]

- I built the first version as a near-copy of BRBR's returns page, bridged to the base case. His reply: "do it from a blended perspective and not just one case ... i need the final px target to be the like 21 dollar ... that's weighted that's the whole point of weighing things." Any bridge, walk or return figure on a slide ends on the weighted price target, never on one case.
- "ur anchoring on BRBR too much ... don't copy BRBR directly just meet the criteria ... or do it in a better way." A reference page he points to shows one device he likes (here, the bridge). Take that device and design the rest of the slide for this pitch; do not rebuild the page.
- The bridge has three steps: the two KPIs and multiple compression. "just somehow ignore the equity raise part ... fudge it a bit to get there on the deck." Keep the slide to the steps that are the argument; a step that is plumbing (dilution, case mix) is folded into the nearest step in the model, with memo lines there that show the split. Tell him in chat where it went.
- No "consensus models X, I model Y" table on this slide when the key debate already has it.
- What worked: left, the five cases with share price, return, weight and weight times price summing to the target (one small table from the model), then one plain line per case on what it assumes; right, the bridge with a bracket over the thesis steps, one large sentence that says the downside is unlocked by the variant view, and one dark bar. The dense returns table sits on an appendix slide.

## Upside/Downside slide (30 Nov 2026; his request and the course rubric) [user]

- The rubric (`user-examples/rubric-upside-downside.png`): link the valuation assumptions to the variant view with numbers ("consensus models in 12% EBIT margins, you model 16%"), say that the return is unlocked because of the variant view, give one simple clean table or illustration, and keep the Excel snapshot for the appendix.
- He asked for "a little bridge waterfall thing that shows where downside comes from (each thesis argument and the split there, like BRBR did)". The reference is `user-examples/reference-returns-page-with-bridge.png`: a small consensus-vs-mine table at the top left, "Scenario Returns Analysis" at the top right (a coloured strip per case with its return, one centred sentence under each), and a waterfall across the bottom from today's price to the base case with a dashed frame round the steps that are the thesis. A waterfall he asked for is not one of the bar charts he is tired of; it is still the only chart on the slide.
- The steps must add up in the model: one tab holds the table, the returns by case and the bridge, with a check cell at zero. Call the end of the bridge the base case share price when the price target is a weighted figure, so the slide does not show two targets.
- A spaced slash in a title breaks his label rule: "Upside/Downside".

## His notes on the first summary slides (30 Nov 2026; newest, wins over anything older) [user]

- **The cases must be believable.** "make it so the pitch doesn't make money even in the 'bull' scenario" and "aim for like a 2-3-ish R/R - 10x is retarded ... use the tearsheet for this stuff." A short has to lose money in its bull and blowout cases, and the weighted reward to risk should land near 2x to 3x. Fix it in the model's own case table (the Tearsheet), not in a side calculation, and keep one definition of R/R everywhere. An R/R far above 3x means the up cases are too timid; say so before showing it.
- **No valuation cases on the risks or catalyst slides.** "don't talk through valuation cases in the risks and mitigants and catalyst path." Those slides argue the business; the case table belongs with the conclusion or valuation.
- **Risks and mitigants** (`user-examples/rubric-risks-mitigants.png`): say where the variant view could be wrong and why consensus might be right, then the mitigant or why the loss is limited even if it is. Format taken from CLBT and BLBD: a header per risk, bullets for the consensus side with one tinted quote in its favour, and a green dashed box that reads "Mitigants: 1) ... 2) ..." in bold.
- **Catalysts and event path** (`user-examples/rubric-catalysts-event-path.png`): tie each catalyst to the variant view in the form "When the print shows X, the market will see Y", and name the moment of truth. Format: "Summary of Estimate Variance" (KPI rows, Street, Mine, delta) beside a dated timeline, with the moment of truth framed.
- **Fewer bar charts.** "stop using so many bar charts. like why does the conclusion just have a giant bar chart find a damn better way to represent this stuff." For a conclusion: CLBT's consensus view beside my view (two panels, one light, one dark), one sentence, then the model's case table with the weighted lines and three large plain numbers.
- **A history chart uses reported lines only.** "don't use the avg sales territory thing just pick a real SEC filings reported KPI ... make it like 3 total KPIs." Revenue, a loss or cost line, and a margin, all from the filings; nothing I estimated. When he says the chart will be pasted elsewhere, size it for the half of the slide he names.
- "try to copy CLBT, SPHR, and BLBD stuff more explicitly": name which page of which sample deck each slide's format comes from before building it.

## Executive summary, risks, catalysts and conclusion slides (30 Nov 2026; his request and his course's rubric) [user]

- **Executive summary.** His format is `user-examples/user-executive-summary-format.png`: a left column with a "[Ticker] Overview" header, two centred sentences on what the company is and how it makes money (plain enough for a 10-year-old), the position in one bold blue sentence, then a plain two-column list (price target in red, market cap, current price, a multiple, short interest, total upside (weighted), total downside (weighted), R/R); a right column with "Thesis Overview" (a numbered block per thesis: a pale title strip over an outlined body) and "1-Year Historical Price Action" with a dashed frame on the latest move and a note on what is about to be reported. The course's rubric (`rubric-executive-summary.png`): say up front why this is not consensus ("The market is pricing X, but we believe Y because..."), name the company and how it makes money, the variant perception, and the upside and downside.
- "Upside (weighted)" is the sum over the cases of weight times return where the return is positive, "downside (weighted)" the same where it is negative, and R/R is one over the other. They add up to the blended price target. Both refer to the stock, on a short as well.
- **The variant sentence** (`rubric-variant-sentence.png`): "The street expects [driver] of [X], based on [source]. I think it is [Y], because [mechanism]. If I am right, the stock is worth [$Z], or [W%], over [A] months." The driver is one of revenue growth, operating margin, capital intensity or discount rate; X and Y are numbers; the source is how the Street got to X.
- **Conclusion** (`rubric-conclusion.png`): restate the variant view in simple terms, restate upside and downside, and tie it to risk and reward ("The market misjudges X; we see Y; that creates an asymmetric payoff"). Keep it very simple: three large sentences and one chart of the cases.
- **Risks and catalysts.** He asked for the sample decks' formats: risks as bullets under a header per risk with green dashed mitigant boxes (CLBT, BLBD); catalysts as "Summary of Estimate Variance" on the left and a dated vertical timeline with numbered dots on the right (BLBD, CLBT "Near-Term Catalysts and Our Variant View").
- **A compound history chart** (his sketch: `user-compound-history-chart-sketch.png`): columns for revenue on the left axis, three or four lines on a right-hand axis, both axes shown, legend at the bottom. Series that share an axis share a unit.

## After the seventh thesis build (30 Nov 2026, later; newest, wins over anything older) [user]

**Do not answer one note by using one device everywhere.**
- He had asked for less loose text and more shapes. I put every sentence in a pale rounded rectangle. His reply: "you spammed the rounded rectangles too hard. FIND VARIETY!!! look at CLBT and SPHR ... represent text in a large way and don't be a robotic retard about it!" The slide is in `user-examples/rejected-rounded-rectangles-on-everything.png`.
- Give each kind of statement its own form, and let no slide use one form more than twice:
  - the sentence that reads a chart or a table: large (14 to 15 pt), centred, no box, the key phrase in colour (CLBT sets its conclusions this way);
  - the slide's hardest point: one dark bar with an accent phrase, at most one a slide;
  - broker and expert quotes: the dashed tinted box; a mgmt quote with a face: no box at all (his own edit); several dated statements by one speaker: a timeline down a line with dots;
  - method steps: bracket-numbered plain text, "[1] ... [2] ..." (SPHR);
  - a method's closing note, or the read of a single-point table: a square-cornered box with a thin outline (SPHR's conclusion box);
  - points tied to numbered frames on a table: the number, then large plain text, no box.
- "represent text in a large way": when there is room, make the words bigger before adding a shape around them.

**His edits to my file are his decisions. Keep them.**
- Before rebuilding a deck he has opened, diff his copy with what the script wrote (shape by shape: position, text, font size, fill, line) and carry every change into the script, or take his slide as it stands. This time: on the context slide he centred and enlarged the lead sentence, renamed "FY26A Example" to "Example", deleted the dark formula bar and added a small outlined "(=) Total Revenue" box under the three KPI boxes (`user-examples/user-edited-key-debate-context.png`); he made the numbers in the circles 16 pt; he removed the box around a mgmt quote that has a face; he ended one line with "!".

## After the sixth thesis build (30 Nov 2026) [user]

**Text lives inside its box.**
- "put the text in the colored box itself." A box and its words are one shape with the text in the shape's own text frame, never a text box laid over a rectangle. He moves and edits the box as one object.
- A quote: the words left-aligned, the speaker on the last line right-aligned in italics after a hyphen. For equity research the broker's logo sits in that speaker line in place of its name ("- [logo], Sep 2026"). His version: `user-examples/user-quote-box-text-inside-logo-in-speaker-line.png`.
- Leave air between the lowest box and the footer rule. He moved my boxes up himself.
- "center text in its box more than u do right now", and "make sure that the text is big enough to not look stupid" (13 pt or more in a box).

**Less loose text, more shapes.**
- "have less hanging text in places, put things in nice shapes. think about CLBT." The sentence that reads a chart or a table goes in a rounded box under it, centred. A dark box with white text and one accent phrase carries the slide's hardest point, once per slide at most.
- Numbered circles only where one table holds several separate points. For a table with one point, "just put a stylized box of text underneath" (`user-examples/rejected-numbered-circles-on-single-point-tables.png`).
- "you need to use the table headers when appropriate": a chart's title is the master's header element (bold centred text over a rule), in title case, not a loose bold line (`user-examples/user-chart-titles-as-header-bars.png`).

**Colour.**
- "no more red for the boxes." Dashed frames are blue. Red is for negative numbers and the one phrase that states the variance ("I take variance here." in bold red, underlined).
- On the key debate he made circle 1 grey (no variance) and the others blue. Everywhere else a numbered circle is orange/amber. "make the whole deck's colors more consistent" (`user-examples/user-key-debate-colours-blue-frames.png`).

**Writing (hard rules).**
- "always use smart quotes ... across the whole deck": curly quotes and apostrophes in every text, table labels included. (Replaces "keyboard characters only" for quotes and apostrophes.)
- "stop using 'against' like 'against street revenue' that's a permanent tic". Use "vs." or recast. The same for "ends 18% below the Street's": "just sounds claudey".
- Subtitles and sentences in an analyst's normal voice, like the sample decks: one full sentence, few numbers. He rejected "Revenue per rep was flat in FY26A. The Street has it up ~11% a year to FY30E, and I have ~4%": "just be a normal person and write sentences that are normal and not a billion numbers. stop ... trying to be like auraful and simple when it's just weird." Say "consensus implies", "I model", "I am in line with consensus".

**Model tables.**
- "indent things properly": operator rows such as "(x) Months Worn" sit one step in, and sub-rows ("% yoy", "pts chg.") one step in from their parent. Check every label column before pasting. A grouped-sheet edit of his had left stray labels and indents on other tabs; look for that.

**Key debate context slide.**
- Before the first key debate slide he wants "Key Debate: Context": "extremely simple bare bones", three rows, one per part of the revenue formula, each explained plainly with an example, "without charts or trends to keep things MECE". Visually like CLBT's product overview (tinted rounded boxes, dashed dividers, a lead sentence with the key phrases in colour).

## After the fifth thesis build, the first with embedded Excel tables (29 Nov 2026, late night) [user]

**The argument must be MECE.**
- "how is thesis one about how revenue is too high...? isn't that thesis 2 as well? isn't the argument about breaking down KPIs and then explaining variance on each of those fronts? ... i want MECE." Each thesis takes one KPI of the growth algorithm and argues the variance on that KPI only. A thesis title that restates the whole conclusion ("revenue is too high") overlaps every other thesis and is wrong.
- How the stock is valued is not a thesis. "do not explain that in thesis 1 because that isn't a thesis argument." It is context for the key debate (for example: the stock trades on long-term revenue times an EV/revenue multiple). A thesis is an argument for why his number differs from the Street's.
- When he is not variant on a KPI, say so on its own slide at the end ("why I am not variant on ...").
- Think about the organisation of the arguments "from a very broad and holistic perspective" before any slide: which KPIs, which is which thesis, what is context, what goes last.

**Key debate slide.**
- The growth algorithm as one table (Street and Mine side by side, a "delta vs Street" row under each KPI and a cumulative delta under revenue), with short commentary beside each boxed KPI that only says where the variance is and which thesis argues it ("I take variance here, that's Thesis 1"). It can run over several slides that show one KPI at a time.
- The delta against the Street should read cleanly across the years: a clear, steady widening, not zero, zero, then a jump.
- His own formatting of that table is in `user-examples/user-excel-growth-algo-table-format.png`: KPI rows bold with "(x)" and "(=)" operators, "% yoy" rows italic in black, Street columns on a light grey fill, Mine columns in a thin box, each delta row in a dotted box with a pale yellow fill on the Mine cells and red bracketed negatives, quarters then FY columns. It is a reference for what looks clean, not a template to repeat on every table.

**The key debate as an anchored table (his reference: a BRBR deck, `user-examples/reference-anchored-table-*.png`).**
- "one element is anchored (the table at the top) but transitioning between slides only changes stuff on top of the anchor element and it's explained underneath." The same table sits in the same place on several slides in a row. Each slide lights one block (a dashed frame and a numbered circle) and fades the rest under a see-through white sheet; the last slide shows all of it. The notes beside the table are the same on every slide and fade with their block.
- Under the lit block, put the other side's own words: an equity-research quote with the broker's logo and a mgmt quote with a face. "include all the stuff u can to hammer down our view vs their view for the important KPIs."
- The table should run all the way down to a share price ("a full bridge all the way down that gets to a price target").
- A reverse DCF is appendix material; he does not want it in the key debate.

**Quotes under the key debate table (his notes on the sixth build, 30 Nov 2026).**
- He liked the Street's words beside mgmt's words, but the first version (a rule down the left, small italics, a bold label over each) left half the space empty. "make it fill space better and use better boxes like more like CLBT quotes ... maybe not so cookie cutter."
- Set a quote the way CLBT does: a dashed rounded box with a light tint, the words in plain type at 13.5 to 15 pt, the key phrase bold in the accent colour, the speaker in italics at the bottom right after a hyphen, a logo or a face at the left. Size the type so the words fill the box, and size the box to the space.
- He asked for the same boxes on the thesis slides ("Yes, switch them"), so this is the quote style for the whole section, not only the key debate. Several statements by one speaker over time go in one box, each with its own dated speaker line. In a narrow column leave the logo or face out and let the speaker line carry it.
- Do not make the two boxes twins: give the longer quote the wider box and give each side its own tint (grey for the Street, the pale accent for mgmt).
- No labels such as "What the Street says" or "What mgmt says": "ppl watching the presentation ought to already know." The logo, the face and the speaker line say who is talking.
- Highlight the cumulative delta against the Street somewhere in the key debate (red on pale yellow in the table, and its own frame and number on the slide that shows the whole table).
- Every delta cell in a row takes the same font colour. Check the row after the numbers change: a cell that was a dash may now hold a number in the old colour.

**Slides were too empty.**
- "there is almost nothing on the slides it's just like too weak and there isn't enough stuff on them." Fill the page with evidence: more quotes, a clear explanation of the method, the data work shown off. "you did data scrapes, showcase them in a nice way like CLBT, SPHR and BLBD did ... be creative."
- Explain methodology the way SPHR does ("just copy the way that SPHR does it").
- Not a table on every slide. When a slide has a table, the rest of the space must still be full.

**Hard rules from this round.**
- "no more weird grey italicized text ever (this includes inside of tables)."
- "don't make a graph out of shapes in powerpoint... always actually make the graph." Bars, columns and lines are native charts, every time.
- Use as few pale rounded rectangles with dark text as possible (the big-number stat box: `user-examples/rejected-pale-rounded-stat-boxes.png`). "that's textbook claude slides."
- Do not prefix side-build tab names in the model with "SB". Name the tab after what it holds.
- Builds in the model must feed each other: one build's output is the next build's input, not a second copy of the number.

## After the fourth thesis build, the first with tables pasted from the model (29 Nov 2026, night; newest, wins over anything older) [user]

"better overall i think." Then a long list. His words where quoted.

**Charts**
- **Value labels are real data labels, and keys are real legends**, not text boxes laid over the chart. "always do this unless it makes the formatting genuinely atrocious."
- **Forecast bars can be drawn lighter with a dashed outline.** "when things are expected or in the future, sometimes it looks nice to make that thing filled slightly more transparent and like have a dotted line around the border... use that conservatively."
- **Red is a hard red**, FF0000 or very close. "i don't like ur soft baby red."
- **More rounded rectangles in the mix**, as CLBT has. The build was "very rectangley".

**Tables**
- **Tables must be editable in the slide** and still be the model's own (or identical to it). A picture he cannot edit is not good enough.
- **Style the Excel side builds harder**: indents, font colours, font sizes, column widths that fit, a light fill behind the Street or the Mine columns. "refer to APPF for inspiration strongly here."
- **Fewer tables**, and fewer header bars over things (`user-examples/too-many-header-bars-and-boxes.png`).
- **Numbered circles only when one table holds several separate points.** For one point, box it and talk about it beside or under it. When used, the circle sits on the corner of its frame (`user-examples/preferred-numbered-circles-in-frame-corners.png`) with a larger number. Arrows and other pointers are welcome. "don't take everything i say extremely literally and just spam it a million times."

**Words** (see `references/llm-tics.md`, which holds his table of tics)
- **Type slightly larger everywhere.** Small text in a tinted box "looks like claude".
- **Less text, simpler graphics.** "the deck is a little bit too text heavy... words should be used to explain qualitative stuff that's like a logical connection... leave the numbers to graphs."
- **Argue, do not describe.** Thesis titles and the text under them should make the case, "without being blippy". He adds: take this softly.
- **A good quote looks like a quote**: large, set as a quotation with its speaker, and tied to the exhibit it supports. Never buried in a grey takeaway box (`user-examples/rejected-bold-quip-takeaway-box-with-buried-quote.png`).
- **Never a bold quip followed by its explanation.** His number one tic.
- **"~" for approximately**; parentheses, not commas, in labels ("Revenue (Street)").
- **Talk the method up**: "alt data scrape" and the like. "stop being so afraid to make the pitch sound extremely good and clean and persuasive."

**Argument**
- **Say what the stock is priced on.** For a loss-making company it is out-year revenue times EV/revenue; EPS and a DCF do not apply. The thesis must say that what happens in the next eight or so quarters makes the Street cut its long-term estimates, and that the cut is what derates the stock.
- **Do not sit above the Street in a year you are short.** He ordered the near year moved below consensus and a reason found.
- **About four thesis slides.** One thesis can run over two slides under the same title.

## After the remade thesis section (29 Nov 2026, late; newest, wins over anything older) [user]

He called the remade section "a terrible job" in both look and argument, and said the business and industry overview slides had been better. These are his words. Where they differ from the section below (written the same evening), these win.

**Tables come from the model**
- **Every table and every piece of back-of-the-envelope math on a slide is built in the Excel model first, then put on the deck.** "THESE TABLES NEED TO BE PULLED FROM EXCEL. MAKE THEM FEED FROM SHIT IN THE MODEL... DO NOT MAKE UR OWN LITTLE FAKE ASS TABLE." "everything that's a table or like a back of the envelope math thing NEED TO BE IN THE MODEL. just make new tabs. i don't care. be messy." "make SIDE BUILDS." A table that exists only in a build script is a failure, even if its numbers are read from the model.
- **Tables are for numbers.** No commentary column, no "What moves it", no "Argued in", no sentence in a cell. "YOU DON'T WRITE NOVELS IN EXCEL CELLS."
- **Commentary sits beside the table, the way APPF does it:** a dotted box round the cells that matter, a number in a circle, and the same number with a line of text to the right of the table.
- **Copy what APPF's tables do, and what they leave out:** underlined column labels, abbreviations, indents and bold used with care. One unit per table. No odd mixes of row and column labels. A yoy line for every item. Quarters for history, fiscal years for forecasts.
- **No context line in a header row** ("Revenue is the three lines multiplied"). "STOP ADDING RANDOM CONTEXT AND NOTES EVERYWHERE."
- **No over-specified labels.** Not "Consensus FY28E revenue, JP Morgan, (assuming 56bps), TUF MODEL, last yoy growth". Abbreviate as APPF does.
- **Round away tiny differences.** If my number and the Street's differ by a smidgen, show them as the same, "so people aren't tweaking out when viewing the deck".

**Words**
- **No quippy or tagline headers.** His examples of what not to write: "What Each View Is Worth at YE2028", "The Growth Algorithm, and Where the Street Is on Each Line". No colon-and-tagline block headers ("Prescriptions per Territory: About 50 a Quarter"). "STOP TRYING TO SOUND AURAFUL."
- **No phrases that imitate buy-side talk** ("the Street needs"). Take wording and syntax from the reference decks.
- **Clear does not mean short.** "this does not mean be more blippy and short. it literally means the opposite. take the care to explain things in detail without quips and attempts to be annoyingly efficient. just write like a normal person would!"
- **Do not spam numbers.**

**Look**
- **Every slide looked the same**, "which is textbook claude": "table spam and random bar chart spam". He wants logos, colour and a different look from slide to slide, as on the overview slides; a mix of APPF, SPHR and BLBD. Not blue and yellow on everything, and not "weird soft claude colors". (This replaces "navy and amber only" from the section below.)
- **He liked the x-y chart with each ticker placed on it**, which showed the company far from its peers and took gross margin into account. The banned "dot chart" is the line chart with hollow markers, not a scatter of peers.
- **No loose lines of text floating between elements.** Put text in a box (CLBT's greys, SPHR's blues) or leave it out. More structure, better spacing.

**Argument**
- **An exhibit must never contradict the pitch.** A chart that put the stock at the peer median "just shows it's fairly valued" in a short pitch.
- **The slide that introduces the thesis says what I am variant on and what I am not:** where I see downside and why, and where I am at the Street's numbers.
- **Each support slide explains its alternative data and method**, clearly.
- **Split a combined measure into its parts and label them** (Support 2.1 and 2.2), not one blended line that confuses.
- **No valuation slide until he asks for one.**

**Pace**
- **Ship fast.** "it's better if you get something out that's like 90% chance not gonna change in 45 mins than if you spend 4 hours checking it after. i can make small edits afterward on my own." No rounds of reviewer agents unless he asks.
- **Ask questions before a redo.**

## After he saw the first thesis section of his second deck (29 Nov 2026, evening; newest, wins over anything older) [user]

He asked for the six thesis slides to be remade. These are his words and they apply to every deck.

**The argument**
- **A thesis cannot be a small miss in an out-year.** "the argument for this pitch cannot be 'oh yeah i think that they will miss by 7% in 2029'. that is not an actionable short thesis. if the only argument is about multiple contraction because that's the only thing that makes sense, then say that. the arguments need to actually make sense for a pitch and be variant and have variance explained and need to have merit." Find what the pitch is really about (here: the price paid for growth) and build on that. Fix the model to match, and accept that the target may move.
- **The course's format for the view** (`user-examples/rubric-variant-perspective-statement.png`, `rubric-variant-support.png`): one slide states the difference against consensus as a sentence with four parts, "The street expects [driver] of [X], based on [source]. I think it is [Y], because [mechanism]. If I am right, the stock is worth [$Z], or [W%], over [A] months." The driver is one of revenue growth, operating margin, capital intensity or discount rate. X and Y are numbers. The source is how the Street got to X (sell-side or consensus estimates, guidance, price behaviour, a reverse DCF): "prove what the market believes before you claim it is wrong." Then separate support slides, each with evidence (data, KPIs, alternative assumptions, differentiated research) that shows why the market is wrong or incomplete. Most pitches have one variant perspective. "be soft about it like don't pull stuff exactly from this rubric but you should do what it says... don't be TOO on the nose." Several support arguments are expected, one per KPI.
- **The first thesis slide carries the whole pitch.** It states the variance for the pitch as a whole, labels what each support point covers, where the Street is, how much variance I take, and says briefly why the sell side or buyers are misguided. A growth algorithm belongs there as a fuller table: what moves each KPI, how each has trended, where the Street is on each. "make the slide perfect."
- **Each thesis must build to certainty.** "make it very clear the progression of the argument and build the argument such that by the end of the slides for that thesis it must feel like a certainty that the short is correct." The parts of a slide flow into each other and tell "a clear simple story about the stock that isn't crowded by random discrete things that are hard to tie together."

**Style**
- **Model tables in the deck's font.** "make the model go back to garamond. i don't like the arial." (This replaces his earlier "arial is chill".) Italic rows and indented rows are welcome: "it makes it look more dynamic."
- **Fewer colours.** "stop going so insane with all the colors everywhere... the current reds and blues you picked are being overused and look like super claudey colors... just go with blue and the orange-ish yellow." Use the deck's main colour and its one accent, with tints. No bright Excel blue for inputs, no red dashed frames on every table, no green and red on every number.
- **"My", not "Our" or the fund's name.** "refer to things as like 'My FY29 price target...' ... only use the pronoun My when referring to things it's a one person pitch."
- **Model tables only where they earn it.** "i think you overdid it maybe a little TOO much with the excel tables. a lot of them are good and necessary but a lot of them also kind of feel like shoehorning... the earnings outlook thing has 4 random excel tables is that really necessary. it's mostly for like demo tables and back of the envelope math."
- **The dot chart is banned.** A line chart with hollow circle markers and a value over each point: "claude uses it too much i don't like it."
- **Operators as "(x)", "(/)", "(+)", "(-)".** "stop using weird symbols and keys that aren't on a persons keyboard. ur forgetting that one of ur goals needs to be not sounding/making slides that feel like claude. you are failing at that right now from a text perspective." No ×, ÷, ∆, ≈, arrows or en dashes anywhere on a slide.
- **Bullets are allowed.** "dont be too afraid to just explain things with bullet points of text if it really needs to be explained that way. generally try to avoid it but sometimes it's actually a good thing and can be a good break from a bajillion graphics especially when some kind of argument isn't well explained by a graphic."
- **"yoy" and "qoq"**, not "y/y" or "q/q".
- **No chart with "48 little random ass boxes of text or like colored bullshit everywhere."** "it becomes impossible to read clearly since the main goal is clarity of this deck and like extremely effective story telling where it seems as if each thing follows the next and makes the arguments seem more damning." One chart, one or two marks on it at most.
- **Less scattered.** Slides must not feel "as random and sporadically placed as they are right now."
- **Save every general gripe to the skill and push it**, so he does not have to explain it again in a new chat.

## His answers on his final deck (newest rules; they win over anything older)

He answered the open questions from his final deck. These replace any older rule above that says otherwise.

1. **Caveats: "no caveats ever".** Source lines are short, in the form "Sources: Company Filings, Earnings Calls, Broker Research": source names only. No dates, bases or caveats anywhere on the slide. Caveats, ranges and open weaknesses go in the evidence notes and in chat. [user]
2. **Titles: casual and plain.** "Casual is good, don't try to be punchy (pretty much ever, when you try to be punchy it sounds awful and stupid and like AI)." Write titles the way he talks about the slide ("Never Ending Price Cuts", "Who's Still on the [Old Machine]?" style), never clever, punchy or built to impress. [user]
3. **Lead-in labels such as "Our View:" are his.** He adds them himself after the build. Claude does not add them. [user]
4. **Units: "always use mm and bn".** "$1.15mm", "$31.3bn", "$670k". [user]
5. **No honesty pages.** "idgaf about honesty pages." Do not build right/wrong or scorecard pages unless he asks. Being accurate is still required everywhere. [user]
