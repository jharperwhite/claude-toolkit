# Measurements from the three sample decks

Measured from the PDFs in `decks/` with pymupdf on 2026-11-11, over the main pitch pages (CLBT pages 2 to 31, SPHR 2 to 22, BLBD 2 to 14). The user said not to anchor on exact sizes or colours. Use these as a sense of scale, not as a specification.

## Page and font

| Deck | Page | Main font |
|---|---|---|
| CLBT | 13.33 x 7.5 in (16:9) | Garamond: regular 57%, bold 26%, italic 13% |
| SPHR | 13.33 x 7.5 in (16:9) | Garamond: regular 60%, bold 24%; a little Roboto in charts |
| BLBD | 13.33 x 7.5 in (16:9) | Garamond: regular 70%, bold 22%, italic 7% |

All three are 16:9. A new deck's page size comes from its own master, whatever that is. If the page is narrower than these samples, keep the point sizes below and fit by using fewer words and fewer sections, not smaller type.

## Type sizes (share of characters at each size)

| Size | CLBT | SPHR | BLBD |
|---|---|---|---|
| 8 pt | under 2% | 3% | 2% |
| 9 pt | 13% | 3% | 11% |
| 10 pt | 8% | 24% | 16% |
| 11 pt | 18% | 5% | 27% |
| 12 pt | 12% | 51% | 32% |
| 14 pt | 21% | 2% | 5% |
| 15 to 16 pt | 11% | 5% | 0% |
| 18 pt | 7% | 0% | 3% |
| 24 pt | 2% | 0% | 2% |

- Text under 9 pt is 1% of CLBT, 4% of SPHR and 3% of BLBD. It is mostly source lines and chart axis numbers.
- CLBT, the deck the user praises most for readability, sets most body text at 11 to 14 pt and key statements at 14 to 18 pt.
- Garamond looks smaller than Arial at the same point size. If a deck's master uses a different font, compare by eye on a render.

## Words per slide

| Deck | Median | Lightest | Heaviest |
|---|---|---|---|
| CLBT | 172 | 3 | 414 |
| SPHR | 217 | 14 | 428 |
| BLBD | 272 | 157 | 459 |

The spread within a deck is wide. A few slides are almost all graphic or a few lines of large text. The user wants that variation.

## Colours found

Text is black almost everywhere, with white on dark fills. Colour in text is rare and reserved for the key phrase.

**SPHR:**
- Navy `19388A`, deep navy `002060` and `0E2841`
- Bright blue `2979FF`, mid blue `047CD4`, light blue `52B4FC`
- Off-black `2C2C3C`, light grey `F2F2F2`
- Green `049443` and `00B050` for positives, red `C00000` and `FF0000` for negatives

**SPHR colour roles** (measured 2026-11-11 by fill area, stroke length and text characters over all 38 pages, and checked on renders):

| Hex | Role in SPHR |
|---|---|
| `0E2841` | Deep navy. Full-bleed background of the cover, the section-divider/TOC pages (9 of 38) and dark blocks. The largest non-white fill by far. |
| `2979FF` | Bright blue. The thin rule under the slide title on every page; also accent lines. |
| `047CD4` | Mid blue. The only coloured text used often (about 5% of characters): section sub-headers and their underlines, plus primary chart series. |
| `19388A` | Navy. Chart bars, filled header boxes and table header rows. |
| `52B4FC` | Light blue. Secondary chart series. |
| `DCEAF7` | Pale blue. Light box fills behind text. |
| `F2F2F2`, `D1D1D1`, `A6A6A6` | Light, mid and darker grey for boxes, dividers and muted series. |
| `000000` / `2C2C3C` | Body text (about 81% of characters is pure black); off-black for dark text boxes. |
| `FFFFFF` | Text on dark fills (about 12% of characters). |
| `049443`, `00B050` | Green for positive numbers. |
| `C00000`, `FF0000` | Red for negative numbers. |

Fonts: Garamond for titles and body; the divider/TOC pages and some charts use Roboto.

**BLBD:** dark navy `0C2135`, blue `003D6B`, `215990`, `4A91D6`, pale blue `DBE9F7` and `AEDCFF`, green `066836`.

**CLBT:** an orange accent, blue-black `111E27`, warm greys `E7E5E5` and `F2F2F2`, green `00B050`, deep red `C00000`.

These hex codes record what the sample decks used. They are not a palette to copy. Each deck's palette is decided per deck: start from the deck's master, research colour theory for that company, and test combinations on a render. What carries over is how the samples use colour: mostly black on white, colour in small areas, one dark block, green for positive and red for negative, one colour for one meaning, strong contrast and colours that visibly belong together.
