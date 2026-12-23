import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from report_builder_base import (
    add_p, add_chapter_heading, add_section_heading, add_table_caption,
    set_cell_margins, set_cell_bg, set_table_borders, format_run, GRAY_BG_HEX
)

def build_chapter4(doc):
    # ==================== PAGE 14 (Doc Page 14) ====================
    add_chapter_heading(doc, "CHAPTER 4", "DEVELOPMENT TOOLS")
    
    add_section_heading(doc, "4.1 Environment", space_before=0, space_after=6)
    
    add_p(doc, "The following development tools, runtimes, and engineering environments were employed to construct, debug, test, and manage the VisionCare platform:", space_after=8)
    
    add_p(doc, "Python 3.10+: Used as the foundational programming language for developing the backend REST API, data validation schemas, image processing pipelines, deep learning inference services, and database integration layers. Python's rich scientific computing ecosystem allows seamless bridging between PyTorch deep learning tensors, OpenCV image buffers, and FastAPI asynchronous web routines.", space_after=6)
    
    add_p(doc, "Visual Studio Code (VS Code) / Cursor: Served as the primary Integrated Development Environment (IDE) for writing, refactoring, debugging, and maintaining the project codebase. Key extensions utilized include Pylance for static Python type checking, Python Debugger for breakpoint inspection, ESLint and Prettier for React code formatting, Flutter and Dart extensions for mobile development, and PostgreSQL client tools for schema inspection.", space_after=6)
    
    add_p(doc, "Pip and Virtual Environment (venv): Employed for package management and environment isolation. A local virtual environment (venv) ensures that all project dependencies—such as FastAPI, PyTorch, timm, OpenCV, ReportLab, and SQLAlchemy—are maintained in reproducible isolated states without conflicting with host system libraries.", space_after=6)
    
    add_p(doc, "PostgreSQL Server and pgAdmin: Utilized as the relational database engine and administrative interface for managing persistent application records. PostgreSQL provides high concurrency, ACID transaction guarantees, and reliable storage for patient profiles, medical scan metadata, and multi-class classification confidence vectors.", space_after=6)
    
    add_p(doc, "Node.js and Vite: Employed for building and serving the React frontend web application. Vite provides an optimized development server with Hot Module Replacement (HMR) and bundles production JavaScript assets into high-performance static files.", space_after=6)
    
    add_p(doc, "Flutter SDK and Android Studio: Used for compiling, emulating, and packaging the patient-facing mobile application into an Android Application Package (VisionCare.apk). Android Studio tools provided device emulation, ADB bridge logging, and UI layout inspection.", space_after=6)
    
    add_p(doc, "Git and GitHub: Utilized for distributed version control, code tracking, branching, and collaborative software management throughout the development lifecycle.", space_after=6)
    
    add_p(doc, "Web Browser Developer Tools: Employed within Chrome and Edge to analyze network requests, inspect REST API JSON payloads, profile DOM rendering performance, debug HTTP headers, and inspect responsive mobile viewports.", space_after=6)
    
    doc.add_page_break()
    
    # ==================== PAGE 15 (Doc Page 15) ====================
    add_section_heading(doc, "4.2 Libraries", space_before=0, space_after=6)
    
    add_p(doc, "The backend and application components of VisionCare leverage an integrated suite of open-source libraries and frameworks:", space_after=8)
    
    add_p(doc, "FastAPI: Used as the asynchronous web framework for implementing RESTful API endpoints, request routing, dependency injection, and automatic OpenAPI documentation generation.", space_after=5)
    
    add_p(doc, "Uvicorn: Functions as the high-throughput ASGI web server to run the FastAPI application with multi-worker concurrency and live reload capabilities.", space_after=5)
    
    add_p(doc, "PyTorch: Used as the primary deep learning framework for loading the pretrained Vision Transformer neural network, managing tensor operations, and executing model inference on CPU or CUDA devices.", space_after=5)
    
    add_p(doc, "Timm (PyTorch Image Models): Provides the underlying architecture definition and weight configurations for the ViT Base Patch16 224 model backbone.", space_after=5)
    
    add_p(doc, "OpenCV (cv2): Utilized for fundamental computer vision tasks: BGR-to-RGB color space conversion, border thresholding, CLAHE contrast enhancement, and circular fundus masking.", space_after=5)
    
    add_p(doc, "Pillow (PIL): Used for image decoding, format conversion, and PIL-to-tensor transformations within torchvision pipelines.", space_after=5)
    
    add_p(doc, "ReportLab: Powers the programmatic synthesis of clinical PDF screening reports, enabling precision coordinate placement of patient metadata, fundus images, and probability distribution tables.", space_after=5)
    
    add_p(doc, "Pydantic: Validates incoming request payloads and serializes database entities into strongly typed JSON response models (e.g., ScanUpload, AnalysisResponse, PatientProfile).", space_after=5)
    
    add_p(doc, "SQLAlchemy: Serves as the Object-Relational Mapping (ORM) framework to define database schemas and execute secure SQL transactions against PostgreSQL.", space_after=5)
    
    add_p(doc, "Psycopg2-binary: Acts as the high-performance PostgreSQL database adapter for Python, handling socket communication and connection pooling.", space_after=5)
    
    add_p(doc, "PyJWT: Encodes and decodes JSON Web Tokens (JWT) signed with HMAC-SHA256, carrying user identity and role claims for API authentication.", space_after=5)
    
    add_p(doc, "Passlib & Bcrypt: Provides cryptographic one-way hashing for user account passwords to enforce zero plaintext credential storage.", space_after=5)
    
    add_p(doc, "CORS Middleware: Governs Cross-Origin Resource Sharing within FastAPI, permitting authorized web frontends to communicate with API endpoints.", space_after=5)
    
    add_p(doc, "Axios & Dio: HTTP client libraries used in the React web application and Flutter mobile app respectively to send REST requests and handle binary PDF downloads.", space_after=5)
    
    doc.add_page_break()
    
    # ==================== PAGE 16 (Doc Page 16) ====================
    add_section_heading(doc, "4.3 Hardware Modules", space_before=0, space_after=6)
    
    add_p(doc, "The VisionCare system design combines accessible consumer computing hardware, mobile smartphones, and a proposed optical acquisition sub-assembly. Table 4.3 details each hardware module and its specific functional responsibility within the complete system architecture.", space_after=8)
    
    add_table_caption(doc, "Table 4.3 Hardware modules and their roles")
    
    hw_headers = ["Module", "Role"]
    hw_data = [
        [
            "Raspberry Pi board (Model 4B)",
            "Device controller and processing interface; coordinates camera capture, runs edge capture scripts, and transfers images to backend (Proposed)."
        ],
        [
            "Camera module (Sony IMX219 / IMX477)",
            "Acquires high-resolution optical photographs of the human ocular fundus under controlled illumination (Proposed)."
        ],
        [
            "Optical lens assembly (20D aspheric)",
            "Double aspheric condensing lens placed coaxially with the eye to enlarge the retinal plane and form a stable aerial image (Proposed)."
        ],
        [
            "Illumination system (LED ring light)",
            "Provides diffuse, uniform illumination to light the posterior ocular chamber without causing excessive pupil constriction (Proposed)."
        ],
        [
            "Power supply / battery unit",
            "5V/3A rechargeable power bank providing portable, uninterrupted electrical power to the edge capture unit for field deployments."
        ],
        [
            "Enclosure and mechanical mount",
            "3D-printed rigid mechanical housing providing coaxial optical alignment, lens-to-camera distance calibration, and patient eye stabilization."
        ],
        [
            "Host PC / Processing server",
            "Executes the FastAPI backend application, PostgreSQL relational store, PyTorch ViT inference engine, and ReportLab PDF generator."
        ],
        [
            "Healthcare worker client / Laptop",
            "Runs the browser-based React web portal, enabling healthcare workers to manage patient records, upload scans, and review AI findings."
        ],
        [
            "Patient smartphone / Mobile device",
            "Runs the Flutter mobile application, enabling authenticated patients to view diagnostic status and download structured PDF screening reports."
        ]
    ]
    
    t_hw = doc.add_table(rows=len(hw_data) + 1, cols=2)
    t_hw.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_hw)
    
    col_w_hw = [Inches(2.2), Inches(4.0)]
    
    # Header row
    for c_idx, h_text in enumerate(hw_headers):
        cell = t_hw.cell(0, c_idx)
        cell.width = col_w_hw[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(h_text)
        format_run(r, size_pt=10.5, bold=True)
        
    # Data rows
    for r_idx, row_vals in enumerate(hw_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_hw.cell(r_idx + 1, c_idx)
            cell.width = col_w_hw[c_idx]
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.10
            r = p.add_run(val)
            format_run(r, size_pt=9.5, bold=(c_idx == 0))
            
    doc.add_page_break()

print("Chapter 4 builder defined successfully")
