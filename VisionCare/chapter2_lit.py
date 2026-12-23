import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from report_builder_base import (
    add_p, add_chapter_heading, add_section_heading, add_table_caption,
    set_cell_margins, set_cell_bg, set_table_borders, format_run, GRAY_BG_HEX
)

def build_chapter2(doc):
    # ==================== PAGE 5 (Doc Page 5) ====================
    add_chapter_heading(doc, "CHAPTER 2", "LITERATURE SURVEY")
    
    add_p(doc, "This chapter surveys the foundational literature and contemporary research upon which VisionCare is constructed. The investigation traces the progression of ophthalmic screening from traditional desktop clinical imaging toward portable edge-assisted acquisition, explores deep learning architectures applied to fundus photography, examines edge intelligence paradigms, and evaluates clinical decision-support and referral workflows. Finally, a comparative analysis is presented that contrasts existing methodologies with the proposed VisionCare framework to elucidate the technical gap this work aims to bridge.", space_after=10)
    
    add_section_heading(doc, "2.1 Existing Systems", space_before=10, space_after=6)
    
    add_p(doc, "[1] IoT & AI-ML Based Portable Non-Contact Retinal Imaging for Glaucoma and Eye Disease Monitoring at Home: Pranav Wankhede, Tannu Bhusari, Vedika Tammewar, Rahul Agrawal, Chetan Dhule, and Nekita Chavan Morris, Department of Electronics and Telecommunication Engineering, Yeshwantrao Chavan College of Engineering, Nagpur, India. Glaucoma is a leading cause of irreversible blindness worldwide, mandating timely identification to prevent permanent visual impairment. Traditional diagnostic techniques rely on costly desktop optical apparatus available only in tertiary hospital settings. The authors introduce a non-contact portable glaucoma detection device that integrates machine learning and Internet of Things (IoT) technologies for real-time automated diagnosis. Their hardware prototype couples a 20D double aspheric condensing lens to enlarge the retina with a Raspberry Pi Camera Module. Retinal images are captured and processed on a Raspberry Pi using an Ultralytics YOLO11x-cls classification model, categorizing images into four classes: Normal, Diabetic Retinopathy, Cataract, or Glaucoma. Diagnostic inferences are displayed on a connected touchscreen LCD for immediate patient feedback. The model was trained on 5,897 retinal photographs using TensorFlow and PyTorch, with hyperparameter tuning yielding reported metrics of 94.6% accuracy, 95% precision, and 100% recall at a 50% confidence threshold. The authors outline future extensions incorporating cloud synchronization and self-enhancement filters.", space_after=10)
    
    add_p(doc, "This investigation serves as the closest foundational inspiration for VisionCare, as it demonstrates the conceptual viability of combining low-cost Raspberry Pi optical hardware with deep learning. However, several critical distinctions separate the two systems: while Wankhede et al. rely on a YOLO-based 4-class classifier, VisionCare implements a Vision Transformer (ViT Base Patch16 224) covering five classes (including Age-related Macular Degeneration). Furthermore, VisionCare distinguishes itself by engineering a complete clinic-to-patient software platform featuring role-based JWT security, relational PostgreSQL persistence, and automated PDF report compilation.", space_after=10)
    
    add_p(doc, "[2] Development and Validation of a Deep Learning Algorithm for Detection of Diabetic Retinopathy in Retinal Fundus Photographs: Varun Gulshan, Lily Peng, Marc Coram, Martin C. Stumpe, Derek Wu, Arunachalam Narayanaswamy, Kim Ramasamy, P. Rajalakshmi, Ravindran D. Ravilla, Subhashree Ratnesh, and Dale R. Webster, Google Research and Aravind Eye Hospital, JAMA, 2016. In this landmark study, the authors developed and clinically validated a deep convolutional neural network (CNN) for the automated detection of diabetic retinopathy and diabetic macular edema in retinal fundus images.", space_after=10)
    
    doc.add_page_break()
    
    # ==================== PAGE 6 (Doc Page 6) ====================
    add_p(doc, "The deep learning model was trained on a massive dataset comprising 128,175 retinal fundus images evaluated by a panel of 54 licensed ophthalmologists. On two independent clinical validation sets (EyePACS-1 with 9,963 images and Messidor-2 with 1,748 images), the algorithm demonstrated high diagnostic sensitivity (97.5% and 96.1%) and specificity (93.4% and 93.9%), with receiver operating characteristic areas under the curve (AUC) exceeding 0.99 for detecting referable diabetic retinopathy. The study demonstrated that deep neural networks can match the diagnostic accuracy of board-certified ophthalmologists when evaluated on high-resolution clinical images.", space_after=10)
    
    add_p(doc, "Gulshan et al.'s work firmly established the feasibility of automated retinal image analysis using deep neural networks. However, the study focused exclusively on diabetic retinopathy using high-end commercial desktop fundus cameras and centralized compute clusters. It did not address the screening of multiple co-occurring ocular pathologies, nor did it explore low-cost portable acquisition devices, edge compute constraints, or connected mobile access workflows for field deployment.", space_after=10)
    
    add_p(doc, "[3] Artificial Intelligence and Deep Learning in Ophthalmology: Daniel S. W. Ting, Louis R. Pasquale, Lily Peng, John Peter Campbell, Aaron Y. Lee, R. Raman, C. Y. Cheng, T. Y. Wong, British Journal of Ophthalmology, 2019. This comprehensive review examines the global landscape of artificial intelligence in eye care, encompassing diabetic retinopathy, glaucoma optic neuropathy, age-related macular degeneration, retinopathy of prematurity, and cataract. The authors analyze convolutional architectures, data augmentation strategies, transfer learning, and the critical challenge of clinical generalizability across ethnically diverse populations and varying camera optics. They emphasize that while algorithms achieve impressive statistical benchmarks on curated research datasets, real-world clinical adoption requires rigorous validation, explainability, data privacy governance, and seamless integration into existing healthcare delivery infrastructures.", space_after=10)
    
    add_p(doc, "[4] Edge Intelligence: Paving the Last Mile of Artificial Intelligence with Edge Computing: Zhi Zhou, Xu Chen, En Li, Liehuang Zeng, Ke Luo, and Junshan Zhang, Proceedings of the IEEE, 2019. As deep neural networks become increasingly pervasive, transferring massive raw sensor and image streams to centralized cloud data centers incurs significant network latency, backhaul congestion, and severe privacy vulnerabilities. The authors formulate edge intelligence as the synergistic convergence of edge computing and artificial intelligence. They present a comprehensive taxonomy covering edge model training, collaborative edge-cloud inference, model quantization, and lightweight neural architectures.", space_after=10)
    
    doc.add_page_break()
    
    # ==================== PAGE 7 (Doc Page 7) ====================
    add_p(doc, "Zhou et al. demonstrate that partitioning deep learning workloads across edge devices and local servers drastically minimizes communication overhead and preserves data sovereignty in sensitive domains. Their theoretical framework strongly supports VisionCare's architectural decision to preprocess retinal photographs and execute preliminary inference locally or at the primary clinic server, rather than transmitting raw, uncompressed patient biometric imagery over public wide-area networks.", space_after=10)
    
    add_p(doc, "[5] Clinically Applicable Deep Learning for Diagnosis and Referral in Retinal Disease: Jeffrey De Fauw, Joseph R. Ledsam, Bernardino Romera-Paredes, Stanislav Nikolov, Nenad Tomasev, Sam Blackwell, et al., DeepMind Technologies and Moorfields Eye Hospital, Nature Medicine, 2018. The researchers developed a two-stage deep learning architecture that directly connects volumetric optical coherence tomography (OCT) scans to practical clinical referral decisions across more than 50 retinal diseases. The first neural network generates a 3D tissue segmentation map, and the second neural network evaluates the segmented anatomy to predict disease categories and referral urgency (urgent, semi-urgent, routine, or observation only). The framework matched or exceeded the diagnostic performance of leading retinal specialists and provided visual segmentation maps to justify referral decisions.", space_after=10)
    
    add_p(doc, "De Fauw et al. established that automated screening systems provide the greatest clinical utility when designed around triage and referral urgency rather than isolated disease classifications. VisionCare adopts this design philosophy by structuring its outputs into standardized PDF reports containing class probability distributions, recommended clinical follow-up actions, and transparent medical disclaimers.", space_after=10)
    
    add_p(doc, "[6] CheXNet: Radiologist-Level Pneumonia Detection on Chest X-Rays with Deep Learning: Pranav Rajpurkar, Jeremy Irvin, Kaylie Zhu, Brandon Yang, Hershel Mehta, Tony Duan, Daisy Ding, Aarti Bagul, et al., Stanford University, arXiv:1711.05225, 2017. Rajpurkar et al. introduced CheXNet, a 121-layer Dense Convolutional Network trained on ChestX-ray14, containing over 100,000 frontal chest radiographs. CheXNet outperformed practicing radiologists in detecting pneumonia using F1-score comparisons and demonstrated the efficacy of transfer learning and Class Activation Mappings (CAM). While focused on thoracic radiography rather than ophthalmology, this study provides vital methodological guidance on multi-label evaluation metrics, sensitivity-specificity trade-offs, and the imperative of validating medical AI models on held-out test distributions.", space_after=10)
    
    doc.add_page_break()
    
    # ==================== PAGE 8 (Doc Page 8) ====================
    add_section_heading(doc, "2.2 Comparative Analysis", space_before=0, space_after=6)
    
    add_p(doc, "Table 2.2 compares the existing research literature with the proposed VisionCare framework across the technical and operational dimensions central to this project.", space_after=8)
    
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
            "[5] De Fauw et al. (2018)",
            "Hospital OCT clinical diagnostic workflow.",
            "Complex two-stage cloud segmentation model.",
            "Not supported; specialized clinical imaging.",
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
    
    # Header row
    for c_idx, h_text in enumerate(comp_headers):
        cell = t_comp.cell(0, c_idx)
        cell.width = col_w_comp[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.05
        r = p.add_run(h_text)
        format_run(r, size_pt=9.5, bold=True)
        
    # Data rows
    for r_idx, row_vals in enumerate(comp_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_comp.cell(r_idx + 1, c_idx)
            cell.width = col_w_comp[c_idx]
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=9.0, bold=(c_idx == 0 or r_idx == len(comp_data) - 1))
            
    doc.add_page_break()
    
    # ==================== PAGE 9 (Doc Page 9) ====================
    add_section_heading(doc, "2.3 Summary", space_before=0, space_after=8)
    
    add_p(doc, "The surveyed literature establishes three crucial principles. First, deep learning algorithms are capable of extracting subtle morphological features from retinal fundus imagery to detect vision-threatening diseases with high diagnostic sensitivity. Second, transitioning computation from distant cloud servers to edge devices and local clinic servers substantially mitigates bandwidth consumption, reduces latency, and addresses sensitive patient privacy mandates. Third, the primary clinical barrier in contemporary medical AI is not merely raw algorithmic classification accuracy, but rather the absence of an integrated, verifiable software and hardware workflow that links field image capture to structured patient health records and automated referral reports.", space_after=10)
    
    add_p(doc, "Existing studies overwhelmingly concentrate on either physical hardware assembly in isolation or purely algorithmic machine learning benchmarks executed on curated public datasets. Wankhede et al. demonstrate portable Raspberry Pi imaging but restrict classification to a 4-class model without persistent database records or patient mobile applications. Gulshan et al. and De Fauw et al. achieve remarkable diagnostic performance but require expensive clinical imaging hardware and centralized computing infrastructure that remain entirely out of reach for rural healthcare outposts.", space_after=10)
    
    add_p(doc, "VisionCare directly bridges this divide by synthesizing portable optical acquisition concepts, standardized CLAHE image preprocessing, PyTorch Vision Transformer multi-condition classification, secure PostgreSQL data persistence, automated ReportLab PDF report generation, and multi-client web and mobile interfaces into a single, cohesive, configuration-driven platform. By maintaining a transparent distinction between the fully verified software pipeline and the proposed optical acquisition hardware, VisionCare delivers a reliable, honest, and reproducible foundation for community-oriented ophthalmic screening support.", space_after=10)
    
    doc.add_page_break()

print("Chapter 2 builder defined successfully")
