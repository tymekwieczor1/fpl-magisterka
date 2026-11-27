"""Składa rozdziały (eksport markdown z Claude Docs) w jeden plik Word
sformatowany według zasad dyplomowania WZ UW.

Użycie: python thesis/build_docx.py ch1.md ch2.md ch3.md -o praca.docx
Wymaga: pandoc >= 3, python-docx.
"""
import argparse
import re
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
SUP_RE = re.compile(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+")
PL = "aąbcćdeęfghijklłmnńoóprsśtuwyzźż"


def pl_key(s):
    s = s.lower()
    return [PL.index(ch) if ch in PL else 100 + ord(ch) for ch in s]


def parse_chapter(md):
    """Zwraca (treść bez przypisów i bibliografii, słownik przypisów, wpisy bibliografii)."""
    lines = md.split("\n")
    notes, body, bib_sci, bib_web = {}, [], [], []
    i = 0
    in_bib, bib_part = False, "sci"
    while i < len(lines):
        ln = lines[i]
        if re.match(r"^## Bibliografia", ln):
            in_bib = True
            i += 1
            continue
        if in_bib:
            if ln.startswith("### "):
                bib_part = "web" if "internet" in ln.lower() else "sci"
            elif ln.strip() and not ln.startswith(("Układ alfabetyczny", "Pozycje cytowane")):
                (bib_web if bib_part == "web" else bib_sci).append(ln.strip())
            i += 1
            continue
        if ln.startswith(">"):
            m = re.match(r"^> ([⁰¹²³⁴⁵⁶⁷⁸⁹]+) (.*)$", ln)
            if m:
                notes[int(m.group(1).translate(SUP))] = m.group(2).strip()
            i += 1  # uwaga robocza, nagłówki bloków przypisów, puste linie cytatu
            continue
        body.append(ln)
        i += 1
    # usuń linię z datą i autorem pod tytułem rozdziału
    body = [ln for ln in body if not re.match(r"^\w{3} \d{1,2}, \d{4} · @", ln)]
    text = "\n".join(body)
    used = [int(m.translate(SUP)) for m in SUP_RE.findall(text)]
    missing = [n for n in used if n not in notes]
    assert not missing, f"brak treści przypisów: {missing}"
    text = SUP_RE.sub(lambda m: f"[^{m.group(0).translate(SUP)}]", text)
    # wzory: blok ```latex -> $$ $$ (pandoc tworzy równania Worda)
    text = re.sub(r"```latex\n(.*?)\n```", lambda m: "$$" + m.group(1).strip() + "$$", text, flags=re.S)
    # podpisy tabel i źródła -> style niestandardowe
    out = []
    for ln in text.split("\n"):
        if re.match(r"^\*\*(Tabela|Rysunek) \d+\.\d+\.\*\*", ln):
            out += ["", '::: {custom-style="Tytul tabeli"}', ln, ":::", ""]
        elif ln.startswith("Źródło:"):
            out += ["", '::: {custom-style="Zrodlo"}', ln, ":::", ""]
        else:
            out.append(ln)
    text = "\n".join(out)
    defs = "\n\n".join(f"[^{n}]: {notes[n]}" for n in sorted(set(used)))
    return text + "\n\n" + defs + "\n", bib_sci, bib_web


def dedupe(entries):
    seen, out = set(), []
    for e in entries:
        k = re.sub(r"\W", "", e.lower())
        if k not in seen:
            seen.add(k)
            out.append(e)
    return sorted(out, key=pl_key)


PAGE_BREAK = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```'
TOC = ('```{=openxml}\n<w:p><w:pPr><w:pStyle w:val="Spis"/></w:pPr><w:r><w:t>Spis treści</w:t></w:r></w:p>'
       '<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
       '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
       '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
       '<w:r><w:t>Kliknij prawym przyciskiem i wybierz „Aktualizuj pole”, aby wygenerować spis treści.</w:t></w:r>'
       '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>\n```')


def title_page(a):
    def blk(style, txt):
        return f'::: {{custom-style="{style}"}}\n{txt}\n:::\n'
    return "\n".join([
        blk("Strona tytulowa", "Uniwersytet Warszawski\\\nWydział Zarządzania"),
        blk("Strona tytulowa odstep", "&nbsp;"),
        blk("Strona tytulowa", f"{a.author}\\\nNr albumu: {a.album}"),
        blk("Strona tytulowa odstep", "&nbsp;"),
        blk("Tytul pracy", a.title),
        blk("Strona tytulowa odstep", "&nbsp;"),
        blk("Strona tytulowa prawa", f"Praca magisterska\\\nna kierunku {a.field}\\\n"
            f"napisana pod kierunkiem\\\n{a.supervisor}"),
        blk("Strona tytulowa odstep", "&nbsp;"),
        blk("Strona tytulowa", f"Warszawa, {a.year}"),
    ])


def set_font(style, size, bold=None, italic=None, color_black=True):
    style.font.name = "Times New Roman"
    rpr = style.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.insert(0, fonts)
    for att in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(att), "Times New Roman")
    for att in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if fonts.get(qn(att)) is not None:
            del fonts.attrib[qn(att)]
    style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    if color_black:
        style.font.color.rgb = RGBColor(0, 0, 0)


def para_fmt(style, spacing=1.5, indent=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=0,
             keep_next=False, page_break=False):
    pf = style.paragraph_format
    if spacing == 1.5:
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    else:
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.first_line_indent = indent if indent is not None else Cm(0)
    pf.left_indent = Cm(0)
    pf.alignment = align
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    pf.keep_with_next = keep_next
    pf.page_break_before = page_break
    pf.widow_control = True


def make_reference(path):
    ref = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"],
                         capture_output=True, check=True).stdout
    Path(path).write_bytes(ref)
    d = Document(path)
    from docx.enum.style import WD_STYLE_TYPE

    class _St:  # python-docx zamienia "Heading 1" na "heading 1"; pandoc używa wielkiej litery
        def __init__(self, styles):
            self.styles = styles
            self.by = {x.name: x for x in styles}

        def __getitem__(self, k):
            return self.by[k]

        def __iter__(self):
            return iter(self.styles)

        def add_style(self, *a):
            s = self.styles.add_style(*a)
            self.by[s.name] = s
            return s
    st = _St(d.styles)
    for name in ["Normal", "Body Text", "First Paragraph", "Compact", "Block Text"]:
        if name in [s.name for s in st]:
            set_font(st[name], 12)
            para_fmt(st[name], indent=Cm(1))
    para_fmt(st["Compact"], spacing=1.5, indent=None)  # listy w tekście; komórki tabel formatowane osobno
    for lvl, size, pb in [(1, 14, True), (2, 13, False), (3, 12, False)]:
        h = st[f"Heading {lvl}"]
        set_font(h, size, bold=True, italic=False)
        para_fmt(h, indent=None, align=WD_ALIGN_PARAGRAPH.LEFT, before=0 if lvl == 1 else 12,
                 after=12 if lvl == 1 else 6, keep_next=True, page_break=pb)
    for name in ["Title", "Subtitle", "Author", "Date"]:
        if name in [s.name for s in st]:
            set_font(st[name], 12)
    fn = st["Footnote Text"]
    set_font(fn, 10)
    para_fmt(fn, spacing=1, indent=None)
    set_font(st["Footnote Reference"], 12, color_black=False)

    def custom(name, size=12, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, spacing=1, before=0, after=0,
               keep_next=False):
        s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        s.base_style = st["Normal"]
        set_font(s, size, bold=bold)
        para_fmt(s, spacing=spacing, indent=None, align=align, before=before, after=after, keep_next=keep_next)
        return s
    custom("Tytul tabeli", 12, align=WD_ALIGN_PARAGRAPH.LEFT, before=12, after=6, keep_next=True)
    custom("Zrodlo", 10, align=WD_ALIGN_PARAGRAPH.LEFT, before=4, after=12)
    custom("Strona tytulowa", 14, align=WD_ALIGN_PARAGRAPH.CENTER)
    custom("Strona tytulowa prawa", 12, align=WD_ALIGN_PARAGRAPH.RIGHT)
    custom("Strona tytulowa odstep", 12, spacing=1, before=60)
    custom("Tytul pracy", 16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.5)
    custom("Spis", 14, bold=True, after=12)
    custom("Bibliografia wpis", 12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, spacing=1, after=6)
    # język sprawdzania pisowni: polski (domyślny szablon pandoca ma angielski)
    root = d.styles.element
    rpr_def = root.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
    if rpr_def.find(qn("w:lang")) is None:
        rpr_def.append(OxmlElement("w:lang"))
    for lang in root.iter(qn("w:lang")):
        for att in ("w:val", "w:eastAsia", "w:bidi"):
            lang.set(qn(att), "pl-PL")
    bw = st["Bibliografia wpis"].paragraph_format
    bw.left_indent, bw.first_line_indent = Cm(1), Cm(-1)
    d.save(path)


def add_page_numbers(doc):
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Cm(2.5))
    sec.footer_distance = Cm(1.25)
    sec.different_first_page_header_footer = True
    # strona tytułowa liczona jako 0
    pg = OxmlElement("w:pgNumType")
    pg.set(qn("w:start"), "0")
    tp = sec._sectPr.find(qn("w:titlePg"))  # kolejność wg schematu: pgNumType przed titlePg
    tp.addprevious(pg) if tp is not None else sec._sectPr.append(pg)
    p = sec.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = None
    run = p.add_run()
    for kind, txt in [("begin", None), (None, "PAGE"), ("end", None)]:
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = txt
        run._r.append(el)
    run.font.name, run.font.size = "Times New Roman", Pt(12)
    sec.first_page_footer.is_linked_to_previous = False  # strona tytułowa bez numeru
    # bez nagłówków stron
    for hdr in (sec.header, sec.first_page_header):
        for par in hdr.paragraphs:
            par.text = ""


def style_tables(doc):
    for t in doc.tables:
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = t._tbl.tblPr
        for el in tblPr.findall(qn("w:tblStyle")):
            tblPr.remove(el)
        borders = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            b = OxmlElement(f"w:{side}")
            b.set(qn("w:val"), "single")
            b.set(qn("w:sz"), "4")
            b.set(qn("w:color"), "000000")
            borders.append(b)
        for el in tblPr.findall(qn("w:tblBorders")):
            tblPr.remove(el)
        tblPr.append(borders)
        w = tblPr.find(qn("w:tblW"))
        if w is not None:
            w.set(qn("w:type"), "pct")
            w.set(qn("w:w"), "5000")
        for ri, row in enumerate(t.rows):
            for cell in row.cells:
                for par in cell.paragraphs:
                    par.paragraph_format.first_line_indent = Cm(0)
                    par.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    par.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                    for r in par.runs:
                        r.font.size = Pt(10)
                        r.font.name = "Times New Roman"
                        if ri == 0:
                            r.font.bold = True
        # nagłówek tabeli powtarzany na kolejnych stronach
        trPr = t.rows[0]._tr.get_or_add_trPr()
        h = OxmlElement("w:tblHeader")
        trPr.append(h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters", nargs="+")
    ap.add_argument("-o", "--out", default="praca.docx")
    ap.add_argument("--author", default="[Imię i nazwisko]")
    ap.add_argument("--album", default="[numer albumu]")
    ap.add_argument("--supervisor", default="[tytuł, imię i nazwisko promotora]\\\n[jednostka WZ UW]")
    ap.add_argument("--field", default="[nazwa kierunku]")
    ap.add_argument("--year", default="2027")
    ap.add_argument("--title", default="Analiza efektywności algorytmów predykcyjnych w optymalizacji "
                    "decyzji menedżerskich w warunkach ograniczeń zasobowych na podstawie gry "
                    "Fantasy Premier League (FPL)")
    a = ap.parse_args()

    parts, sci, web = [], [], []
    for f in a.chapters:
        body, s, w = parse_chapter(Path(f).read_text())
        parts.append(body)
        sci += s
        web += w
    bib = ["# Bibliografia", "", "## Publikacje naukowe", ""]
    bib += [f'::: {{custom-style="Bibliografia wpis"}}\n{e}\n:::\n' for e in dedupe(sci)]
    bib += ["## Źródła internetowe i zbiory danych", ""]
    bib += [f'::: {{custom-style="Bibliografia wpis"}}\n{e}\n:::\n' for e in dedupe(web)]
    md = "\n\n".join([title_page(a), PAGE_BREAK, TOC] + parts + ["\n".join(bib)])

    with tempfile.TemporaryDirectory() as tmp:
        ref = Path(tmp) / "ref.docx"
        make_reference(ref)
        src = Path(tmp) / "praca.md"
        src.write_text(md)
        subprocess.run(["pandoc", str(src), "-f", "markdown+tex_math_dollars-auto_identifiers",
                        "-t", "docx", "--reference-doc", str(ref), "-o", a.out], check=True)
    doc = Document(a.out)
    add_page_numbers(doc)
    style_tables(doc)
    doc.save(a.out)
    print(f"zapisano {a.out}; bibliografia: {len(dedupe(sci))} naukowych, {len(dedupe(web))} internetowych")


if __name__ == "__main__":
    main()
