"""Poprawia formatowanie rozdziału edytowanego ręcznie w Wordzie (zasady WZ UW),
bez zmiany treści. Użycie: python thesis/fix_format.py wejscie.docx wyjscie.docx
"""
import re
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"

# nagłówki z automatyczną numeracją listy Worda -> numer wpisany w tekst
NUMBERED = {
    "Decyzja menadżerska –": "1.1. ",
    "Pojęcie decyzji w naukach": "1.1.1. ",
    "Klasyfikacja decyzji": "1.1.2. ",
    "Od racjonalności klasycznej": "1.2. ",
    "Normatywny model racjonalnego wyboru": "1.2.1. ",
    "Koncepcja racjonalności ograniczonej H.A. Simona": "1.2.2. ",
}


def tnr(rpr_parent_style):
    rpr = rpr_parent_style.element.get_or_add_rPr()
    for el in rpr.findall(qn("w:rFonts")):
        rpr.remove(el)
    f = OxmlElement("w:rFonts")
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        f.set(qn(a), "Times New Roman")
    rpr.insert(0, f)
    for el in rpr.findall(qn("w:color")):
        rpr.remove(el)


def pfmt(pf, spacing15=True, indent=Cm(0), align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=0):
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE if spacing15 else WD_LINE_SPACING.SINGLE
    pf.first_line_indent = indent
    pf.left_indent = Cm(0)
    pf.alignment = align
    pf.space_before, pf.space_after = Pt(before), Pt(after)


def clear_ppr(p, keep_num=False):
    ppr = p._p.pPr
    if ppr is None:
        return
    for child in list(ppr):
        tag = child.tag.replace(W, "")
        if tag in ("rPr", "sectPr", "pStyle") or (keep_num and tag in ("numPr", "ind")):
            continue
        ppr.remove(child)


def clear_runs(p, keep_size=False):
    for r in p._p.iter(qn("w:r")):
        rpr = r.find(qn("w:rPr"))
        if rpr is None:
            continue
        for tag in ("w:rFonts", "w:color", "w:lang") + (() if keep_size else ("w:sz", "w:szCs")):
            for el in rpr.findall(qn(tag)):
                rpr.remove(el)


def has(p, tag):
    return p._p.find(".//" + tag) is not None


def main(src, dst):
    d = Document(src)
    st = d.styles

    # --- style ---
    normal = st["Normal"]
    tnr(normal)
    normal.font.size = Pt(12)
    pfmt(normal.paragraph_format, indent=Cm(1))
    for lvl, size in [(1, 14), (2, 13), (3, 12)]:
        h = st[f"Heading {lvl}"]
        tnr(h)
        h.font.size, h.font.bold, h.font.italic = Pt(size), True, False
        h.font.color.rgb = RGBColor(0, 0, 0)
        pfmt(h.paragraph_format, align=WD_ALIGN_PARAGRAPH.LEFT, before=0 if lvl == 1 else 12, after=12 if lvl == 1 else 6)
        h.paragraph_format.keep_with_next = True
        h.paragraph_format.page_break_before = lvl == 1
    fn = next(x for x in st if x.style_id == "Tekstprzypisudolnego" or x.name.lower() == "footnote text")
    tnr(fn)
    fn.font.size = Pt(10)
    pfmt(fn.paragraph_format, spacing15=False)
    # język polski wszędzie (w tym styl tabel wklejonych z innego dokumentu)
    root = st.element
    rdef = root.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
    if rdef.find(qn("w:lang")) is None:
        rdef.append(OxmlElement("w:lang"))
    for lang in root.iter(qn("w:lang")):
        lang.set(qn("w:val"), "pl-PL")
    for f in root.iter(qn("w:rFonts")):
        for a in ("w:ascii", "w:hAnsi", "w:eastAsia"):
            if f.get(qn(a)) == "Cambria":
                f.set(qn(a), "Times New Roman")

    # --- akapity ---
    body = [p for p in d.paragraphs]
    for i, p in enumerate(body):
        t = p.text.strip()
        is_math = has(p, M + "oMath")
        is_num = has(p, qn("w:numPr"))
        if not t and not is_math and not has(p, qn("w:sectPr")) and not has(p, qn("w:footnoteReference")) \
                and not has(p, qn("w:drawing")):
            p._p.getparent().remove(p._p)  # puste akapity robione Enterem
            continue
        if i == 0:
            clear_ppr(p)
            clear_runs(p)
            p.style = st["Heading 1"]
            continue
        prefix = next((v for k, v in NUMBERED.items() if t.startswith(k) and len(t) < 120), None)
        if t == "Wprowadzenie" or prefix or re.match(r"^1\.\d+\.(\d+\.)? \S", t) and len(t) < 120:
            clear_ppr(p)
            clear_runs(p)
            for r in p.runs:
                r.font.bold = None
                r.font.size = None
            if prefix:
                p.runs[0].text = prefix + p.runs[0].text.lstrip()
            num = prefix or t
            p.style = st["Heading 3" if re.match(r"^1\.\d+\.\d+\.", num) else "Heading 2"]
            continue
        if re.match(r"^Tabela \d+\.\d+\.", t):
            clear_ppr(p)
            clear_runs(p)
            pfmt(p.paragraph_format, spacing15=False, align=WD_ALIGN_PARAGRAPH.LEFT, before=12, after=6)
            p.paragraph_format.keep_with_next = True
            continue
        if t.startswith("Źródło:"):
            clear_ppr(p)
            clear_runs(p)
            pfmt(p.paragraph_format, spacing15=False, align=WD_ALIGN_PARAGRAPH.LEFT, before=4, after=12)
            for r in p.runs:
                r.font.size = Pt(10)
            continue
        if is_math and not t:
            clear_ppr(p)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(6)
            continue
        # zwykły tekst i listy
        clear_ppr(p, keep_num=is_num)
        clear_runs(p)
        p.style = st["Normal"]
        if is_num:
            p.paragraph_format.first_line_indent = None
        if re.match(r"^\d\. ", t):  # lista wpisana ręcznie (1. 2. 3.)
            p.paragraph_format.left_indent = Cm(1)
            p.paragraph_format.first_line_indent = Cm(-0.5)

    # --- tabele ---
    for tb in d.tables:
        tb.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = tb._tbl.tblPr
        for el in tblPr.findall(qn("w:tblBorders")) + tblPr.findall(qn("w:jc")):
            tblPr.remove(el)
        tb.alignment = WD_TABLE_ALIGNMENT.CENTER
        bd = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            b = OxmlElement(f"w:{side}")
            b.set(qn("w:val"), "single")
            b.set(qn("w:sz"), "4")
            b.set(qn("w:color"), "000000")
            bd.append(b)
        tblPr.append(bd)
        w = tblPr.find(qn("w:tblW"))
        if w is None:
            w = OxmlElement("w:tblW")
            tblPr.append(w)
        w.set(qn("w:type"), "pct")
        w.set(qn("w:w"), "5000")
        for ri, row in enumerate(tb.rows):
            for cell in row.cells:
                for par in cell.paragraphs:
                    clear_ppr(par)
                    clear_runs(par)
                    pfmt(par.paragraph_format, spacing15=False, align=WD_ALIGN_PARAGRAPH.LEFT)
                    for r in par.runs:
                        r.font.size = Pt(10)
                        if ri == 0:
                            r.font.bold = True
        trPr = tb.rows[0]._tr.get_or_add_trPr()
        if trPr.find(qn("w:tblHeader")) is None:
            trPr.append(OxmlElement("w:tblHeader"))

    # --- strona: A4, marginesy 2,5 cm, numer strony na dole pośrodku ---
    sec = d.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Cm(2.5))
    fp = sec.footer.paragraphs[0]
    fp.text = ""
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.paragraph_format.first_line_indent = Cm(0)
    run = fp.add_run()
    for kind, txt in [("begin", None), (None, " PAGE "), ("end", None)]:
        el = OxmlElement("w:fldChar" if kind else "w:instrText")
        if kind:
            el.set(qn("w:fldCharType"), kind)
        else:
            el.set(qn("xml:space"), "preserve")
            el.text = txt
        run._r.append(el)
    d.save(dst)

    # --- przypisy: usuń ręczne formatowanie, styl ustala 10 pkt ---
    import shutil
    import tempfile
    import zipfile
    tmp = tempfile.mktemp(suffix=".docx")
    with zipfile.ZipFile(dst) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/footnotes.xml":
                x = data.decode()
                x = re.sub(r"<w:(sz|szCs) w:val=\"\d+\"/>", "", x)
                x = re.sub(r"<w:ind [^>]*/>", "", x)
                x = re.sub(r"<w:jc w:val=\"[a-z]+\"/>", "", x)
                x = re.sub(r"<w:lang [^>]*/>", "", x)
                data = x.encode()
            zout.writestr(item, data)
    shutil.move(tmp, dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
