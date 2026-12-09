"""Small helpers on top of python-docx for a compact, printable report."""
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
import re

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0xC0, 0x1F, 0x2F)  # heading colour
GREY = "F2F2F2"
HEAD = "1F2A44"
HEADER_TEXT = "Course · Case report · Exam date"  # set this per course


def new_doc():
    d = Document()
    s = d.sections[0]
    s.page_height, s.page_width = Cm(29.7), Cm(21.0)
    s.top_margin = s.bottom_margin = Cm(1.6)
    s.left_margin = s.right_margin = Cm(1.8)
    st = d.styles["Normal"]
    st.font.name = "Calibri"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.font.size = Pt(10)
    st.paragraph_format.space_after = Pt(3)
    st.paragraph_format.line_spacing = 1.08
    for lvl, size, col in [(1, 15, ACCENT), (2, 12, RGBColor(0x1F, 0x2A, 0x44)), (3, 10.5, RGBColor(0x1F, 0x2A, 0x44))]:
        h = d.styles[f"Heading {lvl}"]
        h.font.name = "Calibri"
        h.element.rPr.rFonts.set(qn("w:asciiTheme"), "") if False else None
        rf = h.element.rPr.rFonts
        for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rf.set(qn(a), "Calibri")
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            if rf.get(qn(a)) is not None:
                del rf.attrib[qn(a)]
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = col
        h.paragraph_format.space_before = Pt(10 if lvl == 1 else 7)
        h.paragraph_format.space_after = Pt(3)
        h.paragraph_format.keep_with_next = True
    for name in ("List Bullet", "List Number"):
        ls = d.styles[name]
        ls.font.size = Pt(10)
        ls.paragraph_format.space_after = Pt(1.5)
    # footer page number
    p = s.footer.paragraphs[0]
    p.alignment = 2
    _field(p, "PAGE")
    r = p.runs[0] if p.runs else p.add_run()
    for run in p.runs:
        run.font.size = Pt(8)
    hp = s.header.paragraphs[0]
    hr = hp.add_run(HEADER_TEXT)
    hr.font.size = Pt(8)
    hr.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
    return d


def _field(p, code):
    r = p.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = code
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    r._r.append(f1); r._r.append(it); r._r.append(f2)
    r.font.size = Pt(8)


_MARK = re.compile(r"(\*\*.+?\*\*|_.+?_)")


def rich(p, text, size=None, color=None):
    """**bold** and _italic_ inline markup."""
    for part in _MARK.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("_") and part.endswith("_") and len(part) > 2:
            r = p.add_run(part[1:-1]); r.italic = True
        else:
            r = p.add_run(part)
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    return p


def h1(d, t, new_page=True):
    if new_page:
        d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        # remove the empty paragraph spacing
        d.paragraphs[-1].paragraph_format.space_after = Pt(0)
    return d.add_heading(t, 1)


def h2(d, t):
    return d.add_heading(t, 2)


def h3(d, t):
    return d.add_heading(t, 3)


def para(d, t, size=None, after=None, italic=False):
    p = d.add_paragraph()
    rich(p, t, size)
    if italic:
        for r in p.runs:
            r.italic = True
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    return p


def bullets(d, items, style="List Bullet", size=None):
    for it in items:
        p = d.add_paragraph(style=style)
        rich(p, it, size)


def numbered(d, items, size=None):
    # manual numbering keeps each list restarting at 1
    for i, it in enumerate(items, 1):
        p = d.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        p.paragraph_format.space_after = Pt(2)
        rich(p, f"{i}.  " + it, size)


def shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_)
    tcPr.append(sh)


def _cell_margins(table, top=25, bottom=25, left=70, right=70):
    tblPr = table._tbl.tblPr
    m = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{k}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); m.append(e)
    tblPr.append(m)


def _no_split(row):
    trPr = row._tr.get_or_add_trPr()
    c = OxmlElement("w:cantSplit"); c.set(qn("w:val"), "true"); trPr.append(c)


def _repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    c = OxmlElement("w:tblHeader"); c.set(qn("w:val"), "true"); trPr.append(c)


def table(d, rows, widths, header=True, size=8.5, fills=None, first_col_bold=False):
    """rows: list of lists of str (with **bold** markup). widths in cm.
    fills: optional dict {(r, c): hex}."""
    t = d.add_table(rows=len(rows), cols=len(widths))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    _cell_margins(t)
    for ri, row in enumerate(rows):
        tr = t.rows[ri]
        _no_split(tr)
        for ci, txt in enumerate(row):
            c = tr.cells[ci]
            c.width = Cm(widths[ci])
            lines = str(txt).split("\n")
            p = c.paragraphs[0]
            for li, line in enumerate(lines):
                if li:
                    p = c.add_paragraph()
                p.paragraph_format.space_after = Pt(0.5)
                p.paragraph_format.line_spacing = 1.0
                if header and ri == 0:
                    r = p.add_run(line.replace("**", "")); r.bold = True
                    r.font.size = Pt(size); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                else:
                    rich(p, line, size)
                    if first_col_bold and ci == 0:
                        for r in p.runs:
                            r.bold = True
            if header and ri == 0:
                shade(c, HEAD)
            elif fills and (ri, ci) in fills:
                shade(c, fills[(ri, ci)])
        if header and ri == 0:
            _repeat_header(tr)
    # widths on the grid too (Word honours tblGrid)
    for ci, w in enumerate(widths):
        for cell in t.columns[ci].cells:
            cell.width = Cm(w)
    sp = d.add_paragraph()
    sp.paragraph_format.space_after = Pt(2)
    sp.paragraph_format.line_spacing = 0.6
    return t


def box(d, title, lines, fill="FFF4E5", size=9.5):
    """One-cell shaded box: a title and lines (bullets if they start with '- ')."""
    t = d.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    _cell_margins(t, 80, 80, 120, 120)
    _no_split(t.rows[0])
    c = t.rows[0].cells[0]
    c.width = Cm(17.4)
    shade(c, fill)
    p = c.paragraphs[0]
    r = p.add_run(title); r.bold = True; r.font.size = Pt(size + 0.5)
    p.paragraph_format.space_after = Pt(2)
    for ln in lines:
        p = c.add_paragraph()
        p.paragraph_format.space_after = Pt(1.5)
        if ln.startswith("- "):
            p.paragraph_format.left_indent = Cm(0.4)
            p.paragraph_format.first_line_indent = Cm(-0.3)
            rich(p, "• " + ln[2:], size)
        else:
            rich(p, ln, size)
    sp = d.add_paragraph()
    sp.paragraph_format.space_after = Pt(2)
    sp.paragraph_format.line_spacing = 0.6
    return t
