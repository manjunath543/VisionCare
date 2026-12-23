import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

from report_builder_base import (
    BROWN_HEX, GRAY_BG_HEX, BORDER_GRAY_HEX,
    set_cell_margins, set_cell_bg, set_table_borders, format_run,
    add_p, add_bullet, add_chapter_heading, add_section_heading,
    add_subsection_heading, add_fig_caption, add_table_caption,
    add_algorithm_box, add_header_border, add_footer_border
)

def create_report():
    doc = docx.Document()
    
    # -------------------------------------------------------------
    # SECTION 1: Preliminary Pages (Acknowledgement, Abstract, TOC, Figures, Tables)
    # -------------------------------------------------------------
    sec1 = doc.sections[0]
    sec1.page_width = Inches(8.27)
    sec1.page_height = Inches(11.69)
    sec1.top_margin = Inches(1.0)
    sec1.bottom_margin = Inches(1.0)
    sec1.left_margin = Inches(1.1)
    sec1.right_margin = Inches(1.0)
    sec1.header_distance = Inches(0.45)
    sec1.footer_distance = Inches(0.45)
    
    # Section 1 Footer: Roman numeral page number
    p_f1 = sec1.footer.paragraphs[0]
    p_f1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fld1 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    p_f1._p.append(fld1)
    sec1._sectPr.append(parse_xml(r'<w:pgNumType %s w:fmt="lowerRoman" w:start="1"/>' % nsdecls('w')))
    
    # ==================== PAGE i: ACKNOWLEDGEMENT ====================
    add_p(doc, "ACKNOWLEDGEMENT", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=24)
    
    add_p(doc, "We are indebted to our Principal Dr. V. A. Kulkarni and management of KLS VDIT for providing an environment with all facilities that helped us in completing the major project.", space_after=14)
    
    add_p(doc, "We are extremely grateful to Dr. Venkatesh Shankar, HoD from the Department of Computer Science and Engineering, for his moral support, encouragement, valuable guidance and insightful suggestions throughout our work.", space_after=14)
    
    add_p(doc, "We express our sincere gratitude to our project guide Prof. Rajat Acharya, Department of Computer Science and Engineering, for the constant support, expert guidance, valuable suggestions, and encouragement provided throughout the development of this project.", space_after=14)
    
    add_p(doc, "Their continuous motivation and constructive feedback were instrumental in the successful completion of our work. We thank all the teaching and non-teaching staff of the Department of Computer Science and Engineering for their kind help. Finally, we extend our appreciation to our team members for their collaboration, dedication, and team spirit which made this project a success.", space_after=60)
    
    p_team = add_p(doc, "Manjunath Badiger - 2VD24CS404\nAditya Javoor - 2VD24CS400\nLohit Talawar - 2VD24CS402\nShriniketan Kulkarni - 2VD23CS067", align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=0, line_spacing=1.3)
    
    doc.add_page_break()
    
    # ==================== PAGE ii: ABSTRACT ====================
    add_p(doc, "ABSTRACT", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=24)
    
    add_p(doc, "Eye diseases such as diabetic retinopathy, glaucoma, cataract, and age-related macular degeneration (AMD) are major contributors to preventable vision loss and irreversible blindness worldwide. Traditional clinical retinal examinations depend heavily on bulky, expensive desktop fundus cameras and the specialized expertise of trained ophthalmologists, creating severe accessibility barriers for rural, remote, and economically disadvantaged populations. Furthermore, conventional clinical screening often suffers from long appointment lead times, paper-based fragmentation of records, and the lack of automated preliminary triage tools capable of providing rapid, objective screening support at the community health level.", space_after=14)
    
    add_p(doc, "This project presents VisionCare, a Portable Smart Retinal Screening System for Early Eye Disease Detection Using Edge AI and IoT. VisionCare connects a proposed portable, non-contact optical retinal image-acquisition device with a digital healthcare workflow. The system architecture spans three distinct tiers: a proposed edge acquisition hardware tier utilizing a Raspberry Pi, dedicated camera module, 20D condensing lens, and controlled illumination; a centralized backend processing tier built with Python, FastAPI, and PostgreSQL running a PyTorch Vision Transformer (ViT Base Patch16 224) classifier and automated ReportLab PDF report generator; and an application tier comprising a React and Vite web portal for healthcare workers and a cross-platform Flutter mobile application for patients.", space_after=14)
    
    add_p(doc, "The implemented software platform executes a rigorous retinal image preprocessing pipeline comprising resolution standardization (224 × 224 pixels), Contrast Limited Adaptive Histogram Equalization (CLAHE) for local vascular contrast enhancement, circular masking to eliminate peripheral background noise, and tensor normalization. The preprocessed image is classified across five clinical categories: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and AMD. The software enforces role-based access control with JSON Web Tokens (JWT), provides interactive screening dashboards, and compiles comprehensive PDF screening reports. The hardware imaging assembly is documented as a proposed academic design, and the software pipeline is fully verified, demonstrating an accessible and scalable architecture for community-level eye disease screening support.", space_after=14)
    
    doc.add_page_break()
    
    # ==================== PAGE iii: TABLE OF CONTENTS (Part 1) ====================
    add_p(doc, "TABLE OF CONTENTS", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=20)
    
    toc_p1 = [
        ("CHAPTER NO", "CONTENTS", "PAGE NO", True),
        ("", "Acknowledgement", "i", False),
        ("", "Abstract", "ii", False),
        ("", "Table of Contents", "iii", False),
        ("", "List of Figures", "v", False),
        ("", "List of Tables", "vi", False),
        ("Chapter 1:", "Introduction", "", True),
        ("", "1.1 Problem Statement", "1", False),
        ("", "1.2 Motivation", "2", False),
        ("", "1.3 Objectives", "3", False),
        ("", "1.4 Scope", "3", False),
        ("", "1.5 Organization", "4", False),
        ("Chapter 2:", "Literature Survey", "", True),
        ("", "2.1 Existing Systems", "5", False),
        ("", "2.2 Comparative Analysis", "8", False),
        ("", "2.3 Summary", "9", False),
        ("Chapter 3:", "System Requirements", "", True),
        ("", "3.1 Software Requirements", "10", False),
        ("", "3.2 Hardware Requirements", "11", False),
        ("", "3.3 Functional Requirements", "12", False),
        ("", "3.4 Non-Functional Requirements", "13", False),
        ("Chapter 4:", "Development Tools", "", True),
        ("", "4.1 Environment", "14", False),
        ("", "4.2 Libraries", "15", False),
        ("", "4.3 Hardware Modules", "16", False),
    ]
    
    t_toc1 = doc.add_table(rows=len(toc_p1), cols=3)
    t_toc1.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_w1 = [Inches(1.5), Inches(4.0), Inches(0.8)]
    for r_idx, row in enumerate(toc_p1):
        for c_idx in range(3):
            cell = t_toc1.cell(r_idx, c_idx)
            cell.width = col_w1[c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            if c_idx == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(row[c_idx])
            format_run(r, size_pt=11, bold=row[3])
    
    doc.add_page_break()
    
    # ==================== PAGE iv: TABLE OF CONTENTS (Part 2) ====================
    toc_p2 = [
        ("Chapter 5:", "Design and Implementation", "", True),
        ("", "5.1 Architecture", "17", False),
        ("", "5.2 Module Design", "18", False),
        ("", "5.3 Database Design", "20", False),
        ("", "5.4 Algorithms", "21", False),
        ("", "5.5 Implementation", "24", False),
        ("", "5.6 Snapshots", "25", False),
        ("Chapter 6:", "Testing and Results", "", True),
        ("", "6.1 Test Plan", "27", False),
        ("", "6.2 Test Results", "28", False),
        ("", "6.3 Performance", "29", False),
        ("", "6.4 Limitations", "30", False),
        ("Chapter 7:", "Snapshots", "", True),
        ("", "7.1 Components", "31", False),
        ("", "7.2 Working", "31", False),
        ("", "7.3 Screenshots", "32", False),
        ("Chapter 8:", "Advantages and Disadvantages", "", True),
        ("", "8.1 Advantages", "37", False),
        ("", "8.2 Disadvantages", "37", False),
        ("", "8.3 Conclusion", "38", False),
        ("", "Future Scope", "39", True),
        ("", "References", "40", True),
        ("", "Appendices", "", True),
        ("", "Appendix A: Python Package Requirements", "42", False),
        ("", "Appendix B: Configuration Parameters", "43", False),
        ("", "Appendix C: Procedure to Install and Run", "44", False),
    ]
    
    t_toc2 = doc.add_table(rows=len(toc_p2), cols=3)
    t_toc2.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_w2 = [Inches(1.5), Inches(4.0), Inches(0.8)]
    for r_idx, row in enumerate(toc_p2):
        for c_idx in range(3):
            cell = t_toc2.cell(r_idx, c_idx)
            cell.width = col_w2[c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            if c_idx == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(row[c_idx])
            format_run(r, size_pt=11, bold=row[3])
            
    doc.add_page_break()
    
    # ==================== PAGE v: LIST OF FIGURES ====================
    add_p(doc, "LIST OF FIGURES", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=20)
    
    figures_list = [
        ("Fig No.", "Description", "Page No.", True),
        ("5.1", "Three-tier architecture of VisionCare", "18", False),
        ("5.2", "Deployment topology and end-to-end data flow sequence between\nhealthcare web client, backend API, AI service and mobile app", "19", False),
        ("5.3", "Internal software components and technology stack of VisionCare", "20", False),
        ("5.4", "Logical entity-relationship database schema of the PostgreSQL store", "22", False),
        ("5.5", "Flowchart of the AI screening and image preprocessing algorithm", "23", False),
        ("5.6", "Flowchart of patient report access, authentication, and authorization", "24", False),
        ("5.7", "Proposed Raspberry Pi hardware arrangement and capture workflow", "25", False),
        ("5.8", "VisionCare backend service started with Uvicorn on port 8000", "26", False),
        ("5.9", "VisionCare web application development service started with Vite", "26", False),
        ("5.10", "Contents of configuration parameters and model definitions in config.py", "27", False),
        ("7.1", "Proposed hardware components for retinal fundus image acquisition", "32", False),
        ("7.2", "Web application authentication and login portal for healthcare workers", "33", False),
        ("7.3", "Healthcare-worker dashboard showing operational statistics and distribution", "34", False),
        ("7.4", "Retinal (fundus) photograph upload and patient selection interface", "35", False),
        ("7.5", "AI screening result interface displaying 5-class confidence scores", "35", False),
        ("7.6", "Retinal image preprocessing: raw fundus scan vs CLAHE circular masked", "36", False),
        ("7.7", "Generated PDF screening report with class probabilities and disclaimer", "36", False),
        ("7.8", "Patient mobile application welcome screen and screening history", "37", False),
    ]
    
    t_figs = doc.add_table(rows=len(figures_list), cols=3)
    t_figs.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_wf = [Inches(1.0), Inches(4.5), Inches(0.8)]
    for r_idx, row in enumerate(figures_list):
        for c_idx in range(3):
            cell = t_figs.cell(r_idx, c_idx)
            cell.width = col_wf[c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            if c_idx == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(row[c_idx])
            format_run(r, size_pt=11, bold=row[3])
            
    doc.add_page_break()
    
    # ==================== PAGE vi: LIST OF TABLES ====================
    add_p(doc, "LIST OF TABLES", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=20)
    
    tables_list = [
        ("Table No.", "Description", "Page No.", True),
        ("2.2", "Comparison of existing approaches with VisionCare", "9", False),
        ("4.3", "Hardware modules and their roles", "17", False),
        ("5.1", "Communication channels and network protocols", "19", False),
        ("5.2", "Summary of system modules and responsibilities", "20", False),
        ("5.3", "Description of PostgreSQL database tables", "22", False),
        ("6.1", "Test cases and verification scenarios", "28-29", False),
        ("6.2", "Observed results of the functional test cases", "29", False),
        ("6.3", "Performance and processing latency measurements", "30", False),
    ]
    
    t_tabs = doc.add_table(rows=len(tables_list), cols=3)
    t_tabs.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_wt = [Inches(1.2), Inches(4.3), Inches(0.8)]
    for r_idx, row in enumerate(tables_list):
        for c_idx in range(3):
            cell = t_tabs.cell(r_idx, c_idx)
            cell.width = col_wt[c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            if c_idx == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(row[c_idx])
            format_run(r, size_pt=11, bold=row[3])
            
    # -------------------------------------------------------------
    # SECTION 2: Main Body Chapters (Pages 1 to 44)
    # -------------------------------------------------------------
    sec2 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    sec2.header.is_linked_to_previous = False
    sec2.footer.is_linked_to_previous = False
    
    sec2.page_width = Inches(8.27)
    sec2.page_height = Inches(11.69)
    sec2.top_margin = Inches(1.0)
    sec2.bottom_margin = Inches(1.0)
    sec2.left_margin = Inches(1.1)
    sec2.right_margin = Inches(1.0)
    sec2.header_distance = Inches(0.45)
    sec2.footer_distance = Inches(0.45)
    
    # Section 2 Header: Left = VisionCare, Right = BCS786, with double brown bottom border
    head2 = sec2.header.paragraphs[0]
    head2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    head2.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_h1 = head2.add_run("VisionCare")
    format_run(r_h1, size_pt=10.5, bold=True)
    r_h_tab = head2.add_run("\t")
    r_h2 = head2.add_run("BCS786")
    format_run(r_h2, size_pt=12, bold=True)
    add_header_border(head2, hex_color=BROWN_HEX)
    
    # Section 2 Footer: Left = Department, Right = Page number, with double brown top border
    foot2 = sec2.footer.paragraphs[0]
    foot2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    foot2.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_f1 = foot2.add_run("Department of CSE, KLS VDIT, Haliyal 2026-2027")
    format_run(r_f1, size_pt=11, bold=False)
    r_f_tab = foot2.add_run("\t")
    fld2 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    foot2._p.append(fld2)
    add_footer_border(foot2, hex_color=BROWN_HEX)
    
    sec2._sectPr.append(parse_xml(r'<w:pgNumType %s w:fmt="decimal" w:start="1"/>' % nsdecls('w')))
    
    return doc

print("create_report function template created")
