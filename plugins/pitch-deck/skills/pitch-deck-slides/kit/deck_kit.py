# -*- coding: utf-8 -*-
"""Shared helpers for building pitch-deck slides with python-pptx, on any deck's master, on Windows or macOS.

Usage in a slide build script:

    import sys
    sys.path.insert(0, r"<path to this kit folder>")      # or copy deck_kit.py next to the script
    import deck_kit as kit
    kit.configure(master="path/to/Master.pptx", assets="path/to/slide_assets", font="Garamond")
    prs, header_tpl, layout = kit.open_deck()

configure() reads the master's theme colours, so the palette names below (DEEP, NAVY, MID, BRIGHT, LIGHT, GREEN,
RED) follow the deck: dk2, accent1 to accent6. Pass palette={...} to override any of them. The master is opened
read-only and never saved over.
"""
import copy
import os
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
MASTER = None            # set by configure()
ASSETS = None            # set by configure()
ROOT = None              # the master's folder, for scripts that read files next to it

FONT = "Garamond"
BLACK, WHITE = "000000", "FFFFFF"
# Neutral placeholders only. The real colours come from the deck: configure() reads the master's theme
# (dk2 -> DEEP, accent1..6 -> NAVY, MID, BRIGHT, LIGHT, GREEN, RED) and derives PALE, ICE and SOFT as tints of
# the main accent. Pass palette={...} to set any of them by hand. The names are slots, not hues: NAVY is "the
# main accent", BRIGHT "the highlight", whatever colour the deck uses.
DEEP, NAVY, MID, BRIGHT, LIGHT, PALE = "1F2328", "3A3F47", "5A6170", "7A8290", "A3A9B3", "E6E8EB"
GREEN, RED, SRC_GREY = "00B050", "C00000", "404040"
ICE, DKGREEN = "F2F3F5", "049443"


def tint(hex_colour, amount):
    """Mix a colour with white: amount 0 gives the colour, 1 gives white."""
    r, g, b = (int(hex_colour[i:i + 2], 16) for i in (0, 2, 4))
    return "".join(f"{round(c + (255 - c) * amount):02X}" for c in (r, g, b))
HEADER_LAYOUT, HEADER_SLIDE = "Content", 1     # the layout slides are built on; the master slide that holds a header table


def theme_colours(pptx_path):
    """{slot: hex} from the deck's theme (dk1, lt1, dk2, lt2, accent1..6, hlink)."""
    with zipfile.ZipFile(pptx_path) as z:
        name = sorted(n for n in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml$", n))[0]
        xml = z.read(name).decode("utf-8")
    out = {}
    for slot in ("dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3", "accent4", "accent5", "accent6", "hlink"):
        m = re.search(rf"<a:{slot}>(.*?)</a:{slot}>", xml, re.S)
        if m:
            v = re.search(r'(?:val|lastClr)="([0-9A-Fa-f]{6})"', m.group(1))
            if v:
                out[slot] = v.group(1).upper()
    return out


def configure(master, assets=None, font=None, palette=None, layout="Content", header_slide=1, use_theme=True):
    """Point the kit at a deck. palette keys: DEEP NAVY MID BRIGHT LIGHT PALE GREEN RED ICE DKGREEN SOFT SRC_GREY."""
    global MASTER, ASSETS, ROOT, FONT, HEADER_LAYOUT, HEADER_SLIDE
    MASTER = Path(master).resolve()
    ROOT = MASTER.parent
    ASSETS = Path(assets).resolve() if assets else ROOT / "slide_assets"
    HEADER_LAYOUT, HEADER_SLIDE = layout, header_slide
    g = globals()
    if font:
        FONT = font
    else:
        m = re.search(r'<a:minorFont><a:latin typeface="([^"]+)"', _theme_xml(MASTER))
        if m:
            FONT = m.group(1)
    if use_theme:
        t = theme_colours(MASTER)
        for name, slot in (("DEEP", "dk2"), ("NAVY", "accent1"), ("MID", "accent2"), ("BRIGHT", "accent3"),
                           ("LIGHT", "accent4"), ("GREEN", "accent5"), ("RED", "accent6")):
            if slot in t:
                g[name] = t[slot]
        g["PALE"], g["ICE"], g["SOFT"] = tint(g["NAVY"], 0.85), tint(g["NAVY"], 0.92), tint(g["NAVY"], 0.65)
    for k, v in (palette or {}).items():
        g[k] = v.upper()
    return {"master": str(MASTER), "assets": str(ASSETS), "font": FONT,
            "palette": {k: g[k] for k in ("DEEP", "NAVY", "MID", "BRIGHT", "LIGHT", "PALE", "GREEN", "RED", "ICE", "SOFT")}}


def _theme_xml(pptx_path):
    with zipfile.ZipFile(pptx_path) as z:
        name = sorted(n for n in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml$", n))[0]
        return z.read(name).decode("utf-8")


def rgb(h):
    return RGBColor.from_string(h)


def open_deck():
    """Returns (presentation with no slides, header-table template, Content layout)."""
    if MASTER is None:
        raise RuntimeError("call kit.configure(master=...) first")
    prs = Presentation(str(MASTER))
    header_tpl = None
    if len(prs.slides) > HEADER_SLIDE:
        tables = [s for s in prs.slides[HEADER_SLIDE].shapes if s.has_table]
        if tables:
            header_tpl = copy.deepcopy(tables[0]._element)
    lst = prs.slides._sldIdLst
    for sld in list(lst):
        prs.part.drop_rel(sld.rId)
        lst.remove(sld)
    layout = next((l for l in prs.slide_layouts if l.name == HEADER_LAYOUT), prs.slide_layouts[0])
    return prs, header_tpl, layout


def add_header(slide, template, text, x, y, w):
    """Copy of the master's one-cell header table (bold centred text over a thin rule)."""
    el = copy.deepcopy(template)
    c = el.find(".//" + qn("p:cNvPr"))
    c.set("id", str(slide.shapes._next_shape_id))
    c.set("name", "Header: " + text)
    for ext in c.findall(qn("a:extLst")):
        c.remove(ext)
    xfrm = el.find(qn("p:xfrm"))
    xfrm.find(qn("a:off")).set("x", str(Inches(x)))
    xfrm.find(qn("a:off")).set("y", str(Inches(y)))
    xfrm.find(qn("a:ext")).set("cx", str(Inches(w)))
    el.find(".//" + qn("a:gridCol")).set("w", str(Inches(w)))
    el.find(".//" + qn("a:t")).text = text
    slide.shapes._spTree.append(el)


def _bullet(p, indent=0.17):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(Inches(indent)))
    pPr.set("indent", str(-Inches(indent)))
    etree.SubElement(pPr, qn("a:buFont")).set("typeface", "Wingdings")
    etree.SubElement(pPr, qn("a:buChar")).set("char", "§")


def fill_text(tf, paras, size=12, color=BLACK, align=PP_ALIGN.LEFT, bullet=False, space_after=0, line_spacing=None):
    """paras: list of paragraphs. A paragraph is a string, a (text, opts) run, or a list of those.
    opts keys: b, i, size, color, font."""
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        if line_spacing:
            p.line_spacing = line_spacing
        if bullet:
            _bullet(p)
        runs = [para] if isinstance(para, (str, tuple)) else para
        for r in runs:
            text, o = (r, {}) if isinstance(r, str) else r
            run = p.add_run()
            run.text = text
            f = run.font
            f.name = o.get("font", FONT)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("b", False)
            f.italic = o.get("i", False)
            f.color.rgb = rgb(o.get("color", color))


def add_text(slide, x, y, w, h, paras, size=12, color=BLACK, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, bullet=False, space_after=0, line_spacing=None, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    fill_text(tf, paras, size, color, align, bullet, space_after, line_spacing)
    return tb


def add_block(slide, x, y, w, h, paras=None, fill=None, line=None, line_w=1.0, size=12, color=BLACK,
              align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE, margin=0.10, space_after=0, name=None):
    """Square-cornered rectangle with its text inside. fill/line are hex strings or None."""
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        sh.name = name
    sh.shadow.inherit = False
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line)
        sh.line.width = Pt(line_w)
    else:
        sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.05)
    tf.vertical_anchor = anchor
    if paras:
        fill_text(tf, paras, size, color, align, False, space_after, None)
    return sh


def add_picture(slide, path, x, y, w=None, h=None, name=None):
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y),
                                   Inches(w) if w else None, Inches(h) if h else None)
    if name:
        pic.name = name
    return pic


def set_plot_layout(chart, x, y, w, h):
    """Fix the inner plot rectangle as fractions of the chart frame."""
    plot_area = chart._chartSpace.find(".//" + qn("c:plotArea"))
    old = plot_area.find(qn("c:layout"))
    if old is not None:
        plot_area.remove(old)
    layout = etree.Element(qn("c:layout"))
    plot_area.insert(0, layout)
    ml = etree.SubElement(layout, qn("c:manualLayout"))
    for tag, val in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge"),
                     ("x", x), ("y", y), ("w", w), ("h", h)):
        etree.SubElement(ml, qn("c:" + tag)).set("val", str(val))


def series_name_value_labels(ser, color, size=12, number_format='0"%"'):
    """Native labels reading 'Series name 65%' on one line. (Custom per-point label text wraps
    or truncates in PowerPoint even with wrap='none'; series-level labels do not.)"""
    dls = ser.data_labels
    dls.show_series_name = True
    dls.show_value = True
    dls.show_category_name = False
    dls.number_format = number_format
    dls.number_format_is_linked = False
    dls.font.name = FONT
    dls.font.size = Pt(size)
    dls.font.bold = True
    dls.font.color.rgb = rgb(color)
    el = dls._element
    el.find(qn("c:txPr")).find(qn("a:bodyPr")).set("wrap", "none")
    sep = etree.Element(qn("c:separator"))
    sep.text = " "
    el.find(qn("c:showBubbleSize")).addnext(sep)


def add_plain_table(slide, x, y, col_w, row_h, rows, name=None, size=11):
    """Brutalist table: no style, no banding, first column left, the rest centred.
    rows = list of rows; each cell is text or (text, opts). A rule sits under the first row."""
    n_r, n_c = len(rows), len(rows[0])
    gf = slide.shapes.add_table(n_r, n_c, Inches(x), Inches(y), Inches(sum(col_w)), Inches(row_h * n_r))
    if name:
        gf.name = name
    tbl = gf.table
    tbl.first_row = False
    tbl.horz_banding = False
    gf._element.find(".//" + qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for j, w in enumerate(col_w):
        tbl.columns[j].width = Inches(w)
    for i, row in enumerate(rows):
        tbl.rows[i].height = Inches(row_h)
        for j, cell_def in enumerate(row):
            text, o = (cell_def, {}) if isinstance(cell_def, str) else cell_def
            cell = tbl.cell(i, j)
            cell.margin_left = cell.margin_right = Inches(0.02)
            cell.margin_top = cell.margin_bottom = Inches(0.015)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            para = cell.text_frame.paragraphs[0]
            para.alignment = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
            run = para.add_run()
            run.text = text
            f = run.font
            f.name = FONT
            f.size = Pt(o.get("size", size))
            f.bold = o.get("b", False)
            f.color.rgb = rgb(o.get("color", BLACK))
            if i == 0:
                tcPr = cell._tc.get_or_add_tcPr()
                ln = etree.SubElement(tcPr, qn("a:lnB"))
                ln.set("w", "9525")
                etree.SubElement(etree.SubElement(ln, qn("a:solidFill")), qn("a:srgbClr")).set("val", BLACK)
    return gf


def add_source(slide, text):
    """The one small line allowed on a slide: under the footer rule, Garamond 8 pt, dark grey."""
    return add_text(slide, 0.33, 7.01, 9.34, 0.3, [[text]], size=8, color=SRC_GREY, name="Source line")


def word_count(slide):
    n = 0
    for sh in slide.shapes:
        if sh.shape_type == 6:
            n += sum(len(s.text_frame.text.split()) for s in sh.shapes if s.has_text_frame)
        elif sh.has_text_frame:
            n += len(sh.text_frame.text.split())
        elif getattr(sh, "has_table", False) and sh.has_table:
            n += sum(len(c.text.split()) for r in sh.table.rows for c in r.cells)
    return n


# ------------------------------------------------------------------ box styles (CLBT's vocabulary, in this deck's palette)
def rounded_box(slide, x, y, w, h, paras=None, fill=ICE, line=BRIGHT, line_w=1.25, dash=True, radius=0.10,
                size=11.5, color=BLACK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE, margin=0.11,
                space_after=0, name=None):
    """Rounded rectangle with its text inside. Default is the tinted box with a dashed accent edge.
    fill or line may be None. radius is in inches."""
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = min(0.5, radius / min(w, h))
    if name:
        sh.name = name
    sh.shadow.inherit = False
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line)
        sh.line.width = Pt(line_w)
        if dash:
            sh.line.dash_style = MSO_LINE.DASH
    else:
        sh.line.fill.background()
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.05)
    tf.vertical_anchor = anchor
    if paras:
        fill_text(tf, paras, size, color, align, False, space_after, None)
    return sh


def quote_box(slide, x, y, w, h, quote_runs, attribution, size=12, name=None, fill=ICE, line=BRIGHT):
    """A quote in the tinted dashed box: highlighted phrases in the runs, italic attribution set right."""
    sh = rounded_box(slide, x, y, w, h, [quote_runs, [("- " + attribution, {"i": True, "size": size - 1})]],
                     fill=fill, line=line, size=size, space_after=3, name=name)
    sh.text_frame.paragraphs[-1].alignment = PP_ALIGN.RIGHT
    return sh


def stat_box(slide, x, y, w, h, number, text_runs, num_w=1.0, num_size=26, num_color=LIGHT, fill=DEEP,
             size=11.5, name=None):
    """Dark rounded box: one big number on the left, bold white words beside it. Returns the group."""
    box = rounded_box(slide, x, y, w, h, fill=fill, line=None, name=(name or "Stat") + " box")
    num = add_text(slide, x + 0.10, y, num_w, h, [[(number, {"b": True, "size": num_size, "color": num_color})]],
                   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name=(name or "Stat") + " number")
    runs = [(r, {"b": True}) if isinstance(r, str) else (r[0], {"b": True, **r[1]}) for r in text_runs]
    txt = add_text(slide, x + 0.10 + num_w + 0.08, y, w - num_w - 0.30, h, [runs], size=size, color=WHITE,
                   anchor=MSO_ANCHOR.MIDDLE, name=(name or "Stat") + " text")
    grp = slide.shapes.add_group_shape([box, num, txt])
    grp.name = name or "Stat box"
    return grp


def callout(slide, x, y, w, h, paras, size=10.5, line=NAVY, line_w=1.0, align=PP_ALIGN.LEFT, name=None):
    """Square white box with a thin edge, for a short explanation set inside a chart's empty area."""
    return add_block(slide, x, y, w, h, paras, fill=WHITE, line=line, line_w=line_w, size=size, color=BLACK,
                     align=align, anchor=MSO_ANCHOR.MIDDLE, margin=0.08, name=name)


def dashed_frame(slide, x, y, w, h, color=BRIGHT, line_w=1.5, rounded=False, name=None):
    """Dashed outline with no fill, to mark the bars or cells that matter."""
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
                                Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        sh.adjustments[0] = min(0.5, 0.08 / min(w, h))
    if name:
        sh.name = name
    sh.shadow.inherit = False
    sh.fill.background()
    sh.line.color.rgb = rgb(color)
    sh.line.width = Pt(line_w)
    sh.line.dash_style = MSO_LINE.DASH
    return sh


def arrow(slide, x1, y1, x2, y2, color=BLACK, width=2.0, name=None):
    """Straight arrow from (x1, y1) to (x2, y2), head at the second point."""
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    if name:
        c.name = name
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(width)
    ln = c.line._get_or_add_ln()
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle")
    tail.set("w", "med")
    tail.set("len", "med")
    return c


def bullets(slide, x, y, w, h, items, size=11.5, space_after=4, name=None):
    """Square bullets, each item a list of runs (bold the few phrases that matter)."""
    return add_text(slide, x, y, w, h, items, size=size, bullet=True, space_after=space_after, name=name)


# ------------------------------------------------------------------ measuring text (so boxes are sized to their words)
_FONTS = {}


def _font_dirs():
    if sys.platform.startswith("win"):
        return [Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
                Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts"]
    if sys.platform == "darwin":
        return [Path("/Library/Fonts"), Path("/System/Library/Fonts"), Path("/System/Library/Fonts/Supplemental"),
                Path.home() / "Library" / "Fonts",
                Path("/Applications/Microsoft PowerPoint.app/Contents/Resources/DFonts")]
    return [Path("/usr/share/fonts"), Path("/usr/local/share/fonts"), Path.home() / ".fonts"]


_FONT_INDEX = None


def font_file(family=None, bold=False, italic=False):
    """Path of the font file for a family and style, found by reading each installed font's own name."""
    global _FONT_INDEX
    from PIL import ImageFont
    family = (family or FONT).lower()
    if _FONT_INDEX is None:
        _FONT_INDEX = {}
        for d in _font_dirs():
            if not d.is_dir():
                continue
            for f in d.rglob("*"):
                if f.suffix.lower() not in (".ttf", ".otf", ".ttc"):
                    continue
                try:
                    fam, style = ImageFont.truetype(str(f), 10).getname()
                except Exception:
                    continue
                st = (style or "").lower()
                key = (fam.lower(), "bold" in st, "italic" in st or "oblique" in st)
                _FONT_INDEX.setdefault(key, str(f))
    for want in ((family, bold, italic), (family, bold, False), (family, False, False)):
        if want in _FONT_INDEX:
            return _FONT_INDEX[want]
    near = [v for (fam, b_, i_), v in _FONT_INDEX.items() if fam.startswith(family) and b_ == bold and i_ == italic]
    if near:
        return near[0]
    raise FileNotFoundError(f"font '{family}' (bold={bold}, italic={italic}) is not installed; install it or pass "
                            f"font= to configure()")


_FONTS = {}


def text_w(text, size, bold=False, italic=False):
    """Width in inches of one line of the deck's font at the given point size."""
    from PIL import ImageFont
    key = (FONT, bold, italic)
    if key not in _FONTS:
        _FONTS[key] = ImageFont.truetype(font_file(FONT, bold, italic), 200)
    return _FONTS[key].getlength(text) / 200 * size / 72


def line_count(text, size, width, bold=False, italic=False):
    """How many lines the text takes when wrapped to the width (inches). A little pessimistic on purpose."""
    lines, cur = 1, ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if text_w(trial, size, bold, italic) > width * 0.97:
            lines += 1
            cur = word
        else:
            cur = trial
    return lines


# ------------------------------------------------------------------ chart fixes that python-pptx does not expose
def labels_no_wrap(data_labels):
    """Stop PowerPoint wrapping value labels to the bar's width ("$5.30" broke into "$5." and "30")."""
    data_labels.font.name = FONT                      # makes sure c:txPr exists
    data_labels._element.find(qn("c:txPr")).find(qn("a:bodyPr")).set("wrap", "none")


def flat_category_labels(axis, skip=None):
    """Keep category labels horizontal, and optionally show only every nth one."""
    axis.tick_labels.font.name = FONT                 # makes sure c:txPr exists
    body = axis._element.find(qn("c:txPr")).find(qn("a:bodyPr"))
    body.set("rot", "0")
    body.set("vert", "horz")
    if skip:
        for tag in ("c:tickLblSkip", "c:tickMarkSkip"):
            old = axis._element.find(qn(tag))
            if old is not None:
                axis._element.remove(old)
        anchor = axis._element.find(qn("c:noMultiLvlLbl"))
        for tag in ("c:tickLblSkip", "c:tickMarkSkip"):
            el = etree.Element(qn(tag))
            el.set("val", str(skip))
            if anchor is not None:
                anchor.addprevious(el)
            else:
                axis._element.append(el)


# ------------------------------------------------------------------ third round (11 Nov): quieter pieces
SOFT = "C9CDD3"          # pale tint for large bars, so the dark colour is kept for small ones (set from the theme)


def tag(slide, x, y, w, h, paras, size=10.5, align=PP_ALIGN.CENTER, line=BLACK, line_w=0.75, name=None):
    """White box with a thin dark outline. The colour belongs to the number inside, never to the outline."""
    return add_block(slide, x, y, w, h, paras, fill=WHITE, line=line, line_w=line_w, size=size, color=BLACK,
                     align=align, anchor=MSO_ANCHOR.MIDDLE, margin=0.05, name=name)


def rule(slide, x1, y1, x2, y2, color=BLACK, width=0.75, dash=False, name=None):
    """Thin straight line: a row rule, a divider, a guide."""
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(width)
    if dash:
        c.line.dash_style = MSO_LINE.DASH
    if name:
        c.name = name
    return c


def label(slide, x, y, w, text, size=12, align=PP_ALIGN.LEFT, color=BLACK, italic=False, name=None):
    """A section label as plain bold text, for when the header table would be too much."""
    return add_text(slide, x, y, w, 0.24, [[(text, {"b": True, "i": italic, "color": color})]], size=size, align=align,
                    anchor=MSO_ANCHOR.MIDDLE, name=name)


def logo_row(slide, folder, names_h, x0, x1, y_mid, prefix="Logo"):
    """Lay logos out left to right between x0 and x1 with even gaps, centred on y_mid. names_h = ((file stem, height in), ...)."""
    from PIL import Image
    sizes = []
    for nm, h in names_h:
        im = Image.open(Path(folder) / f"{nm}.png")
        sizes.append((nm, h, h * im.size[0] / im.size[1]))
    gap = (x1 - x0 - sum(w for _, _, w in sizes)) / max(len(sizes) - 1, 1)
    x, out = x0, []
    for nm, h, w in sizes:
        out.append(add_picture(slide, Path(folder) / f"{nm}.png", x, y_mid - h / 2, h=h, name=f"{prefix} {nm}"))
        x += w + gap
    return out


# ------------------------------------------------------------------ fourth round (11 Nov): pieces for composed graphics
def chip(slide, x, y, w, h, text, fill=DEEP, color=WHITE, size=10, name=None):
    """Small filled rounded label, like a product badge: white bold text on a dark fill."""
    return rounded_box(slide, x, y, w, h, [[(text, {"b": True})]], fill=fill, line=None, size=size, color=color,
                       align=PP_ALIGN.CENTER, margin=0.02, radius=0.05, name=name)


def step_arrow(slide, x, y1, y2, x2, color=NAVY, width=1.5, dash=False, name=None):
    """Down from (x, y1) to (x, y2), then across to (x2, y2) with an arrowhead: one step down a ladder."""
    v = rule(slide, x, y1, x, y2, color=color, width=width, dash=dash, name=(name or "Step") + " down")
    h = arrow(slide, x, y2, x2, y2, color=color, width=width, name=(name or "Step") + " across")
    if dash:
        h.line.dash_style = MSO_LINE.DASH
    return [v, h]


def bracket(slide, x, y1, y2, depth=0.08, side="right", color=BLACK, width=1.0, name=None):
    """A square bracket spanning y1 to y2 at x, opening to the left (side='right') or to the right (side='left')."""
    d = -depth if side == "right" else depth
    return [rule(slide, x + d, y1, x, y1, color=color, width=width, name=(name or "Bracket") + " top"),
            rule(slide, x, y1, x, y2, color=color, width=width, name=(name or "Bracket") + " side"),
            rule(slide, x + d, y2, x, y2, color=color, width=width, name=(name or "Bracket") + " bottom")]


def circle_photo(src, dst, size=600):
    """Saves a square-cropped, circle-masked copy of a headshot (RGBA) and returns the path."""
    from PIL import Image, ImageDraw
    im = Image.open(src).convert("RGB")
    side = min(im.size)
    left = (im.width - side) // 2
    sq = im.crop((left, 0, left + side, side)).resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    sq.putalpha(mask.resize((size, size), Image.LANCZOS))
    Path(dst).parent.mkdir(exist_ok=True)
    sq.save(dst)
    return dst


def number_dot(slide, x, y, d, text, fill=NAVY, color=WHITE, size=10.5, name=None):
    """A small filled circle with a number in it, to label a thesis or a step."""
    sh = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    sh.shadow.inherit = False
    sh.fill.solid()
    sh.fill.fore_color.rgb = rgb(fill)
    sh.line.fill.background()
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    fill_text(tf, [[(text, {"b": True})]], size=size, color=color, align=PP_ALIGN.CENTER)
    if name:
        sh.name = name
    return sh


# ------------------------------------------------------------------ thesis slides (11 Nov): small finishing pieces
def soft_shadow(shape, alpha=35, dist=0.02, blur=0.03):
    """A light drop shadow on every run of a text shape, as the samples put under their giant numbers."""
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            rPr = r._r.get_or_add_rPr()
            for old in rPr.findall(qn("a:effectLst")):
                rPr.remove(old)
            eff = etree.Element(qn("a:effectLst"))
            sh = etree.SubElement(eff, qn("a:outerShdw"))
            sh.set("blurRad", str(Inches(blur)))
            sh.set("dist", str(Inches(dist)))
            sh.set("dir", "2700000")
            sh.set("algn", "tl")
            clr = etree.SubElement(sh, qn("a:srgbClr"))
            clr.set("val", "000000")
            etree.SubElement(clr, qn("a:alpha")).set("val", str(alpha * 1000))
            # effectLst must come after the fill and before the font elements
            anchor = rPr.find(qn("a:solidFill"))
            if anchor is not None:
                anchor.addnext(eff)
            else:
                rPr.insert(0, eff)
    return shape


def logo_in_cell(slide, path, cx, cy, max_w, max_h, name=None):
    """Place a logo centred on (cx, cy), as large as fits inside max_w x max_h."""
    from PIL import Image
    im = Image.open(path)
    ar = im.size[0] / im.size[1]
    w = min(max_w, max_h * ar)
    h = w / ar
    return add_picture(slide, path, cx - w / 2, cy - h / 2, w=w, name=name)


def steps(slide, x, y, w, items, size=11, gap=0.10, num_w=0.36, name="Step"):
    """Numbered method steps in the samples' style: a bold bracketed number, then one or two lines.
    items = list of run lists. Returns the y just below the last step."""
    for k, runs in enumerate(items, start=1):
        plain = "".join(r if isinstance(r, str) else r[0] for r in runs)
        n = line_count(plain, size, w - num_w)
        h = n * size * 1.2 / 72 + 0.02
        add_text(slide, x, y, num_w, h, [[(f"[ {k} ]", {"b": True})]], size=size, name=f"{name} {k} number")
        add_text(slide, x + num_w, y, w - num_w, h, [runs], size=size, name=f"{name} {k}")
        y += h + gap
    return y - gap


# ------------------------------------------------------------------ Thesis 2 (11 Nov): a brace that ties rows to a result
def brace(slide, x, y1, y2, w=0.14, side="right", color=BLACK, width=1.0, name=None):
    """A curly brace spanning y1 to y2. side='right' draws '}' (its point faces right), side='left' draws '{'."""
    shp = MSO_SHAPE.RIGHT_BRACE if side == "right" else MSO_SHAPE.LEFT_BRACE
    sh = slide.shapes.add_shape(shp, Inches(x), Inches(y1), Inches(w), Inches(y2 - y1))
    sh.shadow.inherit = False
    sh.fill.background()
    sh.line.color.rgb = rgb(color)
    sh.line.width = Pt(width)
    if name:
        sh.name = name
    return sh


def line_count_runs(runs, size, width):
    """Lines a paragraph of mixed runs takes at the width (inches), measuring each word in its own weight.
    runs = list of strings or (text, opts) with opts keys b, i, size."""
    words = []
    for r in runs:
        text, o = (r, {}) if isinstance(r, str) else r
        parts = text.split(" ")
        for k, part in enumerate(parts):
            glue = k == 0 and words and not text.startswith(" ")       # this run continues the previous word
            if part == "":
                continue
            w = text_w(part, o.get("size", size), o.get("b", False), o.get("i", False))
            if glue and words:
                words[-1] += w
            else:
                words.append(w)
    space = text_w(" ", size)
    lines, cur = 1, 0.0
    for w in words:
        trial = w if cur == 0 else cur + space + w
        if trial > width * 0.985:
            lines += 1
            cur = w
        else:
            cur = trial
    return lines


def clear_chart_background(chart):
    """Make the chart area and plot area see-through, so a band or box drawn before the chart shows behind its bars."""
    cs = chart._chartSpace
    for holder in (cs, cs.find(".//" + qn("c:plotArea"))):
        sp = holder.find(qn("c:spPr"))
        if sp is None:
            sp = etree.SubElement(holder, qn("c:spPr"))
            if holder is cs:                                    # c:spPr must come before c:txPr in c:chartSpace
                tx = holder.find(qn("c:txPr"))
                if tx is not None:
                    tx.addprevious(sp)
        for child in list(sp):
            sp.remove(child)
        etree.SubElement(sp, qn("a:noFill"))
        etree.SubElement(etree.SubElement(sp, qn("a:ln")), qn("a:noFill"))


# ------------------------------------------------------------------ Thesis 2 (11 Nov): the gap after an f
def _tighten_paragraph(p_el, amount):
    """Split every run at an 'f' that ends a word and pull the following space in by `amount` (hundredths of a point)."""
    for r in list(p_el.findall(qn("a:r"))):
        t = r.find(qn("a:t"))
        text = (t.text or "") if t is not None else ""
        if "f " not in text:
            continue
        parts, rest = [], text
        while "f " in rest:
            i = rest.index("f ")
            parts.append((rest[:i], False))
            parts.append(("f", True))
            rest = rest[i + 1:]
        parts.append((rest, False))
        anchor = r
        for seg, tight in parts:
            if seg == "":
                continue
            new = copy.deepcopy(r)
            new.find(qn("a:t")).text = seg
            if tight:
                rpr = new.find(qn("a:rPr"))
                if rpr is None:
                    rpr = etree.Element(qn("a:rPr"))
                    new.insert(0, rpr)
                rpr.set("spc", str(amount))
            anchor.addnext(new)
            anchor = new
        p_el.remove(r)


def tighten_f_gaps(slide, header=-110, title=-200, subtitle=-60):
    """Garamond Bold leaves a gap that reads as a double space after a word-ending f ("Half the", "of the").
    Close it in the 13 pt bold header tables and in the title and subtitle. Body text is left alone: at 11 pt in
    the regular weight the same pull runs the words together."""
    for sh in slide.shapes:
        if getattr(sh, "has_table", False) and sh.has_table and sh.name.startswith("Header: "):
            for p_el in sh._element.iter(qn("a:p")):
                _tighten_paragraph(p_el, header)
        elif sh.is_placeholder and sh.has_text_frame:
            amount = title if sh.placeholder_format.idx == 0 else subtitle
            for p in sh.text_frame.paragraphs:
                _tighten_paragraph(p._p, amount)


# ------------------------------------------------------------------ tables that look like a cut from the Excel model
MODEL_FONT = "Arial"
MODEL_BLUE = "0000FF"         # the modelling convention: blue for typed inputs
_MODEL_FONTS = {}


def font_w(text, size, family=MODEL_FONT, bold=False, italic=False):
    """Width in inches of one line in any installed family (text_w measures the deck's own font only)."""
    from PIL import ImageFont
    key = (family, bold, italic)
    if key not in _MODEL_FONTS:
        _MODEL_FONTS[key] = ImageFont.truetype(font_file(family, bold, italic), 200)
    return _MODEL_FONTS[key].getlength(text) / 200 * size / 72


def _cell_rule(tc, side, width_pt, color):
    tcPr = tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("a:" + side)):
        tcPr.remove(old)
    ln = etree.SubElement(tcPr, qn("a:" + side))
    ln.set("w", str(int(width_pt * 12700)))
    etree.SubElement(etree.SubElement(ln, qn("a:solidFill")), qn("a:srgbClr")).set("val", color)
    for f in [c for c in tcPr if c.tag in (qn("a:solidFill"), qn("a:noFill"))]:      # a fill must come after the borders
        tcPr.remove(f)
        tcPr.append(f)


def model_table(slide, x, y, col_w, row_hs, rows, name, size=10.5, pad=0.05, font=None):
    """A native table styled as a cut from the model: one sans font, no banding, explicit row heights, text checked to fit.
    rows = list of rows; a cell is text or (text, opts). opts: b, i, color, fill, align ('l' | 'c' | 'r'), size,
    top / bottom (rule width in pt), rule (rule colour), span (merge this many cells to the right), indent (inches added
    to the left margin, for sub-rows), wrap (lines a commentary cell may take; the row must be tall enough).
    The text may also be a list of runs [(text, {b, i, color}) | text] that inherit the cell's options.
    Typical use: a header row with fill and white bold text, italic and indented rows for memo lines, a bold total row
    with a top rule, operators written "(x)", "(/)", "(+)", "(-)", and at most one frame or tinted cell for the point.
    Keep to the deck's two colours: no Excel blue for inputs, no red frames (his notes of 29 Nov 2026)."""
    font = font or FONT                      # the deck's own font: he rejected Arial in model tables (29 Nov 2026)
    n_r, n_c = len(rows), len(rows[0])
    assert len(col_w) == n_c and len(row_hs) == n_r, (name, len(col_w), n_c, len(row_hs), n_r)
    gf = slide.shapes.add_table(n_r, n_c, Inches(x), Inches(y), Inches(sum(col_w)), Inches(sum(row_hs)))
    gf.name = name
    tb = gf.table
    tb.first_row = False
    tb.horz_banding = False
    gf._element.find(".//" + qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for j, w in enumerate(col_w):
        tb.columns[j].width = Inches(w)
    for i, row in enumerate(rows):
        assert len(row) == n_c, (name, i, len(row))
        tb.rows[i].height = Inches(row_hs[i])
        for j, cd in enumerate(row):
            text, o = (cd, {}) if isinstance(cd, (str, list)) else cd
            cell = tb.cell(i, j)
            span = o.get("span", 1)
            if span > 1:
                cell.merge(tb.cell(i, j + span - 1))
            ind = o.get("indent", 0)
            cell.margin_left = Inches(pad + ind)
            cell.margin_right = Inches(pad)
            cell.margin_top = cell.margin_bottom = Inches(0.0)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[o.get("align", "l" if j == 0 else "c")]
            sz = o.get("size", size)
            if text:
                runs = [(text, {})] if isinstance(text, str) else [(r_, {}) if isinstance(r_, str) else r_ for r_ in text]
                need = 2 * pad + ind
                for rt, ro in runs:
                    r = p.add_run()
                    r.text = rt
                    f = r.font
                    f.name = font
                    f.size = Pt(sz)
                    f.bold = ro.get("b", o.get("b", False))
                    f.italic = ro.get("i", o.get("i", False))
                    f.color.rgb = rgb(ro.get("color", o.get("color", BLACK)))
                    need += font_w(rt, sz, font, f.bold, f.italic)
                have = sum(col_w[j:j + span])
                if o.get("wrap"):
                    n_lines = -(-(need - 2 * pad - ind) // ((have - 2 * pad - ind) * 0.97))
                    assert n_lines <= o["wrap"], f"{name}: '{runs[0][0][:40]}' needs {int(n_lines)} lines, {o['wrap']} allowed"
                    assert row_hs[i] >= o["wrap"] * sz * 1.2 / 72, (name, i, "row too short for its lines")
                else:
                    assert need <= have + 0.005, f"{name}: '{runs[0][0]}' needs {need:.2f} in, column {j} has {have:.2f}"
            for old in p._p.findall(qn("a:endParaRPr")):
                p._p.remove(old)
            etree.SubElement(p._p, qn("a:endParaRPr")).set("sz", str(int(sz * 100)))        # stops empty cells growing the row
            if o.get("fill"):
                cell.fill.solid()
                cell.fill.fore_color.rgb = rgb(o["fill"])
            for side, key in (("lnT", "top"), ("lnB", "bottom")):
                if o.get(key):
                    _cell_rule(cell._tc, side, o[key], o.get("rule", BLACK))
    assert all(h >= size * 1.22 / 72 for h in row_hs), (name, "a row is shorter than its text")
    return gf


# ------------------------------------------------------------------ his wording rules, as a check to run before saving
NOT_ON_A_KEYBOARD = "\u00d7\u00f7\u2206\u2248\u2192\u2190\u2191\u2193\u2013\u2014\u2026\u2022\u2265\u2264\u00b1"


def check_house_rules(slide, one_presenter=True, banned_words=()):
    """Assert the slide's own words follow his rules (29 Nov 2026): keyboard characters only (operators are written
    "(x)", "(/)", "(+)", "(-)"), "yoy" and "qoq" not "y/y" and "q/q", and, for a one-person pitch, no "our" or "we".
    Text that contains a quotation mark is someone else's words and is skipped, as is any shape named "Quote...".
    banned_words: extra lower-case strings for this deck (the fund's name, a retired label)."""
    for sh in slide.shapes:
        texts = []
        if sh.has_text_frame:
            texts.append(sh.text_frame.text)
        if getattr(sh, "has_table", False) and sh.has_table:
            for r in sh.table.rows:
                for c in r.cells:
                    texts.append(c.text_frame.text)
        for t_ in texts:
            for ch in NOT_ON_A_KEYBOARD:
                assert ch not in t_, (sh.name, "character not on a keyboard", ch, t_[:60])
            if sh.name.startswith("Quote") or '"' in t_:
                continue
            low = " " + t_.lower().replace("\n", " ") + " "
            for w in ("y/y", "q/q") + tuple(banned_words):
                assert w not in low, (sh.name, w, t_[:60])
            if one_presenter:
                for w in (" our ", " we ", " us ", " we're ", " we've "):
                    assert w not in low, (sh.name, w.strip(), t_[:60])
