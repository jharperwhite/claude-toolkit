# Ready-made prompts for the reviewer agents

Fill in the <angle brackets> and send each as its own agent (strongest model for the design review, a cheaper one for fact-checks). Reviewers must be fresh: never give them your conclusion, only the slide, the rules and the sources. Run them before the user sees anything, and again after a big rebuild. Do not re-merge or re-render files while a reviewer is reading them.

## 1. Design and logic review (one per slide or per section)

```
You are a hard-to-please reviewer for slides in a student stock-pitch deck. The deck's owner rejects anything
that "looks like Claude made it". Do NOT edit or create any file; report only. Use the Read tool on images.

Read first: <skill>/SKILL.md (sections "The anchors", "The principles", "What the user hates"),
<skill>/references/taste-rules.md (all of it), <skill>/references/sample-deck-notes.md.
Look at the sample pages he admires: <PNG paths of 2-4 rendered sample pages chosen for this slide type>.
Look at the gold examples from his last deck: <skill>/references/gold-examples/ (pick 2-3 of the same kind).
The slide(s) to review: <render paths>. Earlier slides in this deck, for repetition and contradictions:
<render paths>. The owner's brief for this slide, verbatim: "<brief>".

Report, most serious first, with the exact element and the exact change:
A. Anything that breaks a rule he has stated (quote the rule).
B. Logic and clarity: anything a smart judge would not understand at once or could misread; any header that
   claims more than the slide shows; any claim that conflicts with another slide.
C. Composition: are there 2-3 large pieces that feed each other, or a pile of small parts? Quadrants? A layout
   copied from a sample page? A device already used in this deck?
D. Layout defects in the render: overlaps, text touching edges, orphan words, uneven gaps, empty areas, type too
   small or too large against the samples, too much or too weak colour.
E. Writing: paired clauses, bold lead-ins, comma glosses, number spam, consultant phrasing, unplain words.
Then: would this slide be in CLBT, SPHR or BLBD? Answer "better than", "level with" or "behind" the best
sample page of its kind, and the three changes that would most improve it. Do not praise. Under 700 words.
Hard stop: about 12 minutes.
```

## 2. Fact-check (one per 2-3 slides with numbers or quotes)

```
You are a hostile fact-checker for a stock-pitch deck. Do NOT edit or create any file; report only.
Slides: <render paths>, built by <script paths> (the scripts' top comments list sources; the code holds the
exact text). Sources: <transcripts, filings, model path and sheets, research notes, evidence notes>.
Facts read from the web and not in the folder (take as given, check the arithmetic): <list with dates>.

For every number, date, quote and claim: verified (file and line), wrong (right value and source), or
unverifiable. Recompute every derived figure yourself. Then list, most serious first:
(a) factual errors; (b) true but overstated or misleading (mixed periods or bases, different vendors compared,
one quarter set against a full-year forecast, "right"/"wrong" verdicts on thin evidence, a claim stronger than
its source); (c) quotes whose wording, ellipsis, speaker or context differs from the transcript; (d)
contradictions between these slides and the rest of the deck (<other render paths>).
A table per slide, then the ranked list. Hard stop: about 14 minutes.
```

## 3. Whole-section contradiction read (once per section, before showing it)

```
Read these renders in order: <all slides so far, overview to the newest section>. Do NOT edit files.
List every pair of statements that conflict or seem to: two numbers for one quantity, two bases for one
measure, a later slide implying an earlier one was wrong, a header that one slide supports and another
undercuts, the same fact or chart shown twice, a term used two ways. For each, say which slide should change and
how. Then list what the section claims that rests on an estimate, and whether the slide says so.
Hard stop: about 12 minutes.
```

## Using the results

- Fix every factual error and every rule break before showing the slide.
- A reviewer who is told to be hard to please always finds something. Weigh findings on claims and clarity
  highest; style findings that contradict the owner's own stated taste lose.
- Tell the user, in chat, what the reviewers said that you did not change, and why.
- File any new lesson in `taste-rules.md` marked [review].
