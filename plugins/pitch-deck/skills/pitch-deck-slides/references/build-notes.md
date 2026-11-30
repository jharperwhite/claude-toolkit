# Build notes: python-pptx and rendering

Technical lessons for building any slide deck with python-pptx. They come from a long build of a stock-pitch deck on Windows with PowerPoint COM, and each one saved a broken file or a wasted round. Where a point names a Windows tool, a macOS equivalent follows it in a line starting "macOS:". The shared helpers live in `kit/deck_kit.py` and the renderer is `kit/render.py`. Where this file is about a deck's look, the deck's own style guide wins.

## 1. Principles

- **One native object per chart and per table.** The user moves things by hand afterwards and hates selecting dozens of loose parts. Axis labels, legends and data labels belong to the chart. Text belongs inside the shape it labels, not in a text box laid on top.
- **Start from the user's template** when one exists (title style, banner, logos, page number), and keep one helper that draws the frame.
- **Keep the build as a script** that regenerates the file, with every number computed from the data files, so a fix is a re-run.
- **Turn off default shadows** on every shape (`shape.shadow.inherit = False`). A small, deliberate shadow is fine where it earns its place (for example under a giant number). Never glow, and never shadows by default.
- **Say each point once.** A point made four ways (caption, brace, table, quote) reads as padding.
- **Say what a share is a share of, every time.** "40% of revenue" can mean 40% of one product's revenue, which is a much smaller part of the company. Put the base in the caption.

## 2. Render and inspect, every time

Never show a slide you have not looked at.

1. Save the .pptx.
2. Render it with `kit/render.py`. On Windows this uses PowerPoint through COM (`Presentations.Open`, then `SaveAs(path, 32)` for PDF), run from the PowerShell tool. macOS: `soffice --headless --convert-to pdf deck.pptx` (LibreOffice), or PowerPoint for Mac.
3. Turn the PDF pages into PNG (PyMuPDF, about 150 dpi) and view each image.
4. For the truest single-slide check on Windows, export straight from PowerPoint: `Slides.Item(n).Export(path, "PNG", W, H)`, with W and H in the page's own ratio from the deck's master (for example 2000 x 1125 for a 16:9 page). It is better than PDF then rasterise. macOS: PDF then PyMuPDF.
5. If PowerPoint refuses to open the file, the XML is invalid. See section 8.

LibreOffice wraps text differently from PowerPoint, so use PowerPoint when it is installed and leave extra slack when you only have LibreOffice.

What to look for in the render: labels wrapping onto two lines, labels overlapping each other or a marker, text clipped at a box edge, legends sitting on the plot, automatic chart titles that python-pptx adds to single-series charts (set `chart.has_title = False`), holes of empty space, arrows that miss their target, a coloured phrase split across lines.

Check the merged deck's export, not only single-slide exports. A last small edit (a narrower callout) spilled its text and was caught only in the merged export.

Do not rebuild or re-merge slides while a reviewer is reading the rendered PNGs. Prepare fixes and apply them after the findings arrive.

## 3. Text measuring and fitting

- **PowerPoint wraps differently from any estimate.** Leave slack, render, then adjust.
- **Measure text before placing it.** Use PIL `ImageFont.truetype` with the deck's font file and compute inches as `getlength(text) / font_px * pt / 72`. Estimates by character count were wrong by 10 to 20 percent. Table columns need the measured width plus the cell margins. Windows fonts are in `C:/Windows/Fonts` (for example `GARA.TTF`, `GARABD.TTF`). macOS: `/Library/Fonts`, `/System/Library/Fonts` or `~/Library/Fonts`.
- **Measure bold and regular separately.** A line counter that treats everything as regular weight came out a line short on a quote with a long bold phrase and the last line ran into the logo under it. Count mixed runs word by word.
- **A line counter can be one line short** when the text is within about 4% of the width. Leave a margin, or look at the render.
- **Size boxes to their words.** Count lines first, then fix the box height. A quote box that is too tall looks unfinished; a stat box whose words run to five lines looks cramped.
- **Pick a type size by measured line count**, not by eye: take the first size in a descending list (for example 12, 11.5, 11) where `lines * size * 1.2 / 72 <= box_height - 0.03`. If none fits, the sentence is too long, so shorten it.
- **Give side columns fixed slots.** Sizing blocks from a line count let PowerPoint's real wrapping push one block into the next. A fixed height per item with text anchored in the middle cannot collide. Widen the column until the longest text fits in two lines.
- **Compose in shared rows.** Define the y of each row once and place every column from the same constants. When one side is tight, compress inside the slot and keep the row positions, or the two sides stop lining up.
- **Break a two-line head yourself** (two paragraphs) when the natural wrap leaves one word alone on the second line.
- **Keep a number and its unit together** with a non-breaking space ("up\u00a014%").
- **Long row labels on charts wrap unpredictably.** Shorten the label or widen the label gutter with the manual layout. Put numbers in the title or the category label when a data label would collide with a neighbour.
- **Type size in code.** Body text 11 to 14 pt, key statements larger, almost nothing under 9 pt. python-pptx chart defaults and the sizes Claude tends to pick are too small. Set the size on the chart font, the axis tick labels, the axis titles, the legend and every custom data label. Any one left at default renders small.
- **Source lines are one short line:** "Sources: Company Filings, Earnings Calls, Broker Research" style, a list of source names only, with no dates, bases or caveats. Assert it fits on one line (for example `assert text_w(SRC, 8) < footer_width`). Two or three lines of 8 pt under a slide look like small print.
- **Serif f gaps.** In some serif fonts (Garamond) an f before a space leaves a wide gap in bold headers and reviewers read it as a double space. Pull the space in with about -1.1 pt of character spacing on that run, in headers only. The same pull at body size runs words together.
- **Assert every derived height** (`assert H >= 0.36, H`). A negative height corrupts the file (section 8).

## 4. Charts

### Layout and labels

- **Manual plot area.** Insert `c:layout/c:manualLayout` (layoutTarget inner, x, y, w, h as fractions) at the start of `c:plotArea`. It fixes the inner plot rectangle, so you can compute the slide position of any data point and put a note, logo or label exactly on or beside it. A second chart on the same baseline is sized from the first chart's computed baseline (`CY + (plot_y + plot_h) * CH`), not from a guessed height.
- **The manual layout is not exact for every chart: measure when something must land on a point.** On an area chart with `crossBetween = midCat`, PowerPoint drew the inner plot about 0.2 in narrower on the left and 0.07 in on the right than the layout fractions said, so a pointer aimed at the last point by arithmetic hung off the end of the line, and an assert that checked the same arithmetic passed. When an overlay must meet a data point (a pointer, a dot, a line drawn over an area's top edge), save and render the slide once before adding the overlay, read the plot's real edges off the PNG (scan for the fill colour), and place the overlay from those. Column and line charts have matched the arithmetic so far; area charts have not.
- **Draw an area's top edge yourself.** An outline on an area series wraps the whole polygon, so the chart gets a dark wall down each side. Switch the series outline off and draw the top edge as one freeform polyline through the measured points.
- **A waterfall with proof in its stair spaces: one native stacked column chart, then everything else placed from measured bars.** Build the chart alone (an invisible pad series plus one value series with a fill per point, hidden axes, the plot layout set to the whole frame), save and render it once, and find each bar on the PNG by its fill colour: collect the pixel columns that hold the colour, group them into runs, and read each run's top and bottom. From those come the bar centres, the bar width and the scale, and every label, link, stick, pocket table and note is placed from them. Give each kind of bar its own fill colour so the scan can tell them apart.
- **Fit an overlay scale through two measured bar tops, not the baseline.** The axis line overlaps the bottom of the bars, so a scale fitted from the measured baseline was about 0.03 in out at the top of a tall bar: the thin links between bars missed the bar corners and the value labels sat at uneven gaps. Use two tops that have no outline (for example the first step bar and the end bar) and assert the other tops to 0.01 in.
- **A horizontal waterfall is the same chart on its side:** `BAR_STACKED` with `category_axis.reverse_order = True` so the first category is at the top, and set the value axis maximum a little above the largest bar or its outline is clipped at the plot edge.
- **Crop a logo's tagline off for small slots.** A tagline under a wordmark turns to a smear below about 0.8 in of logo width. Save a copy cut above the tagline (look at the row-by-row pixel counts to find the gap; a swoosh can cross it, so do not rely on a fully empty row).
- **Per-point styling.** `series.points[i].format.fill.solid()` first, then set the colour. A fill has no colour until `.solid()` is called. The same goes for marker fills.
- **Dashed "projected" or "next step" bar.** `point.format.fill.background()` then a dashed line on the point. Use one series with per-point formats: solid for actual, no fill with a dashed outline in the same colour for projected.
- **Data labels wrap to the width of the bar.** "$5.30" broke into "$5." and "30" on a narrow column. Set `wrap="none"` on the `a:bodyPr` of the data labels (a helper `labels_no_wrap` in `kit/deck_kit.py` does it).
- **Custom text on a single data label** still wraps or truncates in PowerPoint even with `wrap="none"`. Use series-level labels (series name plus value, space separator) or put the words in a grouped text box.
- **Custom point labels:** `point.data_label.text_frame.text = "..."`, set the position, then set the run fonts.
- **Category labels rotate** when PowerPoint thinks they are crowded, and blank-string categories do not prevent it. Keep the real names and show every nth label with `c:tickLblSkip` and `c:tickMarkSkip` on the category axis, placed before `c:noMultiLvlLbl`.
- **Two-line category labels:** put a newline in the category text.
- **Hide one legend entry:** `c:legendEntry` with `c:idx` and `c:delete val="1"`, as the second child of `c:legend`.
- **Axis crossing.** For scatter charts with a log axis or negative values, set both axes to cross at the minimum, or the axis line lands in the middle of the plot.
- **Gaps in a line:** set `c:dispBlanksAs` to `span`.
- **Log axis:** add `c:logBase val="10"` inside the axis `c:scaling`.
- **Clear a chart background.** To show a tint, band or picture behind a chart, draw that first, add the chart, then give the chart area and the plot area no fill (explicit `c:spPr` with `a:noFill`, inserted straight after `c:chart` for the chart space).

- **Overlays without a calibration render.** With `set_plot_layout` fixing the inner plot rectangle, the value axis hidden and its scale set, bar centres are `x0 + (i + 0.5) * w / n`, bar width is `pitch / (1 + gap / 100)` (for two series, `pitch / (2 + gap / 100 - overlap / 100)`), and a value sits at `y0 + h * (1 - v / vmax)`. Draw value labels, category labels, tags and guide lines from those and turn the chart's own labels off. A scan of the first build's render matched to 0.01 in, so one scan per new chart shape is enough.
- **A negative bar renders hollow** when points have their own fills. Add `<c:invertIfNegative val="0"/>` to each `c:dPt` (insert at index 1) as well as on the series.
- **Bars and a line on different scales:** keep the native column chart and draw the line as connectors and small ovals in the upper band of the same plot rectangle, with its own value labels. Name the two series in a narrow column at the left of the plot rather than inside the bars (white text across bar gaps disappears).
- **A scatter with labelled points is easier by hand:** two axis lines, pale grid lines, ovals at computed positions, a per-point label offset table, and an arrow between two states. Label offsets need one look at the render; clusters collide.

### Number formats

- **Drop the minus sign and hide zeros** with `"0;0;"` (positive; negative without sign; zero blank). Useful for a diverging count chart where cuts are a negative series.
- **Dates on a scatter axis.** Excel date serials render in the workbook's date system and can be years off. Use plain numbers instead: decimal years (`year + day_of_year / 365.25`) with a `0` number format, or day offsets with hand-placed labels.

### Stacked, gap and offset tricks

- **Gantt or timeline:** a stacked bar with an invisible first series as the offset. Use decimal years or day counts.
- **Waterfall:** a stacked column with an invisible pad series. A waterfall or staircase reads faster with boxed tags above the bars (big coloured number over one plain word).
- **Dashed-gap column chart:** `COLUMN_STACKED` with a "Price" series and a "Gap" series (`BASE - price`), value axis fixed at 0 to BASE and hidden, `gap_width` about 62, `overlap` 100. The gap points get no fill and a 1 pt dashed outline. Price goes in white inside the bar, the percentage difference inside the gap box.
- **A stacked split must add to its total.** Two parts computed as compounding factors (16.1% and 4.4%) did not add to the total under them (19.8%), and a judge who adds two bars finds an error. Show the first part and the rest (total less the first), and write the total above each column.
- **A sliver in a stacked column** takes its number beside the bar. Draw the label as a text box: inside when the block is at least 0.24 in tall, otherwise just right of the bar at the sliver's height in the block's own colour. Turn that series' own data labels off.
- **Negative bars with a per-point fill render hollow** (PowerPoint inverts a negative point to white). Give each sign its own series (other value `None`), set `overlap = 100`, fill at series level, and set `invert_if_negative = False`.
- **Clustered-column geometry:** bar width = category width / (2 - overlap/100 + gap/100), with overlap negative for a small space between the pair. Use it to place a tag over a particular bar.
- **Cut axis on a column chart (only if he asks; his rule is no cut axes and no break marks):** set the value axis minimum above zero (or clip the tall value to the axis maximum), put base labels at the inside end so they stay in view, and draw labels as text when a clipped column must show its true value. The usual way round a value that dwarfs the rest is to leave it out of the chart and state it in a text box.
- **Large bars pale, small bars dark.** In a clustered chart give the tall series a soft tint and the short series the dark colour. The page then carries less saturated colour.

### Chart forms that stay native

- Scatter with lines (`XY_SCATTER_LINES`) with markers only gives dot plots, dumbbells (a two-point line per row plus two marker series), range charts, number lines (all y = 0, value axis hidden) and curves.
- **Slope chart:** a line chart with markers and two or three categories.
- **Area chart:** set `c:crossBetween` to `midCat` so the area runs edge to edge, hide the value axis, and fix the inner plot with a manual layout so labels and braces can be placed from data values.
- **Line charts:** markers only on the first and last points, short native labels on the first points, end labels as grouped text boxes placed from plot coordinates in a right gutter of about 1.4 in. An axis that starts above zero is fine for shares and stops lines looking flat, if the axis is shown.
- **Two lines in a narrow column:** `LINE_MARKERS`, `ser.smooth = False`, a 2.5 pt line, round markers in the series colour, value axis hidden, each point's value as a text box just above it, and a key made of two short rules with names in an empty corner.
- **Pies:** names make labels collide. Put the percentage at the inside end of each slice (not the centre), blank the label of any slice under about 5%, and put the names in a native legend with a manual layout (`c:legend/c:layout`).
- **Price chart with call-outs:** pad the category axis with empty slots after the last point so the call-outs have room, compute each point's position from the plot layout, and place circles, labels and leaders from it. Put month names on the first trading day of each month with empty strings between.
- **Logos as chart markers:** hide the series markers and place the logo (or a labelled placeholder) at each computed point position.
- **Text in a chart's open corner:** work out the widest each line may be before it meets the chart (from the plot geometry), then set the lines as separate paragraphs so the block steps down with the shape.
- **A leader from a callout to its bar** is two thin rules (across, then down), stopping above the value label.

## 5. Tables

- **Use a real table** (`shapes.add_table`) with the "No Style, No Grid" style id `{2D5ABB26-0587-4C30-8999-92F81FD0307C}`, then set fills per cell.
- **A row will not go below its text.** python-pptx leaves the paragraph-end mark at the default 18 pt and PowerPoint sizes the row to it. Rows set to 0.27 in rendered at 0.32 in and pushed the last row under the box below. Add `a:endParaRPr sz=...` to every cell paragraph, then anything placed from the row height lands where it should.
- **An empty cell takes the default 18 pt** and makes its row taller. Put a space in it at the row's font size (or set `endParaRPr`).
- **Borders go on the cells** (`a:lnB` and friends), never as free lines, or they cut through text when a row grows.
- **A merged cell loses its bottom border.** Draw that rule as a line. Merging the first header cells is a good way to make a header that reads as a sentence ("When the price halves... customers sequence... and spend").
- **Highlight with one filled row** or a few filled cells. A rectangle outline over a row plus a brace is a good way to tie a row to a statement.
- **A pale fill on one cell** can be a borderless rectangle drawn before the table at the cell's position, since the table has no fill and the tint shows through.
- **A note under one row** (a gap, a share) is an empty table row with a text box laid over it, indented, so the grid is kept.
- **A small table lined up under part of a larger one** (same column centres) reads as its continuation. Give the concluding row a pale fill, a larger size, and put the arrow and tag between its two values.
- **Run `kit.check_house_rules(slide)` before saving** (added 29 Nov 2026): it fails on characters not on a keyboard, "y/y" and "q/q", and "our" or "we" in a one-person pitch. Text with a quotation mark is someone else's words and is skipped.
- **`kit.model_table` cells** can be indented (`indent`), made of several runs (a list of `(text, opts)`), and wrapped (`wrap`: the lines allowed; the row must be tall enough). Use the wrap for one commentary column, never for numbers.
- **A strip under a chart** lines up when the table's first column is the chart's left gutter and each later column is one category's pitch wide. The gutter beside the plot is the place for the key and a quote.
- **Two series in one category** need a gap between the bars (`overlap` negative, about -14) or the value labels touch. With overlap `o` and gap `g`, bar width = pitch / (k + (k - 1) * (-o / 100) + g / 100).
- **A heredoc that writes Python must not contain `\n` inside a string**: the shell turns it into a real line break. Write the patch to a file, or avoid the escape.
- **Charts carry native data labels and a native legend (his rule, 29 Nov 2026, night).** Turn on the series' data labels (font, size, bold, number format, position outside end) and the chart legend, and only fall back to overlaid text boxes where a native label cannot be made to sit right. Forecast points may be drawn with a lighter fill and a dashed outline. The older overlay method in this file is the exception now, not the default.
- **Logos on a scatter.** Give the peer series no marker (`XL_MARKER_STYLE.NONE`, no line) so the chart keeps true axes and data, then place each logo with `kit.logo_in_cell` at the slide position of its point (fixed plot layout). SVG logos rasterise with PyMuPDF (`fitz.open(svg)[0].get_pixmap(matrix=..., alpha=True)`). To find a logo, fetch the company's home page and search the HTML for image URLs with "logo" or the company's name; Wikimedia Commons rarely has small-cap logos.
- **A scatter chart with a path and an arrowhead (python-pptx).** `XyChartData` series; `chart.category_axis` is the x value axis and `chart.value_axis` the y. Marker-only series: `ser.format.line.fill.background()` and style the marker. A path is a series with a line: add `<a:tailEnd type="triangle" w="lg" len="lg"/>` to its `a:ln` for a native arrowhead. `ser.smooth = True` did not curve the line on render; feed 25 to 30 points along a quadratic Bezier and it reads as a curve. Hide a series from the legend with `<c:legendEntry><c:idx val="n"/><c:delete val="1"/></c:legendEntry>` after `c:legendPos`. Per-point names: `point.data_label.position` then `text_frame.text`. With `set_plot_layout` fixed, any data value maps to slide inches, so a tinted box added BEFORE the chart sits behind the dots and text added after sits over it.
- **A column-and-line chart on two axes in python-pptx.** Make a clustered column chart with every series, then move the line series' `c:ser` elements into a new `c:lineChart` (drop `c:invertIfNegative`; give it `c:marker` and two new `c:axId`s) and add a deleted second `c:catAx` and a second `c:valAx` with `c:crosses val="max"`. After that `chart.value_axis` returns the SECOND value axis, so wrap the first one yourself (`ValueAxis(plotArea.findall('c:valAx')[0])`) to set the left scale. `chart.plots[1].series` then takes line colour, width, marker and smooth.
- **A price line on a date axis.** Give `CategoryChartData` real `date` objects; set `mmm-yy` on the tick labels and add `c:majorUnit` 2 and `c:majorTimeUnit` months to the `c:dateAx`. With a fixed plot layout a dashed frame can be placed by date and price.
- **Excel will not name a sheet "History".** It is reserved; the COM call fails with "History is a reserved name".
- **Line breaks in shell-fed Python.** A `\n` typed inside a heredoc becomes a real line break in the file; use `chr(10)` or write the patch with the Write tool.
- **Finding what he edited.** Open his copy and the script's own single-slide files with python-pptx and compare shapes by name: position and size, the text and format of each run, fill and line. Ignore what PowerPoint changes by itself on save (font size written as inherited, chart XML growing, an embedded object's name). To keep one of his slides whole, load his deck, drop every other slide from the slide list (`part.drop_rel` and remove the `sldId`), save it as a one-slide file, and merge it with the rest.
- **Text inside shapes with python-pptx.** Write runs straight into `shape.text_frame` (set margins, `vertical_anchor`, and each paragraph's `alignment`), so a quote can be left-aligned with a right-aligned last line in one shape. For a face at the left, widen the left margin and lay the picture over the box. For a logo in the speaker line, write a hyphen, enough no-break spaces to cover the logo's width, then the date, and place the picture from the box's right edge less the measured width of the date; work out the line's height from the estimated text block and check it on the render. Convert quotes to curly ones as the last step before saving, after the house checks.
- **An anchored table over several slides.** Paste the same model range at the same x, y and scale on each slide (a longer range that starts at the same cell lines up exactly). Fade with white rectangles whose fill has `<a:alpha val="80000"/>`, drawn after the text they cover and before the frame. A numbered dot on a frame corner must not cover a label or a number: frame the number columns only, use the corner that hangs outside the table, or nudge the dot. Check every dot on the render.
- **Grey text in model tabs.** He wants none, in tables as well. Before pasting, set any grey font in the side-build tabs to black (`tidy_tabs.ps1` in the KMTS project does it).
- **Embedded Excel tables (his choice, 29 Nov 2026).** Copy the side-build range in Excel (`Range.Copy()`, with its sheet active) and paste it into the slide with `Shapes.PasteSpecial(10)` (an OLE object). It looks exactly like Excel and he edits it by double-clicking. Set width and height to the placeholder's, send it to the back, and draw frames and numbered dots over it as shapes. Each object carries a copy of the whole workbook (about 0.25 MB each here), and edits made inside it do not flow back to the model. Do not set `Application.CutCopyMode` from PowerShell: it throws, and an exception before `Save` leaves the deck unsaved and open.
- **Native chart labels in python-pptx.** `plot.has_data_labels = True`, then `plot.data_labels` font, `number_format` (with `number_format_is_linked = False`) and `position = OUTSIDE_END`; `chart.has_legend = True` with `legend.position = TOP`. A waterfall is a stacked column with an unfilled base series and per-point label text (`point.data_label.text_frame.text`).
- **A forecast bar (lighter fill, dashed outline).** Style the point, then add `<a:alpha val="45000"/>` to the `a:srgbClr` inside the point's own `c:dPt` (`ser_element.get_or_add_dPt_for_point(idx)`). `point._element` is the series, so writing to its `c:spPr` fades the actual bars instead.
- **A picture paste of a table cannot be edited, and he wants to edit.** Paste the Excel range into PowerPoint keeping source formatting so it lands as a native table with the model's fonts, fills and borders, then repair what the paste drops (row heights, cell margins, indents). An embedded workbook object is the other way: identical to Excel, edited by double-click, heavier.
- **Tables on a slide are pasted from the model, not rebuilt (his rule, 29 Nov 2026).** The method that worked: (1) a script writes each table as a "side build" in its own new tab at the end of the workbook, through Excel, with formulas that link to the model's own cells, in the deck's font, with a filled header row, underlined column labels, indented "(-)" lines and italic memo lines; (2) it records each block's size and the position of every row and column; (3) the slide script leaves an empty placeholder shape named for the tab, sized to the block at 100% (points / 72 = inches), and uses the recorded positions to draw dashed frames and numbered dots over cells; (4) a last step copies each range as a picture (`CopyPicture(2, -4147)`: as printed, vector) and pastes it into PowerPoint as an enhanced metafile (`PasteSpecial(2)`), sets width AND height to the placeholder's (the metafile's own aspect is about 3% off, which misplaces the frames), sends it to the back and deletes the placeholder. Commentary goes beside the table against numbered dots, never in a cell.
- **Check that the workbook really saved.** If the user has the model open in Excel, a second Excel opens it read-only and `Save` fails silently with alerts off. Test `$wb.ReadOnly` after opening and stop. If it is open, work on a copy and tell him.
- **A tab that another tab links to must be created first**, or the formula is written as `#REF!`.
- **A table that looks like a cut from the model:** `kit.model_table` (added 29 Nov 2026; restyled the same evening after he rejected Arial and the colours). The deck's own font at about 10.5 pt on a 13.3 in page, a filled header row with white bold text, italic and indented memo rows, a bold total row with a top rule, no banding, operators as "(x)" and "(/)", and at most one tinted cell or frame in the accent colour for the point. It checks every cell's text against its column width (`kit.font_w`) and sets the end-of-paragraph size so rows keep their height. An empty spacer row cannot be thinner than the font; put a top rule on the next row instead. `span` merges a label across columns (a long total label over an empty neighbour).
- **Read forecast numbers from the model, not from notes.** One helper that opens the workbook with `openpyxl` in `data_only` mode and returns a cached cell (`M(sheet, cell)`), plus asserts on every rounded figure the slide prints, catches a re-based model before a stale number reaches a slide (9.45x printed as 9.4x; 243.47 as 244).
- **Rich text in cells:** use the same run helper as for text boxes.
- **Logo in a cell:** centre a picture on the cell's computed rectangle.
- **Shapes instead of a table** (dashed column dividers, italic body the table will not give cleanly) is acceptable for tables. Charts never get this exemption. For a shape table with bars from zero: set column x positions once, draw the head row and a rule, then per row a name, a thin bar whose width is value over full scale, the value after the bar, and other columns as centred text. Insert a pale band behind the concluding row first so it sits under the text.
- **Row-pairing bands:** one pale rounded band per row, a white 2 pt connector as divider, stacked number-over-word terms, and dark tabs added last so one tab can span two rows.

## 6. Pictures, logos and cut-outs

- **Pictures stand on an edge** when their bottom is set to the edge's y (`edge_y - height`). Use the whole render, not a crop, unless the crop meets a tile's edges on purpose.
- **Logos with a white box** show at once on a tint. Turn white into transparency with PIL (alpha from the darkest channel) and keep the original beside it.
- **A row of logos** is laid out from each file's aspect ratio with even gaps (sum the widths first). Placing by eye made two overlap.
- **A logo inside a centred text box overlaps the text.** Shorten the line and let the logo carry the name. A logo or face can stand in for a typed source: put it just left of the attribution, positioned from the measured width of that text.
- **A filed sentence that sits on one long line can still be a real crop.** Read the page with PyMuPDF, take the word boxes on that line (`get_text("words")`), find the line's ink band by scanning a rendered strip for rows with no ink (word boxes overlap the lines above and below), cut the line at word boundaries into two or three strips and stack them. Draw the underline on the image. Say in chat that the line was reflowed and that the underline is ours. Three short lines at about 12 pt read better than two at 9 pt.
- **Set a coloured logo in dark grey when its colour already means something on the slide** (a red bank logo on a slide where red is money not collected): recolour every non-white pixel and keep the alpha.
- **Low-resolution thumbnails:** crop to the content box and upscale 4x with LANCZOS before inserting. It is smoother than PowerPoint's own scaling.
- **Circular headshot:** crop the photo square, build the mask at 4x and shrink it, save as RGBA.
- **Cut-out from a tile** (a dark object on a tinted tile): threshold on the dark pixels, keep the largest connected piece, fill its holes, grow it about 9 px to take in the lit edge, blur the mask slightly, then crop (scipy.ndimage). One unit out of a two-unit shot: find the run of all-white columns between them and crop.
- **Cut-out from a marketing image:** make a coloured halo transparent by colour (for example green: `g > r + 35 and g > b + 35`), paint over a badge with the panel colour sampled beside it, then crop to the rows and columns where dark opaque pixels are dense.
- **Look at a cut-out on white.** The Read tool shows an RGBA image without its transparency, so paste the cut-out on white before judging it.
- **Crop to whole lines.** A crop through a line of text looks careless. Trim to the gap between lines and check crops on a contact sheet.
- **Frame a line inside a picture by fractions of the picture** (or by the crop's own pixel box), so the frame follows the picture when it is resized.
- **A dot on a document crop must not cover words.** Put numbers in the margin, one line of the passage per level, chosen so no two numbers touch. PyMuPDF `search_for` gives the rectangle of each line of a passage, for underlines.
- **Web pages as images.** Headless Edge renders a public page to PNG: `msedge.exe --headless=new --screenshot=out.png --window-size=W,H --force-device-scale-factor=S --user-data-dir=<fresh folder> <url>`. Use a fresh profile folder for every shot or nothing is written. A narrow window (about 560 CSS px) at scale 3 gives phone-style pages with large text. It cannot render a PDF. macOS: the same flags work with the Chrome or Edge binary inside the .app bundle. If a site refuses automated clients, leave it alone and tell the user where the page is.
- **Do not open a direct link to a PDF in a browser pane.** It starts a download and shows the user a save dialog. Look for an HTML page or an image instead.
- **Pages that needed a trick:** a saved copy needs `<base href>` to load its assets; a web-archive copy needs `<base href="https://web.archive.org/">`.

## 7. Shapes, groups and maps

- **Group loose annotation shapes** (brace, end labels, statement) with `shapes.add_group_shape` so the user moves one object.
- **Freeform silhouette:** `shapes.build_freeform(Inches(x0), Inches(y0), scale=1.0)`, then `add_line_segments([...], close=True)` with points in EMU, then `convert_to_shape()`. Fill it, switch its line off, write on it with ordinary text boxes.
- **Maps:** draw outlines as freeform polygons from public GeoJSON (scale longitude by the cosine of the mid latitude), plot points with the same projection function, and keep it small and pale: light fill, thin grey outline, semi-transparent dots (add `a:alpha` to the fill colour).
- **Brace under a chart or between rows:** add `MSO_SHAPE.RIGHT_BRACE` with width 0.14 in and height equal to the span, centred where it should sit, then set `rotation = 90` so its point faces down at the sentence below.
- **Pointers between blocks:** a small `MSO_SHAPE.FLOWCHART_MERGE` triangle in the block's colour under a dark box; `MSO_SHAPE.PENTAGON` with a small adjustment (about 0.13) as a pale band whose point leads to the next block.
- **Step arrows with two-line tags** need a step gap of about 0.35 in. Size each tag from the wider line.
- **Number line to scale:** one thin axis, ticks every point and labels every second, a small dot at each value, a pointer up to its flag, and dimension arrows between pointers with a thin-outlined tag. Clamp flags to the page edges but keep the pointer at the true value.
- **Ruled quote:** a 2.25 pt vertical line, the quote in a text box beside it, attribution right-aligned in italics. Put the attribution in its own right-aligned box so it sits on one baseline whatever the quote's length.
- **Two captions side by side read as one phrase.** Use a single caption.
- **A schematic can be to scale in one direction only.** Say which in a short caption, not in the source line.
- **Setting an adjustment on a shape that has none** corrupts the file (an oval has no corner radius).

## 8. What corrupts a file

PowerPoint then says "the file or directory is corrupted and unreadable" and names nothing.

- A data label position the chart type does not support. Stacked bars and columns accept centre, inside end and inside base only. Clustered columns do not accept "above". Line and scatter accept above, below, left, right and centre.
- Chart XML children in the wrong order (for example `tickLblSkip` after `noMultiLvlLbl`, or `txPr` after the show flags inside `dLbls`).
- An adjustment value on a shape that has none.
- A text box with a negative height. It happens when a band overflows the page and a height derived from the space left goes below zero. Assert derived heights.
- **Find the bad shape by bisection:** save copies of the deck with half of the shapes removed and open each; narrow down from there.

## 9. Editing the user's own .pptx

- **Never write to the user's file.** Open a copy (or open it and save under a new name) and work only on the copy.
- Work inside their deck: open it with python-pptx, add slides from its layouts, and never rebuild the master by hand.
- Take the header or title template from one of their slides so new headers match theirs. A helper can clear the body (everything but the title and subtitle, dropping the chart and picture parts those shapes pointed at) and keep one slide per file.
- Copy their own devices when they have drawn them (pointers, bands, tabs) instead of inventing new ones.

## 10. Merging slides

- **Merge with PowerPoint, not python-pptx.** Copy one .pptx, open it through COM, and call `Slides.InsertFromFile(path, index)`. Charts, pictures and the master survive. macOS: PowerPoint for Mac scripting, or keep the deck as one file and add slides by script instead of merging.
- **Per-slide scripts and one merge.** Each slide has its own build script and .pptx; a script rebuilds them, merges them, and exports each page. This keeps a fix to one slide cheap.
- **`InsertFromFile` takes multi-slide decks too,** so a section that already holds pasted pictures can be merged whole.

## 10a. Model sheets and company-deck pages as pictures (appendix)

- **Model sheets:** the slide script leaves an unfilled rectangle named `PIC|<key>` and writes a JSON spec `[{key, tab, range, hide_cols, hide_rows}]`. `kit/paste_pictures.ps1 -pptx -model -spec` opens the model read-only, hides the listed columns and rows, copies each range as a vector picture (`CopyPicture(2, -4147)`, `PasteSpecial(2)`), fits it inside the rectangle (aspect kept, centred across, top aligned) and puts the hidden rows back. Nothing is saved to the model.
- **If the model is open in his Excel,** copy the saved file to the scratch folder and paste from the copy; say in chat that the pictures show the last saved state.
- **Wide quarterly sheets** go on two slides: label column to the last forecast quarter, then the label column again with the first block hidden (`hide_cols: ["C:R"]`). **Long sheets** are cut by hiding row blocks, keeping the header rows.
- **Small tabs several to a slide:** `kit/sheet_geometry.ps1` (range `"used"`) gives each tab's used range and size in points; size each rectangle to the range's own shape and stack them in two columns.
- **Company-deck pages:** render the PDF page with PyMuPDF at about 170 dpi, place it about 8.4 in wide with a thin grey outline, and put the notes in the remaining column. Alternate the picture left and right from slide to slide.
- **A red mark inside a document crop** is recoloured to the deck's blue with PIL before use (he has banned red frames).

## 11. Data hygiene

- **Read numbers live from the model** (`openpyxl` with `data_only=True`) and assert every printed number. The build fails when the model changes, which is the point.
- **Assert the arithmetic that the slide prints** (a ratio, a percentage from two prices), so a changed input cannot leave a stale label.
- **Compute printed rates from unrounded figures.** Rounding revenue growth first moved one printed price change by a point.
- **Assert labels as well as values.** When a figure comes from one row of a sheet, assert the row's label and two known values so the basis cannot drift (`assert str(sheet["B10"].value).startswith("Ex-China")`).
- **Rounding range of a figure built from whole-percentage disclosures:** move each disclosed share by half a point either way (`itertools.product((-0.005, 0, 0.005), repeat=3)`), print the smallest and largest result, and put that range in the evidence notes and in chat (source lines carry no caveats).
- **Rebuild the model's solver in the script** when a figure depends on an input the sheet no longer holds. A dozen lines of Python can reproduce it, checked against the sheet's own answer. (Example: a write-up's implied growth rate was solved at an old P/E anchor; the like-for-like figure at today's close was different.)
- **Check that a price series is closes, not opens.** (Example: a chart labelled "daily closes" held daily opens, so one day read as a 10.6% fall when the close-to-close fall was 18.6%.) Before a price chart is rebuilt or quoted, read three known dates against a history page and recompute the moves.
- **Web numbers need the page and the date in the script** (a comment or a constant), and the evidence note lists the pages.
- **Verify quotes and facts at the source.** Search the team's own scrape or build logs for a quote's URL before calling it unverified. WebFetch can read many filing and transcript pages (short verbatim phrases only). Some sites refuse curl and headless browsers (SEC.gov did); leave those alone and use WebFetch.
- **Reviewers get facts, not conclusions.** Give each fresh reviewer the slide's purpose, the true facts to check wording against, and what the user has already rejected. Their verdict against a named benchmark is the test; their layout advice is advisory, because the user's own notes rank higher.

## 12. Tool and shell gotchas

- **Write scripts with the Write tool, never a Bash heredoc.** Slide text is full of apostrophes and quotes (27E's, the company's, "Who's Still on the Old Model?") and heredocs break on them, even with a quoted delimiter and especially with triple-quoted Python.
- **Patch scripts are files.** A patch passed through the shell breaks on apostrophes, `\n` and Windows paths. Write the patch as a .py file with raw strings, assert each old string occurs once (`assert s.count(old) == 1`), and run it. A patch can also replace a whole block by cutting from one marker to the next (`s.index(start)` to `s.index(end, a)`).
- **Editing a model in place through Excel from PowerShell:** set cell values with `$cell.GetType().InvokeMember("Value2", [Reflection.BindingFlags]::SetProperty, $null, $cell, @(,$v))`. Plain `$cell.Value2 = $v` throws a cast error once a string and a number have both been assigned in the session. Trial the whole edit on a scratch copy without saving, read the outputs back to JSON, then run the same script on the real file after a backup, and diff formulas, inputs and styles against the backup with `openpyxl` (read only).
- **Scenario models paste their case outputs.** If a tearsheet holds one pasted number per case, cycle the case switch, recalculate, read the live cells and re-paste every case, then set the switch back.
- **`python -I` ignores the script's folder,** so build scripts add their own folder (and the kit's) to `sys.path` first.
- **Paths:** use forward slashes or raw strings in Python on Windows.
- **Keep a scratch folder** for helper scripts, bisect copies and contact sheets, separate from the deliverables.
