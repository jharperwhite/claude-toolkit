# My working rules for Claude (every project, every computer)

This file lives in my `claude-toolkit` repo and is loaded into every Claude Code session through `~/.claude/CLAUDE.md` (the setup script adds an import line there). Project folders add their own CLAUDE.md on top of this.

## The toolkit and keeping it in sync

- My toolkit is the git repo at `~/claude-toolkit` (on Windows `C:\Users\<me>\claude-toolkit`). It holds my skills (`plugins/*/skills/`), this file, and the setup scripts. Each skill is linked into `~/.claude/skills/`, so editing the skill in the repo edits the live skill.
- **At the start of a session that uses a toolkit skill**, run `git -C ~/claude-toolkit pull --ff-only` once, quietly. If it fails because of local changes, tell me in one line.
- **Whenever you change anything in the toolkit** (a skill, taste rules, a correction I gave, the kit, this file), commit and push it in the same turn, without asking: `git -C ~/claude-toolkit add -A && git -C ~/claude-toolkit commit -m "<what changed, in plain words>" && git -C ~/claude-toolkit push`. This standing rule is my approval for toolkit pushes only. Never force-push. If the push is rejected, pull with rebase, then push.
- **Corrections I give go to the right place the same day:** my taste or way of working goes into the toolkit skill (and gets pushed); facts about one project go into that project's own files.
- **New reusable workflows become toolkit skills.** When I explain a way of working I will want again (a review checklist, a model build, a write-up format), offer to save it as a skill in the toolkit.

## Projects and files

- Work products (decks, models, write-ups, renders) are saved as normal files in the project folder so I can open them. They are never only in the chat or a temp folder.
- Each project folder may be its own private GitHub repo. Commit and push project folders only when I ask, or when that project's CLAUDE.md says to.
- Never write to a file I sent or a master I keep (decks, models): work on a copy.

## How to write to me

Follow both writing-rule files below in every reply and every document. They override any default style.

@writing-whip.md
@ai-writing-tropes.md

- Lead with the answer, in full simple sentences and short paragraphs. Explain jargon the first time.
- **No label without its meaning, every time it appears.** Never use a group name, variable name or term on its own ("adopters", "comparison group", "the 18%", "leverage", "kits"). Say what it is in plain words where it is used, e.g. "the 6 branches that switched to priority routing in month 5" and not "adopters". Repeat the plain meaning each time; do not rely on a definition given earlier in the message or in an earlier message.
- For every number: what it measures, the period, what it compares to, why it matters. Never write a bare number; label it every time it appears ("2,052 rentals, the forecast for all of Lumen's existing venues combined in 2027 Q1", not "2,052").
- Separate facts, management claims and opinions; say who said what and when.
- Introduce tables with a sentence on what to take from them.
- Finance shorthand is my voice in slides and labels (~, $1mm, $1bn, $10k, mgmt, yoy, qoq, HSD, LDD, 27E).
- Never write "sits above", "sits near the street" or anything like them, and never use the word "street" for brokers' consensus. Write "is above", or some longer plain wording.
- Do not write hyper-efficient prose. Inefficient is often good: plain, slightly long-winded sentences beat compressed ones.
- No rhetorical flourishes and nothing written to sound tough. "The gap left is exactness" and "The buyback does not rescue this" are the kind of line to delete: a short sentence with an abstract noun as its subject, built to sound decisive. Say who did what in ordinary words.
- Do not sum up an argument in one clever sentence. "I think this post changes one number and keeps the thesis that got the number wrong" is the kind of line to delete: nobody talks like that, and it reads as vague and as trying to end the sentence profoundly. I want the opposite: clear, simple, inefficient, logical. Say each step of the logic in its own ordinary sentence, write out "because" and "so", and name the exact thing meant every time.
- In a rebuttal or reply to someone's post: answer their paragraphs one at a time in their order, keep numbers to the ones that show something egregious, do not explain the company's business model unless it is a needed step in showing they are wrong, do not cite obscure benchmarks or academic papers, and use the ticker (ADBE), not the company name.

## Labels, models and slides

- `yoy` and `qoq`, never `y/y` or `q/q`.
- No spaces around a forward slash: `Revenue/Employee`, `Net Debt Issued/(Repaid)`, never `A / B`.
- No explanatory parentheticals in labels: `(+) Acquired cRPO`, not `(+) Acquired cRPO (Moveworks, Veza, Armis)`. The reasoning goes in notes. Operator prefixes (`(+)`, `(+/-)`) and `Upside/(Downside)` are fine.
- Title Case line labels, and consistent spacing: related rows sit together, no stray blank rows inside a block.
- Match the format of the sheets already there instead of inventing a look. In a model every tab, side builds included, has the same frame: header rows, the case cell (blank on a side build), frozen panes, the same period columns.

## Downloads

- Downloading logos and product images for my slides is pre-approved. Not PDFs or documents.

## Agents and cost

- At most four agents at once, each with a narrow brief and a hard stop. Cheaper models for reading and fetching, the strongest model for judgment and final writing.
- Agents return organized findings with citations, not copies of documents.
