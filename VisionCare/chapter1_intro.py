import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_builder_base import (
    add_p, add_bullet, add_chapter_heading, add_section_heading
)

def build_chapter1(doc):
    # ==================== PAGE 1 (Doc Page 1) ====================
    add_chapter_heading(doc, "CHAPTER 1", "INTRODUCTION")
    
    add_p(doc, "The human eye is one of the most critical sensory organs, and visual impairment dramatically affects individual independence, quality of life, educational attainment, and economic productivity. According to recent epidemiological studies by the World Health Organization (WHO), over 2.2 billion people globally suffer from near or distance vision impairment, and at least 1 billion of these cases could have been prevented or remain unaddressed. Chronic retinal pathologies such as diabetic retinopathy (DR), glaucoma, cataracts, and age-related macular degeneration (AMD) represent the leading contributors to irreversible blindness worldwide. These ocular conditions typically develop insidiously and progress gradually over extended periods without causing acute pain or noticeable visual symptoms in their initial phases [1]. Consequently, individuals frequently seek ophthalmic examination only after substantial, irreversible structural damage to the neurosensory retina or optic nerve has already occurred.", space_after=10)
    
    add_p(doc, "Conventional diagnostic workflows rely heavily on specialized, hospital-bound clinical instrumentation such as tabletop fundus cameras, optical coherence tomography (OCT) systems, and goldmann applanation tonometers. While highly precise, these desktop diagnostic instruments cost tens of thousands of dollars, require active pharmacological pupil dilation (mydriasis), and demand the manual operation of highly trained ophthalmic technicians. In rural, remote, and economically disadvantaged regions, the acute scarcity of certified ophthalmologists and the logistical challenge of accessing centralized tertiary healthcare centers leave vast segments of the population without timely screening [2][3]. The resulting diagnostic bottleneck causes many treatable ocular conditions to remain undetected until severe visual disability supervenes.", space_after=10)
    
    add_p(doc, "VisionCare addresses these structural disparities by introducing a portable, smart retinal screening platform that integrates edge computing, non-contact optical acquisition concepts, deep learning classification, and modern connected mobile workflows. VisionCare is engineered as an end-to-end healthcare system rather than an isolated machine learning model. The platform connects a proposed portable retinal imaging device with a high-performance backend application programming interface (API) built with Python and FastAPI, a PyTorch Vision Transformer (ViT Base Patch16 224) classifier, a persistent PostgreSQL relational store, and multi-platform client applications (a React web application for community healthcare workers and a Flutter mobile application for patients). By combining standardized image preprocessing, multi-class neural inference, automated ReportLab PDF screening report synthesis, and cryptographic role-based access control, VisionCare bridges the gap between field screening and clinical follow-up.", space_after=10)
    
    add_section_heading(doc, "1.1 Problem Statement", space_before=10, space_after=6)
    
    add_p(doc, "In existing public healthcare paradigms, regular retinal screening remains inaccessible to large rural and underserved populations. The primary barriers include the prohibitive capital cost of clinical fundus cameras, the severe geographical concentration of eye specialists in urban centers, and the absence of lightweight, portable screening tools suitable for primary healthcare workers. Furthermore, when patients do manage to obtain screening in ad-hoc health camps, records are frequently maintained on handwritten paper forms, leading to lost diagnostic histories, fragmented patient records, and the lack of automated preliminary triage to prioritize high-risk patients.", space_after=10)
    
    doc.add_page_break()
    
    # ==================== PAGE 2 (Doc Page 2) ====================
    add_p(doc, "At the same time, deploying deep learning algorithms in resource-constrained community settings presents significant engineering hurdles. Modern neural networks require standardized inputs, robust artifact removal, and secure transmission protocols to prevent data corruption. If raw, uncalibrated fundus photographs are fed into complex neural networks without appropriate preprocessing, specular glare, uneven illumination, and peripheral motion blur induce high rates of misclassification. Moreover, standalone AI algorithms operating in isolation fail to provide tangible medical utility unless seamlessly coupled with patient identity tracking, automated report generation, and direct patient access mechanisms.", space_after=10)
    
    add_p(doc, "The problem addressed by this project is therefore formulated as follows: to design, develop, and evaluate an accessible, self-contained retinal screening platform that combines a proposed portable non-contact optical acquisition arrangement with a robust software platform that standardizes retinal images, executes deep learning-based multi-condition triage using a Vision Transformer, securely persists patient scan records in a relational database, and delivers structured, patient-linked PDF screening reports to healthcare workers and patients across web and mobile interfaces.", space_after=12)
    
    add_section_heading(doc, "1.2 Motivation", space_before=10, space_after=6)
    
    add_p(doc, "Several critical clinical and technological observations motivated the development of VisionCare:", space_after=8)
    
    add_bullet(doc, "Preventing Irreversible Visual Impairment.", "Over 80% of visual impairment resulting from diabetic retinopathy and glaucoma can be prevented or mitigated through early detection and prompt therapeutic intervention. Establishing an accessible screening tier enables timely specialist referral before permanent blindness occurs.")
    
    add_bullet(doc, "Democratizing Diagnostic Technology.", "Traditional ophthalmic equipment is capital-intensive and geographically restricted. Developing an edge-compatible acquisition concept paired with lightweight, open-source software significantly lowers economic and operational barriers for rural health centers and mobile screening camps.")
    
    add_bullet(doc, "Integrated Clinic-to-Patient Workflow.", "Existing research in medical artificial intelligence overwhelmingly focuses on standalone model benchmarks while ignoring end-to-end data delivery. VisionCare integrates patient registration, image capture, automated preprocessing, neural inference, and mobile report delivery into a single unified architecture.")
    
    add_bullet(doc, "Standardized Retinal Image Preprocessing.", "Field fundus photography suffers from lighting variations and peripheral artifacts. Incorporating Contrast Limited Adaptive Histogram Equalization (CLAHE) and circular masking directly into the ingestion pipeline ensures uniform image representations matching training distributions.")
    
    add_bullet(doc, "Architectural Modularity and Extensibility.", "Decoupling the frontend user interfaces, backend API services, and AI inference engines via RESTful protocols enables independent optimization, testing, and future hardware integration without disrupting overall system operation.")
    
    add_bullet(doc, "Patient Empowerment and Data Continuity.", "Allowing patients to securely access their historical screening records and formatted PDF reports via a dedicated mobile application fosters proactive health management and facilitates informed clinical consultations with secondary eye specialists.")
    
    doc.add_page_break()
    
    # ==================== PAGE 3 (Doc Page 3) ====================
    add_section_heading(doc, "1.3 Objectives", space_before=0, space_after=6)
    
    add_p(doc, "The primary objectives of the VisionCare project are:", space_after=8)
    
    add_bullet(doc, "Hardware Concept Formulation:", "To design a portable, non-contact optical retinal imaging arrangement combining a Raspberry Pi 4 Model B, a camera sensor, a 20D double aspheric condensing lens, and controlled diffuse LED illumination for non-mydriatic eye examination.")
    
    add_bullet(doc, "Standardized Image Preprocessing Pipeline:", "To engineer an automated image standardization pipeline utilizing OpenCV and Pillow that performs boundary cropping, 224 × 224 pixel resizing, CLAHE local contrast enhancement, circular masking, and tensor normalization.")
    
    add_bullet(doc, "Multi-Class Vision Transformer Integration:", "To deploy a PyTorch Vision Transformer (ViT Base Patch16 224) classifier configured to categorize retinal images into five diagnostic categories: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and Age-related Macular Degeneration (AMD).")
    
    add_bullet(doc, "High-Performance RESTful Backend Architecture:", "To develop an asynchronous backend API using Python, FastAPI, and Uvicorn that orchestrates image ingestion, biometric fundus verification, model inference, and report compilation.")
    
    add_bullet(doc, "Relational Data Persistence and Security:", "To design and implement a structured PostgreSQL database storing user credentials, patient demographic records, scan references, and multi-class confidence vectors with role-based JWT authentication.")
    
    add_bullet(doc, "Healthcare-Worker Web Management Portal:", "To create a responsive web portal using React 18 and Vite providing healthcare workers with patient selection, fundus upload, real-time inference visualization, and screening telemetry.")
    
    add_bullet(doc, "Patient-Facing Mobile Application:", "To build a cross-platform mobile application using Flutter and Dart that enables patients to securely authenticate, review personal screening histories, and download comprehensive PDF screening reports.")
    
    add_bullet(doc, "Automated Medical Report Generation:", "To implement an automated PDF report generation service using ReportLab that compiles patient metadata, fundus photographs, class confidence distributions, and formal clinical disclaimers.")
    
    add_section_heading(doc, "1.4 Scope", space_before=10, space_after=6)
    
    add_p(doc, "The scope of the VisionCare project encompasses the complete software design, architectural implementation, database modeling, and functional verification of a multi-tiered digital retinal screening platform. The software system provides full operational capabilities for user management, patient registration, fundus image upload, automated biometric verification, CLAHE contrast enhancement, circular masking, Vision Transformer inference across five diagnostic classes, PostgreSQL relational persistence, and automated PDF report compilation. Both web and mobile applications are fully realized and validated through end-to-end test scenarios.", space_after=10)
    
    add_p(doc, "In accordance with sound academic methodology, the boundary between implemented software and proposed physical hardware is strictly maintained. The optical retinal acquisition device—incorporating the Raspberry Pi, camera module, condensing lens, and LED illumination—is documented as a proposed hardware concept whose individual components have been cataloged; its physical mechanical integration, optical alignment, and clinical capture validation remain future work. Furthermore, the outputs produced by the VisionTransformer are explicitly treated as preliminary screening triage indicators rather than final clinical diagnoses, necessitating confirmation by licensed eye-care professionals.", space_after=10)
    
    doc.add_page_break()
    
    # ==================== PAGE 4 (Doc Page 4) ====================
    add_section_heading(doc, "1.5 Organization", space_before=0, space_after=8)
    
    add_p(doc, "The remainder of this report is organized into seven subsequent chapters, followed by future scope, references, and appendices:", space_after=10)
    
    add_bullet(doc, "Chapter 2 – Literature Survey:", "Reviews foundational and recent research across portable retinal imaging, deep learning in ophthalmology, edge intelligence, and clinical referral systems. It presents a detailed comparative analysis contrasting existing systems with VisionCare and establishes the research gap addressed by this work.")
    
    add_bullet(doc, "Chapter 3 – System Requirements:", "Specifies the complete software, hardware, functional (FR1 through FR16), and non-functional requirements governing system implementation, reliability, performance, security, and usability.")
    
    add_bullet(doc, "Chapter 4 – Development Tools:", "Details the development environments, software frameworks, programming languages, third-party libraries, and proposed hardware modules utilized throughout the project.")
    
    add_bullet(doc, "Chapter 5 – Design and Implementation:", "Presents the three-tier system architecture, module decomposition, PostgreSQL relational schema, mathematical formulations of the CLAHE preprocessing and ViT classification algorithms, system implementation details, and service startup snapshots.")
    
    add_bullet(doc, "Chapter 6 – Testing and Results:", "Describes the test methodology, functional test cases (TC1 to TC14), observed verification results, processing latency benchmarks, resource utilization metrics, and operational limitations.")
    
    add_bullet(doc, "Chapter 7 – Snapshots:", "Presents visual evidence of the physical hardware components, the end-to-end operational workflow, and user interface screenshots across web and mobile platforms.")
    
    add_bullet(doc, "Chapter 8 – Advantages, Disadvantages and Conclusion:", "Synthesizes the key operational advantages, technical limitations, potential applications, and concludes the project findings.")
    
    add_bullet(doc, "Future Scope, References and Appendices:", "Outlines planned future extensions, lists 13 comprehensive IEEE citations, and provides package dependencies, configuration parameters, and execution instructions.")
    
    doc.add_page_break()

print("Chapter 1 builder defined successfully")
