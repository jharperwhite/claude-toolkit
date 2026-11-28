# Setting up a new computer (about 10 minutes)

Do these once on each computer. After that, Claude keeps everything in sync.

## Windows

1. Install the tools (PowerShell):
   ```
   winget install --id Git.Git -e
   winget install --id GitHub.cli -e
   winget install --id Python.Python.3.13 -e
   ```
   Also install Claude Code and PowerPoint (needed to render and merge slides).
2. Sign in to GitHub (a browser window opens; this step is yours, Claude cannot do it):
   ```
   gh auth login
   ```
   Choose GitHub.com, HTTPS, "Login with a web browser".
3. Download the toolkit and run setup:
   ```
   gh repo clone <your-github-name>/claude-toolkit "$HOME\claude-toolkit"
   powershell -ExecutionPolicy Bypass -File "$HOME\claude-toolkit\setup.ps1"
   ```
4. Restart Claude Code.

## Mac

1. Install the tools (Terminal; installs Homebrew first if you do not have it, from https://brew.sh):
   ```
   brew install git gh python
   ```
   Also install Claude Code, and PowerPoint for Mac (or `brew install --cask libreoffice` for renders only).
2. Sign in to GitHub (yours to do):
   ```
   gh auth login
   ```
3. Download the toolkit and run setup:
   ```
   gh repo clone <your-github-name>/claude-toolkit ~/claude-toolkit
   bash ~/claude-toolkit/setup.sh
   ```
4. Restart Claude Code.

## What setup does

- Links each skill into `~/.claude/skills/` so Claude loads it in every project.
- Adds one line to `~/.claude/CLAUDE.md` that loads `global/CLAUDE.md`, my rules for every session.
- Installs the Python packages the slide kit needs.
- Checks that git, gh and a slide renderer are present.

## Project folders on the new computer

Projects (a pitch's research, model and decks) are separate from the toolkit. If a project is in its own private repo, download it with `gh repo clone <your-github-name>/<project-repo>`. Otherwise copy the folder over (or keep projects in OneDrive or Google Drive).

## If something looks out of date

Ask Claude "pull the toolkit", or run `git -C ~/claude-toolkit pull`.
