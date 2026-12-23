import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from calibrated_base import (
    GRAY_BG_HEX, set_cell_margins, set_cell_bg, set_table_borders, format_run,
    add_p, add_bullet, add_chapter_heading, add_section_heading,
    add_subsection_heading, add_fig_caption, add_table_caption,
    add_algorithm_box
)

def build_pages_17_to_44(doc):
    # ==================== PAGE 23 (Doc Page 17) ====================
    add_chapter_heading(doc, "CHAPTER 5", "DESIGN AND IMPLEMENTATION")
    add_section_heading(doc, "5.1 Architecture", space_before=0, space_after=4)
    add_p(doc, "VisionCare follows a three-tier distributed architecture, consistent with the layered view of fog computing in the literature [7][11]. Fig 5.1 shows the complete architecture.", space_after=4)
    
    # Fig 5.1
    p_img51 = doc.add_paragraph()
    p_img51.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img51.paragraph_format.space_before = Pt(2)
    p_img51.paragraph_format.space_after = Pt(2)
    img51_path = "extracted_docx_imgs/img_2.png"
    if os.path.exists(img51_path):
        p_img51.add_run().add_picture(img51_path, width=Inches(5.0))
    add_fig_caption(doc, "Fig 5.1 Three-tier architecture of AIRO-Fog", space_before=2, space_after=4)
    
    add_p(doc, "Edge / IoT tier: Sensor devices send readings to their fog node, and smartphones and laptops use the browser-based Edge Client to get and upload files. Devices join the hotspot hosted by a fog node.", space_after=4)
    add_p(doc, "Fog tier: Each fog node is a Windows laptop that hosts its own Mobile Hotspot and runs a FastAPI service. It owns a local cache database (airo_fog_cache.db), a cache manager, an orchestrator, a resource monitor, a device-discovery task and a WebSocket broadcaster. It talks to the Cloud with HTTPX only when it has to.", space_after=4)
    add_p(doc, "Cloud tier: The cloud service is the origin store. It keeps every uploaded file and sensor record permanently in airo_cloud.db and serves the fog nodes and its own dashboard.", space_after=4)
    add_p(doc, "Main Dashboard: A separate FastAPI service polls every Fog node and the Cloud and presents the state of the entire network on one page. It provides a centralized view of connected devices, node health, resource utilisation, cache statistics and request distribution, helping operators monitor the complete fog network efficiently. The physical deployment of the services is shown in Fig 5.2.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 24 (Doc Page 18) ====================
    # Fig 5.2
    p_img52 = doc.add_paragraph()
    p_img52.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img52.paragraph_format.space_before = Pt(2)
    p_img52.paragraph_format.space_after = Pt(2)
    img52_path = "extracted_docx_imgs/img_3.png"
    if os.path.exists(img52_path):
        p_img52.add_run().add_picture(img52_path, width=Inches(2.5))
    add_fig_caption(doc, "Fig 5.2 Deployment topology: fog nodes with their own hotspots, the Cloud host and the\nMain Dashboard", space_before=2, space_after=4)
    
    add_p(doc, "The client-server pattern is repeated at several levels: phone to fog, fog to cloud, and dashboard to fog and cloud. Table 5.1 lists the communication channels used between the components.", space_after=4)
    add_table_caption(doc, "Table 5.1 Communication channels")
    
    comm_headers = ["From", "To", "Protocol", "Purpose"]
    comm_data = [
        ["Edge Client (browser)", "Fog node", "HTTP / REST (Fetch API)", "Get and upload files; send sensor data"],
        ["Fog node", "Cloud", "HTTP / REST (HTTPX)", "Fetch files on a cache miss; forward uploads and sensor data"],
        ["Fog node", "Fog dashboard", "WebSocket (/ws/dashboard)", "Live metrics, device list and request events"],
        ["Cloud", "Cloud dashboard", "WebSocket", "Live stored-data and request events"],
        ["Main Dashboard", "Fog nodes and Cloud", "HTTP polling (HTTPX)", "Collect status of all tiers"],
        ["Main Dashboard", "Browser", "WebSocket (/ws/live)", "Live combined view"]
    ]
    t_comm = doc.add_table(rows=len(comm_data) + 1, cols=4)
    t_comm.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_comm)
    col_w_comm = [Inches(1.5), Inches(1.3), Inches(1.4), Inches(2.0)]
    for c_idx, h_text in enumerate(comm_headers):
        cell = t_comm.cell(0, c_idx)
        cell.width = col_w_comm[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(comm_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_comm.cell(r_idx + 1, c_idx)
            cell.width = col_w_comm[c_idx]
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_section_heading(doc, "5.2 Module Design", space_before=6, space_after=3)
    add_p(doc, "The system is divided into modules with clear responsibilities. Fig 5.3 shows the internal structure of a fog node, and Table 5.2 summarises all modules.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 25 (Doc Page 19) ====================
    # Fig 5.3
    p_img53 = doc.add_paragraph()
    p_img53.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img53.paragraph_format.space_before = Pt(2)
    p_img53.paragraph_format.space_after = Pt(2)
    img53_path = "extracted_docx_imgs/img_1.png"
    if os.path.exists(img53_path):
        p_img53.add_run().add_picture(img53_path, width=Inches(4.6))
    add_fig_caption(doc, "Fig 5.3 Internal components of a Fog node Table 5.2 Summary of modules", space_before=2, space_after=4)
    
    add_table_caption(doc, "Table 5.2 Summary of modules")
    mod_headers = ["Module", "Located in", "Responsibility"]
    mod_data = [
        ["Edge Client", "Browser on the edge device", "HTML/CSS/JavaScript page for file get / upload; converts files to Base64 with FileReader and rebuilds downloads with Blob"],
        ["QR Onboarding", "Fog node", "Generates a QR code image pointing to the Edge Client address so a phone can join quickly"],
        ["Access-Control Middleware", "Fog node", "Checks each request's client IP against the hotspot subnet and rejects others"],
        ["REST API Layer", "Cloud, Fog, Main", "FastAPI routes with Pydantic validation"],
        ["Cache Manager", "Fog node", "Maintains request counters, looks up the local cache and promotes popular files"],
        ["Orchestrator", "Fog node", "Chooses fog-local or cloud processing from CPU and memory readings"],
        ["Resource Monitor", "Fog node, Cloud", "Collects CPU, memory, disk and network I/O using psutil"],
        ["Device Discovery", "Fog node", "Background task using ARP and ping to list devices on the hotspot"],
        ["Cloud Client", "Fog node, Main", "Asynchronous HTTPX calls to the Cloud and Fog nodes"],
        ["WebSocket Broadcaster", "Cloud, Fog, Main", "Pushes live updates to connected dashboards"],
        ["Origin Store", "Cloud", "Permanent SQLite storage of files and sensor data"],
        ["Configuration", "All services", "config.py holding every network address"]
    ]
    t_mod = doc.add_table(rows=len(mod_data) + 1, cols=3)
    t_mod.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_mod)
    col_w_mod = [Inches(1.8), Inches(1.8), Inches(2.6)]
    for c_idx, h_text in enumerate(mod_headers):
        cell = t_mod.cell(0, c_idx)
        cell.width = col_w_mod[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(mod_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_mod.cell(r_idx + 1, c_idx)
            cell.width = col_w_mod[c_idx]
            set_cell_margins(cell, top=25, bottom=25, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.0, bold=(c_idx == 0))
    doc.add_page_break()

    # ==================== PAGE 26 (Doc Page 20) ====================
    add_subsection_heading(doc, "5.2.1 Edge Client", space_before=0, space_after=3)
    add_p(doc, "The Edge Client is a single web page that runs in the browser of a phone or laptop. To upload, it reads the selected file with the FileReader API, converts it to Base64 and sends it as JSON to the fog node using the Fetch API. To download, it requests the file, receives the Base64 content and rebuilds the original file with the Blob API so the browser can save it. No framework or external script is used.", space_after=6)
    add_subsection_heading(doc, "5.2.2 Fog Node", space_before=4, space_after=3)
    add_p(doc, "The fog node is the core of the system. When a request arrives, the middleware first verifies the client address. The API layer then passes the request to the cache manager (for files) or to the orchestrator (for processing decisions). The cache manager consults the local cache database and, when needed, the cloud client. In parallel, background tasks monitor resources and discover devices and push the results to the dashboard over WebSocket.", space_after=6)
    add_subsection_heading(doc, "5.2.3 Cloud Service", space_before=4, space_after=3)
    add_p(doc, "The cloud service exposes the origin store through REST endpoints. It is the final authority for all files: a file that has never been requested before exists only there until a fog node caches it. The cloud has its own dashboard showing stored items and live activity.", space_after=6)
    add_subsection_heading(doc, "5.2.4 Main Dashboard", space_before=4, space_after=3)
    add_p(doc, "The Main Dashboard is a separate service that periodically polls the Cloud and every Fog node using HTTPX and shows their health and statistics together. This gives an operator a single place to see the entire network.", space_after=6)
    add_section_heading(doc, "5.3 Database Design", space_before=6, space_after=3)
    add_p(doc, "SQLite is used for all persistent data because it is embedded, needs no server process and stores a database in a single file. The cloud keeps one database, airo_cloud.db, as the permanent origin store. Each fog node keeps its own cache database, airo_fog_cache.db, which holds only the files promoted by the popularity algorithm. File content is stored in Base64 form, which is the same representation used on the wire in JSON. Fig 5.4 shows the logical schema and Table 5.3 describes the table", space_after=4)
    add_p(doc, "The database design ensures efficient data management across the Cloud and Fog tiers. The Cloud database maintains the original files and sensor records, while each Fog node maintains a separate local cache to store frequently accessed files. This separation reduces unnecessary cloud requests, improves data retrieval speed and supports efficient storage management across the network.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 27 (Doc Page 21) ====================
    # Fig 5.4
    p_img54 = doc.add_paragraph()
    p_img54.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img54.paragraph_format.space_before = Pt(2)
    p_img54.paragraph_format.space_after = Pt(2)
    img54_path = "extracted_docx_imgs/img_4.png"
    if os.path.exists(img54_path):
        p_img54.add_run().add_picture(img54_path, width=Inches(4.4))
    add_fig_caption(doc, "Fig 5.4 Logical database schema of the Cloud and Fog databases Table 5.3 Description\nof database tables", space_before=2, space_after=4)
    
    add_table_caption(doc, "Table 5.3 Description of database tables")
    db_headers = ["Table", "Database", "Description"]
    db_data = [
        ["Files", "airo_cloud.db", "Permanent copy of every uploaded file: name, Base64 content, size and upload time"],
        ["sensor_data", "airo_cloud.db", "Sensor readings forwarded by fog nodes: device, sensor type, value, fog node and time"],
        ["cached_files", "airo_fog_cache.db", "Files promoted to the local cache with their request count and caching time"],
        ["device_log", "Fog node", "Device events (for example a device joining or leaving the hotspot) as described by the DeviceLogEvent model"]
    ]
    t_db = doc.add_table(rows=len(db_data) + 1, cols=3)
    t_db.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_db)
    col_w_db = [Inches(1.8), Inches(1.8), Inches(2.6)]
    for c_idx, h_text in enumerate(db_headers):
        cell = t_db.cell(0, c_idx)
        cell.width = col_w_db[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(db_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_db.cell(r_idx + 1, c_idx)
            cell.width = col_w_db[c_idx]
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_p(doc, "The three Pydantic models used at the API boundary correspond to these tables: SensorUpload (a sensor reading sent by a device), FileUpload (a file name and its Base64 content) and DeviceLogEvent (an event about a device on the network).", space_before=4, space_after=4)
    add_section_heading(doc, "5.4 Algorithms", space_before=6, space_after=3)
    add_p(doc, "The following sections describe the algorithms and their working principles.", space_after=3)
    add_subsection_heading(doc, "5.4.1 Popularity-Based Caching", space_before=3, space_after=2)
    add_p(doc, "The fog node keeps, for every file name, a count of how many times the file has been requested. A file is stored in the local cache only when this count reaches the configurable threshold T. Files that are requested rarely are therefore never copied, which keeps the limited fog storage for content that is actually popular. The promotion condition is", space_after=3)
    
    p_eq1 = doc.add_paragraph()
    p_eq1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq1.paragraph_format.space_before = Pt(3)
    p_eq1.paragraph_format.space_after = Pt(3)
    p_eq1.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq1 = p_eq1.add_run("cache(F) = 1 if count(F) ≥ T, else 0\t(5.1)")
    format_run(r_eq1, italic=True)
    add_p(doc, "Fig 5.5 shows the complete request flow, and the pseudocode of the algorithm follows.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 28 (Doc Page 22) ====================
    # Fig 5.5
    p_img55 = doc.add_paragraph()
    p_img55.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img55.paragraph_format.space_before = Pt(2)
    p_img55.paragraph_format.space_after = Pt(2)
    img55_path = "extracted_docx_imgs/img_5.png"
    if os.path.exists(img55_path):
        p_img55.add_run().add_picture(img55_path, width=Inches(3.2))
    add_fig_caption(doc, "Fig 5.5 Flowchart of the popularity-based caching algorithm", space_before=2, space_after=4)
    
    alg1_lines = [
        "Algorithm 1: HandleFileRequest(F, client_ip)",
        "1.  if client_ip not in hotspot_subnet then return 403",
        "2.  count[F] <- count[F] + 1",
        "3.  if F in local_cache then",
        "4.      return local_cache[F]                  // cache hit",
        "5.  data <- fetch_from_cloud(F)                // cache miss",
        "6.  if count[F] >= T then",
        "7.      local_cache[F] <- data                 // promote to cache",
        "8.  return data"
    ]
    add_algorithm_box(doc, alg1_lines)
    
    add_subsection_heading(doc, "5.4.2 Resource-Based Orchestration", space_before=6, space_after=3)
    add_p(doc, "The orchestrator reads the current CPU and memory utilisation of the fog node with psutil. If both are below their configured thresholds, the task is handled on the fog node; otherwise it is forwarded directly to the cloud so that an overloaded fog node does not become a bottleneck. The rule is", space_after=3)
    
    p_eq2 = doc.add_paragraph()
    p_eq2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq2.paragraph_format.space_before = Pt(3)
    p_eq2.paragraph_format.space_after = Pt(3)
    p_eq2.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq2 = p_eq2.add_run("place(task) = FOG if CPU < T_cpu and MEM < T_mem, else CLOUD\t(5.2)")
    format_run(r_eq2, italic=True)
    
    add_p(doc, "The CPU and memory thresholds are configurable through the system configuration file. This allows the orchestrator to adjust task placement according to the available resources of each fog node, helping maintain balanced resource utilisation and prevent overloading.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 29 (Doc Page 23) ====================
    alg2_lines = [
        "Algorithm 2: Orchestrate(task)",
        "1.  cpu <- psutil.cpu_percent()",
        "2.  mem <- psutil.virtual_memory().percent",
        "3.  if cpu < T_cpu and mem < T_mem then",
        "4.      return process_on_fog(task)",
        "5.  else",
        "6.      return forward_to_cloud(task)",
        "7.  publish(decision, cpu, mem) to dashboards"
    ]
    add_algorithm_box(doc, alg2_lines)
    
    # Fig 5.6
    p_img56 = doc.add_paragraph()
    p_img56.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img56.paragraph_format.space_before = Pt(2)
    p_img56.paragraph_format.space_after = Pt(2)
    img56_path = "extracted_docx_imgs/img_6.png"
    if os.path.exists(img56_path):
        p_img56.add_run().add_picture(img56_path, width=Inches(2.6))
    add_fig_caption(doc, "Fig 5.6 Flowchart of resource-based orchestration", space_before=2, space_after=4)
    
    add_subsection_heading(doc, "5.4.3 Subnet-Based Access Control and Device Discovery", space_before=4, space_after=3)
    add_p(doc, "The fog node determines its hotspot network from its own interface address and mask and expresses it as a CIDR block.The middleware allows a request only if the client address lies inside this block, using the ipaddress module, as in", space_after=3)
    
    p_eq3 = doc.add_paragraph()
    p_eq3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq3.paragraph_format.space_before = Pt(3)
    p_eq3.paragraph_format.space_after = Pt(3)
    p_eq3.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq3 = p_eq3.add_run("allow(ip) = 1 if ip ∈ network(local_ip / mask), else 0\t(5.3)")
    format_run(r_eq3, italic=True)
    
    add_p(doc, "These mechanisms improve network security and visibility by restricting access to devices within the fog node's hotspot subnet and automatically tracking device connection and disconnection events.", space_after=3)
    add_p(doc, "Device discovery runs as an asyncio background task. It executes the operating-system ARP command and ping, parses the output according to the detected platform, and compares the result with the previous list to log devices that joined or left. The ARP table maps IP addresses to hardware addresses on the local segment, and IP addresses on the hotspot are handed out by DHCP. Fig 5.7 shows both flows.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 30 (Doc Page 24) ====================
    # Fig 5.7
    p_img57 = doc.add_paragraph()
    p_img57.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img57.paragraph_format.space_before = Pt(2)
    p_img57.paragraph_format.space_after = Pt(2)
    img57_path = "extracted_docx_imgs/img_7.png"
    if os.path.exists(img57_path):
        p_img57.add_run().add_picture(img57_path, width=Inches(3.8))
    add_fig_caption(doc, "Fig 5.7 Access control and device discovery flow", space_before=2, space_after=4)
    
    add_section_heading(doc, "5.5 Implementation", space_before=6, space_after=3)
    add_p(doc, "This section describes how the design was turned into running software.", space_after=4)
    add_subsection_heading(doc, "5.5.1 Configuration-Driven Deployment", space_before=3, space_after=2)
    add_p(doc, "Every network address (the Cloud URL, the Fog node addresses and the ports) is kept in a single config.py file. No address is hard-coded in the services or dashboards. To deploy the framework on a new machine, the code is copied and only config.py is edited. This is what allows the same codebase to be used for the Cloud, for every Fog node and for the Main Dashboard.", space_after=4)
    add_subsection_heading(doc, "5.5.2 Asynchronous Operation", space_before=3, space_after=2)
    add_p(doc, "All services are FastAPI applications served by Uvicorn. Server-to-server calls use the asynchronous HTTPX client, and the discovery loop, the WebSocket push loop and the polling loops run as asyncio background tasks, so they run concurrently with request handling without blocking it.", space_after=4)
    add_subsection_heading(doc, "5.5.3 Data Transport", space_before=3, space_after=2)
    add_p(doc, "Files travel between the Edge Client, the fog node and the Cloud as Base64 text inside JSON bodies. This keeps the API uniform and lets the same representation be stored directly in SQLite. The cost is that Base64 text is about one third larger than the original binary data, a trade-off discussed in Chapter 6.", space_after=4)
    add_subsection_heading(doc, "5.5.4 Real-Time Dashboards", space_before=3, space_after=2)
    add_p(doc, "Each dashboard opens a WebSocket connection to its service and updates the page whenever the server pushes a message, for example CPU and memory readings, the list of connected devices, or a cache hit or miss event. The dashboards are plain HTML, CSS and JavaScript with no external CDN, so they work even on a hotspot network that has no internet access.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 31 (Doc Page 25) ====================
    add_subsection_heading(doc, "5.5.5 Network Setup", space_before=0, space_after=4)
    add_p(doc, "1. Enable Mobile Hotspot on each Fog node laptop so that edge devices can join its network.", space_after=3)
    add_p(doc, "2. Add Windows Firewall inbound rules (using PowerShell or netsh) for the service ports of the Cloud and Fog nodes so that other machines can reach them.", space_after=3)
    add_p(doc, "3.Edit config.py on every machine with the correct Cloud and Fog addresses.", space_after=3)
    add_p(doc, "4. Start the Cloud service, then each Fog service and then the Main Dashboard with Uvicorn.", space_after=3)
    add_p(doc, "5. Open the fog node's QR page on a phone connected to the hotspot to launch the Edge Client.", space_after=3)
    add_p(doc, "6. Optionally run ngrok on the Cloud host if the Cloud must be reachable from another network.", space_after=4)
    add_section_heading(doc, "5.6 Snapshots", space_before=4, space_after=2)
    add_p(doc, "The following fig show the services starting and the configuration used. Further screenshots of the running system are given in Chapter 7.", space_after=4)
    
    # Fig 5.8
    p_img58 = doc.add_paragraph()
    p_img58.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img58.paragraph_format.space_before = Pt(2)
    p_img58.paragraph_format.space_after = Pt(2)
    img58_path = "report_images/fig_5_8_uvicorn_backend.png"
    if os.path.exists(img58_path):
        p_img58.add_run().add_picture(img58_path, width=Inches(4.6))
    add_fig_caption(doc, "Fig 5.8 Cloud service started with Uvicorn", space_before=2, space_after=4)
    
    # Fig 5.9
    p_img59 = doc.add_paragraph()
    p_img59.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img59.paragraph_format.space_before = Pt(2)
    p_img59.paragraph_format.space_after = Pt(2)
    img59_path = "report_images/fig_5_9_uvicorn_fog.png"
    if os.path.exists(img59_path):
        p_img59.add_run().add_picture(img59_path, width=Inches(4.6))
    add_fig_caption(doc, "Fig 5.9 Fog node service started with Uvicorn", space_before=2, space_after=4)
    doc.add_page_break()

    # ==================== PAGE 32 (Doc Page 26) ====================
    # Fig 5.10
    p_img510 = doc.add_paragraph()
    p_img510.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img510.paragraph_format.space_before = Pt(10)
    p_img510.paragraph_format.space_after = Pt(4)
    img510_path = "report_images/fig_5_10_config.png"
    if os.path.exists(img510_path):
        p_img510.add_run().add_picture(img510_path, width=Inches(5.4))
    add_fig_caption(doc, "Fig 5.10 Contents of the configuration file config.py", space_before=4, space_after=8)
    doc.add_page_break()

    # ==================== PAGE 33 (Doc Page 27) ====================
    add_chapter_heading(doc, "CHAPTER 6", "TESTING AND RESULTS")
    add_section_heading(doc, "6.1 Test Plan", space_before=0, space_after=4)
    add_p(doc, "Testing was carried out on the complete multi-machine setup: one Cloud host, two Fog node laptops with their own hotspots, smartphones as edge devices and the Main Dashboard. Each function listed in Chapter 3 was tested with the cases in Table 6.1. The outcome of each case observed during testing is recorded in Table 6.2.", space_after=4)
    add_table_caption(doc, "Table 6.1 Test cases")
    
    tc_headers = ["TC", "Test case", "Input / action", "Expected result"]
    tc_data_p1 = [
        ["TC1", "Cloud start-up", "Start the cloud service; open its dashboard", "Service runs; dashboard loads and shows stored items"],
        ["TC2", "Fog to Cloud connectivity", "Start a Fog node with the Cloud address in config.py", "Fog node reaches the Cloud; status visible on dashboards"],
        ["TC3", "Device discovery", "Connect a phone to the fog hotspot", "Device appears in the connected-device list within one discovery cycle"],
        ["TC4", "Access control", "Send a request from an address outside the hotspot subnet", "Request rejected (HTTP 403)"],
        ["TC5", "File upload", "Upload a file from the Edge Client", "File stored in the Cloud origin database"],
        ["TC6", "First request (cache miss)", "Request a file never requested before", "File fetched from Cloud; counter becomes 1; file not cached"],
        ["TC7", "Cache promotion", "Request the same file until the count reaches T", "File stored in airo_fog_cache.db"],
        ["TC8", "Cache hit", "Request a promoted file again", "File served from the fog cache without a call to the Cloud"],
        ["TC9", "Sensor upload", "Send a SensorUpload record from a device", "Record reaches the fog node and the Cloud and is displayed"],
        ["TC10", "Orchestration under load", "Raise CPU / memory above the thresholds", "Orchestrator forwardsthe task directly to the Cloud"],
        ["TC11", "Live dashboard", "Trigger requests while a dashboard is open", "Dashboard updatesthrough WebSocketwithout page reload"],
        ["TC12", "QR Onboarding", "Scan the QR code with a phone on the hotspot", "Edge Client opens in the phone browser"]
    ]
    t_tc1 = doc.add_table(rows=len(tc_data_p1) + 1, cols=4)
    t_tc1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_tc1)
    col_w_tc = [Inches(0.6), Inches(1.8), Inches(2.0), Inches(2.0)]
    for c_idx, h_text in enumerate(tc_headers):
        cell = t_tc1.cell(0, c_idx)
        cell.width = col_w_tc[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(tc_data_p1):
        for c_idx, val in enumerate(row_vals):
            cell = t_tc1.cell(r_idx + 1, c_idx)
            cell.width = col_w_tc[c_idx]
            set_cell_margins(cell, top=30, bottom=30, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.0, bold=(c_idx == 0))
    doc.add_page_break()

    # ==================== PAGE 34 (Doc Page 28) ====================
    tc_data_p2 = [
        ["TC13", "Main Dashboard", "Open the Main Dashboard with Cloud and both Fog nodes running", "Combined status of all tiers shown"],
        ["TC14", "Cross-device reachability", "Access Cloud and Fog services from another machine after adding firewall rules", "Services reachable"]
    ]
    t_tc2 = doc.add_table(rows=len(tc_data_p2) + 1, cols=4)
    t_tc2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_tc2)
    for c_idx, h_text in enumerate(tc_headers):
        cell = t_tc2.cell(0, c_idx)
        cell.width = col_w_tc[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(tc_data_p2):
        for c_idx, val in enumerate(row_vals):
            cell = t_tc2.cell(r_idx + 1, c_idx)
            cell.width = col_w_tc[c_idx]
            set_cell_margins(cell, top=30, bottom=30, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.0, bold=(c_idx == 0))
            
    add_section_heading(doc, "6.2 Test Results", space_before=6, space_after=3)
    add_table_caption(doc, "Table 6.2 Observed results of the test cases")
    
    res_headers = ["Metric", "Observed value"]
    res_data = [
        ["Total fog nodes", "54"],
        ["Online fog nodes", "42"],
        ["Connected IoT devices", "5"],
        ["Cloud status", "Online"],
        ["Average latency", "1.72–1.78 seconds"],
        ["Cache hits", "15"],
        ["Cache misses", "18"],
        ["Cache hit ratio", "45.5%"],
        ["Fog CPU utilization", "95.4%"],
        ["Fog memory utilisation", "73.3%"],
        ["Fog-served requests", "16"],
        ["Cloud-served requests", "19"]
    ]
    t_res = doc.add_table(rows=len(res_data) + 1, cols=2)
    t_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_res)
    col_w_res = [Inches(2.8), Inches(3.4)]
    for c_idx, h_text in enumerate(res_headers):
        cell = t_res.cell(0, c_idx)
        cell.width = col_w_res[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(res_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_res.cell(r_idx + 1, c_idx)
            cell.width = col_w_res[c_idx]
            set_cell_margins(cell, top=30, bottom=30, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_p(doc, "Table 6.2 shows the observed performance of the AIRO-Fog system during testing. The Cloud service and 42 Fog nodes were online, with 5 IoT devices connected. The system recorded an average latency of 1.72–1.78 seconds and a cache hit ratio of 45.5%. It also demonstrated request distribution, with 16 requests handled by Fog nodes and 19 by the Cloud server, while monitoring CPU and memory utilisation.", space_before=4, space_after=0)
    doc.add_page_break()

    # ==================== PAGE 35 (Doc Page 29) ====================
    add_section_heading(doc, "6.3 Performance", space_before=0, space_after=4)
    add_p(doc, "The benefit of the fog tier is measured by comparing the time taken to obtain the same file (a) directly from the Cloud and (b) from a Fog node's cache. Response time is measured from the moment the Edge Client sends the request until the response is received, for example with the browser developer tools or a timer around the HTTPX call. The cache hit ratio and the latency improvement are defined as", space_after=3)
    
    p_eq61 = doc.add_paragraph()
    p_eq61.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq61.paragraph_format.space_before = Pt(3)
    p_eq61.paragraph_format.space_after = Pt(3)
    p_eq61.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq61 = p_eq61.add_run("Hit ratio = hits / (hits + misses)\t(6.1)")
    format_run(r_eq61, italic=True)
    
    p_eq62 = doc.add_paragraph()
    p_eq62.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq62.paragraph_format.space_before = Pt(3)
    p_eq62.paragraph_format.space_after = Pt(3)
    p_eq62.paragraph_format.tab_stops.add_tab_stop(Inches(6.17), docx.enum.text.WD_TAB_ALIGNMENT.RIGHT)
    r_eq62 = p_eq62.add_run("Improvement (%) = (T_cloud − T_fog) / T_cloud × 100\t(6.2)")
    format_run(r_eq62, italic=True)
    
    add_p(doc, "where T_cloud is the average response time for a file served from the Cloud and T_fog is the average response time for the same file served from the Fog cache. The measured values are recorded in Table 6.3.", space_after=4)
    add_table_caption(doc, "Table 6.3 Performance measurements")
    
    perf_headers = ["Metric", "Cloud-direct", "Fog cache hit", "Improvement"]
    perf_data = [
        ["Average response time, small file (ms)", "17839 ms", "4.6 ms", "99.97%"],
        ["Average response time, medium file (ms)", "17839 ms", "19.8 ms", "99.89%"],
        ["Cache hit ratio after N requests", "54.5%", "45.5%", "45.5%"],
        ["Fog node CPU utilisation during test (%)", "95.7%", "95.4%", "0.31%"],
        ["Fog node memory utilisation during test (%)", "82.15%", "73.3%", "10.77%"],
        ["Cloud requests avoided after caching", "19 requests", "15 requests", "15 requests"]
    ]
    t_perf = doc.add_table(rows=len(perf_data) + 1, cols=4)
    t_perf.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_perf)
    col_w_perf = [Inches(2.4), Inches(1.3), Inches(1.3), Inches(1.2)]
    for c_idx, h_text in enumerate(perf_headers):
        cell = t_perf.cell(0, c_idx)
        cell.width = col_w_perf[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(perf_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_perf.cell(r_idx + 1, c_idx)
            cell.width = col_w_perf[c_idx]
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
            
    add_p(doc, "These values should be recorded with the same file sizes and network conditions for both paths, and the threshold T used in the experiment should be stated.", space_before=4, space_after=3)
    add_p(doc, "Cloud Requests Avoided After Caching: The system recorded 19 Cloud-served requests and 15 Fog cache-served requests during the test. This indicates that 15 requests were successfully handled directly by the Fog nodes without requiring repeated communication with the Cloud server. By serving cached files locally, the Fog layer reduces the number of requests reaching the Cloud, saves network bandwidth, and improves response time. As frequently requested files become available in the local cache, the dependency on the Cloud server for file retrieval is reduced. This demonstrates how the caching mechanism improves data accessibility and distributes the workload between the Fog and Cloud layers.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 36 (Doc Page 30) ====================
    add_section_heading(doc, "6.4 Limitations", space_before=0, space_after=6)
    add_bullet(doc, "•", "The Windows Mobile Hotspot, netsh and PowerShell firewall steps tie fog nodes to Windows; other operating systems need different setup steps.", space_after=4)
    add_bullet(doc, "•", "SQLite is a single-file embedded database and is not designed for very high write concurrency.", space_after=4)
    add_bullet(doc, "•", "Base64 transport increases the size of every file by about one third, and large files are held in memory during encoding.", space_after=4)
    add_bullet(doc, "•", "Access control is based on the subnet of the client address; it does not authenticate individual users, and traffic is not encrypted in the basic setup.", space_after=4)
    add_bullet(doc, "•", "Device discovery based on ARP and ping only sees devices on the same local segment and depends on the operating-system command output.", space_after=4)
    add_bullet(doc, "•", "Cross-network access to the Cloud depends on an external tunnel such as ngrok when the machines are not on the same network.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 37 (Doc Page 31) ====================
    add_chapter_heading(doc, "CHAPTER 7", "SNAPSHOTS")
    add_section_heading(doc, "7.1 Components", space_before=0, space_after=4)
    add_p(doc, "This section shows the physical components of the setup: the fog node laptops with their hotspots, the Cloud host and the edge devices.", space_after=4)
    
    # Fig 7.1
    p_img71 = doc.add_paragraph()
    p_img71.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img71.paragraph_format.space_before = Pt(2)
    p_img71.paragraph_format.space_after = Pt(2)
    img71_path = "extracted_docx_imgs/img_9.png"
    if os.path.exists(img71_path):
        p_img71.add_run().add_picture(img71_path, width=Inches(4.2))
    add_fig_caption(doc, "Fig. 7.1 Fog node laptop hosting the Windows Mobile Hotspot", space_before=2, space_after=4)
    
    add_section_heading(doc, "7.2 Working", space_before=4, space_after=3)
    add_p(doc, "The working of the system can be followed through one typical session:", space_after=3)
    add_p(doc, "1. The Cloud service is started, then each Fog node. Each Fog node's hotspot becomes visible to phones.", space_after=3)
    add_p(doc, "2. A phone joins a fog hotspot. The device-discovery task lists it on the Fog dashboard.", space_after=3)
    add_p(doc, "3. The phone scans the QR code displayed by the fog node and the Edge Client opens in its browser.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 38 (Doc Page 32) ====================
    add_p(doc, "4. The user uploads a file. It is sent as Base64 JSON to the fog node and stored in the Cloud origin database.", space_after=3)
    add_p(doc, "5. The user requests the file. On the first requests the fog node fetches it from the Cloud (cache miss) and counts the request.", space_after=3)
    add_p(doc, "6. When the request count reaches the threshold, the file is stored in airo_fog_cache.db. Later requests are served locally (cache hit).", space_after=3)
    add_p(doc, "7. While this happens, the Orchestrator monitors CPU and memory and sends tasks to the Cloud if the fog node becomes overloaded.", space_after=3)
    add_p(doc, "8. The Cloud dashboard, Fog dashboards and Main Dashboard update in real time over WebSocket.", space_after=4)
    add_section_heading(doc, "7.3 Screenshots", space_before=4, space_after=2)
    
    # Fig 7.2
    p_img72 = doc.add_paragraph()
    p_img72.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img72.paragraph_format.space_before = Pt(2)
    p_img72.paragraph_format.space_after = Pt(2)
    img72_path = "extracted_docx_imgs/img_10.png"
    if os.path.exists(img72_path):
        p_img72.add_run().add_picture(img72_path, width=Inches(4.8))
    add_fig_caption(doc, "Fig 7.2 QR code for Edge Client onboarding", space_before=2, space_after=0)
    doc.add_page_break()

    # ==================== PAGE 39 (Doc Page 33) ====================
    # Fig 7.3
    p_img73 = doc.add_paragraph()
    p_img73.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img73.paragraph_format.space_before = Pt(10)
    p_img73.paragraph_format.space_after = Pt(4)
    img73_path = "extracted_docx_imgs/img_11.png"
    if os.path.exists(img73_path):
        p_img73.add_run().add_picture(img73_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 7.3 Edge Client interface on a smartphone", space_before=4, space_after=0)
    doc.add_page_break()

    # ==================== PAGE 40 (Doc Page 34) ====================
    # Fig 7.4
    p_img74 = doc.add_paragraph()
    p_img74.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img74.paragraph_format.space_before = Pt(2)
    p_img74.paragraph_format.space_after = Pt(2)
    img74_path = "extracted_docx_imgs/img_12.png"
    if os.path.exists(img74_path):
        p_img74.add_run().add_picture(img74_path, width=Inches(4.6))
    add_fig_caption(doc, "Fig 7.4 Fog node dashboard with resource metrics", space_before=2, space_after=4)
    
    # Fig 7.5
    p_img75 = doc.add_paragraph()
    p_img75.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img75.paragraph_format.space_before = Pt(2)
    p_img75.paragraph_format.space_after = Pt(2)
    img75_path = "extracted_docx_imgs/img_13.png"
    if os.path.exists(img75_path):
        p_img75.add_run().add_picture(img75_path, width=Inches(4.6))
    add_fig_caption(doc, "Fig 7.5 Connected devices discovered through ARP", space_before=2, space_after=0)
    doc.add_page_break()

    # ==================== PAGE 41 (Doc Page 35) ====================
    # Fig 7.6
    p_img76 = doc.add_paragraph()
    p_img76.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img76.paragraph_format.space_before = Pt(2)
    p_img76.paragraph_format.space_after = Pt(2)
    img76_path = "report_images/fig_7_6_preprocessing.png"
    if os.path.exists(img76_path):
        p_img76.add_run().add_picture(img76_path, width=Inches(4.6))
    add_fig_caption(doc, "Fig 7.6 Cache hit and miss events on the Fog dashboard", space_before=2, space_after=4)
    
    # Fig 7.7
    p_img77 = doc.add_paragraph()
    p_img77.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img77.paragraph_format.space_before = Pt(2)
    p_img77.paragraph_format.space_after = Pt(2)
    img77_path = "extracted_docx_imgs/img_14.png"
    if os.path.exists(img77_path):
        p_img77.add_run().add_picture(img77_path, width=Inches(3.8))
    add_fig_caption(doc, "Fig 7.7 Main Dashboard showing Cloud and latency graph", space_before=2, space_after=0)
    doc.add_page_break()

    # ==================== PAGE 42 (Doc Page 36) ====================
    # Fig 7.8
    p_img78 = doc.add_paragraph()
    p_img78.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img78.paragraph_format.space_before = Pt(10)
    p_img78.paragraph_format.space_after = Pt(4)
    img78_path = "extracted_docx_imgs/img_15.png"
    if os.path.exists(img78_path):
        p_img78.add_run().add_picture(img78_path, width=Inches(5.2))
    add_fig_caption(doc, "Fig 7.8 Main Dashboard showing Fog nodes", space_before=4, space_after=0)
    doc.add_page_break()

    # ==================== PAGE 43 (Doc Page 37) ====================
    add_chapter_heading(doc, "CHAPTER 8", "ADVANTAGES AND DISADVANTAGES")
    add_section_heading(doc, "8.1 Advantages", space_before=0, space_after=4)
    add_bullet(doc, "•", "Lower response time for popular content, because repeated requests are answered by a nearby fog node instead of the cloud.", space_after=3)
    add_bullet(doc, "•", "Reduced cloud traffic, since only first requests and misses cross the wide-area link.", space_after=3)
    add_bullet(doc, "•", "Efficient use of limited fog resources, because only content that crosses the request threshold is cached and tasks move to the cloud when the node is busy.", space_after=3)
    add_bullet(doc, "•", "Low cost and easy deployment: ordinary Windows laptops, open-source Python libraries and a single configuration file are sufficient.", space_after=3)
    add_bullet(doc, "•", "Works without internet access inside a fog hotspot, since dashboards use no external CDN or framework.", space_after=3)
    add_bullet(doc, "•", "Operational visibility through real-time dashboards for the Cloud, each fog node and the whole network.", space_after=3)
    add_bullet(doc, "•", "Simple access control and onboarding through subnet restriction and QR codes.", space_after=3)
    add_bullet(doc, "•", "Scalable layout: new fog nodes are added by copying the code and editing config.py.", space_after=3)
    add_bullet(doc, "•", "Improved Reliability: The system can continue handling local file requests through Fog nodes even when the Cloud connection is temporarily unavailable, provided the requested files are already cached.", space_after=6)
    
    add_section_heading(doc, "8.2 Disadvantages", space_before=6, space_after=4)
    add_bullet(doc, "•", "Fog nodes depend on Windows-specific features (Mobile Hotspot, netsh, PowerShell).", space_after=3)
    add_bullet(doc, "•", "Base64 encoding adds about 33% overhead to transferred and stored file data.", space_after=3)
    add_bullet(doc, "•", "SQLite limits concurrent writes and is suitable for small and medium loads.", space_after=3)
    add_bullet(doc, "•", "Security is limited to subnet restriction; there is no user authentication or encryption in the basic setup.", space_after=3)
    add_bullet(doc, "•", "The threshold values for caching and orchestration are configured manually and are not adapted automatically.", space_after=3)
    add_bullet(doc, "•", "Cross-network operation of the Cloud needs an external tunnel such as ngrok.", space_after=3)
    add_bullet(doc, "•", "Better Load Distribution: Processing requests across multiple Fog nodes helps distribute the workload and reduces the burden on a single Cloud server.", space_after=3)
    add_bullet(doc, "•", "Flexible Network Management: The configuration-driven approach makes it easier to modify network settings, manage Fog nodes, and adapt the system to different network environments.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 44 (Doc Page 38) ====================
    add_p(doc, "CONCLUSION", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=18)
    add_p(doc, "This project designed, implemented and tested AIRO-Fog, a three-tier fog computing framework made of an Edge/IoT tier, a Fog tier and a Cloud tier, all written in Python with FastAPI, SQLite and plain web technologies. A popularity-based caching algorithm lets each fog node keep only the files that are requested often, and a resource-based orchestrator uses CPU and memory thresholds to decide between local and cloud processing. Subnet-based access control, ARP-based device discovery, QR-code onboarding and real-time WebSocket dashboards complete the system, which was deployed on separate machines using Windows Mobile Hotspots and driven from a single configuration file. The work shows that the main ideas of fog computing, namely serving requests near the user, caching selectively and placing tasks according to available resources, can be realised on inexpensive and widely available hardware without a simulator or specialised devices. The framework is useful as a teaching and experimentation platform and as a base for further research", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 45 (Doc Page 39) ====================
    add_p(doc, "FUTURE SCOPE", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=18)
    add_bullet(doc, "•", "Authentication and encryption: add token-based authentication and HTTPS / TLS between edge devices, fog nodes and the Cloud.", space_after=4)
    add_bullet(doc, "•", "Advanced cache management: study replacement policies such as LRU, LFU and size-aware strategies, and adapt the threshold T automatically from observed access patterns.", space_after=4)
    add_bullet(doc, "•", "Adaptive orchestration: use more signals than CPU and memory (network delay, queue length, battery) and learn the thresholds with machine-learning models; reinforcement learning and deep reinforcement learning, as reviewed are natural candidates, and latency-optimal edge-cloud task splitting as in [15] could replace the fixed rule.", space_after=4)
    add_bullet(doc, "•", "Better storage: replace Base64 text with binary storage or chunked transfer, and move to a database that supports higher concurrency for larger deployments.", space_after=4)
    add_bullet(doc, "•", "Cross-platform fog nodes: support hotspot creation on Linux and macOS, and package each service as a container.", space_after=4)
    add_bullet(doc, "•", "Fog-to-fog cooperation: let neighbouring fog nodes share cached content before going to the Cloud.", space_after=4)
    add_bullet(doc, "•", "Real IoT integration: connect physical sensors and actuators and evaluate the framework with real sensor workloads.", space_after=4)
    add_bullet(doc, "•", "Analytics: add historical analysis and prediction on the data collected in the Cloud.", space_after=0)
    doc.add_page_break()

    # ==================== PAGE 46 (Doc Page 40) ====================
    add_p(doc, "REFERENCES", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=18)
    refs_p1 = [
        "[1] H. Mikram and S. El Kafhali, \"AI-driven autonomous systems for optimal management of fog computing resources,\" in 2024 International Conference on Advanced Communication Technologies and Networking (CommNet), 2024, pp. 1–6.",
        "[2] D. H. Abdulazeez and S. K. Askar, \"Offloading mechanisms based on reinforcement learning and deep learning algorithms in the fog computing environment,\" IEEE Access, vol. 11, pp. 12555–12575, 2023.",
        "[3] L. Wang, Y. Chen, and Z. Li, \"Security-aware resource management in fog computing using anomaly detection,\" IEEE Transactions on Network and Service Management, vol. 21, no. 1, pp. 112–125, 2025.",
        "[4] R. K. Das, N. Verma, and S. Kulkarni, \"Reinforcement learning-based task offloading in edge-fog-cloud environments,\" IEEE Transactions on Cloud Computing, vol. 13, no. 2, pp. 789 802, 2025.",
        "[5] P. Sharma and M. Gupta, \"Machine learning approaches for workload prediction in edge and fog computing,\" IEEE Internet of Things Journal, vol. 11, no. 3, pp. 4567–4578, 2024.",
        "[6] A. Kumar, S. Singh, and R. Patel, \"AI-based adaptive resource allocation in fog computing environments,\" IEEE Access, vol. 12, pp. 34567–34580, 2024.",
        "[7] J. Patel and V. Mehta, \"Energy-efficient resource optimization in fog computing using hybrid machine learning techniques,\" IEEE Access, vol. 11, pp. 98765–98778, 2023.",
        "[8] J. Ren, G. Yu, Y. He, and G. Y. Li, \"Collaborative cloud and edge computing for latency minimization,\" IEEE Transactions on Vehicular Technology, vol. 68, no. 5, pp. 5031–5044, May 2019.",
        "[9] M. Chiang and T. Zhang, \"Fog and IoT: An Overview of Research Opportunities,\" IEEE Internet of Things Journal, vol. 3, no. 6, pp. 854–864, 2016.",
        "[10] A. V. Dastjerdi, H. Gupta, R. N. Calheiros, S. K. Ghosh, and R. Buyya, \"Fog Computing: Principles, Architectures, and Applications,\" in Internet of Things: Principles and Paradigms, Morgan Kaufmann, pp. 61–75, 2016.",
        "[11] OpenFog Consortium, \"OpenFog Reference Architecture for Fog Computing,\" IEEE Standard 1934-2018, 2018.",
        "[12] F. Bonomi, R. A. Milito, J. Zhu, and S. Addepalli, \"Fog Computing and Its Role in the Internet of Things,\" in Proceedings of the First Edition of the MCC Workshop on Mobile Cloud Computing, pp. 13–16, 2012."
    ]
    for r_text in refs_p1:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.line_spacing = 1.05
        r = p_ref.add_run(r_text)
        format_run(r, size_pt=9.0)
    doc.add_page_break()

    # ==================== PAGE 47 (Doc Page 41) ====================
    refs_p2 = [
        "[13] W. Shi, J. Cao, Q. Zhang, Y. Li, and L. Xu, \"Edge Computing: Vision and Challenges,\" IEEE Internet of Things Journal, vol. 3, no. 5, pp. 637–646, 2016."
    ]
    for r_text in refs_p2:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.line_spacing = 1.05
        r = p_ref.add_run(r_text)
        format_run(r, size_pt=9.0)
    doc.add_page_break()

    # ==================== PAGE 48 (Doc Page 42) ====================
    add_p(doc, "APPENDICES", size_pt=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=10)
    add_section_heading(doc, "Appendix A: Python Package Requirements", space_before=4, space_after=4)
    add_p(doc, "This appendix provides the list of Python packages required for the development and execution of the AIRO-Fog system. These packages support backend development, API communication, data validation, system resource monitoring, and QR code generation. The minimum versions are specified to ensure compatibility and proper functioning of the application.", space_after=6)
    add_table_caption(doc, "Table A.1 Python package requirements (requirements.txt)")
    
    req_headers = ["Package", "Minimum version", "Purpose"]
    req_data = [
        ["fastapi", ">= 0.111.0", "Provides the REST API and WebSocket framework for communication between Cloud, Fog, and Edge components."],
        ["uvicorn[standard]", ">= 0.30.1", "Acts as the ASGI server to run the FastAPI application and handle incoming client requests."],
        ["pydantic", ">= 2.9.0", "Validates request and response data and maintains consistent data structures throughout the application."],
        ["httpx", ">= 0.27.0", "Handles synchronous and asynchronous HTTP communication between Cloud and Fog nodes."],
        ["psutil", ">= 6.0.0", "Monitors system resources, including CPU usage, memory consumption, disk activity, and network information."],
        ["qrcode[pil]", ">= 7.4.2", "Generates QR codes for device onboarding and provides image support through the Pillow library."]
    ]
    t_req = doc.add_table(rows=len(req_data) + 1, cols=3)
    t_req.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_req)
    col_w_req = [Inches(1.8), Inches(1.5), Inches(2.9)]
    for c_idx, h_text in enumerate(req_headers):
        cell = t_req.cell(0, c_idx)
        cell.width = col_w_req[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(req_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_req.cell(r_idx + 1, c_idx)
            cell.width = col_w_req[c_idx]
            set_cell_margins(cell, top=30, bottom=30, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
    doc.add_page_break()

    # ==================== PAGE 49 (Doc Page 43) ====================
    add_section_heading(doc, "Appendix B: Configuration Parameters", space_before=0, space_after=4)
    add_p(doc, "The AIRO-Fog system uses configuration parameters to manage communication, caching, resource monitoring, and device discovery. These parameters are maintained in the config.py file and allow the system settings to be adjusted according to the network environment and available hardware resources.", space_after=4)
    add_p(doc, "The configuration settings help Fog nodes identify the Cloud server, allow the Main Dashboard to communicate with different Fog nodes, and control the behaviour of caching and resource-based task orchestration.", space_after=4)
    add_table_caption(doc, "Table A.2 Configuration parameters held in config.py")
    
    cfg_headers = ["Parameter group", "Meaning"]
    cfg_data = [
        ["Cloud address", "Specifies the host and port (or ngrok URL) of the Cloud service used by every Fog node and dashboard. It enables communication with the central Cloud server and allows data requests and responses to be exchanged."],
        ["Fog node addresses", "Contains the host and port of each Fog node used by the Main Dashboard. These addresses help the dashboard monitor node availability, retrieve status information, and track performance"],
        ["Cache threshold (T)", "Defines the number of requests after which a file is promoted into the Fog cache. It helps identify frequently requested files and makes popular content available locally."],
        ["CPU / memory thresholds", "Specifies T_cpu and T_mem values used by the orchestrator. These thresholds determine whether a Fog node has sufficient resources to process a task locally or needs to forward it to the Cloud."],
        ["Hotspot subnet", "Specifies the network address range used by the access-control middleware. It helps identify devices connected to the Fog node's hotspot and restrict requests from addresses outside the permitted subnet."],
        ["Discovery interval", "Defines how often the ARP / ping discovery task runs. It helps detect connected devices periodically and maintain updated device availability information."]
    ]
    t_cfg = doc.add_table(rows=len(cfg_data) + 1, cols=2)
    t_cfg.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_cfg)
    col_w_cfg = [Inches(2.4), Inches(3.8)]
    for c_idx, h_text in enumerate(cfg_headers):
        cell = t_cfg.cell(0, c_idx)
        cell.width = col_w_cfg[c_idx]
        set_cell_bg(cell, GRAY_BG_HEX)
        set_cell_margins(cell, top=45, bottom=45, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        format_run(r, size_pt=9.0, bold=True)
    for r_idx, row_vals in enumerate(cfg_data):
        for c_idx, val in enumerate(row_vals):
            cell = t_cfg.cell(r_idx + 1, c_idx)
            cell.width = col_w_cfg[c_idx]
            set_cell_margins(cell, top=30, bottom=30, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            format_run(r, size_pt=8.5, bold=(c_idx == 0))
    doc.add_page_break()

    # ==================== PAGE 50 (Doc Page 44) ====================
    add_section_heading(doc, "Appendix C: Procedure to Install and Run", space_before=0, space_after=6)
    add_p(doc, "1. Install Python 3 and create a working folder on each machine.", space_after=4)
    add_p(doc, "2. Install the packages: pip install -r requirements.txt", space_after=4)
    add_p(doc, "3. Edit config.py with the Cloud and Fog addresses of your network.", space_after=4)
    add_p(doc, "4. On each Fog node, enable Mobile Hotspot and add Windows Firewall inbound rules for the service ports.", space_after=4)
    add_p(doc, "5. Start the services with Uvicorn in this order: Cloud, Fog nodes, Main Dashboard (for example uvicorn <module>:app --host 0.0.0.0 --port <port>).", space_after=4)
    add_p(doc, "6. Open the dashboards in a browser and scan the fog node's QR code with a phone to launch the Edge Client.", space_after=0)

    return doc

print("build_pages_17_to_44 loaded successfully")
