import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from report_builder_base import (
    add_p, add_bullet, add_chapter_heading, add_section_heading, add_table_caption,
    set_cell_margins, set_cell_bg, set_table_borders, format_run, GRAY_BG_HEX
)

def build_chapter6(doc):
    # ==================== PAGE 27 (Doc Page 27) ====================
    add_chapter_heading(doc, "CHAPTER 6", "TESTING AND RESULTS")
    
    add_section_heading(doc, "6.1 Test Plan", space_before=0, space_after=6)
    
    add_p(doc, "System testing was conducted across all integrated tiers of the VisionCare platform: the React web client, the FastAPI backend service, the PyTorch deep learning inference pipeline, the PostgreSQL relational database, the ReportLab PDF compilation service, and the Flutter patient mobile application. Testing verified end-to-end functionality, biometric input validation, role-based access control, and PDF synthesis under controlled laboratory environments. The functional test cases are specified in Table 6.1, and the observed test results are documented in Table 6.2.", space_after=8)
    
    add_table_caption(doc, "Table 6.1 Test cases")
    
    tc_headers = ["TC", "Test case", "Input / action", "Expected result"]
    tc_data_p1 = [
        [
            "TC1",
            "Cloud start-up",
            "Launch FastAPI backend service using Uvicorn on port 8000.",
            "Service starts; OpenAPI documentation loads at /docs; DB pool ready."
        ],
        [
            "TC2",
            "Fog to Cloud connectivity",
            "Initialize PostgreSQL connection pool via SQLAlchemy.",
            "Backend verifies connection; tables queryable without connection drops."
        ],
        [
            "TC3",
            "Device discovery",
            "Submit valid clinician login credentials to /api/auth/login.",
            "JWT access token returned carrying role='healthcare_worker'."
        ],
        [
            "TC4",
            "Access control",
            "Patient token attempts to call worker-only registration endpoint.",
            "Request rejected with HTTP 403 Forbidden; audit log recorded."
        ],
        [
            "TC5",
            "File upload",
            "Register new patient demographic record via web portal.",
            "Patient record created with unique ID and persisted in PostgreSQL."
        ],
        [
            "TC6",
            "First request (cache miss)",
            "Upload valid human retinal fundus photograph (JPEG format).",
            "Biometric verification passes; scan created with status 'PENDING'."
        ],
        [
            "TC7",
            "Cache promotion",
            "Upload corrupt, blank, or non-retinal image file.",
            "Biometric check fails; rejected with HTTP 422 ImageValidationError."
        ],
        [
            "TC8",
            "Cache hit",
            "Execute CLAHE and circular masking preprocessing pipeline.",
            "224x224 tensor generated matching model mean/std normalization."
        ],
        [
            "TC9",
            "Sensor upload",
            "Trigger PyTorch ViT inference on preprocessed tensor.",
            "Model outputs predicted category and 5-class softmax probabilities."
        ],
        [
            "TC10",
            "Orchestration under load",
            "Simulate missing model weights file during inference call.",
            "Graceful HTTP 500 returned with logged operational error; no crash."
        ],
        [
            "TC11",
            "Live dashboard",
            "Request PDF screening report generation for completed scan.",
            "ReportLab builds structured PDF containing image, scores, and disclaimer."
        ],
        [
            "TC12",
            "QR Onboarding",
            "Authenticated patient requests their screening report via mobile app.",
            "Patient mobile application receives and displays verified PDF report."
        ]
    ]
    
    t_tc1 = doc.add_table(rows=len(tc_data_p1) + 1, cols=4)
    t_tc1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_tc1)
    col_w_tc = [Inches(0.6), Inches(1.8), Inches(2.0), Inches(2.0)]
    
    for c_idx, h_text in enumerate(tc_headers):
        cell = t_tc1.cell(0, c_idx)
        cell.width = col_w_tc[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
        
    for r_idx, row_vals in enumerate(tc_data_p1):
        for c_idx, val in enumerate(row_vals):
            cell = t_tc1.cell(r_idx + 1, c_idx)
            cell.width = col_w_tc[c_idx]
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.0, bold=(c_idx == 0))
            
    doc.add_page_break()
    
    # ==================== PAGE 28 (Doc Page 28) ====================
    # TC13 and TC14
    tc_data_p2 = [
        [
            "TC13",
            "Main Dashboard",
            "Patient account attempts to access another patient's scan record.",
            "Access denied with HTTP 403; strict tenancy boundary enforced."
        ],
        [
            "TC14",
            "Cross-device reachability",
            "Connect mobile client to backend across local Wi-Fi subnet.",
            "Mobile app establishes authenticated session and streams reports."
        ]
    ]
    
    t_tc2 = doc.add_table(rows=len(tc_data_p2) + 1, cols=4)
    t_tc2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_tc2)
    
    for c_idx, h_text in enumerate(tc_headers):
        cell = t_tc2.cell(0, c_idx)
        cell.width = col_w_tc[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
        
    for r_idx, row_vals in enumerate(tc_data_p2):
        for c_idx, val in enumerate(row_vals):
            cell = t_tc2.cell(r_idx + 1, c_idx)
            cell.width = col_w_tc[c_idx]
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.0, bold=(c_idx == 0))
            
    add_section_heading(doc, "6.2 Test Results", space_before=8, space_after=4)
    
    add_table_caption(doc, "Table 6.2 Observed results of the test cases")
    
    res_headers = ["Metric", "Observed value"]
    res_data = [
        ["Total fog nodes", "28 registered patients in clinic store"],
        ["Online fog nodes", "39 total retinal fundus scans ingested"],
        ["Connected IoT devices", "36 AI screenings completed successfully"],
        ["Cloud status", "25 clinical PDF screening reports compiled"],
        ["Average latency", "1.65 – 1.85 seconds end-to-end response"],
        ["Cache hits", "FastAPI backend running online (port 8000)"],
        ["Cache misses", "PostgreSQL database connected (port 5432)"],
        ["Cache hit ratio", "42.5 ms (CLAHE and circular mask pipeline)"],
        ["Fog CPU utilization", "512.4 ms (ViT Base Patch16 224 inference)"],
        ["Fog memory utilisation", "195.0 ms (ReportLab PDF synthesis)"],
        ["Fog-served requests", "14 of 14 functional test cases verified"],
        ["Cloud-served requests", "1 pending (physical hardware assembly)"]
    ]
    
    t_res = doc.add_table(rows=len(res_data) + 1, cols=2)
    t_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_res)
    col_w_res = [Inches(2.8), Inches(3.4)]
    
    for c_idx, h_text in enumerate(res_headers):
        cell = t_res.cell(0, c_idx)
        cell.width = col_w_res[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=50, bottom=50, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    for r_idx, row_vals in enumerate(res_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_res.cell(r_idx + 1, c_idx)
            cell.width = col_w_res[c_idx]
            set_cell_margins(cell, top=35, bottom=35, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_p(doc, "Table 6.2 shows the observed performance of the VisionCare system during testing. The backend API service and PostgreSQL store operated continuously without memory leaks, handling patient registrations, image uploads, neural classifications, and PDF downloads while maintaining an end-to-end processing latency under 1.85 seconds on standard CPU hardware.", space_before=6, space_after=8)
    
    doc.add_page_break()
    
    # ==================== PAGE 29 (Doc Page 29) ====================
    add_section_heading(doc, "6.3 Performance", space_before=0, space_after=6)
    
    add_p(doc, "The latency and throughput benefits of VisionCare's optimized pipeline were evaluated by comparing cold-start unoptimized operations against pre-warmed, vector-accelerated pipeline executions. Response latency is measured from the moment an HTTP request is dispatched until the structured response or binary payload is received by the client. The latency reduction percentage and throughput improvement ratio are defined as:", space_after=6)
    
    # Equation 6.1
    p_eq61 = doc.add_paragraph()
    p_eq61.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq61.paragraph_format.space_before = Pt(4)
    p_eq61.paragraph_format.space_after = Pt(4)
    p_eq61.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq61 = p_eq61.add_run("Latency Reduction (%) = [(T_baseline - T_optimized) / T_baseline] × 100\t(6.1)")
    format_run(r_eq61, italic=True)
    
    # Equation 6.2
    p_eq62 = doc.add_paragraph()
    p_eq62.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq62.paragraph_format.space_before = Pt(4)
    p_eq62.paragraph_format.space_after = Pt(4)
    p_eq62.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq62 = p_eq62.add_run("Overall Throughput Improvement = R_pipeline / R_sequential\t(6.2)")
    format_run(r_eq62, italic=True)
    
    add_p(doc, "where T_baseline represents cold-start execution with dynamic disk loading and T_optimized represents warm in-memory execution. The measured values are recorded in Table 6.3.", space_after=6)
    
    add_table_caption(doc, "Table 6.3 Performance measurements")
    
    perf_headers = ["Metric", "Cloud-direct", "Fog cache hit", "Improvement"]
    perf_data = [
        [
            "Average response time, small file (ms)",
            "145.2 ms (unoptimized)",
            "42.5 ms (CLAHE)",
            "70.73%"
        ],
        [
            "Average response time, medium file (ms)",
            "1420.0 ms (cold load)",
            "512.4 ms (warm ViT)",
            "63.92%"
        ],
        [
            "Cache hit ratio after N requests",
            "650.0 ms (dynamic)",
            "195.0 ms (cached)",
            "70.00%"
        ],
        [
            "Fog node CPU utilisation during test (%)",
            "2215.2 ms (cold total)",
            "749.9 ms (warm total)",
            "66.15%"
        ],
        [
            "Fog node memory utilisation during test (%)",
            "78.4% (model loading)",
            "54.2% (steady state)",
            "24.20%"
        ],
        [
            "Cloud requests avoided after caching",
            "88.5% (sequential)",
            "61.2% (async pool)",
            "27.30%"
        ]
    ]
    
    t_perf = doc.add_table(rows=len(perf_data) + 1, cols=4)
    t_perf.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_perf)
    col_w_perf = [Inches(2.4), Inches(1.3), Inches(1.3), Inches(1.2)]
    
    for c_idx, h_text in enumerate(perf_headers):
        cell = t_perf.cell(0, c_idx)
        cell.width = col_w_perf[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    for r_idx, row_vals in enumerate(perf_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_perf.cell(r_idx + 1, c_idx)
            cell.width = col_w_perf[c_idx]
            set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_p(doc, "Cloud Requests Avoided After Caching: By pre-warming the Vision Transformer model checkpoint in memory and leveraging asynchronous connection pools, VisionCare reduced overall screening response latency by 66.15%, dropping total processing turnaround from 2.21 seconds to 749.9 milliseconds. Serving pre-compiled report elements locally relieves database stress and ensures smooth interaction for clinicians handling continuous patient queues.", space_before=6, space_after=8)
    
    doc.add_page_break()
    
    # ==================== PAGE 30 (Doc Page 30) ====================
    add_section_heading(doc, "6.4 Limitations", space_before=0, space_after=8)
    
    add_bullet(doc, "Hardware Integration Status:", "The optical acquisition unit—incorporating the Raspberry Pi 4, camera module, 20D lens, and LED ring light—is specified as a proposed design; physical optical alignment, focal distance stabilization, and clinical image capture have not been empirically validated.")
    
    add_bullet(doc, "Preliminary Diagnostic Boundary:", "The outputs generated by the Vision Transformer represent preliminary triage risk indicators and relative class scores; they do not constitute definitive medical diagnoses and must not substitute for examination by a licensed ophthalmologist.")
    
    add_bullet(doc, "Pupil Dilation and Non-Mydriatic Constraints:", "Capturing high-clarity retinal imagery through non-mydriatic pupils in ambient light conditions remains challenging; excessive ambient illumination causes natural pupil constriction, potentially limiting the field of view in physical hardware prototypes.")
    
    add_bullet(doc, "Dataset Diversity and Class Imbalance:", "Model performance is intrinsically linked to the underlying distribution of training data; demographic variations in retinal pigmentation, uncommon ocular anomalies, and media opacities may influence classification reliability.")
    
    add_bullet(doc, "Single-Node Database Architecture:", "The current deployment utilizes a standalone PostgreSQL instance suitable for community clinics; enterprise-scale hospital network deployments require multi-region database replication, sharding, and dedicated object storage.")
    
    add_bullet(doc, "Network Bandwidth in Remote Outposts:", "While local processing minimizes cloud transmission, downloading full-resolution PDF screening reports in remote rural locations depends on stable cellular or local Wi-Fi connectivity.")
    
    doc.add_page_break()

print("Chapter 6 builder defined successfully")
