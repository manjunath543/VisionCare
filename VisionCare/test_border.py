import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()
section = doc.sections[0]
header = section.header
p = header.paragraphs[0]
p.text = "VisionCare\t\tBCS786"
pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="double" w:sz="18" w:space="4" w:color="7E4F23"/></w:pBdr>')
p._p.get_or_add_pPr().append(pBdr)

doc.save("test_border.docx")
print("test_border.docx saved successfully")
