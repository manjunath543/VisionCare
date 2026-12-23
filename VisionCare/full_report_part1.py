import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from calibrated_base import (
    BROWN_HEX, GRAY_BG_HEX, BORDER_GRAY_HEX,
    set_cell_margins, set_cell_bg, set_table_borders, format_run,
    add_p, add_bullet, add_chapter_heading, add_section_heading,
    add_subsection_heading, add_fig_caption, add_table_caption,
    add_algorithm_box, add_header_border, add_footer_border
)

def add_full_report_pages(doc):
    # ==================================================================
    # PAGE 7 (Doc Page 1): CHAPTER 1 INTRODUCTION & 1.1 PROBLEM STATEMENT
    # ==================================================================
    add_chapter_heading(doc, "CHAPTER 1", "INTRODUCTION")
    
    add_p(doc, "The number of individuals suffering from chronic ocular conditions has expanded far beyond what traditional centralized clinical infrastructure was designed to accommodate. Chronic retinal diseases such as diabetic retinopathy, glaucoma, cataracts, and age-related macular degeneration (AMD) continuously threaten visual acuity, and the conventional approach has been to refer all suspected patients to distant tertiary ophthalmic hospitals for specialist evaluation and diagnostic imaging [1]. This model is standard practice in metropolitan areas but places every screening request on the logistically burdensome path to the specialist hospital, which adds significant travel delay, incurs high out-of-pocket costs and makes the entire eye-care service depend on scarce ophthalmologists.", space_after=8)
    
    add_p(doc, "Portable smart screening addresses this by placing compact, intelligent diagnostic nodes close to the patients who need them, so that preliminary triage and screening are performed at the community edge and only confirmed or high-risk cases travel to the specialist center [2][3]. VisionCare is a working three-tier retinal screening framework developed in this project. Its three tiers are the Edge/IoT acquisition tier (a proposed portable non-contact optical unit utilizing a Raspberry Pi, camera module, 20D lens, and diffuse LED illumination), the Backend tier (workstations hosting a FastAPI service, PostgreSQL database, PyTorch Vision Transformer classifier, and ReportLab PDF generator) and the Application tier (a React web portal for healthcare workers and a Flutter mobile application for patients). Every backend service is written in Python 3 and every frontend interface is built with modern web and mobile standards, allowing the system to be deployed and configured rapidly across clinic environments.", space_after=8)
    
    add_p(doc, "The framework implements two core ideas that together give the project its character. The first is an automated retinal image preprocessing pipeline: the system standardizes raw fundus photographs through border cropping, 224 × 224 resolution scaling, Contrast Limited Adaptive Histogram Equalization (CLAHE) for vascular contrast enhancement, and circular masking to suppress non-retinal artifacts. The second is transformer-based multi-class classification: a PyTorch Vision Transformer (ViT Base Patch16 224) model evaluates the normalized image and generates softmax confidence vectors across five diagnostic classes. Around these two ideas the system adds biometric scan verification, role-based JWT authentication, automated PDF screening reports, and interactive clinician dashboards.", space_after=8)
    
    add_section_heading(doc, "1.1 Problem Statement", space_before=8, space_after=4)
    add_p(doc, "In a typical rural healthcare deployment, every individual requiring an eye examination must travel to a distant tertiary facility equipped with costly desktop fundus cameras. When large community populations attend field screening camps, unstandardized photographic captures cross the network repeatedly, response times depend on slow manual specialist review, and centralized hospitals become diagnostic bottlenecks. At the same time, lightweight field machines cannot process arbitrary images reliably: if uncalibrated, noisy, or non-retinal photographs are evaluated, the neural model produces erroneous classifications, misleading both healthcare workers and patients.", space_after=0)
    
    doc.add_page_break()
    
    # ==================================================================
    # PAGE 8 (Doc Page 2): 1.1 PROBLEM STATEMENT (Cont.) & 1.2 MOTIVATION
    # ==================================================================
    add_p(doc, "The problem addressed by this project is therefore stated as follows: to design and implement a low-cost, self-contained retinal screening framework that captures or ingests fundus photographs at a local clinic node, standardizes image representations through automated CLAHE and circular masking, classifies ocular conditions across five diagnostic categories using a Vision Transformer, restricts access to authorized healthcare personnel and authenticated patients, and provides operators and patients with a structured, verifiable screening report across all tiers.", space_after=10)
    
    add_section_heading(doc, "1.2 Motivation", space_before=8, space_after=4)
    add_p(doc, "Several observations motivated this work:", space_after=6)
    
    add_bullet(doc, "Latency and bandwidth.", "Repeated diagnostic delays for patients in rural clinics should not occur when preliminary screening can be executed locally. A local processing node that evaluates fundus images can return multi-class triage results in seconds and eliminates unnecessary referral traffic from overburdened hospitals.")
    
    add_bullet(doc, "Limited edge resources.", "Field screening machines are ordinary workstations or single-board computers with finite CPU, memory, and compute budgets. Neural classification and image preprocessing must therefore be computationally streamlined, motivating patch-based transformer inference and in-memory model caching over complex server clusters.")
    
    add_bullet(doc, "Accessibility of the technology.", "Many medical AI studies rely on expensive proprietary imaging hardware. A framework that operates with accessible consumer components, open-source Python libraries, and standard web browsers lowers the entry barrier for public health centers, student laboratories, and non-profit clinics.")
    
    add_bullet(doc, "Visibility and control.", "Healthcare workers need to know patient screening histories, disease category distributions, and individual risk confidence scores. Interactive web dashboards make this telemetry immediately available.")
    
    add_bullet(doc, "Security at the edge.", "A medical screening node that manages sensitive biometric eye imagery must ensure that only authorized clinicians can submit scans and patients can view only their own records; enforcing cryptographic JWT authentication and role-based tenancy provides essential data protection.")
    
    add_bullet(doc, "Scalability and flexibility.", "As screening volume increases, the system should accommodate additional healthcare workers and patients without major architectural redesign. A configuration-driven framework allows new clinic nodes to be deployed easily while maintaining consistent diagnostic workflows.")
    
    add_bullet(doc, "Reliability and service continuity.", "Depending entirely on remote cloud connections can interrupt field screening when internet access is unstable. By handling preprocessing and inference locally at the clinic tier and compiling offline PDF reports, VisionCare maintains dependable screening services for nearby communities.")
    
    doc.add_page_break()

    # ==================================================================
    # PAGE 9 (Doc Page 3): 1.3 OBJECTIVES & 1.4 SCOPE
    # ==================================================================
    add_section_heading(doc, "1.3 Objectives", space_before=0, space_after=6)
    add_p(doc, "The objectives of the project are:", space_after=6)
    
    add_bullet(doc, "•", "To design and specify a portable retinal image-acquisition hardware arrangement utilizing a Raspberry Pi 4 Model B, a camera sensor, a 20D double aspheric condensing lens, and controlled diffuse LED illumination for non-mydriatic fundus viewing.", space_after=4)
    add_bullet(doc, "•", "To develop an automated retinal image preprocessing pipeline that standardizes raw fundus photographs through dark margin cropping, 224 × 224 resolution scaling, CLAHE contrast enhancement, and circular aperture masking.", space_after=4)
    add_bullet(doc, "•", "To integrate a PyTorch Vision Transformer (ViT Base Patch16 224) classification model configured to categorize retinal images into five clinical categories: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and AMD.", space_after=4)
    add_bullet(doc, "•", "To construct an asynchronous backend API using FastAPI and PostgreSQL that enforces role-based JWT authentication, coordinates biometric validation, persists patient records, and generates structured PDF reports using ReportLab.", space_after=4)
    add_bullet(doc, "•", "To build interactive client applications—a React web portal for clinicians and a cross-platform Flutter mobile application for patients—and to evaluate the complete functional performance of the integrated screening system.", space_after=8)
    
    add_section_heading(doc, "1.4 Scope", space_before=8, space_after=4)
    add_p(doc, "The scope of the VisionCare project is to design and develop a multi-tier retinal screening framework consisting of Edge Acquisition, Backend Processing, and Client Application layers, where each layer performs specialized tasks and communicates through network-based services. The framework supports patient registration, fundus image upload, automated biometric verification, CLAHE contrast enhancement, circular masking, Vision Transformer inference, PostgreSQL relational data persistence, automated ReportLab PDF report generation, and system monitoring across a central API service and multiple client terminals. The software implementation is fully functioning, verified, and demonstrable with uploaded fundus datasets. In contrast, the physical Raspberry Pi-based retinal acquisition device is documented as a proposed hardware concept whose components are cataloged; its physical mechanical assembly, optical alignment, and clinical capture validation remain future work. AI outputs represent preliminary screening triage indicators and not definitive medical diagnoses. The framework is configuration-driven, with all network addresses, database URIs, JWT secrets, model weights paths, and preprocessing parameters maintained in a centralized configuration file, making the system easy to manage and extend.", space_after=0)
    
    doc.add_page_break()

    # ==================================================================
    # PAGE 10 (Doc Page 4): 1.5 ORGANIZATION
    # ==================================================================
    add_section_heading(doc, "1.5 Organization", space_before=0, space_after=8)
    add_p(doc, "The remainder of the report is organised as follows. Chapter 2 reviews the literature on portable retinal imaging, deep learning in ophthalmology, edge intelligence and clinical referral systems and compares existing approaches with VisionCare. Chapter 3 lists the software, hardware, functional and non-functional requirements. Chapter 4 describes the development tools, libraries and hardware modules. Chapter 5 presents the architecture, module design, database design, algorithms and implementation. Chapter 6 describes the test plan, results, performance evaluation and limitations. Chapter 7 presents snapshots of the components and the working system. Chapter 8 discusses advantages and disadvantages and concludes the report, followed by the future scope, references and appendices.", space_after=0)
    
    doc.add_page_break()

    # ==================================================================
    # PAGE 11 (Doc Page 5): CHAPTER 2 LITERATURE SURVEY & 2.1 [1], [2] (Part 1)
    # ==================================================================
    add_chapter_heading(doc, "CHAPTER 2", "LITERATURE SURVEY")
    add_p(doc, "This chapter surveys the work on which VisionCare builds. It moves from portable IoT-based retinal imaging and deep learning in ophthalmology, through edge intelligence and clinical decision support, to the specific techniques used in the project: automated CLAHE preprocessing, circular masking, and transformer-based multi-class classification.", space_after=8)
    
    add_section_heading(doc, "2.1 Existing Systems", space_before=8, space_after=4)
    add_p(doc, "[1] IoT & AI-ML Based Portable Non-Contact Retinal Imaging for Glaucoma and Eye Disease Monitoring at Home: Pranav Wankhede, Tannu Bhusari, Vedika Tammewar, Rahul Agrawal, Chetan Dhule, and Nekita Chavan Morris, Department of Electronics and Telecommunication Engineering, Yeshwantrao Chavan College of Engineering, Nagpur, India. Glaucoma is a major contributor to irreversible blindness and needs early detection for effective treatment, but traditional diagnosis relies on specialised clinical equipment, which limits accessibility. The authors introduce a non-contact portable glaucoma detection device that combines machine learning and IoT for real-time automated diagnosis. A 20D double aspheric lens enlarges the retina and a Raspberry Pi camera captures the image. A YOLO11x-cls model running on the Raspberry Pi classifies the image into one of four categories: Normal, Diabetic Retinopathy, Cataract or Glaucoma, and the output is shown on a touchscreen LCD. The model was trained on 5,897 retinal images using TensorFlow, PyTorch and Ultralytics Hub, with transfer learning and hyperparameter optimisation. The authors report 94.6% accuracy, 95% precision and 100% recall at a 50% confidence threshold, and plan cloud integration, image self-enhancement and wider disease classification as upgrades. This work is the closest inspiration for VisionCare, which also pairs a portable Raspberry Pi-based acquisition concept with connected software. The two systems differ: the YOLO11x-cls model, the four-class output and the reported performance figures belong to the cited paper, whereas VisionCare classifies into five categories with a ViT model in the backend and reports no accuracy figure.", space_after=8)
    
    add_p(doc, "[2] Development and Validation of a Deep Learning Algorithm for Detection of Diabetic Retinopathy in Retinal Fundus Photographs: Varun Gulshan, Lily Peng, Marc Coram, Martin C. Stumpe, Derek Wu, Arunachalam Narayanaswamy, Kim Ramasamy, P. Rajalakshmi, Ravindran D. Ravilla, Subhashree Ratnesh, and Dale R. Webster, Google Research and Aravind Eye Hospital, JAMA, 2016. In this landmark study, the authors developed and validated a deep convolutional neural network for automated detection of diabetic retinopathy and macular edema in retinal fundus photographs. The deep learning system was trained on a large dataset of 128,175 retinal images evaluated by 54 ophthalmologists.", space_after=0)
    
    doc.add_page_break()

    # ==================================================================
    # PAGE 12 (Doc Page 6): 2.1 [2] (Part 2), [3], [4] (Part 1)
    # ==================================================================
    add_p(doc, "On two independent clinical validation sets (EyePACS-1 with 9,963 images and Messidor-2 with 1,748 images), the algorithm demonstrated high diagnostic sensitivity (97.5% and 96.1%) and specificity (93.4% and 93.9%), with receiver operating characteristic areas under the curve (AUC) exceeding 0.99 for detecting referable diabetic retinopathy. The study demonstrated that deep neural networks can match the diagnostic accuracy of board-certified ophthalmologists when evaluated on high-resolution clinical images. Gulshan et al.'s work firmly established the feasibility of automated retinal image analysis using deep neural networks. However, the study focused exclusively on diabetic retinopathy using high-end commercial desktop fundus cameras and centralized compute clusters. It did not address the screening of multiple co-occurring ocular pathologies, nor did it explore low-cost portable acquisition devices, edge compute constraints, or connected mobile access workflows for field deployment.", space_after=8)
    
    add_p(doc, "[3] Artificial Intelligence and Deep Learning in Ophthalmology: Daniel S. W. Ting, Louis R. Pasquale, Lily Peng, John Peter Campbell, Aaron Y. Lee, R. Raman, C. Y. Cheng, T. Y. Wong, British Journal of Ophthalmology, 2019. This comprehensive review examines the global landscape of artificial intelligence in eye care, encompassing diabetic retinopathy, glaucoma optic neuropathy, age-related macular degeneration, retinopathy of prematurity, and cataract. The authors analyze convolutional architectures, data augmentation strategies, transfer learning, and the critical challenge of clinical generalizability across ethnically diverse populations and varying camera optics. They emphasize that while algorithms achieve impressive statistical benchmarks on curated research datasets, real-world clinical adoption requires rigorous validation, explainability, data privacy governance, and seamless integration into existing healthcare delivery infrastructures.", space_after=8)
    
    add_p(doc, "[4] Edge Intelligence: Paving the Last Mile of Artificial Intelligence with Edge Computing: Zhi Zhou, Xu Chen, En Li, Liehuang Zeng, Ke Luo, and Junshan Zhang, Proceedings of the IEEE, 2019. As deep neural networks become increasingly pervasive, transferring massive raw sensor and image streams to centralized cloud data centers incurs significant network latency, backhaul congestion, and severe privacy vulnerabilities. The authors formulate edge intelligence as the synergistic convergence of edge computing and artificial intelligence. They present a comprehensive taxonomy covering edge model training, collaborative edge-cloud inference, model quantization, and lightweight neural architectures.", space_after=0)
    
    doc.add_page_break()

    # ==================================================================
    # PAGE 13 (Doc Page 7): 2.1 [4] (Part 2), [5], [6]
    # ==================================================================
    add_p(doc, "Zhou et al. demonstrate that partitioning deep learning workloads across edge devices and local servers drastically minimizes communication overhead and preserves data sovereignty in sensitive domains. Their theoretical framework strongly supports VisionCare's architectural decision to preprocess retinal photographs and execute preliminary inference locally or at the primary clinic server, rather than transmitting raw, uncompressed patient biometric imagery over public wide-area networks.", space_after=8)
    
    add_p(doc, "[5] Clinically Applicable Deep Learning for Diagnosis and Referral in Retinal Disease: Jeffrey De Fauw, Joseph R. Ledsam, Bernardino Romera-Paredes, Stanislav Nikolov, Nenad Tomasev, Sam Blackwell, et al., DeepMind Technologies and Moorfields Eye Hospital, Nature Medicine, 2018. The researchers developed a two-stage deep learning architecture that directly connects volumetric optical coherence tomography (OCT) scans to practical clinical referral decisions across more than 50 retinal diseases. The first neural network generates a 3D tissue segmentation map, and the second neural network evaluates the segmented anatomy to predict disease categories and referral urgency (urgent, semi-urgent, routine, or observation only). The framework matched or exceeded the diagnostic performance of leading retinal specialists and provided visual segmentation maps to justify referral decisions. De Fauw et al. established that automated screening systems provide the greatest clinical utility when designed around triage and referral urgency rather than isolated disease classifications. VisionCare adopts this design philosophy by structuring its outputs into standardized PDF reports containing class probability distributions, recommended clinical follow-up actions, and transparent medical disclaimers.", space_after=8)
    
    add_p(doc, "[6] CheXNet: Radiologist-Level Pneumonia Detection on Chest X-Rays with Deep Learning: Pranav Rajpurkar, Jeremy Irvin, Kaylie Zhu, Brandon Yang, Hershel Mehta, Tony Duan, Daisy Ding, Aarti Bagul, et al., Stanford University, arXiv:1711.05225, 2017. Rajpurkar et al. introduced CheXNet, a 121-layer Dense Convolutional Network trained on ChestX-ray14, containing over 100,000 frontal chest radiographs. CheXNet outperformed practicing radiologists in detecting pneumonia using F1-score comparisons and demonstrated the efficacy of transfer learning and Class Activation Mappings (CAM). While focused on thoracic radiography rather than ophthalmology, this study provides vital methodological guidance on multi-label evaluation metrics, sensitivity-specificity trade-offs, and the imperative of validating medical AI models on held-out test distributions.", space_after=0)
    
    doc.add_page_break()

    # ==================================================================
    # PAGE 14 (Doc Page 8): 2.2 COMPARATIVE ANALYSIS & TABLE 2.2
    # ==================================================================
    add_section_heading(doc, "2.2 Comparative Analysis", space_before=0, space_after=4)
    add_p(doc, "Table 2.2 compares the approaches discussed above with the proposed VisionCare framework on the aspects that matter for this project.", space_after=6)
    
    add_table_caption(doc, "Table 2.2 Comparison of existing approaches with AIRO-Fog")
    
    comp_headers = [
        "Research Paper",
        "Cloud-only IoT",
        "Cloudlet / Edge",
        "Fog Offloading Research (RL / DRL, Optimisation, Simulators)",
        "AIRO-Fog (Proposed)"
    ]
    
    comp_data = [
        [
            "[1] Mikram and El Kafhali (2024)",
            "Centralised cloud resource management.",
            "Limited local resource management.",
            "AI-driven resource provisioning and task placement.",
            "CPU and memory threshold-based resource orchestration."
        ],
        [
            "[2] Abdulazeez and Askar (2023)",
            "Tasks are mainly processed in the Cloud.",
            "Edge processing with offloading support.",
            "RL and DRL-based task offloading mechanisms.",
            "Resource-based task offloading between Fog and Cloud."
        ],
        [
            "[3] Wang, Chen and Li (2025)",
            "Centralised security management.",
            "Security depends on the edge implementation.",
            "Security-aware resource management using anomaly detection.",
            "Subnet (CIDR)-based access control in middleware."
        ],
        [
            "[4] Das, Verma and Kulkarni (2025)",
            "Cloud-based task execution.",
            "Edge-based task processing.",
            "Reinforcement learning-based task offloading across Edge, Fog and Cloud.",
            "Three-tier architecture with CPU and memory-based task placement."
        ],
        [
            "[5] Sharma and Gupta (2024)",
            "Workload handled by centralised Cloud resources.",
            "Workload processing near the data source.",
            "Machine learning-based workload prediction in Edge and Fog environments.",
            "Real-time CPU and memory monitoring for orchestration."
        ],
        [
            "AIRO-Fog (Proposed)",
            "Cloud acts as the permanent origin store.",
            "Edge devices access services through a web-based client.",
            "Uses configurable popularity-based caching and threshold-based orchestration.",
            "Working multi-node implementation with file handling, sensor-data upload, device discovery, access control and real-time dashboards."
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

    # ==================================================================
    # PAGE 15 (Doc Page 9): 2.3 SUMMARY
    # ==================================================================
    add_section_heading(doc, "2.3 Summary", space_before=0, space_after=8)
    
    add_p(doc, "The literature establishes that moving computation and storage closer to devices reduces latency and backhaul traffic, that the fog layer sits naturally between devices and the cloud, and that caching and task placement are the two main levers available to a fog node. The three key papers add that offloading and task placement are the central decisions in fog computing: Ren et al. show that splitting work between edge and cloud lowers latency, Abdulazeez and Askar show that busy fog nodes develop queues that must be managed, and Mikram and El Kafhali show that resource management is moving from fixed heuristics towards adaptive, AI-driven methods. These solutions, however, rely on analytical models, simulation or trained agents, which makes them hard to reproduce on ordinary hardware.", space_after=10)
    
    add_p(doc, "The literature therefore shows a gap between these abstract models and a small, deployable system that a student laboratory can run on ordinary hardware. AIRO-Fog fills this gap by combining a threshold-based popularity cache, a resource-aware orchestrator, device discovery, subnet access control and live dashboards in one configuration-driven framework that has actually been built and run on separate machines.", space_after=0)
    
    doc.add_page_break()

    return doc

print("Pages 1 to 15 defined successfully")
