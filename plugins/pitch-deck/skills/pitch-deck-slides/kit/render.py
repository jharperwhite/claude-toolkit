# -*- coding: utf-8 -*-
"""Render slides of a .pptx to PNG, and merge one-slide files into one deck, on Windows or macOS.

    python render.py deck.pptx out_dir [--width 2000]          # every slide -> out_dir/<stem>_slideN.png
    python render.py --merge out.pptx a.pptx b.pptx c.pptx      # put one-slide files together, then render out.pptx

Engines, tried in order:
  1. PowerPoint on Windows (COM, through PowerShell). Truest to what the user sees.
  2. PowerPoint for Mac (AppleScript): saves a PDF, then PyMuPDF turns pages into PNGs.
  3. LibreOffice (soffice --headless): saves a PDF, then PyMuPDF. Works anywhere LibreOffice is installed;
     fonts and chart details can differ slightly from PowerPoint, so check text fit with a PowerPoint render
     before the user sees a slide when one is available.
Merging needs PowerPoint (Windows or Mac). Without it, merging is skipped and each slide stays its own file.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def _ps(script):
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or r.stdout.strip())
    return r.stdout


def _pdf_to_png(pdf, out_dir, stem, width):
    import pymupdf
    doc = pymupdf.open(str(pdf))
    paths = []
    for i, page in enumerate(doc, 1):
        zoom = width / page.rect.width
        p = Path(out_dir) / f"{stem}_slide{i}.png"
        page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom)).save(str(p))
        paths.append(p)
    return paths


def _soffice():
    for c in ("soffice", "libreoffice", "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if shutil.which(c) or Path(c).exists():
            return c
    return None


def render(pptx, out_dir, width=2000):
    pptx, out_dir = Path(pptx).resolve(), Path(out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = pptx.stem
    if sys.platform.startswith("win"):
        try:
            h = int(width * 0.75)
            _ps(f'''$pp = New-Object -ComObject PowerPoint.Application
try {{
  $p = $pp.Presentations.Open("{pptx}", $true, $false, $false)
  $w = {width}; $h = [int]($w * $p.PageSetup.SlideHeight / $p.PageSetup.SlideWidth)
  for ($k = 1; $k -le $p.Slides.Count; $k++) {{ $p.Slides.Item($k).Export("{out_dir}\\{stem}_slide$k.png", "PNG", $w, $h) }}
  $p.Close()
}} finally {{ $pp.Quit() }}''')
            return sorted(out_dir.glob(f"{stem}_slide*.png"))
        except Exception as e:
            print("PowerPoint render failed, trying LibreOffice:", e)
    with tempfile.TemporaryDirectory() as td:
        pdf = Path(td) / f"{stem}.pdf"
        if sys.platform == "darwin" and Path("/Applications/Microsoft PowerPoint.app").exists():
            try:
                subprocess.run(["osascript", "-e", f'''tell application "Microsoft PowerPoint"
  open POSIX file "{pptx}"
  set p to active presentation
  save p in POSIX file "{pdf}" as save as PDF
  close p saving no
end tell'''], check=True, capture_output=True)
                if pdf.exists():
                    return _pdf_to_png(pdf, out_dir, stem, width)
            except Exception as e:
                print("PowerPoint for Mac render failed, trying LibreOffice:", e)
        so = _soffice()
        if not so:
            raise RuntimeError("No renderer found: install PowerPoint or LibreOffice (see SETUP.md)")
        subprocess.run([so, "--headless", "--convert-to", "pdf", "--outdir", td, str(pptx)], check=True,
                       capture_output=True)
        return _pdf_to_png(pdf, out_dir, stem, width)


def merge(out, parts):
    out = Path(out).resolve()
    parts = [Path(p).resolve() for p in parts]
    shutil.copyfile(parts[0], out)
    if sys.platform.startswith("win"):
        inserts = "\n".join(f'  [void]$p.Slides.InsertFromFile("{q}", $p.Slides.Count)' for q in parts[1:])
        _ps(f'''$pp = New-Object -ComObject PowerPoint.Application
try {{
  $p = $pp.Presentations.Open("{out}", $false, $false, $false)
{inserts}
  $p.Save(); $p.Close()
}} finally {{ $pp.Quit() }}''')
        return out
    if sys.platform == "darwin" and Path("/Applications/Microsoft PowerPoint.app").exists():
        lines = "\n".join(f'  insert slides from POSIX file "{q}" into p' for q in parts[1:])
        subprocess.run(["osascript", "-e", f'''tell application "Microsoft PowerPoint"
  open POSIX file "{out}"
  set p to active presentation
{lines}
  save p
  close p
end tell'''], check=True, capture_output=True)
        return out
    print("Merging needs PowerPoint; the slides stay as separate files.")
    return None


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx", nargs="?")
    ap.add_argument("out_dir", nargs="?")
    ap.add_argument("--width", type=int, default=2000)
    ap.add_argument("--merge", nargs="+", metavar=("OUT", "PART"))
    a = ap.parse_args()
    if a.merge:
        o = merge(a.merge[0], a.merge[1:])
        if o:
            for p in render(o, Path(o).parent, a.width):
                print(p)
    else:
        for p in render(a.pptx, a.out_dir or Path(a.pptx).parent, a.width):
            print(p)
