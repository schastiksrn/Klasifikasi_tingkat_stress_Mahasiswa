# check_math - ekstrak objek equation (OMML) dari proposal untuk verifikasi
from docx import Document
from docx.oxml.ns import qn

M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
doc = Document("Proposal_Project_Kecerdasan Artificial_Kelompok 4.docx")


def lin(el):
    tag = el.tag.replace(M, "m:")
    if tag == "m:t":
        return el.text or ""
    if tag == "m:f":
        num = den = ""
        for c in el:
            t = c.tag.replace(M, "")
            if t == "num":
                num = "".join(lin(x) for x in c)
            elif t == "den":
                den = "".join(lin(x) for x in c)
        return f"({num})/({den})"
    if tag == "m:sSup":
        b = s = ""
        for c in el:
            t = c.tag.replace(M, "")
            if t == "e":
                b = "".join(lin(x) for x in c)
            elif t == "sup":
                s = "".join(lin(x) for x in c)
        return f"{b}^({s})"
    if tag == "m:sSub":
        b = s = ""
        for c in el:
            t = c.tag.replace(M, "")
            if t == "e":
                b = "".join(lin(x) for x in c)
            elif t == "sub":
                s = "".join(lin(x) for x in c)
        return f"{b}_({s})"
    if tag == "m:sSubSup":
        b = ss = ""
        for c in el:
            t = c.tag.replace(M, "")
            if t == "e":
                b = "".join(lin(x) for x in c)
            elif t == "sub":
                ss += "_" + "".join(lin(x) for x in c)
            elif t == "sup":
                ss += "^" + "".join(lin(x) for x in c)
        return f"{b}({ss})"
    if tag == "m:nary":
        sub = sup = body = ""
        for c in el:
            t = c.tag.replace(M, "")
            if t == "sub":
                sub = "".join(lin(x) for x in c)
            elif t == "sup":
                sup = "".join(lin(x) for x in c)
            elif t == "e":
                body = "".join(lin(x) for x in c)
        return f"SUM[{sub}..{sup}]{{{body}}}"
    if tag == "m:d":
        return "(" + "".join(lin(c) for c in el) + ")"
    if tag == "m:eqArr":
        return " | ".join(lin(c) for c in el)
    return "".join(lin(c) for c in el)


paras = list(doc.paragraphs)
for t in doc.tables:
    for r in t.rows:
        for c in r.cells:
            paras.extend(c.paragraphs)

idx = 0
for p in paras:
    for om in p._p.iter(qn("m:oMath")):
        idx += 1
        print(f"math{idx}: {lin(om)}")
