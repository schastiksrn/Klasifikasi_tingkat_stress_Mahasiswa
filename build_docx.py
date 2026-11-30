# build_docx - potong draft markdown menjadi docx per bagian proposal (F.1, F.2, F.5)
import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "output/draft_F1_F2_F5.md"
IMG = ROOT / "output/gambar1_diagram_alir.png"

SECTIONS = {
    "F.1": ("F.1. Sumber dan Deskripsi Data", "F1_sumber_deskripsi_data.docx"),
    "F.2": ("F.2. Eksplorasi dan Persiapan Data", "F2_eksplorasi_persiapan_data.docx"),
    "F.5": ("F.5. Diagram Alir Project", "F5_diagram_alir.docx"),
}


def add_runs(paragraph, text, size=12, bold=False, italic=False):
    text = text.replace("`", "")
    buf, b, it, i = [], bold, italic, 0

    def flush():
        if buf:
            run = paragraph.add_run("".join(buf))
            run.bold, run.italic = b, it
            run.font.size = Pt(size)
            run.font.name = "Times New Roman"
            buf.clear()

    while i < len(text):
        if text[i:i + 2] == "**":
            flush()
            b = not b
            i += 2
        elif text[i] == "*":
            flush()
            it = not it
            i += 1
        else:
            buf.append(text[i])
            i += 1
    flush()


def body_paragraph(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    add_runs(p, text)
    return p


def heading(doc, text, level):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(6)
    add_runs(p, text, size=12, bold=True)
    return p


def caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    add_runs(p, text, size=10, bold=True)
    return p


def table_block(doc, rows):
    header, body = rows[0], rows[1:]
    table = doc.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"
    table.autofit = False

    longest_word = [max(len(w) for r in rows for w in r[idx].split()) for idx in range(len(header))]
    widths = [0.17 * w + 0.45 for w in longest_word]
    extra_text = [
        max(0, max(len(r[idx]) for r in rows if idx < len(r)) - longest_word[idx]) for idx in range(len(header))
    ]
    remaining = 16.0 - sum(widths)
    if remaining > 0 and sum(extra_text) > 0:
        widths = [w + remaining * e / sum(extra_text) for w, e in zip(widths, extra_text)]
    elif remaining < 0:
        widths = [w * 16.0 / sum(widths) for w in widths]
    widths = [Cm(w) for w in widths]

    for cell, text, w in zip(table.rows[0].cells, header, widths):
        cell.width = w
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_runs(p, text, size=9, bold=True)

    for row in body:
        cells = table.add_row().cells
        for idx, (cell, text) in enumerate(zip(cells, row)):
            cell.width = widths[idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if idx in (0, len(row) - 1) and len(text) < 30 else WD_ALIGN_PARAGRAPH.LEFT
            add_runs(p, text, size=9)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def parse_table_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def render_section(doc, lines, drop_quotes=False):
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip() or line.strip() == "---" or line.strip() == ">":
            i += 1
            continue
        if line.startswith("### "):
            heading(doc, line[4:], 2)
            i += 1
        elif line.startswith("## "):
            heading(doc, line[3:], 1)
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = parse_table_row(lines[i])
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            table_block(doc, rows)
        elif line.startswith("> "):
            if drop_quotes:
                i += 1
                continue
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            add_runs(p, line[2:], size=10, italic=True)
            i += 1
        elif line.startswith("**Tabel"):
            caption(doc, line.strip("*"))
            i += 1
        elif re.match(r"^\d+\.\s", line):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Cm(1.25)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.5
            add_runs(p, line.strip())
            i += 1
        else:
            block = []
            while (
                i < len(lines)
                and lines[i].strip()
                and not lines[i].startswith(("#", "|", "> "))
                and not re.match(r"^\d+\.\s", lines[i])
            ):
                block.append(lines[i].strip())
                i += 1
            body_paragraph(doc, " ".join(block))


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.5)
    sec.top_margin = sec.bottom_margin = Cm(2.5)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    return doc


def main():
    text = SRC.read_text(encoding="utf-8").splitlines()
    starts = {}
    for idx, line in enumerate(text):
        for key in SECTIONS:
            if line.startswith(f"## {key}."):
                starts[key] = idx

    ordered = sorted(starts.items(), key=lambda kv: kv[1])
    for pos, (key, start) in enumerate(ordered):
        end = ordered[pos + 1][1] if pos + 1 < len(ordered) else len(text)
        doc = new_doc()
        render_section(doc, text[start:end], drop_quotes=(key == "F.5"))

        if key == "F.5":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(str(IMG), width=Cm(13.5))
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(cap, "Gambar 1. Diagram alir pelaksanaan project klasifikasi tingkat stres mahasiswa.", size=10)

        out = ROOT / "output" / SECTIONS[key][1]
        doc.save(out)
        print(f"saved {out.name} | paragraphs={len(doc.paragraphs)} | tables={len(doc.tables)}")


if __name__ == "__main__":
    main()
