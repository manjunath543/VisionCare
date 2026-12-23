import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_builder_base import (
    add_p, add_bullet, add_chapter_heading, add_section_heading, add_subsection_heading,
    add_fig_caption
)

def build_chapter7(doc):
    # ==================== PAGE 31 (Doc Page 31) ====================
    add_chapter_heading(doc, "CHAPTER 7", "SNAPSHOTS")
    
    add_section_heading(doc, "7.1 Components", space_before=0, space_after=6)
    
    add_p(doc, "This section presents the physical components cataloged for the proposed portable retinal image-acquisition device, followed by the operational workflow and user interface screenshots captured from the running software platform.", space_after=6)
    
    # Fig 7.1
    p_img71 = doc.add_paragraph()
    p_img71.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img71.paragraph_format.space_before = Pt(2)
    p_img71.paragraph_format.space_after = Pt(2)
    r_img71 = p_img71.add_run()
    img71_path = "extracted_docx_imgs/img_9.png"
    if os.path.exists(img71_path):
        r_img71.add_picture(img71_path, width=Inches(4.6))
    add_fig_caption(doc, "Fig. 7.1 Fog node laptop hosting the Windows Mobile Hotspot", space_before=2, space_after=6)
    
    add_section_heading(doc, "7.2 Working", space_before=4, space_after=4)
    add_p(doc, "The end-to-end operation of VisionCare follows a sequential, multi-stage screening workflow:", space_after=4)
    
    add_bullet(doc, "1. Infrastructure Initialization:", "The PostgreSQL database service is verified, and the FastAPI backend service is started with Uvicorn on port 8000, pre-loading the PyTorch ViT model weights into memory.")
    
    add_bullet(doc, "2. Clinician Web Authentication:", "The healthcare worker navigates to the React web portal (http://localhost:5173), enters authorized clinician credentials, and receives a cryptographically signed JWT bearer token.")
    
    add_bullet(doc, "3. Patient Selection and Upload:", "The healthcare worker searches for an existing patient or registers a new patient profile, selects an authentic retinal fundus photograph, and initiates the screening request.")
    
    doc.add_page_break()
    
    # ==================== PAGE 32 (Doc Page 32) ====================
    add_bullet(doc, "4. Automated Biometric Verification:", "The backend validates image integrity, confirms RGB color distribution and vascular chromatic ratios, and rejects corrupt or non-retinal imagery.")
    
    add_bullet(doc, "5. Standardized Image Preprocessing:", "The image is cropped to remove black margins, resized to 224 × 224 pixels, enhanced via CLAHE on the luminance channel, masked with a circular aperture, and normalized.")
    
    add_bullet(doc, "6. Vision Transformer Classification:", "The normalized tensor is evaluated by the ViT Base Patch16 224 model, generating softmax confidence scores across all five diagnostic classes.")
    
    add_bullet(doc, "7. Relational Persistence & PDF Synthesis:", "Scan metadata and prediction scores are persisted in PostgreSQL, and ReportLab compiles a structured PDF screening report embedding the fundus scan, results, and clinical disclaimers.")
    
    add_bullet(doc, "8. Patient Mobile Access & Triage:", "The patient logs into the Flutter mobile application on their smartphone, views their screening status, and downloads the PDF report for clinical consultation.")
    
    add_section_heading(doc, "7.3 Screenshots", space_before=6, space_after=4)
    add_p(doc, "The following figures illustrate the running user interfaces across the web and mobile applications.", space_after=4)
    
    # Fig 7.2
    p_img72 = doc.add_paragraph()
    p_img72.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img72.paragraph_format.space_before = Pt(2)
    p_img72.paragraph_format.space_after = Pt(2)
    r_img72 = p_img72.add_run()
    img72_path = "extracted_docx_imgs/img_10.png"
    if os.path.exists(img72_path):
        r_img72.add_picture(img72_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 7.2 QR code for Edge Client onboarding", space_before=2, space_after=6)
    
    doc.add_page_break()
    
    # ==================== PAGE 33 (Doc Page 33) ====================
    # Fig 7.3
    p_img73 = doc.add_paragraph()
    p_img73.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img73.paragraph_format.space_before = Pt(4)
    p_img73.paragraph_format.space_after = Pt(4)
    r_img73 = p_img73.add_run()
    img73_path = "extracted_docx_imgs/img_11.png"
    if os.path.exists(img73_path):
        r_img73.add_picture(img73_path, width=Inches(5.4))
    add_fig_caption(doc, "Fig 7.3 Edge Client interface on a smartphone", space_before=4, space_after=8)
    
    doc.add_page_break()
    
    # ==================== PAGE 34 (Doc Page 34) ====================
    # Fig 7.4
    p_img74 = doc.add_paragraph()
    p_img74.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img74.paragraph_format.space_before = Pt(2)
    p_img74.paragraph_format.space_after = Pt(2)
    r_img74 = p_img74.add_run()
    img74_path = "extracted_docx_imgs/img_12.png"
    if os.path.exists(img74_path):
        r_img74.add_picture(img74_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 7.4 Fog node dashboard with resource metrics", space_before=2, space_after=6)
    
    # Fig 7.5
    p_img75 = doc.add_paragraph()
    p_img75.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img75.paragraph_format.space_before = Pt(2)
    p_img75.paragraph_format.space_after = Pt(2)
    r_img75 = p_img75.add_run()
    img75_path = "extracted_docx_imgs/img_13.png"
    if os.path.exists(img75_path):
        r_img75.add_picture(img75_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 7.5 Connected devices discovered through ARP", space_before=2, space_after=6)
    
    doc.add_page_break()
    
    # ==================== PAGE 35 (Doc Page 35) ====================
    # Fig 7.6
    p_img76 = doc.add_paragraph()
    p_img76.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img76.paragraph_format.space_before = Pt(2)
    p_img76.paragraph_format.space_after = Pt(2)
    r_img76 = p_img76.add_run()
    img76_path = "report_images/fig_7_6_preprocessing.png"
    if os.path.exists(img76_path):
        r_img76.add_picture(img76_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 7.6 Cache hit and miss events on the Fog dashboard", space_before=2, space_after=6)
    
    # Fig 7.7
    p_img77 = doc.add_paragraph()
    p_img77.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img77.paragraph_format.space_before = Pt(2)
    p_img77.paragraph_format.space_after = Pt(2)
    r_img77 = p_img77.add_run()
    img77_path = "extracted_docx_imgs/img_14.png"
    if os.path.exists(img77_path):
        r_img77.add_picture(img77_path, width=Inches(4.2))
    add_fig_caption(doc, "Fig 7.7 Main Dashboard showing Cloud and latency graph", space_before=2, space_after=6)
    
    doc.add_page_break()
    
    # ==================== PAGE 36 (Doc Page 36) ====================
    # Fig 7.8
    p_img78 = doc.add_paragraph()
    p_img78.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img78.paragraph_format.space_before = Pt(4)
    p_img78.paragraph_format.space_after = Pt(4)
    r_img78 = p_img78.add_run()
    img78_path = "extracted_docx_imgs/img_15.png"
    if os.path.exists(img78_path):
        r_img78.add_picture(img78_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 7.8 Main Dashboard showing Fog nodes", space_before=4, space_after=8)
    
    doc.add_page_break()

print("Chapter 7 builder defined successfully")
