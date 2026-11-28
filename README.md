# claude-toolkit

My Claude Code toolkit: the skills, rules and scripts that should work the same on every computer.

## What's in it

| Path | What it is |
|---|---|
| `global/CLAUDE.md` | My working rules for every Claude session (writing style, privacy, and the rule that Claude saves toolkit changes to GitHub) |
| `plugins/pitch-deck/skills/pitch-deck-slides/` | The pitch-deck slide skill: my taste rules, notes on the CLBT, SPHR and BLBD sample decks, the sample PDFs, a deck-profile template |
| `.../pitch-deck-slides/kit/` | `deck_kit.py` (python-pptx slide helpers, any deck) and `render.py` (slides to PNG and merging, Windows or Mac) |
| `setup.ps1`, `setup.sh` | One-time setup on a new Windows or Mac computer |
| `.claude-plugin/marketplace.json` | Lets someone else install the skill as a Claude Code plugin |

## How it works day to day

- Each skill folder is linked into `~/.claude/skills/`, so Claude uses the copy in this repo directly.
- When Claude improves a skill (for example after I correct a slide), it commits and pushes here in the same turn. The other computer gets it with the next `git pull`, which Claude runs at the start of a session.
- Decks, models and renders are **not** here. They stay as normal files in each project folder, where I open them.

## Each new pitch

1. Make a project folder and put the master .pptx (and research) in it.
2. Start Claude Code in that folder and ask for slides. The skill makes `.claude/deck-profile.md` for that deck from the master and keeps it current.
3. Feedback about my taste goes into the skill here; feedback about that deck goes into its profile.

## New computer

See [SETUP.md](SETUP.md).

## Sharing with a teammate

They can install the skill as a plugin (the repo must be shared with them):

```
/plugin marketplace add <your-github-name>/claude-toolkit
/plugin install pitch-deck@claude-toolkit
```
