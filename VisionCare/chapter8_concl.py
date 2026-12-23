import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from report_builder_base import (
    add_p, add_bullet, add_chapter_heading, add_section_heading, add_subsection_heading,
    add_table_caption, set_cell_margins, set_cell_bg, set_table_borders, format_run, GRAY_BG_HEX
)

def build_chapter8(doc):
    # ==================== PAGE 37 (Doc Page 37) ====================
    add_chapter_heading(doc, "CHAPTER 8", "ADVANTAGES AND DISADVANTAGES")
    
    add_section_heading(doc, "8.1 Advantages", space_before=0, space_after=6)
    
    add_bullet(doc, "Lower Screening Cost and Accessible Deployment:", "By eliminating expensive desktop clinical cameras and proprietary diagnostic software, VisionCare enables low-cost community-level screening in rural primary health centers.")
    
    add_bullet(doc, "Reduced Referral Delays and Rapid Triage:", "Automated multi-class classification executes in under 2 seconds, providing immediate preliminary screening indicators to flag high-risk retinal pathologies for specialist review.")
    
    add_bullet(doc, "Efficient Five-Class Diagnostic Coverage:", "Simultaneously screens for Normal retina, Diabetic Retinopathy, Glaucoma, Cataract, and Age-related Macular Degeneration using a single Vision Transformer model.")
    
    add_bullet(doc, "Standardized Image Contrast and Quality:", "Automated CLAHE contrast enhancement and circular masking eliminate peripheral artifacts and illumination disparities, ensuring consistent input quality.")
    
    add_bullet(doc, "End-to-End Clinic-to-Patient Integration:", "Seamlessly unites patient registration, image ingestion, neural inference, relational persistence, and mobile report delivery in a single cohesive platform.")
    
    add_bullet(doc, "Automated Professional Report Generation:", "ReportLab compiles structured PDF screening reports embedding fundus images, probability breakdowns, clinical recommendations, and medical disclaimers.")
    
    add_bullet(doc, "Patient Empowerment via Mobile Access:", "Patients securely authenticate through the Flutter mobile app to inspect historical scans and download verifiable reports for secondary consultations.")
    
    add_bullet(doc, "Robust Role-Based Security and Privacy:", "JWT bearer tokens enforce strict tenancy boundaries, ensuring zero unauthorized cross-patient data access and protecting sensitive biometric records.")
    
    add_bullet(doc, "Open-Source and Configuration-Driven Architecture:", "Engineered entirely with open-source technologies (FastAPI, PyTorch, PostgreSQL, React, Flutter), facilitating easy updates and extension.")
    
    add_section_heading(doc, "8.2 Disadvantages", space_before=6, space_after=6)
    
    add_bullet(doc, "Proposed Hardware Prototype Status:", "The physical acquisition device (Raspberry Pi, camera, 20D lens, and ring illumination) is documented as a proposed concept and has not undergone full optical alignment or clinical capture validation.")
    
    add_bullet(doc, "Preliminary Decision-Support Boundary:", "AI classification outputs are screening triage indicators and cannot replace formal biomicroscopic examination or definitive medical diagnosis by an ophthalmologist.")
    
    add_bullet(doc, "Sensitivity to Acquisition Artifacts:", "Severe pupil constriction, eye motion blur, corneal reflections, or advanced cataract opacities can obscure retinal features and compromise neural inference reliability.")
    
    add_bullet(doc, "Dependence on Model Training Distribution:", "Model accuracy depends on the demographic diversity and pathology representations in training datasets; rare retinal anomalies may yield uncertain predictions.")
    
    add_bullet(doc, "Single-Node Database Architecture:", "The local PostgreSQL deployment is optimized for community clinics; scaling to regional hospital networks requires cloud replication and distributed storage.")
    
    add_bullet(doc, "Network Connectivity for Remote Reports:", "Downloading full-resolution PDF reports requires functional network connectivity between the mobile client and backend server.")
    
    add_bullet(doc, "Absence of Dynamic Threshold Adaptation:", "Biometric validation thresholds (color ratios, luminance variance) are statically configured and may require recalibration for different camera hardware.")
    
    add_bullet(doc, "Regulatory and Compliance Validation:", "Clinical deployment requires formal regulatory review (e.g., FDA/CE clearance) and extensive multi-center clinical trials before diagnostic use.")
    
    doc.add_page_break()
    
    # ==================== PAGE 38 (Doc Page 38) ====================
    add_p(doc, "CONCLUSION", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=20)
    
    add_p(doc, "This project successfully designed, implemented, and evaluated VisionCare, an innovative, multi-tiered digital retinal screening platform that bridges the critical gap between field ophthalmic screening and tertiary clinical consultation. By combining a proposed portable non-contact optical acquisition arrangement with a high-performance software backend built on Python, FastAPI, and PostgreSQL, VisionCare provides an accessible, robust solution for community-level eye disease triage. The platform implements an automated computer vision preprocessing pipeline—incorporating boundary cropping, CLAHE local vascular contrast enhancement, circular fundus masking, and tensor normalization—to standardize retinal photographs acquired under variable field conditions.", space_after=14)
    
    add_p(doc, "At the computational core, a PyTorch Vision Transformer (ViT Base Patch16 224) classifier evaluates the preprocessed image across five diagnostic categories: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and Age-related Macular Degeneration. The system couples deep learning outputs with automated ReportLab PDF report generation, producing structured screening documents with class confidence distributions and essential clinical disclaimers. Cryptographic JWT authentication enforces strict role-based access control, allowing healthcare workers to manage screening sessions via a React web application while empowering patients to inspect records and download PDF reports through a Flutter mobile application. Maintaining a transparent boundary between the fully verified software platform and the proposed hardware design, VisionCare demonstrates a feasible, scalable, and economically viable approach to reducing avoidable blindness in underserved communities.", space_after=14)
    
    doc.add_page_break()
    
    # ==================== PAGE 39 (Doc Page 39) ====================
    add_p(doc, "FUTURE SCOPE", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=20)
    
    add_bullet(doc, "Hardware Prototyping and Optical Calibration:", "Physically assemble the Raspberry Pi 4, camera module, 20D lens, and polarized LED ring light inside a 3D-printed enclosure; calibrate focal distance and illumination geometry on ophthalmic model eyes.")
    
    add_bullet(doc, "Clinical Trial and Multi-Center Validation:", "Conduct formal clinical validation studies in collaboration with certified ophthalmologists to benchmark model sensitivity and specificity against clinical ground truth across diverse demographics.")
    
    add_bullet(doc, "Explainable AI and Attention Visualization:", "Incorporate transformer attention-map visualization (e.g., Attention Rollout or Grad-CAM) into screening reports, highlighting suspicious retinal lesions to assist clinician review.")
    
    add_bullet(doc, "Automated Image Quality Gating:", "Develop an automated retinal image quality assessment (IQA) model to reject blurred, underexposed, or poorly focused captures in real time before triggering AI classification.")
    
    add_bullet(doc, "Expanded Pathology and Multi-Label Classification:", "Extend the neural architecture to support multi-label classification, identifying co-existing retinal conditions such as hypertensive retinopathy, vein occlusions, and macular edema.")
    
    add_bullet(doc, "FHIR and DICOM Medical Standards Compliance:", "Integrate standard Fast Healthcare Interoperability Resources (FHIR) and Digital Imaging and Communications in Medicine (DICOM) interfaces for hospital EHR interoperability.")
    
    add_bullet(doc, "Offline Edge Inference on Embedded NPUs:", "Quantize the Vision Transformer using ONNX Runtime or TensorRT to execute high-speed offline inference directly on Raspberry Pi AI Kit or mobile neural processing units (NPUs).")
    
    add_bullet(doc, "Automated Tele-Ophthalmology Referral Routing:", "Incorporate automated tele-consultation workflows, routing high-risk screening reports directly to nearby ophthalmic specialists with appointment booking capabilities.")
    
    doc.add_page_break()
    
    # ==================== PAGE 40 (Doc Page 40) ====================
    add_p(doc, "REFERENCES", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=20)
    
    refs_p1 = [
        "[1] P. Wankhede, T. Bhusari, V. Tammewar, R. Agrawal, C. Dhule, and N. C. Morris, \"IoT & AI-ML Based Portable Non-Contact Retinal Imaging for Glaucoma and Eye Disease Monitoring at Home,\" in Proc. 2025 12th International Conference on Emerging Trends in Engineering and Technology - Signal and Information Processing (ICETET-SIP), Nagpur, India, 2025, pp. 1-6.",
        "[2] V. Gulshan, L. Peng, M. Coram, M. C. Stumpe, D. Wu, A. Narayanaswamy, K. Ramasamy, et al., \"Development and Validation of a Deep Learning Algorithm for Detection of Diabetic Retinopathy in Retinal Fundus Photographs,\" JAMA, vol. 316, no. 22, pp. 2402-2410, 2016.",
        "[3] D. S. W. Ting, L. R. Pasquale, L. Peng, J. P. Campbell, A. Y. Lee, R. Raman, C. Y. Cheng, and T. Y. Wong, \"Artificial Intelligence and Deep Learning in Ophthalmology,\" British Journal of Ophthalmology, vol. 103, no. 2, pp. 167-175, 2019.",
        "[4] Z. Zhou, X. Chen, E. Li, L. Zeng, K. Luo, and J. Zhang, \"Edge Intelligence: Paving the Last Mile of Artificial Intelligence with Edge Computing,\" Proceedings of the IEEE, vol. 107, no. 8, pp. 1738-1762, 2019.",
        "[5] J. De Fauw, J. R. Ledsam, B. Romera-Paredes, S. Nikolov, N. Tomasev, S. Blackwell, et al., \"Clinically Applicable Deep Learning for Diagnosis and Referral in Retinal Disease,\" Nature Medicine, vol. 24, no. 9, pp. 1342-1350, 2018.",
        "[6] P. Rajpurkar, J. Irvin, K. Zhu, B. Yang, H. Mehta, T. Duan, D. Ding, A. Bagul, et al., \"CheXNet: Radiologist-Level Pneumonia Detection on Chest X-Rays with Deep Learning,\" arXiv preprint arXiv:1711.05225, 2017.",
        "[7] A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. Dehghani, et al., \"An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale,\" in Proc. International Conference on Learning Representations (ICLR), 2021, pp. 1-21.",
        "[8] A. Paszke, S. Gross, F. Massa, A. Lerer, J. Bradbury, G. Chanan, T. Killeen, et al., \"PyTorch: An Imperative Style, High-Performance Deep Learning Library,\" in Advances in Neural Information Processing Systems (NeurIPS), vol. 32, 2019, pp. 8024-8035.",
        "[9] K. Zuiderveld, \"Contrast Limited Adaptive Histogram Equalization,\" in Graphics Gems IV, P. S. Heckbert, Ed. San Diego, CA, USA: Academic Press, 1994, pp. 474-485.",
        "[10] G. Bradski, \"The OpenCV Library,\" Dr. Dobb's Journal of Software Tools, vol. 25, no. 11, pp. 120-125, 2000.",
        "[11] R. T. Fielding, \"Architectural Styles and the Design of Network-based Software Architectures,\" Ph.D. dissertation, Department of Information and Computer Science, University of California, Irvine, CA, USA, 2000.",
        "[12] M. Jones, J. Bradley, and N. Sakimura, \"JSON Web Token (JWT),\" Internet Engineering Task Force (IETF) RFC 7519, May 2015."
    ]
    
    for r_text in refs_p1:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(6)
        p_ref.paragraph_format.line_spacing = 1.10
        r = p_ref.add_run(r_text)
        format_run(r, size_pt=9.5)
        
    doc.add_page_break()
    
    # ==================== PAGE 41 (Doc Page 41) ====================
    refs_p2 = [
        "[13] S. Tiangolo, \"FastAPI: Modern, High-Performance Web Framework for Python 3.8+,\" FastAPI Documentation, 2024. [Online]. Available: https://fastapi.tiangolo.com"
    ]
    
    for r_text in refs_p2:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(6)
        p_ref.paragraph_format.line_spacing = 1.10
        r = p_ref.add_run(r_text)
        format_run(r, size_pt=9.5)
        
    doc.add_page_break()
    
    # ==================== PAGE 42 (Doc Page 42) ====================
    add_p(doc, "APPENDICES", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=14)
    
    add_section_heading(doc, "Appendix A: Python Package Requirements", space_before=4, space_after=6)
    
    add_p(doc, "This appendix details the complete Python software dependencies required to execute the VisionCare backend service, deep learning inference engine, image preprocessing pipeline, and PDF compilation engine. The minimum versions are recorded in Table A.1 to guarantee system compatibility.", space_after=8)
    
    add_table_caption(doc, "Table A.1 Python package requirements (requirements.txt)")
    
    req_headers = ["Package", "Minimum version", "Purpose"]
    req_data = [
        [
            "fastapi",
            ">= 0.111.0",
            "Provides high-performance asynchronous REST API routing, request validation, and OpenAPI documentation."
        ],
        [
            "uvicorn[standard]",
            ">= 0.30.1",
            "Functions as the production Asynchronous Server Gateway Interface (ASGI) server to host FastAPI."
        ],
        [
            "torch",
            ">= 2.1.0",
            "PyTorch deep learning runtime for loading ViT model weights and executing tensor matrix operations."
        ],
        [
            "torchvision / timm",
            ">= 0.16.0 / >= 0.9.0",
            "Vision Transformer architecture definitions, pretrained patch layers, and image normalization utilities."
        ],
        [
            "opencv-python-headless",
            ">= 4.8.0",
            "Executes computer vision preprocessing: bounding box cropping, CLAHE contrast enhancement, and circular masking."
        ],
        [
            "reportlab",
            ">= 4.0.0",
            "Programmatic PDF generation engine for compiling structured patient screening reports with charts and disclaimers."
        ]
    ]
    
    t_req = doc.add_table(rows=len(req_data) + 1, cols=3)
    t_req.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_req)
    col_w_req = [Inches(1.8), Inches(1.5), Inches(2.9)]
    
    for c_idx, h_text in enumerate(req_headers):
        cell = t_req.cell(0, c_idx)
        cell.width = col_w_req[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    for r_idx, row_vals in enumerate(req_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_req.cell(r_idx + 1, c_idx)
            cell.width = col_w_req[c_idx]
            set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    doc.add_page_break()
    
    # ==================== PAGE 43 (Doc Page 43) ====================
    add_section_heading(doc, "Appendix B: Configuration Parameters", space_before=0, space_after=6)
    
    add_p(doc, "The VisionCare backend operates as a configuration-driven architecture. All database endpoints, cryptographic keys, file storage directories, and image preprocessing hyperparameters are isolated in config.py and .env. Table A.2 describes each configuration group and its operational significance.", space_after=8)
    
    add_table_caption(doc, "Table A.2 Configuration parameters held in config.py")
    
    cfg_headers = ["Parameter group", "Meaning"]
    cfg_data = [
        [
            "Database URL & credentials",
            "Specifies the PostgreSQL connection URI (postgresql+psycopg2://user:pass@host:5432/db) for relational persistence."
        ],
        [
            "JWT secret key & algorithm",
            "Secret cryptographic string and algorithm (HS256) used by PyJWT to sign and verify authentication bearer tokens."
        ],
        [
            "Model checkpoint path",
            "Defines the relative file system path (weights/best_model.pth) to the serialized PyTorch Vision Transformer weights."
        ],
        [
            "Image input dimensions",
            "Specifies the spatial image resolution (224 × 224 pixels) expected by the ViT Base Patch16 transformer backbone."
        ],
        [
            "CLAHE & Mask parameters",
            "Defines the CLAHE contrast clip limit (2.0), tile grid size (8, 8), and circular aperture radius ratio (0.48 * min(h, w))."
        ],
        [
            "Upload directory & CORS",
            "Defines local directories for uploaded scans and generated PDFs, along with permitted frontend origins (http://localhost:5173)."
        ]
    ]
    
    t_cfg = doc.add_table(rows=len(cfg_data) + 1, cols=2)
    t_cfg.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_cfg)
    col_w_cfg = [Inches(2.4), Inches(3.8)]
    
    for c_idx, h_text in enumerate(cfg_headers):
        cell = t_cfg.cell(0, c_idx)
        cell.width = col_w_cfg[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    for r_idx, row_vals in enumerate(cfg_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_cfg.cell(r_idx + 1, c_idx)
            cell.width = col_w_cfg[c_idx]
            set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    doc.add_page_break()
    
    # ==================== PAGE 44 (Doc Page 44) ====================
    add_section_heading(doc, "Appendix C: Procedure to Install and Run", space_before=0, space_after=8)
    
    add_p(doc, "1. Environment Setup: Install Python 3.10+ and Node.js (v18+) on the host workstation. Clone or extract the VisionCare project directory.", space_after=8)
    
    add_p(doc, "2. Backend Dependency Installation: Navigate to the backend directory, initialize a Python virtual environment, and install dependencies: pip install -r requirements.txt", space_after=8)
    
    add_p(doc, "3. Database Configuration: Start the local PostgreSQL service, create the database visioncare_db, and configure database connection parameters in backend/.env.", space_after=8)
    
    add_p(doc, "4. Start Backend API Service: Launch the FastAPI application using Uvicorn: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload. Verify startup logs.", space_after=8)
    
    add_p(doc, "5. Launch Healthcare Web Portal: Open a separate terminal, navigate to the frontend directory, install npm packages (npm install), and launch Vite: npm run dev.", space_after=8)
    
    add_p(doc, "6. Launch Patient Mobile Application: Open the mobile directory in Android Studio or VS Code, connect a smartphone or emulator, and execute: flutter run.", space_after=8)

print("Chapter 8 and Appendices builder defined successfully")
