import os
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
    add_algorithm_box
)

def build_all_body_pages(doc):
    # ==================== PAGE 7 (Doc Page 1) ====================
    add_chapter_heading(doc, "CHAPTER 1", "INTRODUCTION")
    add_p(doc, "The number of devices that sense, compute and communicate has grown far beyond what centralised infrastructure was originally designed for. In healthcare applications, digital retinal cameras, smartphone adapters, and embedded edge sensors continuously generate high-resolution biomedical data, and the conventional approach has been to push all of it to a remote cloud for storage and diagnostic processing [1]. This model is simple to build but it places every request on the wide-area path to the data centre, which adds latency, consumes bandwidth and makes the whole service depend on a single remote location.", space_after=6)
    add_p(doc, "Fog computing addresses this by placing small computing and storage nodes close to the devices that need them, so that part of the work is done at the network edge and only the necessary traffic travels to the cloud [2][3]. VisionCare is a working three-tier retinal screening framework developed in this project. Its three tiers are the Edge/IoT tier (proposed portable optical acquisition units using a Raspberry Pi, camera sensor, 20D lens, and smartphones running a browser-based Edge Client), the Fog tier (clinic workstations hosting a local network and running a FastAPI service with in-memory deep learning inference) and the Cloud tier (a permanent origin store built on FastAPI, PostgreSQL, and ReportLab). Every service in the system is written in Python 3 and every dashboard is built with modern web technologies, so the complete framework can be deployed to a new clinic machine, configured through a single file and started within minutes.", space_after=6)
    add_p(doc, "The framework implements two ideas that together give the project its character. The first is an automated retinal image preprocessing algorithm: the edge node standardizes raw fundus captures through boundary cropping, 224 × 224 resizing, Contrast Limited Adaptive Histogram Equalization (CLAHE) for vascular contrast enhancement, and circular masking to suppress non-retinal artifacts. The second is transformer-based classification: a PyTorch Vision Transformer (ViT Base Patch16 224) model evaluates the normalized image and generates softmax confidence vectors across five diagnostic classes: Normal, Diabetic Retinopathy, Glaucoma, Cataract, and AMD. Around these two ideas the system adds biometric scan verification, role-based JWT access control, and real-time dashboards for clinics and patients.", space_after=6)
    add_section_heading(doc, "1.1 Problem Statement", space_before=6, space_after=3)
    add_p(doc, "In a typical IoT deployment, every sensor reading and every file request from a local device is served by a distant cloud server. When many devices in the same area request the same content, the identical data crosses the wide-area network again and again, response times depend on the quality of the internet link, and the cloud becomes both a bottleneck and a single point of failure. At the same time, a small edge machine cannot cache everything or accept unlimited work: if it blindly stores every file or processes every task, it exhausts its own memory, storage and CPU.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 8 (Doc Page 2) ====================
    add_p(doc, "The problem addressed by this project is therefore stated as follows: to design and implement a low-cost, self-contained fog computing framework that serves nearby IoT and edge devices from a local fog node, caches only the content that is genuinely popular, decides at run time whether a task should run on the fog node or in the cloud based on the node's current resource usage, restricts access to authorised local devices, and gives operators a real-time view of devices, resources and data flow across all tiers.", space_after=8)
    add_section_heading(doc, "1.2 Motivation", space_before=6, space_after=3)
    add_p(doc, "Several observations motivated this work:", space_after=4)
    add_bullet(doc, "Latency and bandwidth.", "Repeated requests for the same file from devices on one local network should not repeatedly travel to the cloud. A nearby node that remembers popular content can answer in a fraction of the time and removes redundant traffic from the wide-area link.")
    add_bullet(doc, "Limited edge resources.", "Fog nodes are ordinary machines with finite CPU, memory and disk. Caching and processing decisions must therefore be selective, which motivates threshold-based promotion and load-aware orchestration instead of cache-everything policies.")
    add_bullet(doc, "Accessibility of the technology.", "Many fog computing studies rely on simulators or specialised hardware. A framework that runs on common Windows laptops using the built-in Mobile Hotspot, open-source Python libraries and no external cloud account lowers the barrier for students, laboratories and small organisations.")
    add_bullet(doc, "Visibility and control.", "Operators need to know which devices are connected, how loaded each node is and where each request was served. Real-time dashboards built on WebSockets make this information immediately available.")
    add_bullet(doc, "Security at the edge.", "A fog node that opens a wireless network must make sure that only devices on that network can use its services; restricting access by subnet at the middleware layer is a simple and effective first line of control.")
    add_bullet(doc, "Scalability and flexibility.", "As the number of connected IoT devices increases, the system should be able to accommodate additional fog nodes and devices without major architectural changes. A configuration-driven framework allows new nodes to be added easily while maintaining efficient resource utilisation and service availability.")
    add_bullet(doc, "Reliability and service continuity.", "Depending entirely on a remote cloud server can interrupt services when internet connectivity is unstable. By handling requests locally at the fog layer and forwarding only necessary tasks to the cloud, AIRO-Fog aims to maintain faster and more reliable service for nearby devices.")
    doc.add_page_break()

    # ==================== PAGE 9 (Doc Page 3) ====================
    add_section_heading(doc, "1.3 Objectives", space_before=0, space_after=4)
    add_p(doc, "The objectives of the project are:", space_after=4)
    add_bullet(doc, "•", "To design and implement a three-tier Edge/IoT, Fog, and Cloud architecture with independent network-addressable services, where the Cloud acts as the permanent storage for files and sensor data using SQLite, while Fog nodes host local networks through Windows Mobile Hotspot, serve edge devices, and maintain local cache databases.", space_after=3)
    add_bullet(doc, "•", "To develop a popularity-based caching algorithm that promotes a file to the fog cache only after a configurable request threshold is crossed.", space_after=3)
    add_bullet(doc, "•", "To develop a resource-based orchestrator that uses CPU and memory thresholds to select between fog-local and direct cloud processing, while enabling device discovery through ARP and ping and enforcing access control using subnet (CIDR) restrictions in middleware.", space_after=3)
    add_bullet(doc, "•", "To provide a browser-based Edge Client with QR-code onboarding for uploading and retrieving files and for sending sensor data.", space_after=3)
    add_bullet(doc, "•", "To build real-time dashboards for the Cloud, each Fog node and a Main Dashboard using WebSockets, and to evaluate the working of the complete system.", space_after=6)
    add_section_heading(doc, "1.4 Scope", space_before=6, space_after=3)
    add_p(doc, "The scope of the AIRO-Fog project is to design and develop a three-tier computing framework consisting of Edge/IoT, Fog, and Cloud layers, where each layer performs specific tasks and communicates with the other layers through network-based services. The framework supports file retrieval and upload, sensor-data upload, popularity-based caching, resource-based task orchestration, device discovery, subnet-based access control, and system monitoring across a Cloud service and two or more Fog nodes running on Windows machines.The system aims to improve data accessibility and resource utilization by processing requests at the Fog layer whenever sufficient resources are available and forwarding them to the Cloud when required. It also identifies frequently requested files and stores them in the local Fog cache to reduce repeated Cloud communication. The framework is configuration-driven, with all network addresses and related settings maintained in a centralized configuration file, making the system easier to manage and extend. Therefore, adding a new Fog node involves copying the project code to another Windows machine and updating the corresponding network details in the configuration file.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 10 (Doc Page 4) ====================
    add_section_heading(doc, "1.5 Organization", space_before=0, space_after=6)
    add_p(doc, "The remainder of the report is organised as follows. Chapter 2 reviews the literature on cloud-centric IoT, edge and fog computing, caching and orchestration and compares existing approaches with AIRO-Fog. Chapter 3 lists the software, hardware, functional and non-functional requirements. Chapter 4 describes the development tools, libraries and hardware modules. Chapter 5 presents the architecture, module design, database design, algorithms and implementation. Chapter 6 describes the test plan, results, performance evaluation and limitations. Chapter 7 presents snapshots of the components and the working system. Chapter 8 discusses advantages and disadvantages and concludes the report, followed by the future scope, references and appendices.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 11 (Doc Page 5) ====================
    add_chapter_heading(doc, "CHAPTER 2", "LITERATURE SURVEY")
    add_p(doc, "This chapter surveys the work on which AIRO-Fog builds. It moves from the cloud-centric model of IoT, through edge computing and cloudlets, to fog computing, and then to the two specific techniques used in the project: content caching and resource-aware task placement.", space_after=6)
    add_section_heading(doc, "2.1 Existing Systems", space_before=6, space_after=3)
    add_p(doc, "[1] AI-Driven Autonomous Systems for Optimal Management of Fog Computing Resources: Hind Mikram, Said El Kafhali IR2M Lab, Faculty of Sciences and Techniques, Hassan First University of Settat Settat, Morocco Emails: h.mikram@uhp.ac.ma , said.elkafhali@uhp.ac.ma. Fog and edge computing bring computing, network, and storage services closer to the source of data, effectively bridging the gap between cloud infrastructure and end devices. By shifting data processing, analytics, storage, and networking closer to host devices, this technology enables real-time data processing and decision-making. Even though fog and edge computing have fewer resources compared to cloud systems, they play a crucial role in time-sensitive applications. They offer location awareness, support for user mobility, real-time interactions, low latency, high scalability, and interoperability. The increasing number of IoT applications and the resource constraints in these environments have made efficient resource management essential. This has led to the adoption of AI and machine learning. AI-driven autonomous systems optimize resource provisioning, application deployment, task placement, and service management, thereby enhancing the overall efficiency and performance of fog computing systems. This paper delves into the fog computing system, exploring the integration of AI and highlighting the significant opportunities it presents for improving distributed computing systems", space_after=6)
    add_p(doc, "[2] Collaborative Cloud and Edge Computing for Latency Minimization Jinke Ren , Guanding Yu , Senior Member, IEEE, Yinghui He. By performing data processing at the network edge, mobile edge computing can effectively overcome the deficiencies of network congestion and long latency in cloud computing sys tems. To improve edge cloud efficiency with limited communication and computation capacities, we investigate the collaboration between cloud computing and edge computing, where the tasks of mobile devices can be partially processed at the edge node and at the cloud server. First, a joint communication and computation resource allocation problem is formulated to minimize the weighted-sum latency of all mobile devices. Then, the closed-form optimal tasks plitting strategy is derivedasa function of the normalized backhaul communication capacity and the normalized cloud computation capacity. Some interesting and useful insights for the", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 12 (Doc Page 6) ====================
    add_p(doc, "optimal task splitting strategy are also highlighted by analyzing four special scenarios. Based on this, we further transform the original joint communication and computation resource allocation problem into an equivalent convex optimization problem and obtain the closed-form computation resource allocation strategy by leveraging the convex optimization theory. Moreover, a necessary condition is also developed to judge whether a task should be processed at the corresponding edge node only, without offloading to the cloud server. Finally, simulation results confirm our theoretical analysis and demonstrate that the proposed collaborative cloud and edge computing scheme can evidently achieve a better delay performance than the conventional schemes.", space_after=6)
    add_p(doc, "[3] Fog Computing Bonomi et al. introduced fog computing as a highly virtualised platform that extends cloud services to the edge of the network and is characterised by low latency, location awareness, wide geographical distribution, mobility support and heterogeneity Chiang and Zhang give an overview of research opportunities that arise when fog is combined with IoT [3], and Dastjerdi and Buyya describe fog computing as a hierarchical layer between devices and cloud data centres that helps IoT realise its potential [7]. Yi et al. [8], Mouradian et al. [9] and Atlam et al. [10] provide surveys of concepts, applications, architectures and research challenges. The OpenFog Consortium published a reference architecture that formalises the layers and pillars of a fog system [11]. Aazam and Huh proposed a smart-gateway-based approach in which a fog layer between IoT devices and the cloud estimates the resources required by services.", space_after=6)
    add_p(doc, "[4] Offloading Mechanisms Based on Reinforcement Learning and Deep Learning Algorithms in the Fog Computing Environment: DEZHEEN H. ABDULAZEEZ 1ANDSHAVANK.ASKAR 2 1Department of Computer Science, University of Duhok, Duhok 42001, Iraq 2Erbil Technical Engineering College, Erbil Polytechnic University, Erbil 44001, Iraq Corresponding author: Dezheen H. Abdulazeez (dezheen.abdulazeez@gmail.com). Fog computing has emerged as a computing paradigm for resource-restricted Internet of things (IoT) devices to support time-sensitive and computationally intensive applications. Offloading can be utilized to transfer resource-intensive tasks from resource-limited end devices to a resource-rich fog or cloud layer to reduce end-to-end latency and enhance the performance of the system. However, this advantage is still challenging to achieve in systems with a high request rate because it leads to long queues of tasks in fog nodes and reveals inefficiencies in terms of delays. In this regard, reinforcement learning (RL) is a well-known method for addressing such decision-making issues. However, in large-scale wireless networks, both action and state spaces are complex and extremely extensive. Consequently, reinforcement learning techniques may not", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 13 (Doc Page 7) ====================
    add_p(doc, "be able to identify an efficient strategy within an acceptable time frame. Hence, deep reinforcement learning (DRL) was developed to integrate RL and deep learning (DL) to address this problem. This paper presents a systematic analysis of using RL or DRL algorithms to address offloading related issues in fog computing. First, the taxonomy of fog computing offloading mechanisms based on RL and DRL algorithms was divided into three major categories: value-based, policy-based, and hybrid based algorithms. These categories were then compared based on important features, including offloading problem formulation, utilized techniques, performance metrics, evaluation tools, case studies, their strengths and drawbacks, offloading directions, offloading mode, SDN-based architecture, and offloading decisions. Finally, the future research directions and open issues are discussed thoroughly.", space_after=6)
    add_p(doc, "[5] Cloudlets and Edge Computing: Satyanarayanan et al. proposed the cloudlet, a trusted, resource-rich computer or small cluster located close to mobile users that can be reached with low latency and that offloads work from the device and from the distant cloud [5]. Edge computing generalises this idea by performing computation at the network edge, close to the data source; Shi et al. discuss its vision, its advantages for response time and bandwidth, and its open challenges [4]. Mao et al. survey mobile edge computing from the communication perspective, covering offloading decisions and resource allocation [6].", space_after=6)
    add_p(doc, "[6] Centric IoT: Cloud computing, as defined by the U.S. National Institute of Standards and Technology. It provides on-demand network access to a shared pool of configurable computing resources [1]. In the classic IoT model, devices forward all of their data to such a cloud, which stores it and performs analytics. The model offers elastic capacity and central management, but every interaction pays the cost of the wide-area path, and applications that need quick local responses are affected by network delay and by outages of the uplink [4].", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 14 (Doc Page 8) ====================
    add_section_heading(doc, "2.2 Comparative Analysis", space_before=0, space_after=4)
    add_p(doc, "Table 2.2 compares the approaches discussed above with the proposed AIRO-Fog framework on the aspects that matter for this project.", space_after=6)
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

    # ==================== PAGE 15 (Doc Page 9) ====================
    add_section_heading(doc, "2.3 Summary", space_before=0, space_after=8)
    add_p(doc, "The literature establishes that moving computation and storage closer to devices reduces latency and backhaul traffic, that the fog layer sits naturally between devices and the cloud, and that caching and task placement are the two main levers available to a fog node. The three key papers add that offloading and task placement are the central decisions in fog computing: Ren et al. show that splitting work between edge and cloud lowers latency, Abdulazeez and Askar show that busy fog nodes develop queues that must be managed, and Mikram and El Kafhali show that resource management is moving from fixed heuristics towards adaptive, AI-driven methods. These solutions, however, rely on analytical models, simulation or trained agents, which makes them hard to reproduce on ordinary hardware.", space_after=10)
    add_p(doc, "The literature therefore shows a gap between these abstract models and a small, deployable system that a student laboratory can run on ordinary hardware. AIRO-Fog fills this gap by combining a threshold-based popularity cache, a resource-aware orchestrator, device discovery, subnet access control and live dashboards in one configuration-driven framework that has actually been built and run on separate machines.", space_after=0)
    doc.add_page_break()

    return doc

print("build_all_body_pages (part 1) loaded")
