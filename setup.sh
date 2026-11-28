#!/usr/bin/env bash
# One-time setup of claude-toolkit on a Mac (or Linux). Safe to run again.
#   1. Clone first:  gh repo clone <your-github-name>/claude-toolkit ~/claude-toolkit
#   2. Then run:     bash ~/claude-toolkit/setup.sh
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"
skills="$HOME/.claude/skills"
mkdir -p "$skills"

# link every skill in the repo into ~/.claude/skills
for d in "$repo"/plugins/*/skills/*/; do
  name="$(basename "$d")"
  link="$skills/$name"
  if [ -L "$link" ]; then rm "$link"
  elif [ -e "$link" ]; then mv "$link" "$link.old-$(date +%Y%m%d%H%M%S)"; echo "Moved an existing $name folder aside"; fi
  ln -s "${d%/}" "$link"
  echo "Linked skill $name"
done

# load the global rules in every session through an import line in ~/.claude/CLAUDE.md
global="$HOME/.claude/CLAUDE.md"
line="@$repo/global/CLAUDE.md"
touch "$global"
grep -qxF "$line" "$global" || printf '\n%s\n' "$line" >> "$global"
echo "Global rules imported in $global"

# Python packages for the slide kit
python3 -m pip install --quiet --upgrade -r "$repo/requirements.txt" || python3 -m pip install --user --quiet -r "$repo/requirements.txt"
echo "Python packages installed"

for t in git gh; do command -v "$t" >/dev/null && echo "$t found" || echo "MISSING: $t (brew install $t)"; done
if [ -d "/Applications/Microsoft PowerPoint.app" ]; then echo "PowerPoint found (renders and merges)"
elif command -v soffice >/dev/null || [ -d "/Applications/LibreOffice.app" ]; then echo "LibreOffice found (renders only)"
else echo "No renderer: install PowerPoint, or LibreOffice (brew install --cask libreoffice)"; fi
echo "Done. Restart Claude Code so it picks up the skills and rules."
