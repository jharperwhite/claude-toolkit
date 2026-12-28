# One-time setup of claude-toolkit on a Windows computer. Safe to run again.
#   1. Clone first:  gh repo clone <your-github-name>/claude-toolkit "$HOME\claude-toolkit"
#   2. Then run:     powershell -ExecutionPolicy Bypass -File "$HOME\claude-toolkit\setup.ps1"
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$claude = Join-Path $HOME ".claude"
$skills = Join-Path $claude "skills"
New-Item -ItemType Directory -Force $skills | Out-Null

# link every skill in the repo into ~/.claude/skills (a junction needs no admin rights)
Get-ChildItem -Directory (Join-Path $repo "plugins\*\skills\*") | ForEach-Object {
  $link = Join-Path $skills $_.Name
  if (Test-Path $link) {
    $item = Get-Item $link -Force
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { $item.Delete() }
    else { Rename-Item $link ($link + ".old-" + (Get-Date -Format yyyyMMddHHmmss)); "Moved an existing $($_.Name) folder aside" }
  }
  New-Item -ItemType Junction -Path $link -Target $_.FullName | Out-Null
  "Linked skill $($_.Name)"
}

# load the global rules in every session through an import line in ~/.claude/CLAUDE.md
$global = Join-Path $claude "CLAUDE.md"
# (forward slashes, and "\ " for a space: Claude Code stops reading an import path at a plain backslash)
$old = "@" + (Join-Path $repo "global\CLAUDE.md")
$line = $old.Replace("\", "/").Replace(" ", "\ ")
$text = ""
if (Test-Path $global) { $text = [IO.File]::ReadAllText($global).Replace($old, $line) }
if (-not $text.Contains($line)) { $text = ($text.TrimEnd() + "`n`n$line`n").TrimStart() }
[IO.File]::WriteAllText($global, $text)
"Global rules imported in $global"

# Python packages for the slide kit
python -m pip install --quiet --upgrade -r (Join-Path $repo "requirements.txt")
"Python packages installed"

# tools check
foreach ($t in "git", "gh") { if (Get-Command $t -ErrorAction SilentlyContinue) { "$t found" } else { "MISSING: $t (winget install --id Git.Git / GitHub.cli)" } }
if (Test-Path "HKLM:\SOFTWARE\Microsoft\Office\ClickToRun") { "PowerPoint found (renders and merges)" } else { "PowerPoint not found: install it, or LibreOffice for renders" }
"Done. Restart Claude Code so it picks up the skills and rules."
