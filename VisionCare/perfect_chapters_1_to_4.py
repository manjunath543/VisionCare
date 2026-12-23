import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from calibrated_base import (
    GRAY_BG_HEX, set_cell_margins, set_cell_bg, set_table_borders, format_run,
    add_p, add_bullet, add_chapter_heading, add_section_heading, add_table_caption
)

def build_pages_1_to_16(doc):
    # ==================== PAGE 7 (Doc Page 1) ====================
    add_chapter_heading(doc, "CHAPTER 1", "INTRODUCTION")
    add_p(doc, "The number of individuals suffering from chronic ocular conditions has expanded far beyond what traditional centralized clinical infrastructure was originally designed to accommodate. Chronic retinal diseases such as diabetic retinopathy, glaucoma, cataracts, and age-related macular degeneration (AMD) continuously threaten visual acuity, and the conventional approach has been to refer all suspected patients to distant tertiary ophthalmic hospitals for specialist evaluation and diagnostic imaging [1]. This model is standard practice in metropolitan areas but places every screening request on the logistically burdensome path to the specialist hospital, which adds significant travel delay, incurs high out-of-pocket costs and makes the entire eye-care service depend on scarce ophthalmologists.", space_after=6)
    add_p(doc, "Portable smart screening addresses this by placing compact, intelligent diagnostic nodes close to the patients who need them, so that preliminary triage and screening are performed at the community edge and only confirmed or high-risk cases travel to the specialist center [2][3]. VisionCare is a working three-tier retinal screening framework developed in this project. Its three tiers are the Edge/IoT acquisition tier (a proposed portable non-contact optical unit utilizing a Raspberry Pi, camera module, 20D lens, and diffuse LED illumination), the Backend tier (workstations hosting a FastAPI service, PostgreSQL database, PyTorch Vision Transformer classifier, and ReportLab PDF generator) and the Application tier (a React web portal for healthcare workers and a Flutter mobile application for patients). Every backend service is written in Python 3 and every frontend interface is built with modern web and mobile standards, allowing the system to be deployed and configured rapidly across clinic environments.", space_after=6)
    add_p(doc, "The framework implements two core ideas that together give the project its character. The first is an automated retinal image preprocessing pipeline: the system standardizes raw fundus photographs through border cropping, 224 × 224 resolution scaling, Contrast Limited Adaptive Histogram Equalization (CLAHE) for vascular contrast enhancement, and circular masking to suppress non-retinal artifacts. The second is transformer-based multi-class classification: a PyTorch Vision Transformer (ViT Base Patch16 224) model evaluates the normalized image and generates softmax confidence vectors across five diagnostic classes: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and AMD. Around these two ideas the system adds biometric scan verification, role-based JWT authentication, automated PDF screening reports, and interactive clinician dashboards.", space_after=6)
    add_section_heading(doc, "1.1 Problem Statement", space_before=6, space_after=3)
    add_p(doc, "In a typical rural healthcare deployment, every individual requiring an eye examination must travel to a distant tertiary facility equipped with costly desktop fundus cameras. When large community populations attend field screening camps, unstandardized photographic captures cross the network repeatedly, response times depend on slow manual specialist review, and centralized hospitals become diagnostic bottlenecks. At the same time, lightweight field machines cannot process arbitrary images reliably: if uncalibrated, noisy, or non-retinal photographs are evaluated, the neural model produces erroneous classifications, misleading both healthcare workers and patients.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 8 (Doc Page 2) ====================
    add_p(doc, "The problem addressed by this project is therefore stated as follows: to design and implement a low-cost, self-contained retinal screening framework that captures or ingests fundus photographs at a local clinic node, standardizes image representations through automated CLAHE and circular masking, classifies ocular conditions across five diagnostic categories using a Vision Transformer, restricts access to authorized healthcare personnel and authenticated patients, and provides operators and patients with a structured, verifiable screening report across all tiers.", space_after=8)
    add_section_heading(doc, "1.2 Motivation", space_before=6, space_after=3)
    add_p(doc, "Several observations motivated this work:", space_after=4)
    add_bullet(doc, "Latency and bandwidth.", "Repeated diagnostic delays for patients in rural clinics should not occur when preliminary screening can be executed locally. A local processing node that evaluates fundus images can return multi-class triage results in seconds and eliminates unnecessary referral traffic from overburdened hospitals.")
    add_bullet(doc, "Limited edge resources.", "Field screening machines are ordinary workstations or single-board computers with finite CPU, memory, and compute budgets. Neural classification and image preprocessing must therefore be computationally streamlined, motivating patch-based transformer inference and in-memory model caching over complex server clusters.")
    add_bullet(doc, "Accessibility of the technology.", "Many medical AI studies rely on expensive proprietary imaging hardware. A framework that operates with accessible consumer components, open-source Python libraries, and standard web browsers lowers the entry barrier for public health centers, student laboratories, and non-profit clinics.")
    add_bullet(doc, "Visibility and control.", "Healthcare workers need to know patient screening histories, disease category distributions, and individual risk confidence scores. Interactive web dashboards make this telemetry immediately available.")
    add_bullet(doc, "Security at the edge.", "A medical screening node that manages sensitive biometric eye imagery must ensure that only authorized clinicians can submit scans and patients can view only their own records; enforcing cryptographic JWT authentication and role-based tenancy provides essential data protection.")
    add_bullet(doc, "Scalability and flexibility.", "As screening volume increases, the system should accommodate additional healthcare workers and patients without major architectural redesign. A configuration-driven framework allows new clinic nodes to be deployed easily while maintaining consistent diagnostic workflows.")
    add_bullet(doc, "Reliability and service continuity.", "Depending entirely on remote cloud connections can interrupt field screening when internet access is unstable. By handling preprocessing and inference locally at the clinic tier and compiling offline PDF reports, VisionCare maintains dependable screening services for nearby communities.")
    doc.add_page_break()

    # ==================== PAGE 9 (Doc Page 3) ====================
    add_section_heading(doc, "1.3 Objectives", space_before=0, space_after=4)
    add_p(doc, "The objectives of the project are:", space_after=4)
    add_bullet(doc, "•", "To design and specify a portable retinal image-acquisition hardware arrangement utilizing a Raspberry Pi 4 Model B, a camera sensor, a 20D double aspheric condensing lens, and controlled diffuse LED illumination for non-mydriatic fundus viewing.", space_after=3)
    add_bullet(doc, "•", "To develop an automated retinal image preprocessing pipeline that standardizes raw fundus photographs through dark margin cropping, 224 × 224 resolution scaling, CLAHE contrast enhancement, and circular aperture masking.", space_after=3)
    add_bullet(doc, "•", "To integrate a PyTorch Vision Transformer (ViT Base Patch16 224) classification model configured to categorize retinal images into five clinical categories: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and AMD.", space_after=3)
    add_bullet(doc, "•", "To construct an asynchronous backend API using FastAPI and PostgreSQL that enforces role-based JWT authentication, coordinates biometric validation, persists patient records, and generates structured PDF reports using ReportLab.", space_after=3)
    add_bullet(doc, "•", "To build interactive client applications—a React web portal for clinicians and a cross-platform Flutter mobile application for patients—and to evaluate the complete functional performance of the integrated screening system.", space_after=6)
    add_section_heading(doc, "1.4 Scope", space_before=6, space_after=3)
    add_p(doc, "The scope of the VisionCare project is to design and develop a multi-tier retinal screening framework consisting of Edge Acquisition, Backend Processing, and Client Application layers, where each layer performs specialized tasks and communicates through network-based services. The framework supports patient registration, fundus image upload, automated biometric verification, CLAHE contrast enhancement, circular masking, Vision Transformer inference, PostgreSQL relational data persistence, automated ReportLab PDF report generation, and system monitoring across a central API service and multiple client terminals. The software implementation is fully functioning, verified, and demonstrable with uploaded fundus datasets. In contrast, the physical Raspberry Pi-based retinal acquisition device is documented as a proposed hardware concept whose components are cataloged; its physical mechanical assembly, optical alignment, and clinical capture validation remain future work. AI outputs represent preliminary screening triage indicators and not definitive medical diagnoses. The framework is configuration-driven, with all network addresses, database URIs, JWT secrets, model weights paths, and preprocessing parameters maintained in a centralized configuration file, making the system easy to manage and extend.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 10 (Doc Page 4) ====================
    add_section_heading(doc, "1.5 Organization", space_before=0, space_after=6)
    add_p(doc, "The remainder of the report is organised as follows. Chapter 2 reviews the literature on portable retinal imaging, deep learning in ophthalmology, edge intelligence and clinical referral systems and compares existing approaches with VisionCare. Chapter 3 lists the software, hardware, functional and non-functional requirements. Chapter 4 describes the development tools, libraries and hardware modules. Chapter 5 presents the architecture, module design, database design, algorithms and implementation. Chapter 6 describes the test plan, results, performance evaluation and limitations. Chapter 7 presents snapshots of the components and the working system. Chapter 8 discusses advantages and disadvantages and concludes the report, followed by the future scope, references and appendices.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 11 (Doc Page 5) ====================
    add_chapter_heading(doc, "CHAPTER 2", "LITERATURE SURVEY")
    add_p(doc, "This chapter surveys the work on which VisionCare builds. It moves from portable IoT-based retinal imaging and deep learning in ophthalmology, through edge intelligence and clinical decision support, to the specific techniques used in the project: automated CLAHE preprocessing, circular masking, and transformer-based multi-class classification.", space_after=6)
    add_section_heading(doc, "2.1 Existing Systems", space_before=6, space_after=3)
    add_p(doc, "[1] IoT & AI-ML Based Portable Non-Contact Retinal Imaging for Glaucoma and Eye Disease Monitoring at Home: Pranav Wankhede, Tannu Bhusari, Vedika Tammewar, Rahul Agrawal, Chetan Dhule, and Nekita Chavan Morris, Department of Electronics and Telecommunication Engineering, Yeshwantrao Chavan College of Engineering, Nagpur, India. Glaucoma is a major contributor to irreversible blindness and needs early detection for effective treatment, but traditional diagnosis relies on specialised clinical equipment, which limits accessibility. The authors introduce a non-contact portable glaucoma detection device that combines machine learning and IoT for real-time automated diagnosis. A 20D double aspheric lens enlarges the retina and a Raspberry Pi camera captures the image. A YOLO11x-cls model running on the Raspberry Pi classifies the image into one of four categories: Normal, Diabetic Retinopathy, Cataract or Glaucoma, and the output is shown on a touchscreen LCD. The model was trained on 5,897 retinal images using TensorFlow, PyTorch and Ultralytics Hub, with transfer learning and hyperparameter optimisation. The authors report 94.6% accuracy, 95% precision and 100% recall at a 50% confidence threshold, and plan cloud integration, image self-enhancement and wider disease classification as upgrades. This work is the closest inspiration for VisionCare, which also pairs a portable Raspberry Pi-based acquisition concept with connected software. The two systems differ: the YOLO11x-cls model, the four-class output and the reported performance figures belong to the cited paper, whereas VisionCare classifies into five categories with a ViT model in the backend and reports no accuracy figure.", space_after=6)
    add_p(doc, "[2] Development and Validation of a Deep Learning Algorithm for Detection of Diabetic Retinopathy in Retinal Fundus Photographs: Varun Gulshan, Lily Peng, Marc Coram, Martin C. Stumpe, Derek Wu, Arunachalam Narayanaswamy, Kim Ramasamy, P. Rajalakshmi, Ravindran D. Ravilla, Subhashree Ratnesh, and Dale R. Webster, Google Research and Aravind Eye Hospital, JAMA, 2016. In this landmark study, the authors developed and validated a deep convolutional neural network for automated detection of diabetic retinopathy and macular edema in retinal fundus photographs. The deep learning system was trained on a large dataset of 128,175 retinal images evaluated by 54 ophthalmologists.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 12 (Doc Page 6) ====================
    add_p(doc, "On two independent clinical validation sets (EyePACS-1 with 9,963 images and Messidor-2 with 1,748 images), the algorithm demonstrated high diagnostic sensitivity (97.5% and 96.1%) and specificity (93.4% and 93.9%), with receiver operating characteristic areas under the curve (AUC) exceeding 0.99 for detecting referable diabetic retinopathy. The study demonstrated that deep neural networks can match the diagnostic accuracy of board-certified ophthalmologists when evaluated on high-resolution clinical images. Gulshan et al.'s work firmly established the feasibility of automated retinal image analysis using deep neural networks. However, the study focused exclusively on diabetic retinopathy using high-end commercial desktop fundus cameras and centralized compute clusters. It did not address the screening of multiple co-occurring ocular pathologies, nor did it explore low-cost portable acquisition devices, edge compute constraints, or connected mobile access workflows for field deployment.", space_after=6)
    add_p(doc, "[3] Artificial Intelligence and Deep Learning in Ophthalmology: Daniel S. W. Ting, Louis R. Pasquale, Lily Peng, John Peter Campbell, Aaron Y. Lee, R. Raman, C. Y. Cheng, T. Y. Wong, British Journal of Ophthalmology, 2019. This comprehensive review examines the global landscape of artificial intelligence in eye care, encompassing diabetic retinopathy, glaucoma optic neuropathy, age-related macular degeneration, retinopathy of prematurity, and cataract. The authors analyze convolutional architectures, data augmentation strategies, transfer learning, and the critical challenge of clinical generalizability across ethnically diverse populations and varying camera optics. They emphasize that while algorithms achieve impressive statistical benchmarks on curated research datasets, real-world clinical adoption requires rigorous validation, explainability, data privacy governance, and seamless integration into existing healthcare delivery infrastructures.", space_after=6)
    add_p(doc, "[4] Edge Intelligence: Paving the Last Mile of Artificial Intelligence with Edge Computing: Zhi Zhou, Xu Chen, En Li, Liehuang Zeng, Ke Luo, and Junshan Zhang, Proceedings of the IEEE, 2019. As deep neural networks become increasingly pervasive, transferring massive raw sensor and image streams to centralized cloud data centers incurs significant network latency, backhaul congestion, and severe privacy vulnerabilities. The authors formulate edge intelligence as the synergistic convergence of edge computing and artificial intelligence. They present a comprehensive taxonomy covering edge model training, collaborative edge-cloud inference, model quantization, and lightweight neural architectures.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 13 (Doc Page 7) ====================
    add_p(doc, "Zhou et al. demonstrate that partitioning deep learning workloads across edge devices and local servers drastically minimizes communication overhead and preserves data sovereignty in sensitive domains. Their theoretical framework strongly supports VisionCare's architectural decision to preprocess retinal photographs and execute preliminary inference locally or at the primary clinic server, rather than transmitting raw, uncompressed patient biometric imagery over public wide-area networks.", space_after=6)
    add_p(doc, "[5] Clinically Applicable Deep Learning for Diagnosis and Referral in Retinal Disease: Jeffrey De Fauw, Joseph R. Ledsam, Bernardino Romera-Paredes, Stanislav Nikolov, Nenad Tomasev, Sam Blackwell, et al., DeepMind Technologies and Moorfields Eye Hospital, Nature Medicine, 2018. The researchers developed a two-stage deep learning architecture that directly connects volumetric optical coherence tomography (OCT) scans to practical clinical referral decisions across more than 50 retinal diseases. The first neural network generates a 3D tissue segmentation map, and the second neural network evaluates the segmented anatomy to predict disease categories and referral urgency (urgent, semi-urgent, routine, or observation only). The framework matched or exceeded the diagnostic performance of leading retinal specialists and provided visual segmentation maps to justify referral decisions. De Fauw et al. established that automated screening systems provide the greatest clinical utility when designed around triage and referral urgency rather than isolated disease classifications. VisionCare adopts this design philosophy by structuring its outputs into standardized PDF reports containing class probability distributions, recommended clinical follow-up actions, and transparent medical disclaimers.", space_after=6)
    add_p(doc, "[6] CheXNet: Radiologist-Level Pneumonia Detection on Chest X-Rays with Deep Learning: Pranav Rajpurkar, Jeremy Irvin, Kaylie Zhu, Brandon Yang, Hershel Mehta, Tony Duan, Daisy Ding, Aarti Bagul, et al., Stanford University, arXiv:1711.05225, 2017. Rajpurkar et al. introduced CheXNet, a 121-layer Dense Convolutional Network trained on ChestX-ray14, containing over 100,000 frontal chest radiographs. CheXNet outperformed practicing radiologists in detecting pneumonia using F1-score comparisons and demonstrated the efficacy of transfer learning and Class Activation Mappings (CAM). While focused on thoracic radiography rather than ophthalmology, this study provides vital methodological guidance on multi-label evaluation metrics, sensitivity-specificity trade-offs, and the imperative of validating medical AI models on held-out test distributions.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 14 (Doc Page 8) ====================
    add_section_heading(doc, "2.2 Comparative Analysis", space_before=0, space_after=4)
    add_p(doc, "Table 2.2 compares the approaches discussed above with the proposed VisionCare framework on the aspects that matter for this project.", space_after=6)
    add_table_caption(doc, "Table 2.2 Comparison of existing approaches with VisionCare")
    
    comp_headers = [
        "Research Paper",
        "Traditional Clinical Screening",
        "Tele-Ophthalmology / Cloud-only AI",
        "Portable / Edge AI Retinal Imaging",
        "VisionCare (Proposed)"
    ]
    comp_data = [
        [
            "[1] Wankhede and Bhusari (2025)",
            "Desktop fundus camera in specialized clinic.",
            "Post-capture cloud offloading planned.",
            "Raspberry Pi with 20D lens; YOLO11x 4-class model.",
            "Vision Transformer (ViT Base) 5-class triage with clinic software."
        ],
        [
            "[2] Gulshan et al. (2016)",
            "Tabletop clinical fundus photography.",
            "Centralized high-performance cloud CNN inference.",
            "Not supported; requires server infrastructure.",
            "Edge-compatible modular API with local PyTorch inference."
        ],
        [
            "[3] Ting et al. (2019)",
            "Manual specialist biomicroscopy & OCT.",
            "Surveys cloud-hosted ophthalmic AI platforms.",
            "Identifies edge devices as emerging future need.",
            "Standardized CLAHE & circular masking pipeline on edge/server."
        ],
        [
            "[4] Zhou et al. (2019)",
            "Not addressed (edge computing survey).",
            "Centralized cloud data processing paradigm.",
            "Theoretical framework for edge-device AI inference.",
            "Implemented 3-tier architecture with FastAPI and PostgreSQL."
        ],
        [
            "[5] Sharma and Gupta (2024)",
            "Hospital OCT clinical diagnostic workflow.",
            "Complex two-stage cloud segmentation model.",
            "Machine learning-based workload prediction in edge/fog.",
            "Patient-linked triage with automated ReportLab PDF reports."
        ],
        [
            "VisionCare (Proposed)",
            "Bypasses bulky clinical hardware barrier.",
            "RESTful API enables flexible on-premise or cloud hosting.",
            "Proposed Raspberry Pi non-contact imaging concept.",
            "Full working platform: React web UI, Flutter app, ViT model, PDF reports."
        ]
    ]
    t_comp = doc.add_table(rows=len(comp_data) + 1, cols=5)
    t_comp.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_comp)
    col_w_comp = [Inches(1.2), Inches(1.2), Inches(1.2), Inches(1.3), Inches(1.3)]
    for c_idx, h_text in enumerate(comp_headers):
        cell = t_comp.cell(0, c_idx)
        cell.width = col_w_comp[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.05
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(comp_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_comp.cell(r_idx + 1, c_idx)
            cell.width = col_w_comp[c_idx]
            set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0 or r_idx == len(comp_data) - 1))
    doc.add_page_break()

    # ==================== PAGE 15 (Doc Page 9) ====================
    add_section_heading(doc, "2.3 Summary", space_before=0, space_after=8)
    add_p(doc, "The literature establishes that moving computation and storage closer to clinical screening devices reduces latency and backhaul traffic, that the local server tier sits naturally between portable acquisition devices and centralized health clouds, and that standardized preprocessing and neural inference are the two main levers available to a clinic node. The key referenced papers demonstrate that automated image analysis significantly improves early detection sensitivity, that busy field screening outposts require robust queue management, and that ophthalmic decision support is moving rapidly towards transformer-based deep learning methods. Many existing academic solutions, however, rely on theoretical simulation, closed proprietary datasets, or specialized laboratory apparatus, making them difficult to deploy in community public health settings.", space_after=10)
    add_p(doc, "The literature therefore reveals a distinct gap between abstract algorithmic models and a self-contained, deployable digital health platform that primary clinics can operate on accessible computing hardware. VisionCare fills this gap by combining a proposed portable non-contact optical acquisition arrangement, an automated CLAHE and circular masking preprocessing pipeline, a PyTorch Vision Transformer classifier, relational PostgreSQL storage, automated ReportLab PDF screening reports, and live web and mobile dashboards in one configuration-driven framework that has actually been built and verified.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 16 (Doc Page 10) ====================
    add_chapter_heading(doc, "CHAPTER 3", "SYSTEM REQUIREMENTS")
    add_p(doc, "This chapter lists what is required to build and run VisionCare. The requirements are grouped into software, hardware, functional and non-functional requirements.", space_after=6)
    add_section_heading(doc, "3.1 Software Requirements", space_before=6, space_after=3)
    add_p(doc, "The following software requirements are necessary for the development and implementation of the proposed system:", space_after=6)
    add_p(doc, "Operating System: A 64-bit operating system such as Windows 10, Windows 11, or Ubuntu Linux 22.04 LTS is required on host workstations. For the proposed edge acquisition controller, Raspberry Pi OS (64-bit Debian Bookworm) provides native hardware camera support.", space_after=4)
    add_p(doc, "Programming Language: Python 3.10 or above is used as the primary programming language for developing the backend service, deep learning inference, image preprocessing, and database integration.", space_after=4)
    add_p(doc, "Web Framework and Server: FastAPI (version 0.111.0 or above) is used for developing the backend REST API, while Uvicorn (version 0.30.1 or above) is used as the ASGI server to run the application.", space_after=4)
    add_p(doc, "Deep Learning Framework: PyTorch (version 2.1.0 or above) and timm (version 0.9.0 or above) are used for loading the Vision Transformer (ViT Base Patch16 224) model and executing neural classification.", space_after=4)
    add_p(doc, "Computer Vision Libraries: OpenCV (opencv-python-headless version 4.8.0 or above) and Pillow are used for cropping dark margins, CLAHE contrast enhancement, circular masking, and tensor resizing.", space_after=4)
    add_p(doc, "Relational Database: PostgreSQL (version 15 or above) is used as the persistent relational database, integrated with Python through SQLAlchemy and psycopg2-binary.", space_after=4)
    add_p(doc, "Data Validation: Pydantic (version 2.7.0 or above) is used for validating request payloads and managing application schemas across API boundaries.", space_after=4)
    add_p(doc, "Security and Authentication: PyJWT is used for JSON Web Token creation and verification, while passlib with bcrypt provides secure password hashing.", space_after=4)
    add_p(doc, "PDF Generation: ReportLab (version 4.0.0 or above) is used for programmatically generating structured clinical PDF screening reports.", space_after=4)
    add_p(doc, "Client Frontend: React 18 with Vite is used for the healthcare worker web portal, and Flutter SDK (version 3.19 or above) powers the patient mobile app.", space_after=4)
    add_p(doc, "Network Requirements: A stable Wi-Fi or local area network (LAN) connection is required to establish communication between Edge devices, the backend server, and client applications.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 17 (Doc Page 11) ====================
    add_section_heading(doc, "3.2 Hardware Requirements", space_before=0, space_after=4)
    add_p(doc, "The following hardware requirements are necessary for the successful implementation and operation of the proposed system:", space_after=6)
    add_p(doc, "Proposed Edge Acquisition Unit: A Raspberry Pi 4 Model B single-board computer (quad-core ARM Cortex-A72 processor, 4 GB RAM) coupled with an 8-megapixel Raspberry Pi Camera Module V2 (Sony IMX219) or High Quality Camera (Sony IMX477). An optical condensing lens assembly (20D double aspheric lens) and a circular diffuse LED ring light provide retinal magnification and controlled non-mydriatic illumination (proposed hardware concept).", space_after=6)
    add_p(doc, "Host Processing Server: A laptop or workstation with a minimum quad-core processor (Intel Core i5/i7 or AMD Ryzen 5/7), 8 GB RAM (16 GB recommended), and network connectivity to client terminals. It is used to execute the FastAPI backend, host the PostgreSQL database, run PyTorch ViT inference, and compile PDF reports.", space_after=6)
    add_p(doc, "Healthcare Worker Terminal: Laptops, desktop PCs, or tablets with modern web browsers (Chrome, Firefox, Edge) and Wi-Fi connectivity. These machines allow healthcare workers to search and register patients, upload fundus images, review AI classifications, and inspect clinic statistics.", space_after=6)
    add_p(doc, "Patient Mobile Devices: Android smartphones (running Android 8.0 or above) or Apple iPhones with active Wi-Fi or cellular connectivity. These devices run the Flutter mobile application, allowing patients to inspect screening results and download PDF reports.", space_after=6)
    add_p(doc, "Network Infrastructure: A local Wi-Fi router or mobile hotspot is used to establish communication between Edge capture devices, the backend server, and client terminals across standard TCP/IP protocols.", space_after=6)
    add_p(doc, "Storage Allocation: A minimum of 20 GB of free SSD storage is required on the host server to maintain PostgreSQL database tables, uploaded retinal images, preprocessed tensors, and synthesized PDF screening reports.", space_after=6)
    add_p(doc, "Supporting Hardware: Standard input/output peripherals (monitors, keyboards, mice) for system administration and a 5V/3A rechargeable power supply for portable field operation.", space_after=6)
    add_p(doc, "Processor Architecture: Compatible 64-bit x86_64 or ARM64 multi-core processor capable of executing Vision Transformer matrix operations efficiently.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 18 (Doc Page 12) ====================
    add_section_heading(doc, "3.3 Functional Requirements", space_before=0, space_after=4)
    add_p(doc, "The proposed system consists of the following functional requirements:", space_after=4)
    add_p(doc, "FR1: The system shall provide secure authentication for healthcare workers and patients using bcrypt password hashing and JWT access tokens.", space_after=3)
    add_p(doc, "FR2: The healthcare worker shall be able to register new patients and update demographic profiles through the web portal.", space_after=3)
    add_p(doc, "FR3: The system shall accept retinal fundus image uploads (JPEG/PNG/BMP) and reject files exceeding 20 MB.", space_after=3)
    add_p(doc, "FR4: The backend shall execute automated biometric validation to verify that an uploaded photograph exhibits authentic retinal fundus characteristics.", space_after=3)
    add_p(doc, "FR5: The preprocessing pipeline shall automatically crop non-retinal black margins and resize the fundus image to 224 × 224 pixels.", space_after=3)
    add_p(doc, "FR6: The preprocessing pipeline shall apply CLAHE on the luminance channel to enhance local micro-vascular contrast.", space_after=3)
    add_p(doc, "FR7: The preprocessing pipeline shall apply a circular binary mask to eliminate irrelevant peripheral background noise.", space_after=3)
    add_p(doc, "FR8: The system shall normalize pixel intensities using pre-computed channel mean and standard deviation tensors.", space_after=3)
    add_p(doc, "FR9: The AI inference service shall load the PyTorch Vision Transformer (ViT Base Patch16 224) checkpoint into memory.", space_after=3)
    add_p(doc, "FR10: The model shall classify the retinal tensor across five categories: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and AMD.", space_after=3)
    add_p(doc, "FR11: The model shall output softmax confidence scores across all five diagnostic classes.", space_after=3)
    add_p(doc, "FR12: The backend shall persist scan records, image file paths, predicted labels, and confidence vectors in PostgreSQL.", space_after=3)
    add_p(doc, "FR13: The system shall automatically compile a standardized PDF screening report using ReportLab containing patient data, image, scores, and disclaimer.", space_after=3)
    add_p(doc, "FR14: The web portal shall render interactive dashboards showing patient counts, scan statistics, and disease distributions.", space_after=3)
    add_p(doc, "FR15: The Flutter mobile app shall authenticate registered patients and display their personalized scan history and downloadable reports.", space_after=3)
    add_p(doc, "FR16: The system shall enforce role-based access control, preventing cross-patient inspection of sensitive health records.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 19 (Doc Page 13) ====================
    add_section_heading(doc, "3.4 Non-Functional Requirements", space_before=0, space_after=4)
    add_p(doc, "The proposed system must satisfy the following non-functional requirements to ensure efficient, reliable, and user-friendly operation.", space_after=6)
    add_p(doc, "Performance: The complete screening workflow—including image validation, CLAHE preprocessing, ViT inference, and database persistence—shall execute within an average response latency of 1.5 to 2.0 seconds on standard CPU hardware. PDF reports shall compile in under 300 milliseconds.", space_after=6)
    add_p(doc, "Scalability: The architecture shall support concurrent clinic sessions through asynchronous FastAPI request handlers and PostgreSQL database connection pooling.", space_after=6)
    add_p(doc, "Portability: The software shall run on standard platforms supporting Python 3.10+ (Windows, Linux, macOS). The web interface shall function across modern browsers, and the Flutter app shall support Android and iOS.", space_after=6)
    add_p(doc, "Reliability: The backend shall implement comprehensive error handling. Malformed files, unreadable images, or database disconnects shall return informative HTTP error responses without crashing the server.", space_after=6)
    add_p(doc, "Security: Patient records and retinal scans shall be protected by cryptographic JWT tokens and bcrypt password hashing. Role-based access control shall strictly isolate patient data.", space_after=6)
    add_p(doc, "Usability: The healthcare dashboard shall offer intuitive drag-and-drop file uploads, clear diagnostic badges, and high-contrast views. The mobile app shall feature simplified one-tap PDF downloads.", space_after=6)
    add_p(doc, "Maintainability: The backend shall follow a modular service architecture with centralized configuration management in config.py, enabling seamless model swapping and parameter updates.", space_after=6)
    add_p(doc, "Cost: The software platform shall be developed entirely with open-source technologies, eliminating software licensing costs for public health screening deployments.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 20 (Doc Page 14) ====================
    add_chapter_heading(doc, "CHAPTER 4", "DEVELOPMENT TOOLS")
    add_section_heading(doc, "4.1 Environment", space_before=0, space_after=4)
    add_p(doc, "The following development tools and technologies are used for implementing and managing the proposed system:", space_after=6)
    add_p(doc, "Python 3.10+: Used as the primary programming language for implementing the backend API service, deep learning inference, image processing routines, and database operations. It provides high performance and extensive library support for medical artificial intelligence.", space_after=5)
    add_p(doc, "Visual Studio Code (VS Code): Used as the primary integrated development environment (IDE) for writing, editing, debugging, and managing the project code. Extensions such as Pylance, Python Debugger, and GitLens supported efficient development.", space_after=5)
    add_p(doc, "Pip: Used for installing and managing required Python packages and dependencies, ensuring that libraries such as FastAPI, PyTorch, timm, OpenCV, ReportLab, and SQLAlchemy are properly maintained.", space_after=5)
    add_p(doc, "PostgreSQL & pgAdmin: Used as the relational database engine and management console for defining schemas, managing migrations, and monitoring database transactions.", space_after=5)
    add_p(doc, "Node.js & Vite: Used for building and serving the React frontend web application with fast Hot Module Replacement (HMR) and optimized asset compilation.", space_after=5)
    add_p(doc, "Flutter SDK & Android Studio: Used for developing, compiling, and packaging the cross-platform patient mobile application into an Android Application Package (VisionCare.apk).", space_after=5)
    add_p(doc, "Git: Used for source code version control, modification tracking, and collaborative branch management throughout the project lifecycle.", space_after=5)
    add_p(doc, "Web Browser (with Developer Tools): Used to run and test the web application, inspect REST API JSON payloads, analyze network latencies, and debug frontend rendering.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 21 (Doc Page 15) ====================
    add_section_heading(doc, "4.2 Libraries", space_before=0, space_after=4)
    add_p(doc, "The backend and application services of VisionCare leverage a cohesive set of open-source libraries and modules:", space_after=6)
    add_p(doc, "FastAPI: Used as the web framework for developing high-performance REST APIs across all system endpoints.", space_after=4)
    add_p(doc, "Uvicorn: Used as the asynchronous server gateway interface (ASGI) server to host and run the FastAPI application.", space_after=4)
    add_p(doc, "PyTorch: Used as the deep learning framework for defining the Vision Transformer architecture and executing tensor inference.", space_after=4)
    add_p(doc, "Timm: Used for loading pretrained Vision Transformer backbones (vit_base_patch16_224) and model configurations.", space_after=4)
    add_p(doc, "OpenCV (cv2): Used for digital image processing tasks: BGR-to-RGB conversion, border thresholding, CLAHE contrast enhancement, and circular masking.", space_after=4)
    add_p(doc, "Pillow (PIL): Used for image file loading, format conversions, and PIL-to-tensor transformations in torchvision pipelines.", space_after=4)
    add_p(doc, "ReportLab: Used for programmatic PDF generation, creating formatted medical screening reports with images and score tables.", space_after=4)
    add_p(doc, "Pydantic: Used for request data validation, schema enforcement, and JSON response serialization.", space_after=4)
    add_p(doc, "SQLAlchemy: Used as the Object-Relational Mapping (ORM) library to manage PostgreSQL database interactions.", space_after=4)
    add_p(doc, "Psycopg2-binary: Used as the high-speed database driver connecting Python services to PostgreSQL.", space_after=4)
    add_p(doc, "PyJWT: Used for encoding and decoding cryptographic JSON Web Tokens signed with HMAC-SHA256 for role-based authentication.", space_after=4)
    add_p(doc, "Passlib & Bcrypt: Used for secure one-way password hashing to prevent plaintext credential exposure.", space_after=4)
    add_p(doc, "CORS Middleware: Used to govern Cross-Origin Resource Sharing between the React frontend and FastAPI backend.", space_after=4)
    add_p(doc, "Axios & Dio: HTTP client libraries used in the React web application and Flutter mobile app respectively for REST communication.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 22 (Doc Page 16) ====================
    add_section_heading(doc, "4.3 Hardware Modules", space_before=0, space_after=4)
    add_p(doc, "VisionCare does not need proprietary clinical electronics. Its hardware modules are accessible, commonly available devices, each playing a defined role, as shown in Table 4.3.", space_after=6)
    add_table_caption(doc, "Table 4.3 Hardware modules and their roles")
    
    hw_headers = ["Module", "Role"]
    hw_data = [
        [
            "Fog node laptop",
            "Hosts the FastAPI backend, PostgreSQL database, PyTorch ViT inference engine, and ReportLab PDF generator."
        ],
        [
            "Cloud host (laptop / PC)",
            "Runs centralized database backups, administrative reporting, and remote tele-ophthalmology endpoints."
        ],
        [
            "Wi-Fi adapter",
            "Provides local network connectivity between the client web/mobile terminals and the backend processing server."
        ],
        [
            "Smartphones / laptops",
            "Run the React web portal for healthcare workers and the Flutter mobile application for patients."
        ],
        [
            "IoT / sensor devices",
            "Acquires retinal photographs via camera sensor, 20D lens, and LED ring light (proposed acquisition hardware)."
        ],
        [
            "RAM (Memory)",
            "Provides high-speed temporary memory (8 GB+) for in-memory model caching, tensor buffers, and request pooling."
        ],
        [
            "Processor (CPU)",
            "Executes backend application logic, image preprocessing, ViT matrix operations, and PDF synthesis."
        ],
        [
            "Local storage",
            "Stores PostgreSQL relational tables, uploaded raw fundus images, preprocessed tensors, and generated PDF reports."
        ],
        [
            "Network router / Internet connection",
            "Provides network connectivity between client terminals, backend services, and external medical consultation links."
        ]
    ]
    t_hw = doc.add_table(rows=len(hw_data) + 1, cols=2)
    t_hw.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_hw)
    col_w_hw = [Inches(2.2), Inches(4.0)]
    for c_idx, h_text in enumerate(hw_headers):
        cell = t_hw.cell(0, c_idx)
        cell.width = col_w_hw[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
    for r_idx, row_vals in enumerate(hw_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_hw.cell(r_idx + 1, c_idx)
            cell.width = col_w_hw[c_idx]
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
    doc.add_page_break()

    return doc

print("build_pages_1_to_16 loaded successfully")
