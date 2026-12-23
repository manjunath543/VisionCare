import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from report_builder_base import (
    add_p, add_bullet, add_chapter_heading, add_section_heading, add_subsection_heading,
    add_fig_caption, add_table_caption, add_algorithm_box,
    set_cell_margins, set_cell_bg, set_table_borders, format_run, GRAY_BG_HEX
)

def build_chapter5(doc):
    # ==================== PAGE 17 (Doc Page 17) ====================
    add_chapter_heading(doc, "CHAPTER 5", "DESIGN AND IMPLEMENTATION")
    
    add_section_heading(doc, "5.1 Architecture", space_before=0, space_after=6)
    
    add_p(doc, "VisionCare is designed as an integrated, multi-tiered digital healthcare architecture rather than an isolated artificial intelligence classifier. The system coordinates optical acquisition, computer vision standardization, transformer-based neural inference, relational persistence, and role-based mobile report delivery. Fig 5.1 depicts the high-level three-tier architecture of VisionCare.", space_after=8)
    
    # Fig 5.1
    p_img51 = doc.add_paragraph()
    p_img51.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img51.paragraph_format.space_before = Pt(4)
    p_img51.paragraph_format.space_after = Pt(4)
    r_img51 = p_img51.add_run()
    img51_path = "extracted_docx_imgs/img_2.png"
    if os.path.exists(img51_path):
        r_img51.add_picture(img51_path, width=Inches(5.6))
    add_fig_caption(doc, "Fig 5.1 Three-tier architecture of VisionCare", space_before=4, space_after=8)
    
    add_p(doc, "Tier 1 – Image Acquisition Tier (Proposed): Consists of the proposed non-contact optical hardware unit coupling a Raspberry Pi 4 Model B controller, camera sensor, 20D double aspheric condensing lens, and polarized LED ring illumination. It is designed to capture non-mydriatic fundus photographs and transfer digital image files to the processing tier via local network or USB connection.", space_after=6)
    
    add_p(doc, "Tier 2 – Processing and Backend Tier: The core computational engine running Python, FastAPI, and Uvicorn. It incorporates the biometric validation filter, OpenCV CLAHE and masking preprocessing pipeline, PyTorch Vision Transformer (ViT Base Patch16 224) inference service, PostgreSQL relational database, and ReportLab PDF compilation engine.", space_after=6)
    
    add_p(doc, "Tier 3 – Application and Presentation Tier: Provides dedicated user interfaces for clinical operators and patients. The healthcare worker interacts through a responsive React and Vite web portal to register patients, upload scans, and monitor clinic metrics. Patients interact through a secure cross-platform Flutter mobile application to view screening results and download PDF reports.", space_after=8)
    
    doc.add_page_break()
    
    # ==================== PAGE 18 (Doc Page 18) ====================
    # Fig 5.2
    p_img52 = doc.add_paragraph()
    p_img52.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img52.paragraph_format.space_before = Pt(2)
    p_img52.paragraph_format.space_after = Pt(2)
    r_img52 = p_img52.add_run()
    img52_path = "extracted_docx_imgs/img_3.png"
    if os.path.exists(img52_path):
        r_img52.add_picture(img52_path, width=Inches(2.8)) # Vertical sequence diagram
    add_fig_caption(doc, "Fig 5.2 Deployment topology and end-to-end data flow sequence between\nhealthcare web client, backend API, AI service and mobile app", space_before=2, space_after=6)
    
    add_p(doc, "The interaction pattern across the system relies on standard RESTful HTTP protocols and structured JSON data envelopes. Table 5.1 details the communication channels and protocols connecting each subsystem.", space_after=6)
    
    add_table_caption(doc, "Table 5.1 Communication channels")
    
    comm_headers = ["From", "To", "Protocol", "Purpose"]
    comm_data = [
        [
            "Healthcare Web (React / Vite)",
            "Backend API",
            "HTTP / REST (Axios)",
            "User login, patient registration, fundus image upload, initiate AI screening."
        ],
        [
            "Patient Mobile App (Flutter)",
            "Backend API",
            "HTTP / REST (Dio)",
            "Patient authentication, retrieve personal screening history, download PDF reports."
        ],
        [
            "Backend API (FastAPI)",
            "PostgreSQL Database",
            "TCP / SQLAlchemy (Psycopg2)",
            "Persist and query user accounts, patient records, scan metadata, and AI predictions."
        ],
        [
            "Backend API (FastAPI)",
            "PyTorch ViT Engine",
            "In-Process Memory Call",
            "Transfer preprocessed 224x224 tensor; retrieve 5-class softmax confidence scores."
        ],
        [
            "Backend API (FastAPI)",
            "ReportLab Engine",
            "In-Process Method Call",
            "Compile scan metadata, retinal thumbnail, AI prediction vector, and disclaimer into PDF."
        ],
        [
            "Proposed Raspberry Pi",
            "Backend Ingestion API",
            "HTTP / Multipart-Form (Wi-Fi/LAN)",
            "Transfer captured fundus photograph to backend upload endpoint (Proposed)."
        ]
    ]
    
    t_comm = doc.add_table(rows=len(comm_data) + 1, cols=4)
    t_comm.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_comm)
    col_w_comm = [Inches(1.5), Inches(1.3), Inches(1.4), Inches(2.0)]
    
    for c_idx, h_text in enumerate(comm_headers):
        cell = t_comm.cell(0, c_idx)
        cell.width = col_w_comm[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    for r_idx, row_vals in enumerate(comm_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_comm.cell(r_idx + 1, c_idx)
            cell.width = col_w_comm[c_idx]
            set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_section_heading(doc, "5.2 Module Design", space_before=8, space_after=4)
    add_p(doc, "The system is decomposed into autonomous, modular services with well-defined operational boundaries.", space_after=4)
    
    doc.add_page_break()
    
    # ==================== PAGE 19 (Doc Page 19) ====================
    # Fig 5.3
    p_img53 = doc.add_paragraph()
    p_img53.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img53.paragraph_format.space_before = Pt(2)
    p_img53.paragraph_format.space_after = Pt(2)
    r_img53 = p_img53.add_run()
    img53_path = "extracted_docx_imgs/img_1.png"
    if os.path.exists(img53_path):
        r_img53.add_picture(img53_path, width=Inches(5.4))
    add_fig_caption(doc, "Fig 5.3 Internal components of a Fog node Table 5.2 Summary of modules", space_before=2, space_after=4)
    
    add_table_caption(doc, "Table 5.2 Summary of modules")
    
    mod_headers = ["Module", "Located in", "Responsibility"]
    mod_data = [
        [
            "Healthcare Web UI",
            "Browser (React / Vite)",
            "Responsive SPA for patient selection, image upload, real-time result viewing, and clinic dashboard metrics."
        ],
        [
            "Patient Mobile App",
            "Mobile (Flutter / Android)",
            "Cross-platform client allowing authenticated patients to inspect scan status and download screening PDFs."
        ],
        [
            "Authentication & RBAC",
            "Backend (FastAPI / PyJWT)",
            "Issues and verifies cryptographically signed JWTs; enforces role-based tenancy across workers and patients."
        ],
        [
            "REST API Gateway",
            "Backend (FastAPI routers)",
            "Defines endpoints (/api/auth, /api/patients, /api/scans, /api/reports) with Pydantic request validation."
        ],
        [
            "Biometric Validation",
            "Backend (app/services/ai)",
            "Inspects RGB color channels, luminance, and variance to ensure uploaded file is an authentic retinal scan."
        ],
        [
            "Image Preprocessing",
            "Backend (OpenCV / cv2)",
            "Crops dark borders, resizes to 224x224, applies CLAHE contrast equalization, circular mask, and normalization."
        ],
        [
            "Vision Transformer AI",
            "Backend (PyTorch / timm)",
            "Executes ViT Base Patch16 224 architecture with disease MLP head (768->512->256->5) for multi-class classification."
        ],
        [
            "PDF Report Engine",
            "Backend (ReportLab)",
            "Compiles scan metadata, fundus thumbnail, 5-class softmax probabilities, and disclaimer into a formatted PDF."
        ],
        [
            "Database Service",
            "Backend (PostgreSQL)",
            "Provides relational schema persistence for users, patients, scans, analysis results, and report references."
        ],
        [
            "File Storage Service",
            "Backend (uploads directory)",
            "Safely stores uploaded raw fundus images, preprocessed tensors, and synthesized PDF reports with sanitized paths."
        ],
        [
            "Notification Service",
            "Backend (Firebase / FCM)",
            "Transmits automated push notifications to mobile devices when screening reports are generated and ready."
        ],
        [
            "Configuration Module",
            "Backend (config.py / .env)",
            "Centralizes database connection strings, JWT secret keys, model paths, and preprocessing hyperparameters."
        ]
    ]
    
    t_mod = doc.add_table(rows=len(mod_data) + 1, cols=3)
    t_mod.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_mod)
    col_w_mod = [Inches(1.8), Inches(1.8), Inches(2.6)]
    
    for c_idx, h_text in enumerate(mod_headers):
        cell = t_mod.cell(0, c_idx)
        cell.width = col_w_mod[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    for r_idx, row_vals in enumerate(mod_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_mod.cell(r_idx + 1, c_idx)
            cell.width = col_w_mod[c_idx]
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    doc.add_page_break()
    
    # ==================== PAGE 20 (Doc Page 20) ====================
    add_subsection_heading(doc, "5.2.1 Edge Client", space_before=0, space_after=4)
    add_p(doc, "The Healthcare Worker Web Portal is engineered as a responsive single-page application using React 18 and Vite. To initiate a screening, the worker searches for or registers a patient, selects an authentic retinal photograph from local storage, and submits it to the backend ingestion endpoint using Axios. The portal renders live preview thumbnails, monitors upload progress, displays the 5-class predicted probability breakdown upon inference completion, and offers one-click preview and download of the compiled PDF report.", space_after=8)
    
    add_subsection_heading(doc, "5.2.2 Fog Node", space_before=4, space_after=4)
    add_p(doc, "The Backend API Service represents the primary coordination node of VisionCare. Built with FastAPI and executed using Uvicorn, the service exposes structured RESTful endpoints under /api. Incoming HTTP requests pass through security dependency injectors that validate bearer JWT tokens, authenticate user identities, and enforce role-based access control. The service coordinates biometric verification, passes validated images to the AI inference service, writes transaction records to PostgreSQL, and calls the report generator.", space_after=8)
    
    add_subsection_heading(doc, "5.2.3 Cloud Service", space_before=4, space_after=4)
    add_p(doc, "The Deep Learning Inference and Report Generation Service encapsulates model evaluation and document synthesis. Implemented as an in-process service module, it maintains the pre-warmed PyTorch Vision Transformer (ViT Base Patch16 224) checkpoint in memory to eliminate cold-start loading overhead. When an image tensor is received, the module evaluates the forward pass, applies softmax activation, returns confidence vectors, and triggers the ReportLab canvas builder.", space_after=8)
    
    add_subsection_heading(doc, "5.2.4 Main Dashboard", space_before=4, space_after=4)
    add_p(doc, "The Patient Mobile Application provides an accessible, patient-centric window into the screening system. Built with Flutter and compiled for Android, the application allows patients to log in using their credentials, view their demographic profile, inspect historical retinal scans, observe condition risk levels, and download full PDF screening reports directly to local device storage.", space_after=8)
    
    add_section_heading(doc, "5.3 Database Design", space_before=6, space_after=4)
    add_p(doc, "PostgreSQL is employed for all persistent structured data management due to its proven reliability, strict ACID transactional compliance, foreign key constraint enforcement, and robust relational querying. The database stores user authentication records, patient demographics, scan metadata, multi-class prediction probabilities, and generated report links. Fig 5.4 depicts the logical entity-relationship schema, and Table 5.3 describes the relational tables.", space_after=6)
    
    add_p(doc, "The database design ensures strict relational integrity across patient lifecycles. One user account is associated with a patient profile, each patient record links to multiple screening scans, and each scan record maintains a 1:1 foreign key relationship with an analysis result record and a generated PDF report record. This guarantees complete auditability from physical image upload to medical report generation.", space_after=8)
    
    doc.add_page_break()
    
    # ==================== PAGE 21 (Doc Page 21) ====================
    # Fig 5.4
    p_img54 = doc.add_paragraph()
    p_img54.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img54.paragraph_format.space_before = Pt(2)
    p_img54.paragraph_format.space_after = Pt(2)
    r_img54 = p_img54.add_run()
    img54_path = "extracted_docx_imgs/img_4.png"
    if os.path.exists(img54_path):
        r_img54.add_picture(img54_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 5.4 Logical database schema of the Cloud and Fog databases Table 5.3 Description\nof database tables", space_before=2, space_after=4)
    
    add_table_caption(doc, "Table 5.3 Description of database tables")
    
    db_headers = ["Table", "Database", "Description"]
    db_data = [
        [
            "users",
            "visioncare_db (PostgreSQL)",
            "User credentials: id (PK), email/username, password_hash (bcrypt), role (admin, healthcare_worker, patient), created_at."
        ],
        [
            "patients",
            "visioncare_db (PostgreSQL)",
            "Patient profiles: id (PK), user_id (FK), full_name, age, gender, contact_phone, medical_history, assigned_worker."
        ],
        [
            "scans",
            "visioncare_db (PostgreSQL)",
            "Retinal scan records: id (PK), patient_id (FK), raw_image_path, preprocessed_image_path, eye_side (OD/OS), status, uploaded_at."
        ],
        [
            "analysis_results",
            "visioncare_db (PostgreSQL)",
            "AI predictions: id (PK), scan_id (FK), predicted_class (0-4), confidence_score, probabilities (JSON: 5 classes), inference_time."
        ]
    ]
    
    t_db = doc.add_table(rows=len(db_data) + 1, cols=3)
    t_db.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_db)
    col_w_db = [Inches(1.8), Inches(1.8), Inches(2.6)]
    
    for c_idx, h_text in enumerate(db_headers):
        cell = t_db.cell(0, c_idx)
        cell.width = col_w_db[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    for r_idx, row_vals in enumerate(db_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_db.cell(r_idx + 1, c_idx)
            cell.width = col_w_db[c_idx]
            set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_section_heading(doc, "5.4 Algorithms", space_before=8, space_after=4)
    add_p(doc, "The following sections formalize the algorithmic principles and mathematical models governing VisionCare.", space_after=4)
    
    add_subsection_heading(doc, "5.4.1 Popularity-Based Caching", space_before=4, space_after=4)
    add_p(doc, "Retinal photographs acquired in field environments exhibit varying illumination, black background borders, and subtle vascular lesions. VisionCare employs an automated preprocessing algorithm that crops non-informative black margins, scales image geometry to 224 × 224 pixels, enhances local micro-vascular contrast using CLAHE, applies a circular mask to eliminate border glare, and normalizes pixel intensities using pre-computed channel statistics. The standardized mathematical transformation is expressed as:", space_after=4)
    
    # Equation 5.1
    p_eq1 = doc.add_paragraph()
    p_eq1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq1.paragraph_format.space_before = Pt(4)
    p_eq1.paragraph_format.space_after = Pt(4)
    p_eq1.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq1 = p_eq1.add_run("I_norm(x, y) = [(I_CLAHE(x, y) - μ) / σ] · M_circ(x, y)\t(5.1)")
    format_run(r_eq1, italic=True)
    
    add_p(doc, "Fig 5.5 shows the complete request flow, and the pseudocode of the algorithm follows.", space_after=4)
    
    doc.add_page_break()
    
    # ==================== PAGE 22 (Doc Page 22) ====================
    # Fig 5.5
    p_img55 = doc.add_paragraph()
    p_img55.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img55.paragraph_format.space_before = Pt(2)
    p_img55.paragraph_format.space_after = Pt(2)
    r_img55 = p_img55.add_run()
    img55_path = "extracted_docx_imgs/img_5.png"
    if os.path.exists(img55_path):
        r_img55.add_picture(img55_path, width=Inches(3.8))
    add_fig_caption(doc, "Fig 5.5 Flowchart of the popularity-based caching algorithm", space_before=2, space_after=6)
    
    alg1_lines = [
        "Algorithm 1: PreprocessRetinalImage(image_bgr, target_size=(224, 224))",
        "1.  is_valid, reason <- VerifyRetinalBiometrics(image_bgr)",
        "2.  if not is_valid then raise ImageValidationError(reason)",
        "3.  image_rgb <- ConvertColor(image_bgr, BGR2RGB)",
        "4.  gray <- ConvertColor(image_rgb, RGB2GRAY)",
        "5.  mask <- gray > 7; [r0, r1, c0, c1] <- GetBoundingBox(mask)",
        "6.  cropped <- image_rgb[r0:r1+1, c0:c1+1]                       // crop dark borders",
        "7.  resized <- Resize(cropped, target_size, interpolation=AREA)",
        "8.  lab <- ConvertColor(resized, RGB2LAB)",
        "9.  clahe <- CreateCLAHE(clipLimit=2.0, tileGridSize=(8, 8))",
        "10. lab[:, :, 0] <- clahe.apply(lab[:, :, 0])                   // enhance L channel",
        "11. enhanced <- ConvertColor(lab, LAB2RGB)",
        "12. circular_mask <- CreateCircularMask(radius=0.48 * min(h, w))",
        "13. masked <- BitwiseAnd(enhanced, mask=circular_mask)",
        "14. tensor <- Normalize(masked, mean=[0.43, 0.28, 0.16], std=[0.29, 0.21, 0.15])",
        "15. return tensor.unsqueeze(0)                                   // add batch dim"
    ]
    add_algorithm_box(doc, alg1_lines)
    
    add_subsection_heading(doc, "5.4.2 Resource-Based Orchestration", space_before=8, space_after=4)
    add_p(doc, "VisionCare employs a Vision Transformer (ViT Base Patch16 224) deep learning architecture. The input fundus tensor is divided into a grid of 14 × 14 non-overlapping patches (each 16 × 16 pixels), flattened, and projected into a 768-dimensional embedding space. A learnable classification token [CLS] and 1D position embeddings are prepended. The sequence traverses 12 multi-head self-attention transformer encoder blocks. The extracted [CLS] representation is passed through a multi-stage classification head (768 -> 512 -> 256 -> 5) to generate logit scores z_i across five classes. The predicted class probability is computed via the softmax function:", space_after=4)
    
    # Equation 5.2
    p_eq2 = doc.add_paragraph()
    p_eq2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq2.paragraph_format.space_before = Pt(4)
    p_eq2.paragraph_format.space_after = Pt(4)
    p_eq2.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq2 = p_eq2.add_run("P(c_i | x) = exp(z_i / τ) / [ Σ_{j=1}^{K} exp(z_j / τ) ],   K = 5\t(5.2)")
    format_run(r_eq2, italic=True)
    
    add_p(doc, "The class exhibiting the highest probability is selected as the primary triage recommendation, while all five confidence scores are recorded in PostgreSQL and rendered on patient reports.", space_after=4)
    
    doc.add_page_break()
    
    # ==================== PAGE 23 (Doc Page 23) ====================
    alg2_lines = [
        "Algorithm 2: ViT_Retinal_Inference(image_tensor, model_weights)",
        "1.  model <- LoadRetinaSenseViT(weights=model_weights, num_classes=5)",
        "2.  model.eval()",
        "3.  with torch.no_grad():",
        "4.      logits <- model(image_tensor)                            // forward pass",
        "5.      probabilities <- torch.softmax(logits, dim=1)[0]",
        "6.      predicted_class_idx <- torch.argmax(probabilities).item()",
        "7.      confidence_score <- probabilities[predicted_class_idx].item()",
        "8.  result_dict <- MapToClassLabels(predicted_class_idx, probabilities)",
        "9.  return predicted_class_idx, confidence_score, result_dict"
    ]
    add_algorithm_box(doc, alg2_lines)
    
    # Fig 5.6
    p_img56 = doc.add_paragraph()
    p_img56.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img56.paragraph_format.space_before = Pt(4)
    p_img56.paragraph_format.space_after = Pt(2)
    r_img56 = p_img56.add_run()
    img56_path = "extracted_docx_imgs/img_6.png"
    if os.path.exists(img56_path):
        r_img56.add_picture(img56_path, width=Inches(3.2))
    add_fig_caption(doc, "Fig 5.6 Flowchart of resource-based orchestration", space_before=2, space_after=6)
    
    add_subsection_heading(doc, "5.4.3 Subnet-Based Access Control and Device Discovery", space_before=6, space_after=4)
    add_p(doc, "To ensure patient confidentiality and prevent unauthorized inspection of sensitive biometric medical data, VisionCare implements cryptographic role-based access control (RBAC). Upon successful login, the server issues a digitally signed JWT containing the user ID, role, and expiration timestamp. When a request targets a patient-linked endpoint (/api/reports/{scan_id}), the middleware verifies the signature and validates data tenancy according to the rule:", space_after=4)
    
    # Equation 5.3
    p_eq3 = doc.add_paragraph()
    p_eq3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq3.paragraph_format.space_before = Pt(4)
    p_eq3.paragraph_format.space_after = Pt(4)
    p_eq3.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq3 = p_eq3.add_run("allow(u, r) = 1 if [role(u) = 'worker'] ∨ [role(u) = 'patient' ∧ id(u) = patient_id(r)] else 0\t(5.3)")
    format_run(r_eq3, italic=True)
    
    add_p(doc, "These mechanisms ensure that patients can only inspect and download their own diagnostic reports, while authorized healthcare personnel can manage screening workflows across the clinic population.", space_after=4)
    
    doc.add_page_break()
    
    # ==================== PAGE 24 (Doc Page 24) ====================
    # Fig 5.7
    p_img57 = doc.add_paragraph()
    p_img57.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img57.paragraph_format.space_before = Pt(2)
    p_img57.paragraph_format.space_after = Pt(2)
    r_img57 = p_img57.add_run()
    img57_path = "extracted_docx_imgs/img_7.png"
    if os.path.exists(img57_path):
        r_img57.add_picture(img57_path, width=Inches(4.2))
    add_fig_caption(doc, "Fig 5.7 Access control and device discovery flow", space_before=2, space_after=6)
    
    add_section_heading(doc, "5.5 Implementation", space_before=6, space_after=4)
    add_p(doc, "This section describes how the system architecture was translated into functioning, robust software components.", space_after=6)
    
    add_subsection_heading(doc, "5.5.1 Configuration-Driven Deployment", space_before=4, space_after=4)
    add_p(doc, "Every operational parameter—including the PostgreSQL connection URI, JWT secret keys, model checkpoint file paths, upload directory boundaries, and CORS-allowed domains—is isolated within app/config.py and backed by a local .env configuration file. Hard-coded constants are strictly avoided, permitting instantaneous re-targeting between local development, hospital intranet servers, and cloud infrastructure without modifying core application logic.", space_after=6)
    
    add_subsection_heading(doc, "5.5.2 Asynchronous Operation", space_before=4, space_after=4)
    add_p(doc, "The backend API is implemented using Python's asyncio event loop within FastAPI. Network I/O operations, database connection pooling, and multi-part image uploads execute asynchronously, ensuring that long-running operations do not block concurrent requests. CPU-intensive Vision Transformer inference is dispatched to dedicated worker threads via FastAPI's run_in_threadpool, maintaining low API response latency during active clinical sessions.", space_after=6)
    
    add_subsection_heading(doc, "5.5.3 Data Transport", space_before=4, space_after=4)
    add_p(doc, "Retinal fundus photographs are transferred from client applications to the backend API as multi-part form data over HTTP/REST, allowing binary image streaming without Base64 encoding bloat. Upon ingestion, files are validated, assigned sanitized unique UUID identifiers, and persisted in structured file storage, while relative URI references and metadata are stored in PostgreSQL.", space_after=6)
    
    add_subsection_heading(doc, "5.5.4 Real-Time Dashboards", space_before=4, space_after=4)
    add_p(doc, "The React web application provides dynamic dashboards that update screening metrics, recent patient analyses, and categorical disease distributions. Summary statistic cards reflect real-time patient registrations and scan completions, enabling clinical administrators to monitor screening throughput continuously.", space_after=6)
    
    doc.add_page_break()
    
    # ==================== PAGE 25 (Doc Page 25) ====================
    add_subsection_heading(doc, "5.5.5 Network Setup", space_before=0, space_after=6)
    
    add_p(doc, "The end-to-end deployment of VisionCare is established through the following structured network procedure:", space_after=6)
    
    add_bullet(doc, "1. Database Initialization:", "Start the PostgreSQL database service on port 5432 and execute database initialization scripts to verify table schemas (users, patients, scans, analysis_results, reports).")
    
    add_bullet(doc, "2. Backend Environment Configuration:", "Configure backend/.env with database credentials, JWT secret keys, model checkpoint path (weights/best_model.pth), and allowed CORS frontend origins.")
    
    add_bullet(doc, "3. Backend Service Launch:", "Activate the Python virtual environment and start the FastAPI service with Uvicorn: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload.")
    
    add_bullet(doc, "4. Web Application Launch:", "Navigate to the frontend directory and launch the Vite development server: npm run dev, establishing local hosting on http://localhost:5173.")
    
    add_bullet(doc, "5. Mobile Application Deployment:", "Connect an Android device via USB debugging or run an Android emulator, and launch the Flutter patient app using flutter run.")
    
    add_bullet(doc, "6. Ingestion Testing:", "Perform a test scan upload via the web interface to verify that biometric verification, CLAHE preprocessing, ViT inference, and ReportLab PDF compilation execute successfully.")
    
    add_section_heading(doc, "5.6 Snapshots", space_before=8, space_after=4)
    add_p(doc, "The following figures illustrate the backend API and frontend services executing during active system deployment. Comprehensive operational screenshots are provided in Chapter 7.", space_after=6)
    
    # Fig 5.8
    p_img58 = doc.add_paragraph()
    p_img58.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img58.paragraph_format.space_before = Pt(2)
    p_img58.paragraph_format.space_after = Pt(2)
    r_img58 = p_img58.add_run()
    img58_path = "report_images/fig_5_8_uvicorn_backend.png"
    if os.path.exists(img58_path):
        r_img58.add_picture(img58_path, width=Inches(5.4))
    add_fig_caption(doc, "Fig 5.8 Cloud service started with Uvicorn", space_before=2, space_after=6)
    
    # Fig 5.9
    p_img59 = doc.add_paragraph()
    p_img59.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img59.paragraph_format.space_before = Pt(2)
    p_img59.paragraph_format.space_after = Pt(2)
    r_img59 = p_img59.add_run()
    img59_path = "report_images/fig_5_9_uvicorn_fog.png"
    if os.path.exists(img59_path):
        r_img59.add_picture(img59_path, width=Inches(5.4))
    add_fig_caption(doc, "Fig 5.9 Fog node service started with Uvicorn", space_before=2, space_after=6)
    
    doc.add_page_break()
    
    # ==================== PAGE 26 (Doc Page 26) ====================
    # Fig 5.10
    p_img510 = doc.add_paragraph()
    p_img510.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img510.paragraph_format.space_before = Pt(4)
    p_img510.paragraph_format.space_after = Pt(4)
    r_img510 = p_img510.add_run()
    img510_path = "report_images/fig_5_10_config.png"
    if os.path.exists(img510_path):
        r_img510.add_picture(img510_path, width=Inches(5.4))
    add_fig_caption(doc, "Fig 5.10 Contents of the configuration file config.py", space_before=4, space_after=8)
    
    doc.add_page_break()

print("Chapter 5 builder defined successfully")
