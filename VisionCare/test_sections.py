import docx
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()

# Section 1: Preliminary
sec1 = doc.sections[0]
footer1 = sec1.footer
p1 = footer1.paragraphs[0]
p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
# Add Roman page number field
fldSimple = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
p1._p.append(fldSimple)

# Set page numbering to lowercase roman
sectPr1 = sec1._sectPr
pgNumType1 = parse_xml(r'<w:pgNumType %s w:fmt="lowerRoman" w:start="1"/>' % nsdecls('w'))
sectPr1.append(pgNumType1)

doc.add_paragraph("Acknowledgement (Page i)")
doc.add_page_break()
doc.add_paragraph("Abstract (Page ii)")

# Section 2: Main Body
sec2 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
sec2.header.is_linked_to_previous = False
sec2.footer.is_linked_to_previous = False

header2 = sec2.header
p_head = header2.paragraphs[0]
p_head.text = "VisionCare\t\tBCS786"
pBdr_top = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="double" w:sz="18" w:space="4" w:color="7E4F23"/></w:pBdr>')
p_head._p.get_or_add_pPr().append(pBdr_top)

footer2 = sec2.footer
p_foot = footer2.paragraphs[0]
p_foot.text = "Department of CSE, KLS VDIT, Haliyal  2026-2027\t\t"
fldSimple2 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
p_foot._p.append(fldSimple2)
pBdr_bot = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="double" w:sz="18" w:space="4" w:color="7E4F23"/></w:pBdr>')
p_foot._p.get_or_add_pPr().append(pBdr_bot)

sectPr2 = sec2._sectPr
pgNumType2 = parse_xml(r'<w:pgNumType %s w:start="1"/>' % nsdecls('w'))
sectPr2.append(pgNumType2)

doc.add_paragraph("Chapter 1: Introduction (Page 1)")
doc.add_page_break()
doc.add_paragraph("Chapter 1: Cont (Page 2)")

doc.save("test_sections.docx")
print("Saved test_sections.docx")
