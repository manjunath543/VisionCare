import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_builder_base import (
    add_p, add_bullet, add_chapter_heading, add_section_heading
)

def build_chapter3(doc):
    # ==================== PAGE 10 (Doc Page 10) ====================
    add_chapter_heading(doc, "CHAPTER 3", "SYSTEM REQUIREMENTS")
    
    add_p(doc, "This chapter specifies the software, hardware, functional, and non-functional requirements necessary for the engineering, deployment, and operation of the VisionCare platform. A clear delineation of system requirements ensures that the software components operate reliably under defined computational constraints, enforce clinical data privacy, and maintain operational stability across diverse field deployment environments.", space_after=10)
    
    add_section_heading(doc, "3.1 Software Requirements", space_before=10, space_after=6)
    
    add_p(doc, "The following software technologies and runtimes constitute the implementation foundation of the proposed VisionCare system:", space_after=8)
    
    add_p(doc, "Operating System: A 64-bit operating system such as Windows 10/11 or Ubuntu Linux 22.04 LTS is required on host workstations and development environments. For the proposed edge acquisition controller, Raspberry Pi OS (64-bit Debian Bookworm) provides native hardware camera interface support and GPIO access.", space_after=6)
    
    add_p(doc, "Programming Languages: Python 3.10+ serves as the core programming language for the backend API, deep learning inference, and image processing pipeline. JavaScript (ECMAScript 2022) with TypeScript is utilized for the React web portal, and Dart 3.3+ powers the cross-platform Flutter patient mobile application.", space_after=6)
    
    add_p(doc, "Web Framework and ASGI Server: FastAPI (version 0.111.0 or higher) is employed as the high-performance asynchronous web framework for building the RESTful API endpoints. Uvicorn (version 0.30.1 or higher) functions as the Asynchronous Server Gateway Interface (ASGI) production server.", space_after=6)
    
    add_p(doc, "Deep Learning Engine: PyTorch (version 2.1.0 or higher) along with torchvision and timm (PyTorch Image Models, version 0.9.0+) is used to construct, load, and execute the Vision Transformer (ViT Base Patch16 224) neural classification architecture.", space_after=6)
    
    add_p(doc, "Image Processing Libraries: OpenCV (opencv-python-headless version 4.8.0+) and Pillow (version 10.0.0+) provide robust computer vision capabilities, including boundary cropping, CLAHE contrast enhancement, circular masking, and tensor resizing.", space_after=6)
    
    add_p(doc, "Relational Database: PostgreSQL (version 15 or higher) is utilized as the primary relational database management system, integrated via SQLAlchemy ORM (version 2.0+) and the psycopg2-binary PostgreSQL driver for ACID-compliant persistence.", space_after=6)
    
    add_p(doc, "Data Validation and Serialization: Pydantic (version 2.7.0+) is used to define strict schema models for request payloads, scan ingestion parameters, and JSON response serialization.", space_after=6)
    
    add_p(doc, "Authentication and Security: PyJWT (version 2.8.0+) implements cryptographic JSON Web Token creation and verification, while passlib with bcrypt provides secure salted password hashing.", space_after=6)
    
    add_p(doc, "PDF Generation: ReportLab (version 4.0.0+) is utilized to generate formatted, printable PDF screening reports embedding patient metadata, fundus photographs, probability charts, and clinical disclaimers.", space_after=6)
    
    add_p(doc, "Frontend Framework: React 18 with Vite is used to build the responsive single-page web interface for community healthcare workers, utilizing Axios for asynchronous HTTP communication.", space_after=6)
    
    add_p(doc, "Mobile Framework: Flutter SDK (version 3.19+) is used to compile the cross-platform mobile application for Android (API level 24+) and iOS, utilizing Dio for network requests.", space_after=6)
    
    doc.add_page_break()
    
    # ==================== PAGE 11 (Doc Page 11) ====================
    add_section_heading(doc, "3.2 Hardware Requirements", space_before=0, space_after=6)
    
    add_p(doc, "The VisionCare platform requires specific physical computing, optical, and mobile hardware components to achieve end-to-end operation across its three functional tiers:", space_after=8)
    
    add_p(doc, "Proposed Edge Acquisition Unit: The portable retinal image-acquisition device is designed around a Raspberry Pi 4 Model B single-board computer equipped with a 64-bit quad-core ARM Cortex-A72 processor clocked at 1.5 GHz and 4 GB of LPDDR4 SDRAM. It interfaces with an 8-megapixel Raspberry Pi Camera Module V2 (Sony IMX219) or a 12.3-megapixel High Quality (HQ) Camera (Sony IMX477) configured with an adjustable C/CS-mount lens adapter. The optical sub-assembly incorporates a 20-diopter (20D) double aspheric ophthalmic condensing lens positioned coaxially to capture an enlarged, non-contact aerial fundus image. Illumination is delivered via a circular LED ring light with diffuse cross-polarization filters to minimize corneal glare, powered by a 5V/3A rechargeable lithium-polymer battery bank. A 3D-printed ergonomic enclosure provides optical alignment and physical stability.", space_after=8)
    
    add_p(doc, "Host Workstation / Processing Server: The centralized backend services, database engine, and deep learning inference modules are hosted on a workstation or cloud server equipped with a modern multi-core processor (Intel Core i5/i7 8th Gen+ or AMD Ryzen 5/7 3000 series+), a minimum of 8 GB RAM (16 GB recommended for concurrent inference), and at least 20 GB of high-speed solid-state drive (SSD) storage. While PyTorch model inference executes efficiently on standard CPU architectures, an optional dedicated NVIDIA GPU (such as RTX 3060 with 6GB+ VRAM) running CUDA 11.8+ can be utilized to accelerate high-throughput screening sessions.", space_after=8)
    
    add_p(doc, "Healthcare Worker Client Devices: The web portal for clinicians and community healthcare workers is accessible via any modern desktop, laptop, or tablet computer equipped with a standards-compliant web browser (Google Chrome, Mozilla Firefox, Microsoft Edge, or Safari) supporting HTML5, CSS3, JavaScript ES6+, Fetch API, and responsive viewport rendering.", space_after=8)
    
    add_p(doc, "Patient Mobile Devices: Patients access their diagnostic summaries and download PDF screening reports using Android smartphones (running Android 8.0 Oreo, API Level 26 or higher) or Apple iPhones (running iOS 14.0 or higher) with active Wi-Fi or cellular network connectivity.", space_after=8)
    
    add_p(doc, "Network and Interconnect Infrastructure: A stable local area network (LAN), mobile Wi-Fi hotspot, or broad internet connection provides TCP/IP data transfer across Edge devices, the FastAPI backend server, and the PostgreSQL database. Standard HTTP/HTTPS protocols over port 8000 and 5173 facilitate client-server communication.", space_after=8)
    
    add_p(doc, "Storage Allocation: A minimum of 20 GB free disk space is designated for storing raw uploaded retinal images, CLAHE-processed fundus photographs, generated PDF screening reports, model weight checkpoints (weights/best_model.pth), and PostgreSQL database tables.", space_after=8)
    
    doc.add_page_break()
    
    # ==================== PAGE 12 (Doc Page 12) ====================
    add_section_heading(doc, "3.3 Functional Requirements", space_before=0, space_after=6)
    
    add_p(doc, "The proposed VisionCare system encompasses the following sixteen formal functional requirements:", space_after=6)
    
    add_p(doc, "FR1: The system shall provide secure user registration and authentication for healthcare workers and patients using cryptographic salted password hashing and JWT access tokens.", space_after=4)
    
    add_p(doc, "FR2: The healthcare worker shall be able to register new patients, update demographic records, and view patient profiles via the React web portal.", space_after=4)
    
    add_p(doc, "FR3: The system shall accept retinal fundus image uploads in common formats (JPEG, PNG, BMP, TIFF) and enforce a configurable maximum upload size limit (20 MB).", space_after=4)
    
    add_p(doc, "FR4: The backend shall execute automated biometric verification on uploaded files to validate that the photograph represents an authentic retinal fundus scan before proceeding to AI inference.", space_after=4)
    
    add_p(doc, "FR5: The image preprocessing pipeline shall automatically crop peripheral dark margins and resize the fundus image to the standardized dimensions of 224 × 224 pixels.", space_after=4)
    
    add_p(doc, "FR6: The preprocessing module shall apply Contrast Limited Adaptive Histogram Equalization (CLAHE) on the luminance channel to enhance retinal vascular and lesion contrast.", space_after=4)
    
    add_p(doc, "FR7: The preprocessing module shall generate a circular binary mask to eliminate irrelevant peripheral border noise and preserve the circular fundus aperture.", space_after=4)
    
    add_p(doc, "FR8: The system shall normalize image pixel values using pre-computed channel mean and standard deviation tensors corresponding to the deep learning model training configuration.", space_after=4)
    
    add_p(doc, "FR9: The AI inference engine shall load a PyTorch Vision Transformer (ViT Base Patch16 224) checkpoint and evaluate the preprocessed image across five clinical categories.", space_after=4)
    
    add_p(doc, "FR10: The model shall output softmax confidence scores across all five diagnostic classes: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and Age-related Macular Degeneration.", space_after=4)
    
    add_p(doc, "FR11: The backend shall persist scan records, file paths, predicted diagnostic labels, and full class probability distributions in the PostgreSQL database.", space_after=4)
    
    add_p(doc, "FR12: The system shall automatically compile a downloadable PDF screening report using ReportLab containing patient details, fundus image, AI confidence breakdown, and clinical disclaimer.", space_after=4)
    
    add_p(doc, "FR13: The web dashboard shall display operational statistics including total patients registered, scans completed, report counts, and disease category distributions.", space_after=4)
    
    add_p(doc, "FR14: The Flutter mobile application shall authenticate registered patients and display their personalized scan history and screening summaries.", space_after=4)
    
    add_p(doc, "FR15: The system shall enforce strict data isolation and role-based permissions, preventing patients from accessing records belonging to other individuals.", space_after=4)
    
    add_p(doc, "FR16: All application settings, database credentials, JWT secrets, model weights paths, and preprocessing thresholds shall be managed through a centralized configuration module.", space_after=4)
    
    doc.add_page_break()
    
    # ==================== PAGE 13 (Doc Page 13) ====================
    add_section_heading(doc, "3.4 Non-Functional Requirements", space_before=0, space_after=6)
    
    add_p(doc, "The proposed VisionCare system must satisfy the following non-functional requirements to ensure robust, secure, and responsive field operation:", space_after=8)
    
    add_bullet(doc, "Performance and Latency:", "The complete software screening pipeline—comprising image upload, biometric verification, CLAHE preprocessing, ViT model inference, and database persistence—shall execute within an average response latency of 1.5 to 2.0 seconds on standard CPU hardware. PDF report compilation shall complete within 300 milliseconds of request receipt.")
    
    add_bullet(doc, "Scalability:", "The architecture shall maintain loose coupling between the React web client, Flutter mobile app, FastAPI backend, and PostgreSQL store, supporting horizontal scaling of backend ASGI workers and database connection pooling to handle concurrent community screening sessions.")
    
    add_bullet(doc, "Portability and Platform Independence:", "The backend services shall run on any operating system supporting Python 3.10+ (Windows, Linux, macOS). The web interface shall function across all standard modern web browsers, and the Flutter mobile application shall support both Android and iOS targets from a single shared codebase.")
    
    add_bullet(doc, "Reliability and Fault Tolerance:", "The system shall implement graceful error handling. If an unreadable or non-retinal image is uploaded, or if the model weights file is momentarily unreachable, the system shall return informative error messages with HTTP status codes rather than terminating or hanging the application server.")
    
    add_bullet(doc, "Security and Data Privacy:", "Patient health records and biometric retinal photographs shall be protected by strict authentication boundaries. Passwords shall be hashed using salted bcrypt. JWT tokens shall enforce role-based tenancy, preventing unauthorized cross-patient data access. Sensitive credentials shall never be hard-coded.")
    
    add_bullet(doc, "Usability and Accessibility:", "The healthcare worker dashboard shall provide high visual contrast, intuitive file upload drag-and-drop zones, and clear color-coded diagnostic badges. The patient mobile app shall feature simplified typographic layouts and one-tap PDF downloads suitable for elderly or visually impaired individuals.")
    
    add_bullet(doc, "Maintainability and Modularity:", "The codebase shall follow a clean architectural structure separating route controllers, business logic services, database models, and schemas. A centralized configuration file (config.py) shall govern all operational constants, easing future model swapping or database relocation.")
    
    add_bullet(doc, "Cost-Effectiveness:", "The entire software ecosystem shall be engineered using open-source, permissively licensed libraries and frameworks (FastAPI, PyTorch, PostgreSQL, React, Flutter), completely eliminating software licensing expenditures for rural public health deployments.")
    
    doc.add_page_break()

print("Chapter 3 builder defined successfully")
