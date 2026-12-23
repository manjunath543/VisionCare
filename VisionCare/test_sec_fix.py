import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()
sec1 = doc.sections[0]
p1 = sec1.footer.paragraphs[0]
fld1 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
p1._p.append(fld1)
sec1._sectPr.append(parse_xml(r'<w:pgNumType %s w:fmt="lowerRoman" w:start="1"/>' % nsdecls('w')))
doc.add_paragraph('Acknowledgement (Page i)')
doc.add_page_break()
doc.add_paragraph('Abstract (Page ii)')

sec2 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
sec2.header.is_linked_to_previous = False
sec2.footer.is_linked_to_previous = False
sec2.header.paragraphs[0].text = 'Header Sec 2'
p2 = sec2.footer.paragraphs[0]
p2.text = 'Department of CSE, KLS VDIT, Haliyal  2026-2027\t\t'
fld2 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
p2._p.append(fld2)
sec2._sectPr.append(parse_xml(r'<w:pgNumType %s w:fmt="decimal" w:start="1"/>' % nsdecls('w')))
doc.add_paragraph('Chapter 1: Introduction (Page 1)')
doc.add_page_break()
doc.add_paragraph('Chapter 1: Cont (Page 2)')

doc.save('test_sec2.docx')
print('test_sec2.docx created successfully')
