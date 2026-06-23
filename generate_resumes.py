import os
import json
import random
import string
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, black, white, Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame

random.seed(42)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "resumes")
GT_DIR = os.path.join(OUTPUT_DIR, "ground_truth")

# ── Colors (matching Dhruvaraj's clean style) ────────────────────────────────
C_PRIMARY   = black # In the image, text is mostly black
C_SECONDARY = black
C_MUTED     = HexColor("#333333")
C_DIVIDER   = black # HexColor("#000000")
C_SIDEBAR   = HexColor("#f3f4f6")
C_ACCENT    = HexColor("#2563eb")

# ── Data pools ────────────────────────────────────────────────────────────────

FIRST_NAMES_M = [
    "Arjun","Rohan","Vikram","Siddharth","Aditya","Karthik","Rahul","Pranav",
    "Nikhil","Harsh","Ankit","Varun","Aman","Akash","Deepak","Ravi","Manoj",
    "Naveen","Gaurav","Vivek","Rohit","Mohit","Sachin","Tarun","Pavan","Dev",
    "Ishaan","Kabir","Lakshya","Yash","Dhruv","Arnav","Reyansh","Aarav","Vihaan",
    "Surya","Nithish","Bharath","Logesh","Dinesh","Praveen","Kishore","Balaji",
    "Santhosh","Harish","Suresh","Venkat","Mithun","Gokul","Dhanush"
]
FIRST_NAMES_F = [
    "Priya","Sneha","Anjali","Divya","Pooja","Nisha","Kavya","Meera","Riya",
    "Sakshi","Tanvi","Shruti","Neha","Swathi","Lakshmi","Shalini","Deepika",
    "Ananya","Ishita","Bhavana","Manisha","Pallavi","Rashmi","Jyoti","Aishwarya",
    "Kritika","Lavanya","Saanvi","Myra","Aanya","Diya","Kiara","Pari","Tara",
    "Revathi","Nithya","Janani","Sindhu","Pavithra","Keerthana","Vaishnavi",
    "Nandhini","Harini","Dharini","Amritha","Gayathri","Monisha","Sruthi"
]
FIRST_NAMES_NB = ["Avery","Morgan","Jordan","Casey","Riley","Rowan","Sage","Quinn","Arin","Kiran"]
LAST_NAMES = [
    "Sharma","Patel","Kumar","Singh","Reddy","Gupta","Nair","Iyer","Joshi",
    "Verma","Mishra","Mehta","Shah","Das","Pillai","Rao","Menon","Bhat","Hegde",
    "Deshmukh","Kulkarni","Patil","Jadhav","Ghosh","Mukherjee","Roy","Agarwal",
    "Jain","Bansal","Saxena","Tiwari","Pandey","Yadav","Chauhan","Thakur",
    "Krishnamurthy","Subramaniam","Venkataraman","Rajendran","Sundaram","Murugan",
    "Ramachandran","Natarajan","Gopalakrishnan","Balakrishnan","Subramanian"
]

DEPARTMENTS = [
    "Computer Science and Engineering",
    "Computer Science and Engineering (AI & ML)",
    "Computer Science and Engineering (Data Science)",
    "Artificial Intelligence and Data Science",
    "Information Technology",
    "Electronics and Communication Engineering",
    "Electrical and Electronics Engineering",
    "Mechanical Engineering",
    "Aerospace Engineering",
    "Cyber Security",
    "Cloud Computing",
    "Gaming Technology",
    "Game Design",
]

DEPT_SHORT = {
    "Computer Science and Engineering": "CSE",
    "Computer Science and Engineering (AI & ML)": "AIML",
    "Computer Science and Engineering (Data Science)": "CSDS",
    "Artificial Intelligence and Data Science": "AIDS",
    "Information Technology": "IT",
    "Electronics and Communication Engineering": "ECE",
    "Electrical and Electronics Engineering": "EEE",
    "Mechanical Engineering": "MECH",
    "Aerospace Engineering": "AERO",
    "Cyber Security": "CYS",
    "Cloud Computing": "CC",
    "Gaming Technology": "GT",
    "Game Design": "GD",
}

DEPT_WEIGHTS = [0.18,0.15,0.08,0.10,0.10,0.08,0.05,0.05,0.03,0.05,0.04,0.05,0.04]

BOARDS_10 = ["CBSE","State Board","ICSE","Matriculation Board"]
BOARDS_12 = ["CBSE","State Board","ICSE","HSC"]

PHONE_PREFIXES = ["9677","8667","9884","7845","8754","9500","9003","8248","6380","7601"]

EMAILS_DOMAIN = "gmail.com" # Changed to match sample

GRADUATION_YEARS = {2: 2027, 3: 2026, 4: 2025}

# ── Certifications by domain ──────────────────────────────────────────────────
CERTS_ALL = [
    ("App Development with Swift Certification","Apple","Global_Premium"),
    ("Associate Android Developer","Google","Global_Premium"),
    ("IBM Certified Mobile Application Developer","IBM","Global_Standard"),
    ("Certified Full Stack Developer (CFSD)","GAQM","National"),
    ("Oracle Certified Professional: Java SE 11 Developer","Oracle","Global_Standard"),
    ("Oracle Certified Professional: Java SE 17 Developer","Oracle","Global_Standard"),
    ("Oracle Cloud Visual Builder Studio 2023 Application Associate","Oracle","Global_Standard"),
    ("SAP Certified Application Associate - Business Process Integration with SAP S/4HANA 2020","SAP","Global_Premium"),
    ("Certified React.js Developer","W3Schools","National"),
    ("JSE – Certified Entry-Level JavaScript Programmer","PTI","National"),
    ("Certified Modern Web Development","Coursera","National"),
    ("Salesforce Certified Administrator","Salesforce","Global_Standard"),
    ("Salesforce Certified Platform Developer I","Salesforce","Global_Standard"),
    ("Platform App Builder Certification","Salesforce","Global_Standard"),
    ("ServiceNow Certified System Administrator","ServiceNow","Global_Standard"),
    ("ServiceNow Certified Application Developer","ServiceNow","Global_Standard"),
    ("Certified Pega System Architect","Pegasystems","Global_Standard"),
    ("MuleSoft Certified Developer - Level 1","MuleSoft","Global_Standard"),
    ("Microsoft Certified: Dynamics 365 Fundamentals (CRM)","Microsoft","Global_Standard"),
    ("Salesforce Certified Agentforce Specialist","Salesforce","Global_Standard"),
    ("UiPath Automation Developer Associate","UiPath","Global_Standard"),
    ("Blue Prism Certified Associate Developer","Blue Prism","Global_Standard"),
    ("Blue Prism Certified Developer","Blue Prism","Global_Standard"),
    ("Oracle Database SQL Specialist (1Z0-914)","Oracle","Global_Standard"),
    ("MongoDB Associate Developer","MongoDB","Global_Standard"),
    ("Certified Prompt Engineer","CPE Institute","National"),
    ("Microsoft Certified: Azure AI Fundamentals","Microsoft","Global_Standard"),
    ("Google Cloud Certified: Machine Learning Engineer","Google","Global_Premium"),
    ("Oracle Cloud Infrastructure 2025 Generative AI Professional","Oracle","Global_Standard"),
    ("Oracle Cloud Infrastructure 2025 Data Science Professional","Oracle","Global_Standard"),
    ("Oracle AI Autonomous Database 2025 Professional","Oracle","Global_Standard"),
    ("AWS Certified AI Practitioner","Amazon","Global_Premium"),
    ("AWS Certified Machine Learning - Specialty","Amazon","Global_Premium"),
    ("NVIDIA Certified Associate - Generative AI LLMs","NVIDIA","Global_Standard"),
    ("NVIDIA Certified Associate - Generative AI Multimodal","NVIDIA","Global_Standard"),
    ("Red Hat Certified Specialist in Containers","Red Hat","Global_Standard"),
    ("GitHub Copilot Certification","GitHub","Global_Standard"),
    ("Azure Data Scientist Associate","Microsoft","Global_Standard"),
    ("ISTQB Foundation Level","ISTQB","Global_Standard"),
    ("A4Q Certified Selenium 4 Tester Foundation","A4Q","National"),
    ("Certified Associate in Project Management (CAPM)","PMI","Global_Premium"),
    ("Professional Scrum Master (PSM I)","Scrum.org","Global_Standard"),
    ("Atlassian Certified Associate - Jira Software Essentials","Atlassian","Global_Standard"),
    ("Docker Certified Associate","Docker","Global_Standard"),
    ("CompTIA IT Fundamentals","CompTIA","Global_Standard"),
    ("GitHub Actions Certification","GitHub","Global_Standard"),
    ("AWS Certified Cloud Practitioner","Amazon","Global_Standard"),
    ("AWS Certified Developer - Associate","Amazon","Global_Premium"),
    ("AWS Certified Solutions Architect - Associate","Amazon","Global_Premium"),
    ("Google Cloud Certified: Cloud Engineer","Google","Global_Premium"),
    ("Google Cloud Certified: Cloud Developer","Google","Global_Premium"),
    ("Google Cloud Certified: Cloud Digital Leader","Google","Global_Standard"),
    ("Microsoft Certified: Azure Fundamentals","Microsoft","Global_Standard"),
    ("Microsoft Certified: Azure Developer Associate","Microsoft","Global_Standard"),
    ("Red Hat Certified Engineer (DevOps)","Red Hat","Global_Standard"),
    ("Oracle APEX Cloud Developer Professional","Oracle","Global_Standard"),
    ("Certified Kubernetes Application Developer (CKAD)","CNCF","Global_Premium"),
    ("CompTIA Cloud+","CompTIA","Global_Standard"),
    ("Linux Essentials","LPI","National"),
    ("CCNA","Cisco","Global_Premium"),
    ("EC-Council Certified Network Defender v2","EC-Council","Global_Standard"),
    ("Juniper Networks Certified Associate (JNCIA)","Juniper","Global_Standard"),
    ("Red Hat Certified System Administrator (RHCSA)","Red Hat","Global_Standard"),
    ("Nutanix Certified Associate 6","Nutanix","Global_Standard"),
    ("CompTIA Network+","CompTIA","Global_Standard"),
    ("Certified Ethical Hacker (CEH V12)","EC-Council","Global_Premium"),
    ("Cisco Certified CyberOps Associate","Cisco","Global_Standard"),
    ("Microsoft Certified: Security, Compliance, and Identity Fundamentals","Microsoft","Global_Standard"),
    ("Palo Alto Networks Cybersecurity Entry-Level Technician","Palo Alto","Global_Standard"),
    ("CompTIA Security+ (SY0-701)","CompTIA","Global_Standard"),
    ("Certified Cloud Security Engineer","EC-Council","Global_Standard"),
    ("Check Point Security Administrator","Check Point","Global_Standard"),
    ("Microsoft Power BI Data Analyst","Microsoft","Global_Standard"),
    ("Microsoft Power Platform Fundamentals","Microsoft","Global_Standard"),
    ("Tableau Certified Data Analyst","Tableau","Global_Standard"),
    ("Tableau Desktop Specialist","Tableau","Global_Standard"),
    ("CompTIA Data+","CompTIA","Global_Standard"),
    ("AWS Certified Data Engineer - Associate","Amazon","Global_Premium"),
    ("Microsoft Certified: Azure Data Engineer Associate","Microsoft","Global_Standard"),
    ("Google Cloud Certified: Data Engineer","Google","Global_Premium"),
    ("Unity Certified Associate Game Developer","Unity Technologies","Global_Standard"),
    ("Certified Blockchain Expert","Blockchain Council","National"),
    ("Entry Certificate in Business Analysis (ECBA)","IIBA","Global_Standard"),
    ("Microsoft Dynamics 365 Finance Functional Consultant (MB-310)","Microsoft","Global_Standard"),
    ("Scaler - Data Structures and Algorithms","Scaler","National"),
    ("NPTEL - Programming in Java","NPTEL","National"),
    ("NPTEL - Machine Learning","NPTEL","National"),
    ("NPTEL - Data Science for Engineers","NPTEL","National"),
]

DEPT_CERT_AFFINITY = {
    "CSE": [0,1,2,3,4,5,6,8,9,10,22,23,24,26,27,28,29,30,31,42,43,44,45,46,47,48,49,50,51],
    "AIML": [26,27,28,29,30,31,32,33,34,35,36,37,38,82,83,84],
    "AIDS": [26,27,28,29,30,31,32,33,34,35,37,72,73,74,75,76],
    "CSDS": [26,27,28,29,30,31,32,33,37,72,73,74,75,76,77,78,79,80],
    "IT": [4,5,6,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,42,43,44,45],
    "ECE": [4,5,22,23,26,42,45,46,47,48,49,50,51,52,53,54,55,56,57],
    "EEE": [4,5,22,23,42,55,56,57,58,59,60,61,62,63,64,65,66],
    "MECH": [39,40,41,42,85,86],
    "AERO": [39,40,41,42,85,86],
    "CYS": [60,61,62,63,64,65,66,67,68,69,70,53,54,55,56,57,58,59],
    "CC": [44,45,46,47,48,49,50,51,52,53,54,55,72,73,74,75],
    "GT": [81,85,86],
    "GD": [81,85,86],
}

SKILLS_BY_DEPT = {
    "CSE": {"Languages": ["Python","Java","Kotlin","JavaScript","C++"],
            "Backend & Systems": ["Flask","FastAPI","REST APIs","WebSockets","Real-time Systems","Node.js"],
            "ML & Data": ["TensorFlow","scikit-learn","Pandas","NumPy"],
            "Databases & Cloud": ["SQL","Firebase (Auth, Realtime DB)","AWS","MongoDB"],
            "Tools": ["Docker","Git","GitHub","Linux","WSL2","VS Code"]},
    "AIML": {"Languages": ["Python","Java","JavaScript","C++"],
            "Backend & Systems": ["Flask","FastAPI","REST APIs","Django"],
            "ML & Data": ["TensorFlow","PyTorch","scikit-learn","Pandas","NumPy","OpenCV","Hugging Face"],
            "Databases & Cloud": ["SQL","AWS","Azure","MongoDB"],
            "Tools": ["Docker","Git","GitHub","Linux","Jupyter","VS Code"]},
    "AIDS": {"Languages": ["Python","R","SQL","Java"],
            "Backend & Systems": ["Flask","REST APIs"],
            "ML & Data": ["Pandas","NumPy","Tableau","Power BI","Scikit-learn","TensorFlow","Spark"],
            "Databases & Cloud": ["MongoDB","AWS","PostgreSQL"],
            "Tools": ["Docker","Git","GitHub","Linux","Jupyter","VS Code"]},
    "CSDS": {"Languages": ["Python","R","SQL","Java"],
            "Backend & Systems": ["Flask","REST APIs","Node.js"],
            "ML & Data": ["Pandas","NumPy","Tableau","Power BI","Scikit-learn","TensorFlow","Spark"],
            "Databases & Cloud": ["MongoDB","AWS","PostgreSQL","Firebase"],
            "Tools": ["Docker","Git","GitHub","Linux","Jupyter","VS Code"]},
    "IT": {"Languages": ["Python","Java","JavaScript","PHP","TypeScript"],
            "Backend & Systems": ["React","Node.js","Flask","REST APIs","Spring Boot"],
            "ML & Data": ["Pandas","NumPy"],
            "Databases & Cloud": ["SQL","MongoDB","AWS","Azure","Firebase"],
            "Tools": ["Docker","Git","GitHub","Linux","VS Code"]},
    "ECE": {"Languages": ["Python","C","C++","MATLAB"],
            "Backend & Systems": ["Embedded C","Arduino","Raspberry Pi","VHDL","Verilog"],
            "ML & Data": ["Signal Processing","IoT"],
            "Databases & Cloud": ["AWS","SQL"],
            "Tools": ["Git","Linux","VS Code","Vivado"]},
    "EEE": {"Languages": ["Python","C","MATLAB"],
            "Backend & Systems": ["Embedded C","Arduino","Raspberry Pi","VHDL","PLC","SCADA"],
            "ML & Data": ["Pandas","NumPy"],
            "Databases & Cloud": ["AWS","SQL"],
            "Tools": ["Git","Linux","AutoCAD Electrical","PowerWorld"]},
    "MECH": {"Languages": ["Python","MATLAB","C"],
            "Backend & Systems": ["PLC"],
            "ML & Data": ["Excel","Data Analysis"],
            "Databases & Cloud": ["SQL"],
            "Tools": ["AutoCAD","SolidWorks","ANSYS","CATIA","Git"]},
    "AERO": {"Languages": ["Python","MATLAB","C","C++"],
            "Backend & Systems": ["Simulink"],
            "ML & Data": ["CFD"],
            "Databases & Cloud": ["AWS"],
            "Tools": ["ANSYS","AutoCAD","SolidWorks","OpenFOAM","CATIA","Linux"]},
    "CYS": {"Languages": ["Python","Bash","C","SQL"],
            "Backend & Systems": ["Linux","Metasploit","Nmap","Kali Linux","Network Security"],
            "ML & Data": ["Pandas"],
            "Databases & Cloud": ["AWS","Azure"],
            "Tools": ["Wireshark","Git","GitHub","VS Code"]},
    "CC": {"Languages": ["Python","Bash","Go","JavaScript"],
            "Backend & Systems": ["Linux","CI/CD","Jenkins","Ansible","Terraform"],
            "ML & Data": ["Pandas"],
            "Databases & Cloud": ["AWS","Azure","GCP","Docker","Kubernetes"],
            "Tools": ["GitHub Actions","Prometheus","Grafana","Git"]},
    "GT": {"Languages": ["C#","Python","C++","JavaScript","Lua"],
            "Backend & Systems": ["Unity","Unreal Engine","Godot"],
            "ML & Data": ["OpenGL","GLSL"],
            "Databases & Cloud": ["Firebase","AWS"],
            "Tools": ["Blender","Git","GitHub","Photoshop"]},
    "GD": {"Languages": ["C#","Lua"],
            "Backend & Systems": ["Unity","Unreal Engine","Maya"],
            "ML & Data": ["Animation","3D Modeling"],
            "Databases & Cloud": ["Firebase"],
            "Tools": ["Figma","Photoshop","Illustrator","Blender","Git"]},
}

INTERNSHIP_ROLES = {
    "CSE": ["Software Development Intern","Backend Engineering Intern","Full Stack Intern","DevOps Intern"],
    "AIML": ["Machine Learning Intern","AI Research Intern","Data Science Intern","NLP Intern"],
    "AIDS": ["Data Analyst Intern","Business Intelligence Intern","Data Science Intern"],
    "CSDS": ["Data Science Intern","Analytics Intern","ML Engineering Intern"],
    "IT": ["Software Intern","IT Support Intern","Web Development Intern","Cloud Intern"],
    "ECE": ["Embedded Systems Intern","VLSI Design Intern","IoT Intern","RF Engineering Intern"],
    "EEE": ["Electrical Engineering Intern","Power Systems Intern","Control Systems Intern"],
    "MECH": ["Mechanical Design Intern","CAD Engineering Intern","Manufacturing Intern"],
    "AERO": ["Aerospace Engineering Intern","CFD Analyst Intern","Structural Analysis Intern"],
    "CYS": ["Cybersecurity Analyst Intern","SOC Analyst Intern","Penetration Tester Intern"],
    "CC": ["Cloud Engineer Intern","DevOps Intern","Infrastructure Intern","SRE Intern"],
    "GT": ["Game Developer Intern","Unity Developer Intern","QA Game Tester Intern"],
    "GD": ["Game Designer Intern","Concept Artist Intern","UI/UX Designer Intern"],
}

COMPANIES_TIER1 = ["Google","Microsoft","Amazon","Apple","Meta","Adobe","Salesforce",
                   "Goldman Sachs","JPMorgan","Deloitte","McKinsey","Accenture"]
COMPANIES_TIER2 = ["Wipro","Infosys","TCS","HCL","Cognizant","Capgemini","Mphasis",
                   "Hexaware","LTIMindtree","Tech Mahindra","Zoho","Freshworks"]
COMPANIES_TIER3 = ["StartupHub","CodeLabs","TechSprint","InnovateTech","DevForge",
                   "ByteBuilders","CloudNest","DataQuest","WebWorks","AppVenture"]
COMPANIES_NGO   = ["iVolunteer","GiveIndia","Teach For India","Sammaan Foundation",
                   "Akanksha Foundation","Smile Foundation"]

CLUBS_TECHNICAL = [
    "IEEE Student Branch","ACM Student Chapter","Google Developer Student Club (GDSC)",
    "Microsoft Learn Student Ambassadors","AWS Cloud Club","Blockchain Club SRM",
    "AI & ML Club SRM","Robotics Club SRM","Cybersecurity Club SRM",
    "Open Source Community SRM","Web Dev Club","HackClub SRM","CodeChef SRM Chapter",
    "Competitive Programming Club","Data Science Club SRM"
]

CLUBS_CULTURAL = [
    "AIESEC SRM (Global Exchange Program)","Rotaract Club SRM","NSS SRM",
    "Dance Club SRM","Music Club SRM","Photography Club SRM","Drama Club SRM",
    "Literary Club SRM","Entrepreneurship Cell SRM","Sports Club SRM",
    "Global Run Club SRM","Model United Nations (MUN) Club","Debate Club SRM",
    "Cultural Fest Core Team","Social Service League"
]

PROJECT_TITLES = {
    "CSE": [
        ("AI-Based Bus Route Allotment","Python, Flask, TensorFlow, scikit-learn, Docker"),
        ("Real-time Auction Platform","Java, WebSockets, HTML, CSS, JavaScript"),
        ("Online Voting System","Kotlin, JavaScript, Firebase"),
        ("Microservices E-Commerce Platform","Docker, Kubernetes, Spring Boot, PostgreSQL"),
        ("Smart Library Management System","Python, Flask, SQLite, RFID Integration"),
    ],
    "AIML": [
        ("Crop Disease Detection Using CNN","Python, TensorFlow, OpenCV, Flask"),
        ("Fake News Detection System","Python, BERT, Scikit-learn, Streamlit"),
        ("Sign Language to Text Translator","Python, MediaPipe, TensorFlow, OpenCV"),
        ("Sentiment Analysis Dashboard","Python, HuggingFace, Streamlit, Pandas"),
        ("LLM-Powered Study Assistant","Python, LangChain, ChromaDB, FastAPI"),
    ],
    # Fallback for others...
}

for k in DEPT_SHORT.values():
    if k not in PROJECT_TITLES:
        PROJECT_TITLES[k] = PROJECT_TITLES["CSE"]


RESEARCH_TOPICS = [
    "Deep Learning-Based Plant Disease Classification Using Transfer Learning",
    "Federated Learning for Privacy-Preserving Medical Image Analysis",
    "Bias Detection and Mitigation in AI-Based Hiring Systems",
    "Explainable AI for Credit Risk Assessment in Indian Banking",
    "BERT-Based Sentiment Analysis for Tamil Language Social Media",
]

VENUES = [
    ("IEEE ICACCS","Conference","2025"),
    ("Springer LNCS","Conference","2024"),
    ("IJCRT","Journal","2025"),
]

OBJECTIVES_BY_DEPT = {
    "CSE": "Seeking Software Engineering / Backend internship opportunities to deliver scalable, production-ready solutions.",
    "AIML": "Seeking Machine Learning / AI Research internship opportunities to build intelligent, production-grade systems.",
    "AIDS": "Seeking Data Science / Analytics internship opportunities to extract actionable insights from complex datasets.",
    "CSDS": "Seeking Data Science / Business Intelligence internship opportunities to drive data-informed decisions.",
    "IT": "Seeking Software Development / IT Consulting internship opportunities to build enterprise-grade solutions.",
    "ECE": "Seeking Embedded Systems / IoT internship opportunities to build hardware-software integrated solutions.",
    "EEE": "Seeking Power Systems / Embedded Engineering internship opportunities in industrial automation.",
    "MECH": "Seeking Mechanical Design / Manufacturing internship opportunities in product development.",
    "AERO": "Seeking Aerospace Engineering internship opportunities in structural analysis or CFD simulation.",
    "CYS": "Seeking Cybersecurity / SOC Analyst internship opportunities to strengthen organizational security postures.",
    "CC": "Seeking Cloud Engineering / DevOps internship opportunities to build resilient, scalable infrastructure.",
    "GT": "Seeking Game Development / Unity Developer internship opportunities to ship engaging gaming experiences.",
    "GD": "Seeking Game Design / 3D Artist internship opportunities to craft compelling interactive experiences.",
}

ACHIEVEMENTS_POOL = [
    "Solved {lc}+ problems on LeetCode with a peak contest rating of {rt}.",
    "Ranked in the top {pct}% in TCS National Qualifier Test (NQT).",
    "Won Best Project Award at SRM inter-department Tech Expo {yr}.",
    "Received Merit Scholarship for maintaining CGPA above 8.5 for {sem} consecutive semesters.",
    "Contributed to {gh} open-source repositories on GitHub; {stars}+ combined stars.",
    "Completed Google Cloud's 30-day Skills Boost challenge earning {badges} skill badges.",
    "Delivered a technical session on {topic} at department knowledge-sharing forum.",
    "Ranked {rank} out of 200+ participants in SRM inter-college coding contest.",
    "Completed {course} certification with a score of {score}% on Coursera.",
    "Designed and deployed a personal project that received {users}+ active users within a month.",
]
_ACH_TOPICS  = ["REST API design", "ML model deployment", "cloud security", "DSA optimisation"]
_ACH_COURSES = ["Python for Data Science", "Machine Learning A-Z", "Full Stack Web Dev", "Cloud Foundations"]

def gen_achievements(cgpa):
    n = random.randint(2, 3)
    filled = [
        f"Solved {random.randint(150,350)}+ problems on LeetCode; peak contest rating {random.randint(1350,1850)}.",
        f"Ranked in top {random.choice([5,8,10,15])}% in TCS National Qualifier Test (NQT).",
        f"Won Best Project Award at SRM inter-department Tech Expo {random.choice([2023,2024,2025])}.",
        f"Received Merit Scholarship for maintaining CGPA above 8.5 for {random.choice([2,3])} consecutive semesters.",
        f"Contributed to {random.randint(2,5)} open-source repositories; {random.randint(40,150)}+ combined GitHub stars.",
        f"Completed Google Cloud 30-day Skills Boost challenge earning {random.randint(3,6)} skill badges.",
        f"Delivered a technical session on {random.choice(_ACH_TOPICS)} at department knowledge forum.",
        f"Ranked {random.randint(1,20)} out of 200+ participants in SRM inter-college coding contest.",
        f"Completed '{random.choice(_ACH_COURSES)}' on Coursera with a score of {random.randint(88,99)}%.",
        f"Deployed a personal project that gained {random.randint(100,500)}+ active users within its first month.",
    ]
    return random.sample(filled, min(n, len(filled)))


# ── Data generation ────────────────────────────────────────────────────────────

def gen_phone():
    prefix = random.choice(PHONE_PREFIXES)
    suffix = "".join([str(random.randint(0,9)) for _ in range(6)])
    return f"+91 {prefix}{suffix}"

def gen_email(name):
    clean = name.lower().replace(" ","").replace(".","")
    n = random.randint(2,4)
    suffix = "".join(random.choices(string.digits, k=n))
    return f"{clean}{suffix}@{EMAILS_DOMAIN}"

def gen_linkedin(name):
    slug = name.lower().replace(" ","-")
    n = random.randint(100000,999999)
    return f"linkedin.com/in/{slug}-{n}"

def gen_github(name):
    first = name.split()[0].lower()
    suffix = random.choice(["-dev","-code","-tech","_png","_git",""])
    return f"github.com/{first}{suffix}"

def gen_cgpa():
    r = random.random()
    if r < 0.40:   return round(random.uniform(6.0, 7.5), 2)
    elif r < 0.75: return round(random.uniform(7.5, 8.5), 2)
    elif r < 0.90: return round(random.uniform(8.5, 9.5), 2)
    else:
        return round(random.uniform(4.5, 6.0), 2) if random.random() < 0.5 else round(random.uniform(9.5, 10.0), 2)

def gen_school_marks(cgpa):
    base = cgpa * 10
    m10 = round(max(35.0, min(99.0, base + random.gauss(0, 8))), 1)
    m12 = round(max(35.0, min(99.0, (base + m10)/2 + random.gauss(0, 6))), 1)
    return m10, m12

def gen_backlogs(cgpa):
    if cgpa >= 8.5:    hist = random.choices([0,1], weights=[0.90,0.10])[0]
    elif cgpa >= 7.0:  hist = random.choices([0,1,2,3], weights=[0.60,0.25,0.10,0.05])[0]
    elif cgpa >= 6.0:  hist = random.choices([0,1,2,3,4], weights=[0.30,0.30,0.20,0.15,0.05])[0]
    else:              hist = random.choices([0,1,2,3,4,5], weights=[0.10,0.20,0.25,0.20,0.15,0.10])[0]
    active = 0 if hist == 0 else random.randint(0, min(hist, 2))
    return hist, active

def gen_certs(dept_short, n=None):
    pool_indices = DEPT_CERT_AFFINITY.get(dept_short, list(range(len(CERTS_ALL))))
    pool = [CERTS_ALL[i] for i in pool_indices if i < len(CERTS_ALL)]
    if not pool: pool = CERTS_ALL[:10]
    n = n or random.randint(3, 4)
    chosen = random.sample(pool, min(n, len(pool)))
    years = sorted(random.choices([2023,2024,2025], weights=[0.2,0.4,0.4], k=len(chosen)), reverse=True)
    return [{"name": c[0], "issuer": c[1], "tier": c[2], "year": y} for c, y in zip(chosen, years)]

def gen_skills(dept_short, cgpa):
    pool = SKILLS_BY_DEPT.get(dept_short, SKILLS_BY_DEPT["CSE"])
    return {k: random.sample(v, min(len(v), 4)) for k, v in pool.items()}

def gen_projects(dept_short, cgpa, n=None):
    pool = PROJECT_TITLES.get(dept_short, PROJECT_TITLES["CSE"])
    n = n or 3
    chosen = random.sample(pool, min(n, len(pool)))
    projects = []
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    for title, tech in chosen:
        start_yr = random.choice([2023,2024,2025])
        start_mo = random.choice(months)
        end = "Present" if random.random() < 0.3 else f"{start_yr + (1 if random.random()<0.3 else 0)}"
        bullets = [
            f"Built a {tech.split(',')[0].strip().lower()} module, achieving significant performance improvements over baseline.",
            f"Designed and exposed REST APIs; reduced manual coordination overhead.",
            f"Deployed on {random.choice(['AWS EC2','Heroku','Railway','Render','GCP App Engine'])} with CI/CD pipeline reducing deployment time by {random.randint(30,70)}%.",
        ]
        if random.random() < 0.5:
            bullets.append(f"Collaborated in a team of {random.randint(2,4)}, managing the codebase through structured GitHub workflows.")
        projects.append({
            "title": title,
            "tech": tech,
            "period": f"{start_mo} {start_yr} – {end}" if end == "Present" else f"{start_yr}",
            "bullets": bullets[:3],
        })
    return projects

def gen_internships(dept_short, cgpa, year):
    if random.random() < 0.55:  # 55% chance of having 1 internship
        pool = INTERNSHIP_ROLES.get(dept_short, INTERNSHIP_ROLES["CSE"])
        role = random.choice(pool)
        company = random.choice(COMPANIES_TIER1 + COMPANIES_TIER2 + COMPANIES_TIER3)
        dur = random.choice(["2 months", "3 months", "6 months"])
        return [{
            "role": role, "company": company, "duration": dur,
            "desc": "Contributed to core features, optimized performance, and collaborated with cross-functional teams."
        }]
    return []

def gen_clubs(n=None):
    n = n or random.randint(1, 2)
    pool = random.sample(CLUBS_TECHNICAL, min(1, len(CLUBS_TECHNICAL)))
    pool += random.sample(CLUBS_CULTURAL, min(1, len(CLUBS_CULTURAL)))
    return random.sample(pool, min(n, len(pool)))

def gen_activities(clubs, dept_short, year):
    acts = []
    if year >= 3 and random.random() < 0.8:
        n = random.randint(1,4)
        acts.append(f"Participated in {n}+ hackathons, delivering full-stack solutions under tight deadlines.")
    if random.random() < 0.7:
        acts.append("Actively practice competitive programming to sharpen problem-solving skills.")
    for club in clubs:
        role = random.choice(["Member", "Core Team Member"])
        acts.append(f"{role}, {club}")
    return acts[:4]

def build_student(student_id):
    gender = random.choices(["M","F","NB"], weights=[0.55,0.40,0.05])[0]
    names_m = FIRST_NAMES_M; names_f = FIRST_NAMES_F; names_nb = FIRST_NAMES_NB
    first = random.choice(names_m if gender=="M" else (names_f if gender=="F" else names_nb))
    last = random.choice(LAST_NAMES)
    name = f"{first} {last}"

    dept_full = random.choices(DEPARTMENTS, weights=DEPT_WEIGHTS)[0]
    dept_s = DEPT_SHORT[dept_full]
    year = random.choices([2,3,4], weights=[0.15,0.30,0.55])[0]
    cgpa = gen_cgpa()
    m10, m12 = gen_school_marks(cgpa)
    board10 = random.choice(BOARDS_10)
    board12 = random.choice(BOARDS_12)
    hist, active = gen_backlogs(cgpa)
    grad_year = GRADUATION_YEARS.get(year, 2025)

    phone = gen_phone()
    email = gen_email(name)
    linkedin = gen_linkedin(name)
    github = gen_github(name)

    skills = gen_skills(dept_s, cgpa)
    certs = gen_certs(dept_s)
    projects = gen_projects(dept_s, cgpa)
    internships = gen_internships(dept_s, cgpa, year)
    clubs = gen_clubs()
    activities = gen_activities(clubs, dept_s, year)
    achievements = gen_achievements(cgpa)
    research = []

    year_label = {2:"Pre-final year", 3:"Pre-final year", 4:"Final year"}.get(year, "")
    dept_core = dept_full.split('(')[0].strip()
    
    # Matching the objective precisely to the image style
    objective = (
        f"{year_label} {dept_core} student with strong fundamentals in "
        f"data structures, algorithms, and real-time applications. "
        f"Built and deployed systems using {', '.join(skills.get('Backend & Systems', ['REST APIs'])[:3])}. "
        f"{OBJECTIVES_BY_DEPT.get(dept_s, 'Seeking engineering internship opportunities.')}"
    )

    return {
        "student_id": student_id,
        "name": name,
        "gender": gender,
        "phone": phone,
        "email": email,
        "linkedin": linkedin,
        "github": github,
        "department": dept_full,
        "dept_short": dept_s,
        "year": year,
        "grad_year": grad_year,
        "cgpa": cgpa,
        "10th_marks": m10,
        "10th_board": board10,
        "12th_marks": m12,
        "12th_board": board12,
        "backlogs_history": hist,
        "active_backlogs": active,
        "objective": objective,
        "skills": skills,
        "certifications": certs,
        "projects": projects,
        "internships": internships,
        "clubs": clubs,
        "activities": activities,
        "achievements": achievements,
        "research": research,
    }


# ── FORMAT 1: Standard (matches Dhruvaraj's style exactly) ───────────────────

def make_style(name, **kw):
    from reportlab.lib.styles import ParagraphStyle as PS
    base = kw.pop("parent", None)
    s = PS(name, **kw)
    return s

def build_standard(student, out_path):
    doc = SimpleDocTemplate(out_path, pagesize=A4,
        rightMargin=14*mm, leftMargin=14*mm, topMargin=12*mm, bottomMargin=12*mm)

    N        = make_style("N",    fontName="Times-Roman",   fontSize=10.5, textColor=black, leading=14)
    N_tight  = make_style("N_tight", fontName="Times-Roman", fontSize=10.5, textColor=black, leading=13.5)
    NB       = make_style("NB",   fontName="Times-Bold",    fontSize=10.5, textColor=black, leading=14)
    SH       = make_style("SH",   fontName="Times-Bold",    fontSize=13,   textColor=black, leading=15,
                          spaceBefore=4*mm, spaceAfter=1.5*mm)
    TL       = make_style("TL",   fontName="Times-Bold",    fontSize=10.5, textColor=black, leading=14)
    SM       = make_style("SM",   fontName="Times-Roman",   fontSize=9.5,  textColor=HexColor("#333333"), leading=12)
    SM_Header= make_style("SM_Header", fontName="Times-Roman", fontSize=9.5, textColor=black, leading=12,
                          alignment=TA_CENTER)
    IT       = make_style("IT",   fontName="Times-Italic",  fontSize=10.5, textColor=black, leading=14)
    IT_Right = make_style("IT_Right", fontName="Times-Italic", fontSize=10.5, textColor=black, leading=14,
                          alignment=TA_RIGHT)
    NAME     = make_style("NAME", fontName="Times-Bold",    fontSize=22,   textColor=black, alignment=TA_CENTER)

    e = []

    # Header — use pipe separators to avoid XML entity issues
    e.append(Paragraph(student["name"], NAME))
    e.append(Spacer(1, 1.5*mm))
    contact1 = f'{student["phone"]}   |   {student["email"]}   |   {student["linkedin"]}'
    e.append(Paragraph(contact1, SM_Header))
    e.append(Paragraph(student["github"], SM_Header))
    e.append(Spacer(1, 2*mm))

    # Objective
    e.append(Paragraph("Objective", SH))
    e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))
    e.append(Paragraph(student["objective"], N_tight))

    # Education
    e.append(Paragraph("Education", SH))
    e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))

    edu_rows = [
        [Paragraph("<b>SRM Institute of Science and Technology</b>", NB), Paragraph("Kattankulathur, Chennai", IT_Right)],
        [Paragraph(f"<i>B.Tech in {student['department']}</i>", N),       Paragraph(f"CGPA: {student['cgpa']}/10", IT_Right)],
        [Paragraph(f"Expected Graduation: {student['grad_year']}", SM),    Paragraph("", SM)],
        [Paragraph(f"Class XII: {student['12th_marks']}% ({student['12th_board']})   |   "
                   f"Class X: {student['10th_marks']}% ({student['10th_board']})", SM), Paragraph("", SM)],
    ]
    edu_t = Table(edu_rows, colWidths=[120*mm, 62*mm])
    edu_t.setStyle(TableStyle([
        ('FONTSIZE',(0,0),(-1,-1),10),
        ('TOPPADDING',(0,0),(-1,-1),1),
        ('BOTTOMPADDING',(0,0),(-1,-1),1),
        ('LEFTPADDING',(0,0),(-1,-1),0),
        ('RIGHTPADDING',(0,0),(-1,-1),0),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
    ]))
    e.append(edu_t)
    e.append(Spacer(1, 2*mm))

    # Skills
    e.append(Paragraph("Skills", SH))
    e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))
    for level, skls in student["skills"].items():
        e.append(Paragraph(f"<b>{level}:</b> {', '.join(skls)}", N_tight))

    # Internships
    if student["internships"]:
        e.append(Paragraph("Experience", SH))
        e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))
        for it in student["internships"]:
            hdr = Table([[Paragraph(f"<b>{it['role']}</b> at {it['company']}", TL), Paragraph(it["duration"], IT_Right)]],
                        colWidths=[120*mm, 62*mm])
            hdr.setStyle(TableStyle([
                ('TOPPADDING',(0,0),(-1,-1),0),
                ('BOTTOMPADDING',(0,0),(-1,-1),0),
                ('LEFTPADDING',(0,0),(-1,-1),0),
                ('RIGHTPADDING',(0,0),(-1,-1),0),
            ]))
            e.append(hdr)
            e.append(Paragraph(f"• {it['desc']}", N_tight))
            e.append(Paragraph(f"• Worked closely with senior engineers; improved code coverage and reduced bug rate.", N_tight))
            e.append(Spacer(1, 2*mm))

    # Projects
    if student["projects"]:
        e.append(Paragraph("Projects", SH))
        e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))
        for p in student["projects"]:
            hdr = Table([[Paragraph(f"<b>{p['title']}</b>", TL), Paragraph(p["period"], IT_Right)]],
                        colWidths=[120*mm, 62*mm])
            hdr.setStyle(TableStyle([
                ('TOPPADDING',(0,0),(-1,-1),0),
                ('BOTTOMPADDING',(0,0),(-1,-1),0),
                ('LEFTPADDING',(0,0),(-1,-1),0),
                ('RIGHTPADDING',(0,0),(-1,-1),0),
            ]))
            e.append(hdr)
            e.append(Paragraph(p["tech"], IT))
            for b in p["bullets"]:
                e.append(Paragraph(f"• {b}", N_tight))
            e.append(Spacer(1, 2*mm))

    # Certifications
    if student["certifications"]:
        e.append(Paragraph("Certifications", SH))
        e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))
        for c in student["certifications"]:
            e.append(Paragraph(f"• {c['name']} — {c['issuer']} ({c['year']})", N_tight))
            e.append(Spacer(1, 1*mm))

    # Activities
    if student["activities"]:
        e.append(Paragraph("Activities &amp; Leadership", SH))
        e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))
        for a in student["activities"]:
            e.append(Paragraph(f"• {a}", N_tight))

    # Achievements
    if student.get("achievements"):
        e.append(Paragraph("Achievements", SH))
        e.append(HRFlowable(width="100%", thickness=0.8, color=black, spaceBefore=0, spaceAfter=1*mm))
        for a in student["achievements"]:
            e.append(Paragraph(f"• {a}", N_tight))

    doc.build(e)


# ── FORMAT 2: Two-column (sidebar layout) ─────────────────────────────────────

def build_two_column(student, out_path):
    from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, FrameBreak

    LEFT_W = 58*mm
    RIGHT_W = 112*mm
    GAP = 5*mm

    N   = make_style("N2",  fontName="Helvetica",      fontSize=8.5, textColor=C_SECONDARY, leading=12)
    NB  = make_style("NB2", fontName="Helvetica-Bold",  fontSize=8.5, textColor=C_SECONDARY, leading=12)
    SH  = make_style("SH2", fontName="Helvetica-Bold",  fontSize=10,   textColor=C_PRIMARY,   leading=13, spaceBefore=4*mm, spaceAfter=1*mm)
    SM  = make_style("SM2", fontName="Helvetica",       fontSize=7.5, textColor=C_MUTED,     leading=11)
    TL  = make_style("TL2", fontName="Helvetica-Bold",  fontSize=8.5, textColor=black,       leading=12)
    IT  = make_style("IT2", fontName="Helvetica-Oblique",fontSize=8,  textColor=C_MUTED,     leading=11)

    left_elements = []
    right_elements = []

    # LEFT
    left_elements.append(Paragraph(f'<font size="12" color="#000000"><b>{student["name"]}</b></font>', NB))
    left_elements.append(Paragraph(student["department"].split("(")[0].strip(), SM))
    left_elements.append(Spacer(1, 2*mm))
    left_elements.append(Paragraph(student["phone"], SM))
    left_elements.append(Paragraph(student["email"], SM))
    left_elements.append(Paragraph(student["linkedin"], SM))
    left_elements.append(Paragraph(student["github"], SM))

    left_elements.append(Paragraph("Skills", SH))
    for level, skls in student["skills"].items():
        left_elements.append(Paragraph(f"<b>{level}</b>", NB))
        for s in skls:
            left_elements.append(Paragraph(f"• {s}", N))

    if student["certifications"]:
        left_elements.append(Paragraph("Certifications", SH))
        for c in student["certifications"]:
            left_elements.append(Paragraph(f"• {c['name'][:35]}", N))
            left_elements.append(Paragraph(f"  {c['issuer']} | {c['year']}", SM))

    # RIGHT
    right_elements.append(Paragraph("Objective", SH))
    right_elements.append(Paragraph(student["objective"], N))

    right_elements.append(Paragraph("Education", SH))
    right_elements.append(Paragraph("<b>SRM Institute of Science and Technology</b>", NB))
    right_elements.append(Paragraph(f"B.Tech – {student['department']}", N))
    right_elements.append(Paragraph(f"CGPA: {student['cgpa']}/10 | Expected: {student['grad_year']}", N))
    right_elements.append(Paragraph(f"Class XII: {student['12th_marks']}% ({student['12th_board']}) | Class X: {student['10th_marks']}% ({student['10th_board']})", SM))
    if student["active_backlogs"] > 0:
        right_elements.append(Paragraph(f"Active backlogs: {student['active_backlogs']}", SM))

    if student["internships"]:
        right_elements.append(Paragraph("Experience", SH))
        for it in student["internships"]:
            right_elements.append(Paragraph(f"<b>{it['role']}</b> | {it['company']}", TL))
            right_elements.append(Paragraph(it["duration"], IT))
            right_elements.append(Paragraph(f"• {it['desc']}", N))
            right_elements.append(Spacer(1, 1*mm))

    if student["projects"]:
        right_elements.append(Paragraph("Projects", SH))
        for p in student["projects"]:
            right_elements.append(Paragraph(f"<b>{p['title']}</b> | {p['period']}", TL))
            right_elements.append(Paragraph(p["tech"], IT))
            for b in p["bullets"]:
                right_elements.append(Paragraph(f"• {b}", N))
            right_elements.append(Spacer(1, 1*mm))

    if student["activities"]:
        right_elements.append(Paragraph("Activities", SH))
        for a in student["activities"][:4]:
            right_elements.append(Paragraph(f"• {a}", N))

    if student.get("achievements"):
        right_elements.append(Paragraph("Achievements", SH))
        for a in student["achievements"]:
            right_elements.append(Paragraph(f"• {a}", N))

    w, h = A4

    doc = BaseDocTemplate(out_path, pagesize=A4, rightMargin=10*mm, leftMargin=10*mm, topMargin=12*mm, bottomMargin=12*mm)
    frame_left  = Frame(10*mm,  10*mm, LEFT_W,  h-22*mm, id="left",  leftPadding=3*mm, rightPadding=3*mm)
    frame_right = Frame(10*mm+LEFT_W+GAP, 10*mm, RIGHT_W, h-22*mm, id="right", leftPadding=2*mm)

    def sidebar_bg(canv, doc):
        canv.setFillColor(C_SIDEBAR)
        canv.rect(10*mm, 10*mm, LEFT_W, h-20*mm, fill=1, stroke=0)

    pt = PageTemplate(id="two_col", frames=[frame_left, frame_right], onPage=sidebar_bg)
    doc.addPageTemplates([pt])
    doc.build(left_elements + [FrameBreak()] + right_elements)

# ── FORMAT 3: Table-heavy ─────────────────────────────────────────────────────

def build_table_heavy(student, out_path):
    # usable width = 210 - 15 - 15 = 180mm
    doc = SimpleDocTemplate(out_path, pagesize=A4, rightMargin=15*mm, leftMargin=15*mm, topMargin=14*mm, bottomMargin=14*mm)

    N  = make_style("N3",  fontName="Helvetica",          fontSize=10,  textColor=C_SECONDARY, leading=14)
    NB = make_style("NB3", fontName="Helvetica-Bold",      fontSize=10,  textColor=C_SECONDARY, leading=14)
    NI = make_style("NI3", fontName="Helvetica-Oblique",   fontSize=9.5, textColor=C_MUTED,     leading=13)
    SH = make_style("SH3", fontName="Helvetica-Bold",      fontSize=12,  textColor=C_PRIMARY,   leading=15, spaceBefore=8*mm, spaceAfter=2.5*mm)
    SM = make_style("SM3", fontName="Helvetica",           fontSize=9.5, textColor=C_MUTED,     leading=13)
    NAME_STYLE = make_style("NAME3", fontName="Helvetica-Bold", fontSize=22, textColor=black, leading=26)

    PAD = 12   # uniform row padding

    def base_ts():
        return [
            ('BACKGROUND',   (0,0), (-1,0), C_PRIMARY),
            ('TEXTCOLOR',    (0,0), (-1,0), white),
            ('FONTNAME',     (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE',     (0,0), (-1,-1), 10),
            ('GRID',         (0,0), (-1,-1), 0.4, C_DIVIDER),
            ('TOPPADDING',   (0,0), (-1,-1), PAD),
            ('BOTTOMPADDING',(0,0), (-1,-1), PAD),
            ('LEFTPADDING',  (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ('ROWBACKGROUNDS',(0,1),(-1,-1), [white, HexColor("#f4f6f8")]),
            ('VALIGN',       (0,0), (-1,-1), 'TOP'),
        ]

    e = []

    # ── Header ──────────────────────────────────────────────────────────────────
    e.append(Paragraph(student["name"], NAME_STYLE))
    e.append(Spacer(1, 2*mm))
    e.append(Paragraph(f'{student["phone"]}   |   {student["email"]}   |   {student["linkedin"]}', SM))
    e.append(Paragraph(student["github"], SM))
    e.append(HRFlowable(width="100%", thickness=2, color=C_PRIMARY, spaceBefore=3*mm, spaceAfter=4*mm))

    # ── Education  (cols: 50+78+30+22 = 180mm) ──────────────────────────────────
    e.append(Paragraph("EDUCATION", SH))
    edu_data = [
        [Paragraph("<b>Qualification</b>", NB), Paragraph("<b>Institution / Board</b>", NB),
         Paragraph("<b>Score</b>", NB), Paragraph("<b>Year</b>", NB)],
        [Paragraph(f"B.Tech – {student['dept_short']}", N),
         Paragraph("SRM Institute of Science and Technology, Kattankulathur", N),
         Paragraph(f"CGPA: {student['cgpa']}", N), Paragraph(str(student["grad_year"]), N)],
        [Paragraph("Class XII", N), Paragraph(student["12th_board"], N),
         Paragraph(f"{student['12th_marks']}%", N), Paragraph("2021", N)],
        [Paragraph("Class X",   N), Paragraph(student["10th_board"], N),
         Paragraph(f"{student['10th_marks']}%",  N), Paragraph("2019", N)],
    ]
    edu_t = Table(edu_data, colWidths=[50*mm, 78*mm, 30*mm, 22*mm])
    edu_t.setStyle(TableStyle(base_ts()))
    e.append(edu_t)
    e.append(Spacer(1, 6*mm))

    # ── Technical Skills  (cols: 50+130 = 180mm) ────────────────────────────────
    e.append(Paragraph("TECHNICAL SKILLS", SH))
    skill_rows = [[Paragraph("<b>Category</b>", NB), Paragraph("<b>Technologies</b>", NB)]]
    for level, skls in student["skills"].items():
        skill_rows.append([Paragraph(level, NB), Paragraph(", ".join(skls), N)])
    sk_t = Table(skill_rows, colWidths=[50*mm, 130*mm])
    sk_t.setStyle(TableStyle(base_ts()))
    e.append(sk_t)
    e.append(Spacer(1, 6*mm))

    # ── Certifications  (cols: 112+46+22 = 180mm) ───────────────────────────────
    if student["certifications"]:
        e.append(Paragraph("CERTIFICATIONS", SH))
        cert_rows = [[Paragraph("<b>Certification</b>", NB), Paragraph("<b>Issuer</b>", NB), Paragraph("<b>Year</b>", NB)]]
        for c in student["certifications"]:
            cert_rows.append([Paragraph(c["name"], N), Paragraph(c["issuer"], N), Paragraph(str(c["year"]), N)])
        cert_t = Table(cert_rows, colWidths=[112*mm, 46*mm, 22*mm])
        cert_t.setStyle(TableStyle(base_ts()))
        e.append(cert_t)
        e.append(Spacer(1, 6*mm))

    # ── Experience  (cols: 78+80+22 = 180mm) ────────────────────────────────────
    if student["internships"]:
        e.append(Paragraph("EXPERIENCE", SH))
        int_rows = [[Paragraph("<b>Role</b>", NB), Paragraph("<b>Company</b>", NB), Paragraph("<b>Duration</b>", NB)]]
        for it in student["internships"]:
            int_rows.append([Paragraph(it["role"], N), Paragraph(it["company"], N), Paragraph(it["duration"], NI)])
        int_t = Table(int_rows, colWidths=[78*mm, 80*mm, 22*mm])
        int_t.setStyle(TableStyle(base_ts()))
        e.append(int_t)
        e.append(Spacer(1, 6*mm))

    # ── Projects  (title+tech header + bullet sub-rows; cols: 78+80+22 = 180mm) ──
    if student["projects"]:
        e.append(Paragraph("PROJECTS", SH))
        proj_rows = [[Paragraph("<b>Project Title</b>", NB), Paragraph("<b>Tech Stack</b>", NB), Paragraph("<b>Period</b>", NB)]]
        for p in student["projects"]:
            proj_rows.append([Paragraph(f"<b>{p['title']}</b>", N), Paragraph(p["tech"], NI), Paragraph(p["period"], SM)])
            bullet_text = "   ".join([f"• {b}" for b in p["bullets"]])
            proj_rows.append([Paragraph(bullet_text, NI), Paragraph("", N), Paragraph("", N)])
        proj_t = Table(proj_rows, colWidths=[78*mm, 80*mm, 22*mm])
        ts = base_ts()
        for i in range(len(student["projects"])):
            ts.append(('SPAN', (0, i*2+2), (2, i*2+2)))
        proj_t.setStyle(TableStyle(ts))
        e.append(proj_t)
        e.append(Spacer(1, 6*mm))

    # ── Activities ──────────────────────────────────────────────────────────────
    if student["activities"]:
        e.append(Paragraph("ACTIVITIES &amp; LEADERSHIP", SH))
        for a in student["activities"]:
            e.append(Paragraph(f"• {a}", N))
            e.append(Spacer(1, 2*mm))

    # ── Achievements  (cols: 15+165 = 180mm) ────────────────────────────────────
    if student.get("achievements"):
        e.append(Paragraph("ACHIEVEMENTS", SH))
        ach_rows = [[Paragraph("<b>#</b>", NB), Paragraph("<b>Achievement</b>", NB)]]
        for i, a in enumerate(student["achievements"], 1):
            ach_rows.append([Paragraph(str(i), N), Paragraph(a, N)])
        ach_t = Table(ach_rows, colWidths=[15*mm, 165*mm])
        ach_t.setStyle(TableStyle(base_ts()))
        e.append(ach_t)

    doc.build(e)

# ── FORMAT 4: LaTeX style ─────────────────────────────────────────────────────

def build_latex_style(student, out_path):
    doc = SimpleDocTemplate(out_path, pagesize=A4, rightMargin=20*mm, leftMargin=20*mm, topMargin=15*mm, bottomMargin=15*mm)

    MONO = "Courier"
    MONO_B = "Courier-Bold"
    C_BLK = HexColor("#000000")

    N  = make_style("NL",  fontName=MONO,   fontSize=9.5,  textColor=C_BLK, leading=14)
    NB = make_style("NBL", fontName=MONO_B, fontSize=9.5,  textColor=C_BLK, leading=14)
    SH = make_style("SHL2",fontName=MONO_B, fontSize=10.5, textColor=C_BLK, leading=14, spaceBefore=5*mm, spaceAfter=1*mm)
    SM = make_style("SML", fontName=MONO,   fontSize=9,    textColor=HexColor("#444444"), leading=13)
    BIG= make_style("BGL", fontName=MONO_B, fontSize=16,   textColor=C_BLK, leading=20, alignment=TA_CENTER)
    CTR= make_style("CTL", fontName=MONO,   fontSize=9,    textColor=C_BLK, leading=13, alignment=TA_CENTER)

    e = []
    e.append(Paragraph(student["name"].upper(), BIG))
    e.append(Paragraph(f"{student['phone']}  |  {student['email']}  |  {student['linkedin']}", CTR))
    e.append(HRFlowable(width="100%", thickness=1.5, color=C_BLK, spaceBefore=2*mm, spaceAfter=1*mm))

    def section(title):
        e.append(Spacer(1, 1*mm))
        e.append(Paragraph(title.upper(), SH))
        e.append(HRFlowable(width="100%", thickness=0.7, color=C_BLK, spaceAfter=1.5*mm))

    section("Education")
    e.append(Paragraph(f"SRM INSTITUTE OF SCIENCE AND TECHNOLOGY", NB))
    e.append(Paragraph(f"Location: Kattankulathur, Chennai", SM))
    e.append(Paragraph(f"Degree  : B.Tech in {student['department']}", N))
    e.append(Paragraph(f"CGPA    : {student['cgpa']}/10.0   |   Expected: {student['grad_year']}", N))
    e.append(Paragraph(f"Class XII: {student['12th_marks']}% ({student['12th_board']})   |   "
                       f"Class X: {student['10th_marks']}% ({student['10th_board']})", SM))
    e.append(Spacer(1, 1*mm))

    section("Technical Skills")
    for level, skls in student["skills"].items():
        e.append(Paragraph(f"{level[:12].upper():<13}: {', '.join(skls)}", N))
        e.append(Spacer(1, 0.5*mm))

    if student["internships"]:
        section("Experience")
        for it in student["internships"]:
            e.append(Paragraph(f"{it['role']} at {it['company']} ({it['duration']})", NB))
            e.append(Paragraph(f"  * {it['desc']}", N))
            e.append(Paragraph(f"  * Worked closely with senior engineers; improved code coverage and reduced bug rate.", N))
            e.append(Spacer(1, 2*mm))

    if student["projects"]:
        section("Projects")
        for p in student["projects"]:
            e.append(Paragraph(f"{p['title']} ({p['period']})", NB))
            e.append(Paragraph(f"Technologies: {p['tech']}", SM))
            for b in p["bullets"]:
                e.append(Paragraph(f"  * {b}", N))
            e.append(Spacer(1, 2*mm))

    if student["certifications"]:
        section("Certifications")
        for c in student["certifications"]:
            e.append(Paragraph(f"[{c['year']}] {c['name']} -- {c['issuer']}", N))
            e.append(Spacer(1, 1*mm))

    if student["activities"]:
        section("Activities")
        for a in student["activities"]:
            e.append(Paragraph(f"* {a}", N))
            e.append(Spacer(1, 1*mm))

    if student.get("achievements"):
        section("Achievements")
        for a in student["achievements"]:
            e.append(Paragraph(f"* {a}", N))
            e.append(Spacer(1, 1*mm))

    doc.build(e)

# ── FORMAT 5: Dense text ──────────────────────────────────────────────────────

def build_dense_text(student, out_path):
    doc = SimpleDocTemplate(out_path, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=14*mm, bottomMargin=14*mm)

    N = make_style("ND", fontName="Helvetica", fontSize=9, textColor=C_SECONDARY, leading=13)
    B = make_style("BD", fontName="Helvetica-Bold", fontSize=9, textColor=black, leading=13)
    SM= make_style("SD", fontName="Helvetica", fontSize=8.5, textColor=C_MUTED, leading=12)
    H1= make_style("H1D",fontName="Helvetica-Bold", fontSize=15, textColor=C_PRIMARY, leading=20)

    e = []
    e.append(Paragraph(student["name"], H1))
    e.append(Paragraph(f"{student['phone']} | {student['email']} | {student['linkedin']} | {student['github']}", SM))
    e.append(Spacer(1, 2*mm))

    e.append(Paragraph(f"<b>Objective:</b> {student['objective']}", N))
    e.append(Spacer(1, 1.5*mm))

    edu_str = (f"<b>Education:</b> B.Tech in {student['department']}, SRM Institute of Science and Technology, "
               f"Kattankulathur — CGPA: {student['cgpa']}/10 (Expected {student['grad_year']}). "
               f"Class XII: {student['12th_marks']}% [{student['12th_board']}]. "
               f"Class X: {student['10th_marks']}% [{student['10th_board']}].")
    e.append(Paragraph(edu_str, N))
    e.append(Spacer(1, 1.5*mm))

    skill_parts = [f"{k}: {', '.join(v)}" for k, v in student["skills"].items()]
    e.append(Paragraph(f"<b>Technical Skills:</b> {' | '.join(skill_parts)}.", N))
    e.append(Spacer(1, 1.5*mm))

    if student["internships"]:
        int_str = "<b>Experience:</b> "
        parts = [f"{it['role']} at {it['company']} ({it['duration']}): {it['desc']}" for it in student["internships"]]
        e.append(Paragraph(int_str + " | ".join(parts) + ".", N))
        e.append(Spacer(1, 1.5*mm))

    if student["projects"]:
        proj_str = "<b>Projects:</b> "
        parts = [f"{p['title']} ({p['tech']}, {p['period']}): {p['bullets'][0]}" for p in student["projects"]]
        e.append(Paragraph(proj_str + " | ".join(parts) + ".", N))
        e.append(Spacer(1, 1.5*mm))

    if student["certifications"]:
        cert_names = [f"{c['name']} ({c['issuer']}, {c['year']})" for c in student["certifications"]]
        e.append(Paragraph(f"<b>Certifications:</b> {'; '.join(cert_names)}.", N))
        e.append(Spacer(1, 1.5*mm))

    if student["activities"]:
        e.append(Paragraph(f"<b>Activities &amp; Leadership:</b> {'; '.join(student['activities'])}.", N))
        e.append(Spacer(1, 1.5*mm))

    if student.get("achievements"):
        e.append(Paragraph(f"<b>Achievements:</b> {'; '.join(student['achievements'])}.", N))

    doc.build(e)


# ── Ground truth JSON ─────────────────────────────────────────────────────────

def save_ground_truth(student, fmt, filename):
    gt = {
        "student_id": student["student_id"],
        "format_type": fmt,
        "pdf_filename": filename,
        "ground_truth": {
            "name": student["name"],
            "cgpa": student["cgpa"],
            "10th_marks": student["10th_marks"],
            "10th_board": student["10th_board"],
            "12th_marks": student["12th_marks"],
            "12th_board": student["12th_board"],
            "department": student["department"],
            "year_of_study": student["year"],
            "active_backlogs": student["active_backlogs"],
            "skills": {k: v for k, v in student["skills"].items()},
            "all_skills_flat": [s for skls in student["skills"].values() for s in skls],
            "certifications": [c["name"] for c in student["certifications"]],
            "cert_count": len(student["certifications"]),
            "internship_count": len(student["internships"]),
            "project_count": len(student["projects"]),
            "has_research": len(student["research"]) > 0,
            "phone": student["phone"],
            "email": student["email"],
        }
    }
    gt_path = os.path.join(GT_DIR, f"{student['student_id']}_{fmt}.json")
    with open(gt_path, "w") as f:
        json.dump(gt, f, indent=2)


# ── Main generation loop ──────────────────────────────────────────────────────

FORMATS = {
    "standard":    build_standard,
    "two_column":  build_two_column,
    "table_heavy": build_table_heavy,
    "latex_style": build_latex_style,
    "dense_text":  build_dense_text,
}

PER_FORMAT = 200

def main():
    for fmt in FORMATS:
        os.makedirs(os.path.join(OUTPUT_DIR, fmt), exist_ok=True)

    print("=" * 60)
    print("  SRM Student Resume Generator")
    print(f"  Producing {PER_FORMAT * len(FORMATS)} PDFs ({PER_FORMAT} per format)")
    print("=" * 60)

    total = 0
    errors = 0
    for fmt, builder in FORMATS.items():
        print(f"\n[{fmt.upper()}] Generating {PER_FORMAT} resumes...")
        for i in range(1, PER_FORMAT + 1):
            random.seed(i * 1000 + hash(fmt) % 1000)  # unique seed per resume
            sid = f"SRM_{fmt[:3].upper()}_{i:03d}"
            student = build_student(sid)
            filename = f"{sid}_resume.pdf"
            out_path = os.path.join(OUTPUT_DIR, fmt, filename)
            try:
                builder(student, out_path)
                total += 1
                if i % 20 == 0:
                    print(f"  -> {i}/{PER_FORMAT} done")
            except Exception as ex:
                import traceback
                print(f"  ERROR on {sid}: {ex}")
                traceback.print_exc()
                errors += 1

    print(f"\n{'='*60}")
    print(f"  Done. {total} PDFs generated, {errors} errors.")
    print(f"  Resumes saved to: {OUTPUT_DIR}/")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()

