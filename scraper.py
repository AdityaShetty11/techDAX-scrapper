#!/usr/bin/env python3
"""TecDAX Career Portal Job Scraper & CV Matcher — V3"""

import time
import re
import html as html_module
import urllib.parse
import urllib.robotparser
from datetime import datetime, date
from bs4 import BeautifulSoup
import requests
import pdfplumber

# ─── CV Path ─────────────────────────────────────────────────────────────────
CV_PATHS = [
    "/Users/adityashetty/Google Drive/My Drive/Personal/Resume/2026/Full CV 5.0/Aditya_Shetty_CV_mit_Summary.pdf",
    "/Users/adityashetty/Library/CloudStorage/GoogleDrive-aditya.shetty306@gmail.com/My Drive/Personal/Resume/2026/Full CV 5.0/Aditya_Shetty_CV_mit_Summary.pdf",
]

# ─── Candidate Profile (loaded from CV or fallback) ──────────────────────────
CANDIDATE: dict = {}


def load_candidate_from_cv() -> dict:
    text = ""
    for path in CV_PATHS:
        try:
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    text += (page.extract_text() or "") + "\n"
            print(f"  CV parsed from: {path}")
            print(f"  CV text length: {len(text)} chars", flush=True)
            break
        except Exception as e:
            print(f"  CV path failed ({path}): {e}", flush=True)

    if not text:
        print("  WARNING: Could not read CV — using hardcoded fallback profile", flush=True)

    return {
        "name": "Aditya Shetty",
        "location": "Hof, Germany",
        "seniority": "Master's Student — Werkstudent / Internship / Mandatory Internship / Thesis",
        "education": (
            "M.Sc Software Engineering for Industrial Applications, Hof University of Applied Sciences (Oct 2025–Present)\n"
            "B.Eng Computer Science & Engineering, VTU India (2015–2019)"
        ),
        "work_history": [
            {"role": "Frontend Developer", "company": "PwC", "period": "2023–2025"},
            {"role": "Software Engineer (Frontend)", "company": "EY", "period": "2019–2023"},
        ],
        "experience_summary": (
            "6+ years total: Frontend Developer @ PwC (2023–2025), "
            "Software Engineer (Frontend) @ EY (2019–2023)"
        ),
        "target_roles": [
            "Werkstudent", "Working Student", "Intern", "Internship",
            "Pflichtpraktikum", "Praktikant", "Frontend Developer",
            "Software Engineer", "React Developer", "Web Developer",
            "Full-Stack Developer", "Software Developer",
        ],
        "skills_technical": [
            "react", "react.js", "reactjs", "typescript", "javascript", "python",
            "html", "css", "html/css", "node.js", "nodejs", "rest api", "rest",
            "git", "agile", "scrum", "component", "frontend", "web application",
            "recharts", "ollama", "llm", "generative ai", "cloud", "iot",
            "non-relational database", "nosql", "n8n", "etl",
        ],
        "domain_experience": [
            "insurance", "fintech", "enterprise", "kpi", "dashboard", "reporting",
            "ui/ux", "ux", "ui", "responsive design", "pwa", "accessibility",
            "requirement engineering", "agile", "scrum",
        ],
        "languages": ["english", "german"],
        "relocation_preference": "Yes — anywhere in Germany. Europe acceptable. Outside Europe: not preferred.",
        "cv_text": text,
    }


# ─── TecDAX Company List ──────────────────────────────────────────────────────
COMPANIES = [
    {
        "name": "1&1 Drillisch",
        "url": "https://www.1und1.jobs/",
        "student_paths": ["/werkstudent", "/internship", "/?q=werkstudent", "/?q=software"],
    },
    {
        "name": "Adtran",
        "url": "https://www.adtran.com/careers",
        "student_paths": ["/internship", "/student", "/jobs"],
    },
    {
        "name": "Aixtron",
        "url": "https://www.aixtron.com/en/careers",
        "student_paths": ["/en/careers/job-offers", "/en/careers/students-graduates"],
    },
    {
        "name": "Atoss Software SE",
        "url": "https://www.atoss.com/en/company/careers",
        "student_paths": ["/en/company/careers/students", "/en/company/careers/jobs"],
    },
    {
        "name": "Bechtle",
        "url": "https://www.bechtle.com/careers",
        "student_paths": [
            "/karriere/studenten-schueler",
            "/karriere/jobs?search=werkstudent",
            "/karriere/jobs?search=praktikum",
            "/karriere/jobs?search=software",
        ],
    },
    {
        "name": "Cancom SE",
        "url": "https://www.cancom.com/careers",
        "student_paths": ["/careers/students", "/careers/internship", "/de/career/jobs"],
    },
    {
        "name": "Carl Zeiss Meditec",
        "url": "https://www.zeiss.com/careers",
        "student_paths": [
            "/careers/de/de/job-offers/students.html",
            "/careers/de/de/job-offers.html?q=werkstudent",
            "/careers/de/de/job-offers.html?q=intern",
        ],
    },
    {
        "name": "CompuGroup Medical",
        "url": "https://www.cgm.com/careers",
        "student_paths": ["/careers/student-jobs", "/careers/internships", "/int_en/careers/jobs.html"],
    },
    {
        "name": "Deutsche Telekom",
        "url": "https://www.telekom.com/en/careers",
        "student_paths": [
            "https://www.telekom.com/en/careers/jobs?q=werkstudent&location=Germany",
            "https://www.telekom.com/en/careers/jobs?q=software+developer&location=Germany",
            "https://www.telekom.com/en/careers/jobs?q=internship&location=Germany",
        ],
    },
    {
        "name": "Energiekontor",
        "url": "https://www.energiekontor.de/karriere",
        "student_paths": ["/karriere/stellenangebote", "/karriere/praktikum"],
    },
    {
        "name": "Evotec",
        "url": "https://www.evotec.com/en/career",
        "student_paths": ["/en/career/students", "/en/career/open-positions"],
    },
    {
        "name": "Freenet",
        "url": "https://www.freenet-group.de/karriere",
        "student_paths": ["/karriere/stellenangebote", "/karriere/studierende"],
    },
    {
        "name": "Hensoldt",
        "url": "https://www.hensoldt.net/careers",
        "student_paths": ["/careers/students-graduates", "/careers/internships", "/careers/jobs"],
    },
    {
        "name": "Infineon Technologies",
        "url": "https://www.infineon.com/cms/en/careers",
        "student_paths": [
            "https://www.infineon.com/cms/en/careers/jobs/search/?term=werkstudent&location=germany",
            "https://www.infineon.com/cms/en/careers/jobs/search/?term=internship&location=germany",
            "https://www.infineon.com/cms/en/careers/jobs/search/?term=software&location=germany",
        ],
    },
    {
        "name": "Jenoptik",
        "url": "https://www.jenoptik.com/career",
        "student_paths": ["/career/students-and-graduates", "/career/jobs"],
    },
    {
        "name": "Kontron",
        "url": "https://www.kontron.com/en/careers",
        "student_paths": ["/en/careers/students", "/en/careers/job-offers"],
    },
    {
        "name": "MorphoSys",
        "url": "https://www.morphosys.com/careers",
        "student_paths": ["/careers/students", "/careers/open-positions"],
    },
    {
        "name": "Nagarro SE",
        "url": "https://www.nagarro.com/careers",
        "student_paths": [
            "/en/careers/open-positions/germany",
            "/en/careers/open-positions",
        ],
    },
    {
        "name": "Nemetschek",
        "url": "https://www.nemetschek.com/career",
        "student_paths": ["/career/student-jobs", "/career/job-offers"],
    },
    {
        "name": "Nordex",
        "url": "https://www.nordex-online.com/en/careers",
        "student_paths": [
            "/en/careers/students-graduates",
            "/en/careers/jobs?q=werkstudent",
            "/en/careers/jobs?q=software",
        ],
    },
    {
        "name": "PNE AG",
        "url": "https://www.pne-ag.com/career",
        "student_paths": ["/career/students", "/career/job-offers"],
    },
    {
        "name": "Qiagen",
        "url": "https://www.qiagen.com/careers",
        "student_paths": ["/careers/students", "/careers/open-positions"],
    },
    {
        "name": "SAP",
        "url": "https://jobs.sap.com",
        "student_paths": [
            "https://jobs.sap.com/search/?q=werkstudent&location=Germany&startrow=0",
            "https://jobs.sap.com/search/?q=intern+software&location=Germany&startrow=0",
            "https://jobs.sap.com/search/?q=developer+intern&location=Germany&startrow=0",
            "https://jobs.sap.com/search/?q=working+student&location=Germany&startrow=0",
        ],
    },
    {
        "name": "Sartorius",
        "url": "https://www.sartorius.com/en/careers",
        "student_paths": ["/en/careers/students-graduates", "/en/careers/job-search"],
    },
    {
        "name": "Siemens Healthineers",
        "url": "https://www.siemens-healthineers.com/careers",
        "student_paths": [
            "/careers/career-levels/student-programs",
            "/careers/search-jobs?keywords=werkstudent&country=DE",
            "/careers/search-jobs?keywords=software&country=DE",
        ],
    },
    {
        "name": "Siltronic",
        "url": "https://www.siltronic.com/en/career",
        "student_paths": ["/en/career/students-graduates", "/en/career/open-positions"],
    },
    {
        "name": "SMA Solar Technology",
        "url": "https://www.sma.de/en/career",
        "student_paths": [
            "/en/career/students-graduates",
            "https://www.sma.de/en/career/job-offers?search=werkstudent",
            "https://www.sma.de/en/career/job-offers?search=software",
        ],
    },
    {
        "name": "TeamViewer",
        "url": "https://careers.teamviewer.com/",
        "student_paths": ["/jobs", "/?department=student", "/?q=werkstudent"],
    },
    {
        "name": "United Internet",
        "url": "https://www.united-internet.de/karriere",
        "student_paths": ["/karriere/stellenangebote", "/karriere/studenten"],
    },
    {
        "name": "Verbio",
        "url": "https://www.verbio.de/karriere",
        "student_paths": ["/karriere/stellenangebote", "/karriere/praktikum"],
    },
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9,de;q=0.8",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

SESSION = requests.Session()
SESSION.headers.update(HEADERS)

# ─── Location / Language helpers ──────────────────────────────────────────────
GERMAN_LOCATION_TOKENS = [
    "germany", "deutschland", "berlin", "munich", "münchen", "hamburg",
    "frankfurt", "stuttgart", "cologne", "köln", "düsseldorf", "dresden",
    "erlangen", "heidelberg", "darmstadt", "mannheim", "bremen", "hannover",
    "nuremberg", "nürnberg", "bavaria", "bayern", "hof", "leipzig",
    "ingolstadt", "augsburg", "fürth", "würzburg", "regensburg",
    "munich,", "karlsruhe", "ulm", "aachen", "bonn", "münster",
    "wiesbaden", "bielefeld", "bochum", "wuppertal", "gelsenkirchen",
    "potsdam", "jena", "kiel", "rostock", "kassel", "lübeck", "erfurt",
]

EUROPE_TOKENS = [
    "austria", "österreich", "wien", "vienna", "graz",
    "switzerland", "schweiz", "zürich", "zurich", "geneva", "basel",
    "netherlands", "amsterdam", "rotterdam", "eindhoven",
    "belgium", "brussels", "antwerp",
    "france", "paris", "lyon", "toulouse",
    "spain", "madrid", "barcelona",
    "italy", "milan", "rome",
    "poland", "warsaw", "krakow", "wroclaw",
    "portugal", "lisbon", "porto",
    "czech republic", "czechia", "prague", "brno",
    "denmark", "copenhagen",
    "sweden", "stockholm",
    "finland", "helsinki",
    "ireland", "dublin",
    "romania", "bucharest",
    "hungary", "budapest",
    "europe",
]

OUTSIDE_EUROPE_TOKENS = [
    "india", "noida", "bangalore", "bengaluru", "pune", "hyderabad", "gurgaon",
    "mumbai", "delhi", "chennai",
    "united states", " usa", " us ", "new york", "austin", "seattle", "california",
    "san francisco", "boston", "chicago",
    "canada", "toronto", "vancouver", "montreal",
    "singapore", "australia", "new zealand",
    "china", "japan", "korea", "malaysia", "vietnam",
    "brazil", "mexico", "argentina",
    "uae", "dubai", "saudi arabia",
]


def infer_country(location: str, description: str, url: str = "") -> str:
    text = " ".join(filter(None, [location, description, url])).lower()
    for t in GERMAN_LOCATION_TOKENS:
        if t in text:
            return "Germany"
    for t in OUTSIDE_EUROPE_TOKENS:
        if t in text:
            return "Outside Europe"
    for t in EUROPE_TOKENS:
        if t in text:
            return "Europe (non-DE)"
    if "remote" in text or "hybrid" in text:
        return "Remote/Unknown"
    return "Germany"  # TecDAX companies are German by default


def infer_language_requirement(description: str, title: str = "") -> str:
    text = (title + " " + description).lower()
    # C1/C2 / native — strong requirement
    patterns_c2 = [
        r"\b(c1|c2)\b[^\n]{0,30}\b(german|deutsch)\b",
        r"\b(german|deutsch)\b[^\n]{0,30}\b(c1|c2)\b",
        r"\b(native|muttersprachlich|fließend|verhandlungssicher)\b[^\n]{0,30}\b(german|deutsch)\b",
        r"\b(german|deutsch)\b[^\n]{0,30}\b(native|muttersprachlich|fließend|verhandlungssicher)\b",
        r"\bsehr gute deutschkenntnisse\b",
        r"\bdeutsch[kK]enntnisse[^\n]{0,20}(c1|c2|verhandlungssicher|fließend)\b",
    ]
    for pat in patterns_c2:
        if re.search(pat, text):
            return "German C1/C2 Required"
    # B1/B2 — manageable
    patterns_b = [
        r"\b(b1|b2)\b[^\n]{0,30}\b(german|deutsch)\b",
        r"\b(german|deutsch)\b[^\n]{0,30}\b(b1|b2)\b",
        r"\bgute deutschkenntnisse\b",
        r"\bgerman (required|language)\b",
    ]
    for pat in patterns_b:
        if re.search(pat, text):
            return "German B1/B2"
    if re.search(r"\benglish.{0,30}(only|required|fluent|working language)\b", text):
        return "English Only"
    if "english" in text and "german" not in text and "deutsch" not in text:
        return "English Mentioned"
    if "german" in text or "deutsch" in text:
        return "German Mentioned"
    return "Not specified"


# ─── Pre-filter ───────────────────────────────────────────────────────────────
SENIOR_TITLE_KW = [
    "senior", "sr.", " lead ", "principal", "staff engineer", "head of",
    " director", " vp ", "vice president", " chief ", "cto", "ceo", "coo",
    "architect ", "distinguished", " fellow",
]
NON_SOFTWARE_TITLE_KW = [
    "sales ", "account manager", "account executive", "marketing",
    " legal ", "finance ", " procurement", " hr ", "human resources",
    "recruiting", "recruiter", "customer support", "customer success",
    " controller", " accountant", " auditor", "supply chain",
    "compensation", "benefits ", "training & development", "learning & development",
    "l&d", "talent management", "organizational development", "people operations",
    "communications", "public relations", " pr ", "brand manager",
]
STUDENT_INCLUDE_KW = [
    "werkstudent", "werkstudentin", "werkstudierende", "working student",
    "work student", "pflichtpraktikum", "mandatory internship", "pflichtpraktikant",
    "praktikum", "praktikant", "praktikantin", "internship", "intern ",
    "masterarbeit", "bachelorarbeit", "abschlussarbeit", "master thesis",
    "bachelor thesis", " thesis", "hiwi", "studentische hilfskraft",
    "student employee", "student assistant", "trainee", " junior",
    "entry level", "entry-level", "graduate",
]
SOFTWARE_INCLUDE_KW = [
    "software", "frontend", "front-end", "developer", "react", "typescript",
    "javascript", "python", "web ", "fullstack", "full-stack", "engineer",
    " api", "cloud", " ai ", "llm", "automation", "devops", "backend",
    "mobile", " iot", "platform", "data", "digital", "coding", "programming",
]

REJECT_REASONS = {
    "senior": "seniority",
    "non_software": "non_software_function",
    "geography": "geography",
    "language": "language_mismatch",
    "noise": "not_a_real_job",
    "duplicate": "duplicate",
    "weak": "weak_relevance",
    "blocked": "blocked_unverifiable",
}


def pre_filter(title: str, description: str, location: str, url: str = "") -> tuple[str, str]:
    """Returns (classification, reject_reason)."""
    t = title.lower()
    text = (title + " " + description + " " + location).lower()

    # Hard exclude: senior title
    for kw in SENIOR_TITLE_KW:
        if kw in t:
            return "Reject", REJECT_REASONS["senior"]

    # Hard exclude: non-software role
    for kw in NON_SOFTWARE_TITLE_KW:
        if kw in t:
            tech_in_title = any(s in t for s in ["software", "developer", "technical", "digital", "it "])
            if not tech_in_title:
                return "Reject", REJECT_REASONS["non_software"]

    has_student = any(kw in text for kw in STUDENT_INCLUDE_KW)
    has_software = any(kw in text for kw in SOFTWARE_INCLUDE_KW)

    # Geography checks
    in_germany = any(tok in location.lower() for tok in GERMAN_LOCATION_TOKENS)
    in_outside = any(tok in text for tok in OUTSIDE_EUROPE_TOKENS)
    if not in_germany:
        in_outside = in_outside or any(tok in url.lower() for tok in OUTSIDE_EUROPE_TOKENS)

    if in_outside and not in_germany:
        is_remote = "remote" in text
        has_europe = any(tok in text for tok in ["germany", "europe", "deutschland"])
        if not (is_remote and has_europe):
            return "Reject", REJECT_REASONS["geography"]

    # Language check — hard exclude strong German requirement
    lang = infer_language_requirement(description, title)
    if lang == "German C1/C2 Required":
        # Only reject if the role itself isn't a top-tier software match
        if not (has_student and has_software):
            return "Reject", REJECT_REASONS["language"]

    if has_student and has_software:
        return "Strong Fit", ""
    if has_student and in_germany:
        return "Strong Fit", ""
    if has_software and in_germany:
        return "Strong Fit", ""
    if has_student or has_software:
        return "Possible Fit", ""
    return "Reject", REJECT_REASONS["weak"]


# ─── Confidence assignment ─────────────────────────────────────────────────────
def assign_confidence(job: dict) -> str:
    has_desc = len(job.get("description", "")) > 200
    has_loc = bool(job.get("location", "").strip())
    has_posted = bool(job.get("posted", "").strip())
    has_real_url = bool(re.search(r"/job|/position|/vacancy|/stelle|\d{4,}", job.get("url", "")))

    signals = sum([has_desc, has_loc, has_posted, has_real_url])
    if signals >= 3:
        return "High"
    if signals >= 1:
        return "Medium"
    return "Low"


# ─── Scoring ─────────────────────────────────────────────────────────────────
FRONTEND_PRIORITY_SKILLS = [
    "react", "reactjs", "react.js", "typescript", "javascript",
    "frontend", "front-end", "front end", "fullstack", "full-stack", "full stack",
    "node.js", "nodejs", "next.js", "nextjs", "vue", "angular",
    "html", "css", "web development", "web developer", "ui development",
    "ui/ux", "ux design", "ui design", "responsive design", "pwa", "accessibility",
    "data visualization", "dashboard", "user interface", "user experience",
]
GENERAL_TECH_SKILLS = [
    "python", "rest api", "rest", "git", "agile", "scrum",
    "web application", "cloud", "iot", "nosql", "api", "software engineer",
    "software developer", "generative ai", "llm", "automation", "etl",
    "reporting", "kpi",
]

# Job type → (base_pts, multiplier)
JOB_TYPE_MAP = {
    "pflichtpraktikum": (20, 1.5),
    "mandatory internship": (20, 1.5),
    "compulsory internship": (20, 1.5),
    "pflichtpraktikant": (20, 1.5),
    "pflichtpraktikantin": (20, 1.5),
    "werkstudent": (20, 1.4),
    "werkstudentin": (20, 1.4),
    "werkstudierende": (20, 1.4),
    "working student": (20, 1.4),
    "work student": (20, 1.4),
    "studentische hilfskraft": (18, 1.4),
    "hiwi": (16, 1.4),
    "praktikum": (18, 1.5),
    "praktikant": (18, 1.5),
    "praktikantin": (18, 1.5),
    "internship": (18, 1.5),
    "intern ": (18, 1.5),
    "masterarbeit": (14, 1.2),
    "bachelorarbeit": (14, 1.2),
    "abschlussarbeit": (14, 1.2),
    "master thesis": (14, 1.2),
    "bachelor thesis": (14, 1.2),
    " thesis": (14, 1.2),
    "trainee": (12, 1.0),
    "graduate": (10, 1.0),
    "entry level": (10, 1.0),
    "entry-level": (10, 1.0),
    " junior": (10, 1.0),
}


def score_job(title: str, description: str, location: str) -> tuple[int, int, list[str], dict]:
    """
    V3 scoring: base (0-100) then multipliers.
    Returns (base_score, final_score, matched_skills, breakdown).
    """
    title_lower = title.lower()
    text = (title + " " + description + " " + location).lower()
    breakdown = {}

    # ── 1. Job Type Alignment (0-20 pts) ──
    job_type_pts = 0
    job_type_mult = 0.8  # no student signal = slight penalty
    for kw, (pts, mult) in JOB_TYPE_MAP.items():
        if kw in title_lower:
            if pts > job_type_pts:
                job_type_pts = pts
                job_type_mult = mult
    if job_type_pts == 0:
        # Check description for weaker signal
        for kw, (pts, mult) in JOB_TYPE_MAP.items():
            if kw in text:
                reduced = int(pts * 0.55)
                if reduced > job_type_pts:
                    job_type_pts = reduced
                    job_type_mult = mult * 0.85
    breakdown["job_type"] = job_type_pts

    # ── 2. Skills Match (0-35 pts) ──
    frontend_hits = [s for s in FRONTEND_PRIORITY_SKILLS if s in text]
    general_hits = [s for s in GENERAL_TECH_SKILLS if s in text]
    frontend_pts = min(28, len(frontend_hits) * 7)
    general_pts = min(7, len(general_hits) * 3)
    skill_score = min(35, frontend_pts + general_pts)
    breakdown["skills"] = skill_score

    matched_skills = sorted(
        list(set(frontend_hits + general_hits)),
        key=lambda s: (s not in FRONTEND_PRIORITY_SKILLS),
    )[:8]

    # ── 3. Software/Function Relevance (0-15 pts) ──
    func_score = 0
    if any(k in title_lower for k in ["software", "developer", "engineer", "frontend", "web", "fullstack", "full-stack"]):
        func_score = 15
    elif any(k in title_lower for k in ["data", "cloud", "platform", "digital", "automation", "devops"]):
        func_score = 12
    elif any(k in text for k in ["software", "developer", "frontend", "engineer"]):
        func_score = 8
    elif any(k in text for k in ["coding", "programming", "technical"]):
        func_score = 5
    breakdown["function"] = func_score

    # ── 4. Location Fit (0-15 pts) ──
    loc_lower = location.lower()
    full_text_lower = text.lower()
    if any(tok in loc_lower for tok in GERMAN_LOCATION_TOKENS):
        loc_base = 15
        loc_mult = 1.25
        loc_label = "Germany"
    elif any(tok in full_text_lower for tok in GERMAN_LOCATION_TOKENS):
        loc_base = 13
        loc_mult = 1.25
        loc_label = "Germany (inferred)"
    elif any(tok in full_text_lower for tok in OUTSIDE_EUROPE_TOKENS):
        loc_base = 3
        loc_mult = 0.35
        loc_label = "Outside Europe"
    elif any(tok in full_text_lower for tok in EUROPE_TOKENS):
        loc_base = 10
        loc_mult = 0.90
        loc_label = "Europe (non-DE)"
    else:
        loc_base = 12   # TecDAX = Germany by default
        loc_mult = 1.20
        loc_label = "Germany (default)"
    breakdown["location"] = loc_base

    # ── 5. Language Fit (0-10 pts) ──
    lang_req = infer_language_requirement(description, title)
    if lang_req == "German C1/C2 Required":
        lang_score = 3
    elif lang_req == "German B1/B2":
        lang_score = 7
    elif lang_req in ("English Only", "English Mentioned"):
        lang_score = 10
    else:
        lang_score = 8  # unspecified — assume English acceptable
    breakdown["language"] = lang_score

    # ── 6. Freshness (0-5 pts) ──
    # Will be updated after detail fetch if posted date is known
    freshness_score = 3  # neutral; updated later if date known
    breakdown["freshness"] = freshness_score

    # ── Base score ──
    base_score = job_type_pts + skill_score + func_score + loc_base + lang_score + freshness_score
    base_score = min(100, base_score)
    breakdown["base"] = base_score

    # ── Apply multipliers ──
    is_senior = any(kw in title_lower for kw in SENIOR_TITLE_KW)
    if is_senior:
        return base_score, min(35, base_score), matched_skills, breakdown

    after_type = base_score * job_type_mult
    final_score = round(after_type * loc_mult)
    # Cap at 190 (max theoretical: 100 × 1.5 × 1.25 = 187.5)
    final_score = min(190, final_score)

    breakdown["job_type_mult"] = round(job_type_mult, 2)
    breakdown["loc_mult"] = round(loc_mult, 2)
    breakdown["final"] = final_score

    return base_score, final_score, matched_skills, breakdown


def update_freshness(score_breakdown: dict, posted_raw: str) -> int:
    """Recalculate final score if a posted date is known."""
    if not posted_raw:
        return score_breakdown.get("final", 0)
    now = datetime.now().date()
    patterns = [
        r"(\d{4})[.\-/](\d{1,2})[.\-/](\d{1,2})",
        r"(\d{1,2})[.\-/](\d{1,2})[.\-/](\d{4})",
    ]
    post_date = None
    for pat in patterns:
        m = re.search(pat, posted_raw)
        if m:
            g = m.groups()
            try:
                if len(g[0]) == 4:
                    post_date = date(int(g[0]), int(g[1]), int(g[2]))
                else:
                    post_date = date(int(g[2]), int(g[1]), int(g[0]))
                break
            except ValueError:
                pass
    if not post_date:
        return score_breakdown.get("final", 0)
    days_ago = (now - post_date).days
    if days_ago <= 30:
        fresh = 5
    elif days_ago <= 60:
        fresh = 3
    elif days_ago <= 90:
        fresh = 2
    else:
        fresh = 0
    old_fresh = score_breakdown.get("freshness", 3)
    delta = fresh - old_fresh
    new_base = min(100, score_breakdown.get("base", 0) + delta)
    job_type_mult = score_breakdown.get("job_type_mult", 1.0)
    loc_mult = score_breakdown.get("loc_mult", 1.0)
    new_final = round(new_base * job_type_mult * loc_mult)
    return min(190, new_final)


# ─── Robots.txt ───────────────────────────────────────────────────────────────
def check_robots(url: str) -> bool:
    try:
        parsed = urllib.parse.urlparse(url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url(robots_url)
        rp.read()
        return rp.can_fetch(HEADERS["User-Agent"], url)
    except Exception:
        return True


# ─── Fetch helpers ────────────────────────────────────────────────────────────
def fetch_static(url: str, timeout: int = 15) -> tuple[str | None, int]:
    try:
        resp = SESSION.get(url, timeout=timeout, allow_redirects=True)
        return resp.text, resp.status_code
    except requests.exceptions.SSLError:
        try:
            resp = SESSION.get(url, timeout=timeout, allow_redirects=True, verify=False)
            return resp.text, resp.status_code
        except Exception:
            return None, 0
    except Exception:
        return None, 0


def fetch_with_playwright(url: str, wait_ms: int = 3500) -> str | None:
    try:
        from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            ctx = browser.new_context(user_agent=HEADERS["User-Agent"], locale="en-US")
            page = ctx.new_page()
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=28000)
                page.wait_for_timeout(wait_ms)
                content = page.content()
            except PWTimeout:
                content = page.content()
            finally:
                browser.close()
        return content
    except Exception as e:
        print(f"      Playwright error: {e}", flush=True)
        return None


def get_html(url: str, try_playwright_first: bool = False) -> tuple[str | None, str]:
    if try_playwright_first:
        html = fetch_with_playwright(url)
        return html, "playwright"
    html, code = fetch_static(url)
    if html and code == 200:
        return html, "static"
    if code in (403, 429, 0) or code >= 400:
        html = fetch_with_playwright(url)
        return html, "playwright"
    return html, "static"


# ─── Generic job extractor ────────────────────────────────────────────────────
NOISE_HREFS = re.compile(
    r"(facebook|twitter|linkedin|xing|instagram|youtube|glassdoor|kununu"
    r"|privacy|cookie|imprint|impressum|terms|sitemap|mailto:|tel:"
    r"|#|javascript:|about|contact|news|blog|press|investor|media)",
    re.I,
)
JOB_HREFS = re.compile(
    r"(job|career|position|vacancy|opening|stelle|arbeit|apply|jobangebot"
    r"|jobdetail|stellen|work|offre|vacature|angebot|job-offer|job_offer)",
    re.I,
)


def extract_jobs_from_soup(soup: BeautifulSoup, base_url: str) -> list[dict]:
    jobs = []
    parsed = urllib.parse.urlparse(base_url)
    domain_root = f"{parsed.scheme}://{parsed.netloc}"
    seen = set()

    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        title = a.get_text(separator=" ", strip=True)
        if NOISE_HREFS.search(href):
            continue
        if not JOB_HREFS.search(href):
            continue
        if len(title) < 8 or len(title) > 200:
            continue

        if href.startswith("http"):
            full_url = href
        elif href.startswith("//"):
            full_url = "https:" + href
        elif href.startswith("/"):
            full_url = domain_root + href
        else:
            full_url = base_url.rstrip("/") + "/" + href

        # Strip tracking params
        full_url = re.sub(r"[?&](utm_[^&]*|source=[^&]*|ref=[^&]*|token=[^&]*)", "", full_url)
        full_url = full_url.rstrip("?&")

        if full_url in seen:
            continue
        seen.add(full_url)

        # Try to get sibling location text
        loc = ""
        parent = a.find_parent(["li", "tr", "div"])
        if parent:
            loc_span = parent.find(string=re.compile(
                r"(Germany|Deutschland|München|Munich|Berlin|Hamburg|Frankfurt|Remote|Hybrid|"
                r"Nuremberg|Nürnberg|Stuttgart|Düsseldorf|Cologne|Köln|Dresden|Leipzig)",
                re.I,
            ))
            if loc_span:
                loc = loc_span.strip()[:60]

        jobs.append({
            "title": title,
            "url": full_url,
            "location": loc,
            "department": "",
            "description": "",
            "posted": "",
        })

    return jobs[:60]


def extract_job_detail(url: str) -> tuple[str, str, str]:
    """Fetch job detail page → (description, location, posted_date)."""
    content, code = fetch_static(url, timeout=12)
    if not content or code != 200:
        content = fetch_with_playwright(url)
    if not content:
        return "", "", ""

    soup = BeautifulSoup(content, "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "aside"]):
        tag.decompose()

    # Location
    location = ""
    loc_candidates = soup.find_all(string=re.compile(
        r"(Germany|Deutschland|München|Munich|Berlin|Hamburg|Frankfurt|Remote|Hybrid|"
        r"Nuremberg|Nürnberg|Stuttgart|Düsseldorf|Cologne|Köln|Dresden|Leipzig|"
        r"Hof|Erlangen|Heidelberg|Darmstadt|Mannheim|Bremen|Hannover|Augsburg|Ingolstadt)",
        re.I,
    ))
    if loc_candidates:
        location = loc_candidates[0].strip()[:80]

    # Posted date
    posted = ""
    time_tag = soup.find("time")
    if time_tag:
        posted = time_tag.get("datetime", time_tag.get_text(strip=True))[:20]
    else:
        date_match = re.search(
            r"\b((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2},?\s+202[0-9]"
            r"|202[0-9][.\-/]\d{1,2}[.\-/]\d{1,2}"
            r"|(?:0?[1-9]|[12]\d|3[01])[.\-/](?:0?[1-9]|1[0-2])[.\-/]202[0-9])\b",
            content, re.I,
        )
        if date_match:
            posted = date_match.group(0)[:20]

    # Description — grab the richest content block
    best = ""
    for selector in ["main", "article", '[class*="job-detail"]', '[class*="job-description"]',
                     '[class*="description"]', '[class*="content"]', "section", "div"]:
        for el in soup.select(selector):
            t = el.get_text(separator=" ", strip=True)
            if len(t) > len(best):
                best = t
    description = best[:2500]
    return description, location, posted


# ─── Noise filter ─────────────────────────────────────────────────────────────
NAV_NOISE_EXACT = {
    "germany", "austria", "denmark", "finland", "france", "hungary", "norway",
    "poland", "portugal", "romania", "sweden", "switzerland", "philippines",
    "singapore", "south africa", "sri lanka", "thailand", "colombia", "ecuador",
    "united kingdom", "uk", "canada", "mexico", "united states", "usa",
    "united arab emirates", "uae", "india", "australia", "netherlands", "belgium",
    "spain", "italy", "czech republic", "bulgaria", "ukraine", "morocco",
    "malaysia", "vietnam", "indonesia", "brazil", "argentina", "chile", "peru",
    "americas", "europe", "asia", "apac", "emea", "latam",
    "careers", "jobs", "open positions", "apply", "job openings", "vacancies",
    "current openings", "see all jobs", "view all", "more jobs", "all jobs",
    "job listing", "career opportunities", "opportunities", "students",
    "graduates", "professionals", "internships", "our culture", "benefits",
    "life at", "search jobs", "top jobs", "international job offers",
    "global career website", "jobs & karriere",
}
GARBAGE_TITLE_PAT = re.compile(
    r"^(facebook|twitter|linkedin|youtube|instagram|xing|kununu|glassdoor)$"
    r"|^(explore our|learn about|read story|become part|join us|find out|discover)"
    r"|^(general terms|terms of|privacy policy|cookie|imprint|impressum|legal)"
    r"|^(subscribe|newsletter|press release|investor|media|news|blog|podcast)"
    r"|^(home|about|contact|sitemap|search|menu|back|next|previous|skip)"
    r"|general terms of (delivery|purchase|sale)"
    r"|\d{1,2}\s*-\s*\d{1,2}\s*of\s*\d+"
    r"|^\d+$",
    re.I,
)


def is_real_job_title(title: str) -> bool:
    t = title.strip().lower()
    if len(t) < 8 or len(t) > 180:
        return False
    if t in NAV_NOISE_EXACT:
        return False
    if GARBAGE_TITLE_PAT.search(t):
        return False
    if not re.search(r"[a-zA-ZÄÖÜäöüß]{3,}", title):
        return False
    return True


# ─── Company-specific scrapers ────────────────────────────────────────────────

def scrape_sap(company: dict) -> list[dict]:
    jobs = []
    search_urls = [
        "https://jobs.sap.com/search/?q=werkstudent&location=Germany&startrow=0",
        "https://jobs.sap.com/search/?q=intern+software&location=Germany&startrow=0",
        "https://jobs.sap.com/search/?q=developer+intern&location=Germany&startrow=0",
        "https://jobs.sap.com/search/?q=working+student+software&location=Germany&startrow=0",
        "https://jobs.sap.com/search/?q=pflichtpraktikum&location=Germany&startrow=0",
    ]
    seen = set()
    for url in search_urls:
        content, code = fetch_static(url)
        if not content or code != 200:
            content = fetch_with_playwright(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for item in soup.select("tr.data-row, li.job-listing, div.job-listing, .job-title a, a[href*='/job/']"):
                a = item if item.name == "a" else item.find("a", href=True)
                if not a:
                    continue
                title_text = a.get_text(strip=True)
                href = a.get("href", "")
                if not title_text or href in seen:
                    continue
                seen.add(href)
                full_url = href if href.startswith("http") else "https://jobs.sap.com" + href
                loc = ""
                parent = a.find_parent("tr")
                if parent:
                    cells = parent.find_all("td")
                    if cells:
                        loc = cells[-1].get_text(strip=True)
                jobs.append({"title": title_text, "url": full_url,
                             "location": loc, "department": "", "description": "", "posted": ""})
        time.sleep(2)
    return jobs


def scrape_teamviewer(company: dict) -> list[dict]:
    jobs = []
    base = "https://careers.teamviewer.com"
    seen = set()
    for path in ["/jobs", "/"]:
        content, code = fetch_static(base + path)
        if not content or code != 200:
            content = fetch_with_playwright(base + path)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if not re.search(r"/jobs/\d+", href):
                    continue
                text = a.get_text(separator="\n", strip=True)
                parts = [p.strip() for p in text.split("\n") if p.strip()]
                title = parts[0] if parts else text.strip()
                loc = parts[1] if len(parts) > 1 else "Germany"
                full_url = href if href.startswith("http") else base + href
                if full_url in seen or len(title) < 5:
                    continue
                seen.add(full_url)
                jobs.append({"title": title[:120], "url": full_url, "location": loc[:80],
                             "department": "", "description": "", "posted": ""})
        if jobs:
            break
    return jobs[:60]


def scrape_nagarro(company: dict) -> list[dict]:
    jobs = []
    seen = set()
    for url in [
        "https://www.nagarro.com/en/careers/open-positions/germany",
        "https://www.nagarro.com/en/careers/open-positions",
    ]:
        content, code = fetch_static(url)
        if not content or code != 200:
            content = fetch_with_playwright(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if not re.search(r"(/job/|/position/|/opening/|\d{4,})", href):
                    continue
                title = a.get_text(strip=True)
                if len(title) < 8:
                    continue
                full_url = href if href.startswith("http") else "https://www.nagarro.com" + href
                if full_url in seen:
                    continue
                seen.add(full_url)
                jobs.append({"title": title, "url": full_url, "location": "Germany",
                             "department": "", "description": "", "posted": ""})
            if jobs:
                break
    return jobs[:60]


def scrape_bechtle(company: dict) -> list[dict]:
    jobs = []
    seen = set()
    for url in [
        "https://www.bechtle.com/karriere/jobs?search=werkstudent",
        "https://www.bechtle.com/karriere/jobs?search=praktikum",
        "https://www.bechtle.com/karriere/jobs?search=software+developer",
        "https://www.bechtle.com/karriere/jobs?search=frontend",
        "https://www.bechtle.com/karriere/studenten-schueler",
    ]:
        content, code = fetch_static(url)
        if not content or code != 200:
            content = fetch_with_playwright(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                title = a.get_text(strip=True)
                if not re.search(r"(/jobs?/|/stelle|/angebot|/opening)", href, re.I):
                    continue
                if len(title) < 8:
                    continue
                full_url = href if href.startswith("http") else "https://www.bechtle.com" + href
                if full_url in seen:
                    continue
                seen.add(full_url)
                jobs.append({"title": title, "url": full_url, "location": "Germany",
                             "department": "", "description": "", "posted": ""})
        time.sleep(2)
    return jobs[:60]


def scrape_infineon(company: dict) -> list[dict]:
    jobs = []
    seen = set()
    for term in ["werkstudent", "internship", "software developer", "frontend developer"]:
        url = f"https://www.infineon.com/cms/en/careers/jobs/search/?term={urllib.parse.quote(term)}&location=germany"
        content, code = fetch_static(url)
        if not content or code != 200:
            content = fetch_with_playwright(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                title = a.get_text(strip=True)
                if not re.search(r"(/jobs?/|/position|/vacancy|/stelle)", href, re.I):
                    continue
                if len(title) < 8:
                    continue
                full_url = href if href.startswith("http") else "https://www.infineon.com" + href
                if full_url in seen:
                    continue
                seen.add(full_url)
                jobs.append({"title": title, "url": full_url, "location": "Germany",
                             "department": "", "description": "", "posted": ""})
        time.sleep(2)
    return jobs[:60]


def scrape_telekom(company: dict) -> list[dict]:
    jobs = []
    seen = set()
    for url in [
        "https://www.telekom.com/en/careers/jobs?q=werkstudent&location=Germany",
        "https://www.telekom.com/en/careers/jobs?q=software+developer&location=Germany",
        "https://www.telekom.com/en/careers/jobs?q=internship&location=Germany",
        "https://www.telekom.com/en/careers/jobs?q=frontend&location=Germany",
    ]:
        content, code = fetch_static(url)
        if not content or code != 200:
            content = fetch_with_playwright(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                title = a.get_text(strip=True)
                if not re.search(r"(/jobs?/|/career/|/position|/stelle)", href, re.I):
                    continue
                if len(title) < 8:
                    continue
                full_url = href if href.startswith("http") else "https://www.telekom.com" + href
                if full_url in seen:
                    continue
                seen.add(full_url)
                jobs.append({"title": title, "url": full_url, "location": "Germany",
                             "department": "", "description": "", "posted": ""})
        time.sleep(2)
    return jobs[:60]


def scrape_siemens_healthineers(company: dict) -> list[dict]:
    jobs = []
    seen = set()
    base = "https://www.siemens-healthineers.com"
    for url in [
        f"{base}/careers/search-jobs?keywords=werkstudent&country=DE",
        f"{base}/careers/search-jobs?keywords=software+developer&country=DE",
        f"{base}/careers/search-jobs?keywords=internship&country=DE",
        f"{base}/careers/career-levels/student-programs",
    ]:
        content, code = fetch_static(url)
        if not content or code != 200:
            content = fetch_with_playwright(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                title = a.get_text(strip=True)
                if not re.search(r"(/jobs?/|/career|/position|/vacancy|\d{5,})", href, re.I):
                    continue
                if len(title) < 8:
                    continue
                full_url = href if href.startswith("http") else base + href
                if full_url in seen:
                    continue
                seen.add(full_url)
                jobs.append({"title": title, "url": full_url, "location": "Germany",
                             "department": "", "description": "", "posted": ""})
        time.sleep(2)
    return jobs[:60]


def scrape_zeiss(company: dict) -> list[dict]:
    jobs = []
    seen = set()
    base = "https://www.zeiss.com"
    for url in [
        f"{base}/careers/de/de/job-offers/students.html",
        f"{base}/careers/de/de/job-offers.html?q=werkstudent",
        f"{base}/careers/de/de/job-offers.html?q=software",
        f"{base}/careers/de/de/job-offers.html",
    ]:
        content, code = fetch_static(url)
        if not content or code != 200:
            content = fetch_with_playwright(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                title = a.get_text(strip=True)
                if not re.search(r"(/jobs?/|/position|/vacancy|/stelle|job-offer|\d{4,})", href, re.I):
                    continue
                if len(title) < 8:
                    continue
                full_url = href if href.startswith("http") else base + href
                if full_url in seen:
                    continue
                seen.add(full_url)
                jobs.append({"title": title, "url": full_url, "location": "Germany",
                             "department": "", "description": "", "posted": ""})
        time.sleep(2)
        if len(jobs) >= 40:
            break
    return jobs[:60]


# ─── Main company scrape function ────────────────────────────────────────────
SPECIAL_SCRAPERS = {
    "SAP": scrape_sap,
    "Deutsche Telekom": scrape_telekom,
    "TeamViewer": scrape_teamviewer,
    "Nagarro SE": scrape_nagarro,
    "Bechtle": scrape_bechtle,
    "Infineon Technologies": scrape_infineon,
    "Siemens Healthineers": scrape_siemens_healthineers,
    "Carl Zeiss Meditec": scrape_zeiss,
}


def scrape_company(company: dict) -> dict:
    name = company["name"]
    base_url = company["url"]
    student_paths = company.get("student_paths", [])

    result = {
        "name": name, "url": base_url,
        "status": "Unknown", "jobs_found": 0, "notes": "", "jobs": [],
    }

    print(f"\n[{name}] Checking robots.txt …", flush=True)
    if not check_robots(base_url):
        result["status"] = "robots.txt restricted"
        result["notes"] = "Disallowed by robots.txt"
        print("  → robots.txt restricted", flush=True)
        return result

    if name in SPECIAL_SCRAPERS:
        jobs = SPECIAL_SCRAPERS[name](company)
        if jobs:
            result["status"] = "Success"
            result["jobs"] = jobs
            result["jobs_found"] = len(jobs)
            result["notes"] = "Special scraper"
            print(f"  → {len(jobs)} jobs (special scraper)", flush=True)
            return result

    all_jobs = []
    methods_tried = []
    seen_urls = set()

    targeted_urls = []
    for sp in student_paths:
        if sp.startswith("http"):
            targeted_urls.append(sp)
        else:
            parsed = urllib.parse.urlparse(base_url)
            targeted_urls.append(f"{parsed.scheme}://{parsed.netloc}{sp}")
    targeted_urls.append(base_url)

    for url in targeted_urls[:5]:
        print(f"  Trying: {url}", flush=True)
        content, code = fetch_static(url)
        time.sleep(2)

        if code in (403, 429, 0) or not content:
            print(f"    Static blocked ({code}), trying Playwright …", flush=True)
            content = fetch_with_playwright(url)
            if content:
                methods_tried.append("playwright")
        elif code == 200:
            methods_tried.append("static")
        else:
            content = fetch_with_playwright(url)
            if content:
                methods_tried.append("playwright")

        if not content:
            continue

        soup = BeautifulSoup(content, "html.parser")
        jobs = extract_jobs_from_soup(soup, url)
        for j in jobs:
            if j["url"] not in seen_urls:
                seen_urls.add(j["url"])
                all_jobs.append(j)

        if len(all_jobs) >= 30:
            break

    if all_jobs:
        result["status"] = "Success"
        result["jobs"] = all_jobs[:60]
        result["jobs_found"] = len(all_jobs[:60])
        result["notes"] = ",".join(set(methods_tried))
        print(f"  → {len(all_jobs)} jobs found", flush=True)
    else:
        if methods_tried:
            result["status"] = "No Listings"
            result["notes"] = "Page accessible but no job listings extractable (likely JS-rendered)"
        else:
            result["status"] = "Blocked"
            result["notes"] = "Could not access portal"
        print(f"  → {result['status']}", flush=True)

    return result


# ─── Score all jobs with pre-filter ──────────────────────────────────────────
def score_all(company_results: list[dict]) -> tuple[list[dict], list[dict]]:
    flat = []
    for cr in company_results:
        for job in cr.get("jobs", []):
            if is_real_job_title(job.get("title", "")):
                flat.append({**job, "company": cr["name"]})

    total = len(flat)
    print(f"\n  Pre-filtering {total} raw jobs …", flush=True)

    to_score = []
    rejected_jobs = []

    for job in flat:
        clf, reject_reason = pre_filter(
            job.get("title", ""),
            job.get("description", ""),
            job.get("location", ""),
            job.get("url", ""),
        )
        job["classification"] = clf
        job["reject_reason"] = reject_reason
        if clf == "Reject":
            rejected_jobs.append(job)
        else:
            to_score.append(job)

    print(f"  Pre-filter: {len(to_score)} to score, {len(rejected_jobs)} rejected", flush=True)

    # Deduplicate by (company + normalized title + normalized location)
    seen_combos = set()
    deduped = []
    for job in to_score:
        key = (
            job.get("company", "").lower(),
            re.sub(r"[^a-z0-9]", "", job.get("title", "").lower())[:40],
        )
        if key not in seen_combos:
            seen_combos.add(key)
            deduped.append(job)
        else:
            rejected_jobs.append({**job, "reject_reason": REJECT_REASONS["duplicate"]})
    to_score = deduped
    print(f"  After dedup: {len(to_score)} unique jobs to score", flush=True)

    print(f"  Fetching detail pages for {len(to_score)} jobs …", flush=True)
    all_scored = []
    for i, job in enumerate(to_score, 1):
        if i % 10 == 0 or i == len(to_score):
            print(f"  [{i}/{len(to_score)}] detail pages fetched", flush=True)

        url = job.get("url", "")
        if not job.get("description") and url:
            desc, loc, posted = extract_job_detail(url)
            job["description"] = desc
            if not job.get("location") and loc:
                job["location"] = loc
            if not job.get("posted") and posted:
                job["posted"] = posted
            time.sleep(1.5)

        base_score, final_score, matched, breakdown = score_job(
            job.get("title", ""),
            job.get("description", ""),
            job.get("location", ""),
        )

        # Update freshness-adjusted final score
        if job.get("posted"):
            final_score = update_freshness(breakdown, job["posted"])

        confidence = assign_confidence(job)

        all_scored.append({
            **job,
            "base_score": base_score,
            "score": final_score,
            "matched_skills": matched,
            "score_breakdown": breakdown,
            "country": infer_country(job.get("location", ""), job.get("description", ""), job.get("url", "")),
            "language_requirement": infer_language_requirement(job.get("description", ""), job.get("title", "")),
            "confidence": confidence,
        })

    # Sort: final_score desc, then confidence (High > Medium > Low)
    conf_order = {"High": 0, "Medium": 1, "Low": 2}
    all_scored.sort(key=lambda x: (-x["score"], conf_order.get(x["confidence"], 2)))
    return all_scored, rejected_jobs


# ─── HTML Report ──────────────────────────────────────────────────────────────
def generate_html(company_results: list[dict], all_jobs: list[dict], rejected_jobs: list[dict]) -> str:
    THRESHOLD = 45
    matched_jobs = [j for j in all_jobs if j["score"] >= THRESHOLD]

    # Tier classification (V3 spec)
    tier1 = [j for j in matched_jobs
              if j.get("country") in ("Germany", "Germany (inferred)", "Germany (default)")
              and any(k in j["title"].lower() for k in [
                  "werkstudent", "internship", "intern", "praktikum", "thesis",
                  "abschlussarbeit", "working student", "pflichtpraktikum",
                  "praktikant", "masterarbeit", "bachelorarbeit",
              ])][:15]
    tier2 = [j for j in matched_jobs
              if j.get("country") in ("Germany", "Germany (inferred)", "Germany (default)")
              and j not in tier1][:10]
    tier3 = [j for j in matched_jobs
              if j not in tier1 and j not in tier2][:10]

    total_companies = len(company_results)
    successful = sum(1 for c in company_results if c["status"] == "Success")
    total_raw = len(all_jobs) + len(rejected_jobs)
    total_scored = len(all_jobs)
    total_matches = len(matched_jobs)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    status_icons = {
        "Success": "🟢", "Blocked": "🔴", "Partial": "🟡",
        "No Listings": "⚫", "robots.txt restricted": "🔵", "Unknown": "⚪",
    }

    def esc(s: str) -> str:
        return html_module.escape(str(s))

    def score_color(score: int) -> str:
        if score >= 110:
            return "#7c3aed"  # purple — exceptional
        if score >= 80:
            return "#22c55e"  # green — very good
        if score >= 60:
            return "#3b82f6"  # blue — good
        if score >= 45:
            return "#f59e0b"  # orange — acceptable
        return "#6b7280"      # gray — below threshold

    def job_type_badge(title: str) -> str:
        t = title.lower()
        if any(k in t for k in ["pflichtpraktikum", "mandatory internship", "compulsory internship"]):
            return '<span class="badge badge-mandatory">🌟 Pflichtpraktikum</span>'
        if any(k in t for k in ["werkstudent", "werkstudentin", "werkstudierende", "working student", "work student"]):
            return '<span class="badge badge-werkstudent">💼 Werkstudent</span>'
        if any(k in t for k in ["praktikum", "praktikant", "internship", "intern "]):
            return '<span class="badge badge-internship">📋 Internship</span>'
        if any(k in t for k in ["masterarbeit", "bachelorarbeit", "abschlussarbeit", "thesis", "master thesis"]):
            return '<span class="badge badge-thesis">📝 Thesis</span>'
        if any(k in t for k in ["junior", "entry level", "entry-level", "graduate", "trainee"]):
            return '<span class="badge badge-junior">🟢 Junior / Entry</span>'
        return ""

    def confidence_badge(conf: str) -> str:
        colors = {"High": "#dcfce7;color:#166534", "Medium": "#fef9c3;color:#713f12", "Low": "#fee2e2;color:#991b1b"}
        style = colors.get(conf, "#f3f4f6;color:#374151")
        return f'<span style="background:{style};padding:1px 7px;border-radius:10px;font-size:10px;font-weight:700">{conf}</span>'

    def score_breakdown_html(bd: dict) -> str:
        if not bd:
            return ""
        return (
            f'<div class="breakdown">'
            f'<span>Skills: {bd.get("skills",0)}/35</span>'
            f'<span>Job type: {bd.get("job_type",0)}/20</span>'
            f'<span>Function: {bd.get("function",0)}/15</span>'
            f'<span>Location: {bd.get("location",0)}/15</span>'
            f'<span>Language: {bd.get("language",0)}/10</span>'
            f'<span>Fresh: {bd.get("freshness",0)}/5</span>'
            f'<span class="mult">×{bd.get("job_type_mult",1.0)} type · ×{bd.get("loc_mult",1.0)} loc</span>'
            f'</div>'
        )

    def job_card(job: dict, highlight: bool = False) -> str:
        score = job["score"]
        bar_color = score_color(score)
        border = f"border: 2px solid {bar_color};" if highlight else ""
        skills_html = " ".join(f'<span class="skill-tag">{esc(s)}</span>' for s in job.get("matched_skills", [])) or "<em>—</em>"
        badge = job_type_badge(job["title"])
        conf_badge = confidence_badge(job.get("confidence", "Medium"))
        snippet = esc(job.get("description", "")[:220])
        posted_html = f'<span>📅 {esc(job["posted"])}</span>' if job.get("posted") else ""
        why_match = ""
        if job.get("matched_skills"):
            why_match = f'<p class="why-match">✅ Matched: {esc(", ".join(job["matched_skills"][:5]))}</p>'
        lang_warn = ""
        if job.get("language_requirement") == "German C1/C2 Required":
            lang_warn = '<p style="color:#ef4444;font-size:11px">⚠️ Strong German requirement</p>'
        bd_html = score_breakdown_html(job.get("score_breakdown", {}))
        country = esc(job.get("country", "Unknown"))
        bar_pct = min(100, int(score / 1.9))  # visual bar: 190 max → 100%
        return f"""
        <div class="job-card" style="{border}">
          <div class="job-card-header">
            <div>
              <div class="company-name">{esc(job['company'])}</div>
              <div class="job-title">{esc(job['title'])}</div>
              <div style="margin-top:6px;display:flex;gap:6px;flex-wrap:wrap">{badge} {conf_badge}</div>
            </div>
            <div class="score-badge" style="background:{bar_color}">{score}</div>
          </div>
          <div class="job-meta">
            <span>📍 {esc(job.get('location') or 'Location not specified')}</span>
            <span>🌍 {country}</span>
            <span>🗣️ {esc(job.get('language_requirement', 'Not specified'))}</span>
            {posted_html}
          </div>
          <div class="progress-bar-wrap">
            <div class="progress-bar" style="width:{bar_pct}%;background:{bar_color}"></div>
          </div>
          <div class="skills-wrap">{skills_html}</div>
          {why_match}
          {lang_warn}
          {bd_html}
          {f'<p class="snippet">{snippet}…</p>' if snippet else ''}
          <a class="apply-btn" href="{esc(job['url'])}" target="_blank">Apply Now →</a>
        </div>"""

    def tier_section(label: str, tier_jobs: list[dict], color: str) -> str:
        if not tier_jobs:
            return f'<div class="tier-header" style="border-left:4px solid {color}"><h3>{label}</h3><p style="color:#64748b">No matching roles in this tier.</p></div>'
        cards = "".join(job_card(j, highlight=True) for j in tier_jobs)
        return f"""
        <div class="tier-block">
          <div class="tier-header" style="border-left:4px solid {color}">
            <h3 style="color:{color}">{label}</h3>
            <span class="tier-count">{len(tier_jobs)} roles</span>
          </div>
          <div class="cards-grid">{cards}</div>
        </div>"""

    # Status table
    status_rows = ""
    for cr in company_results:
        icon = status_icons.get(cr["status"], "⚪")
        css = cr["status"].replace(" ", "-").replace(".", "").lower()
        status_rows += f"""
        <tr>
          <td><strong>{esc(cr['name'])}</strong></td>
          <td><a href="{esc(cr['url'])}" target="_blank">{esc(cr['url'])}</a></td>
          <td><span class="status-badge status-{css}">{icon} {esc(cr['status'])}</span></td>
          <td>{cr['jobs_found']}</td>
          <td>{esc(cr.get('notes', ''))}</td>
        </tr>"""

    # All jobs table
    all_rows = ""
    for job in all_jobs:
        score = job["score"]
        bar_color = score_color(score)
        country = esc(job.get("country", "Unknown"))
        lang = esc(job.get("language_requirement", "Not specified"))
        clf = esc(job.get("classification", ""))
        conf = esc(job.get("confidence", ""))
        search_blob = esc((job["company"] + " " + job["title"] + " " + job.get("location", "") + " " + country + " " + lang).lower())
        all_rows += f"""
        <tr data-search="{search_blob}" data-country="{country}" data-language="{lang}">
          <td>{esc(job['company'])}</td>
          <td><a href="{esc(job['url'])}" target="_blank">{esc(job['title'])}</a></td>
          <td>{esc(job.get('location', '—'))}</td>
          <td>{country}</td>
          <td>{lang}</td>
          <td><span class="clf-badge clf-{clf.lower().replace(' ', '-')}">{clf}</span></td>
          <td><span style="color:{bar_color};font-weight:700">{score}</span></td>
          <td>{conf}</td>
          <td><a href="{esc(job['url'])}" target="_blank" class="mini-link">View</a></td>
        </tr>"""

    # Rejected counts
    rej_senior = [j for j in rejected_jobs if j.get("reject_reason") == "seniority"]
    rej_nonsw = [j for j in rejected_jobs if j.get("reject_reason") == "non_software_function"]
    rej_outside = [j for j in rejected_jobs if j.get("reject_reason") == "geography"]
    rej_lang = [j for j in rejected_jobs if j.get("reject_reason") == "language_mismatch"]
    rej_other = [j for j in rejected_jobs if j not in rej_senior and j not in rej_nonsw
                 and j not in rej_outside and j not in rej_lang]

    def rej_table(jobs: list[dict], max_rows: int = 20) -> str:
        if not jobs:
            return "<p style='color:#64748b'>None.</p>"
        rows = ""
        for j in jobs[:max_rows]:
            rows += f"<tr><td>{esc(j.get('company',''))}</td><td>{esc(j.get('title',''))}</td><td>{esc(j.get('location','—'))}</td></tr>"
        return f"<table style='width:100%;border-collapse:collapse;font-size:13px'><thead><tr><th>Company</th><th>Title</th><th>Location</th></tr></thead><tbody>{rows}</tbody></table>"

    matched_cards_html = ("".join(job_card(j) for j in matched_jobs)
                         if matched_jobs
                         else "<p style='color:#64748b'>No jobs matched the threshold of 45.</p>")

    CANDIDATE_NAME = CANDIDATE.get("name", "Aditya Shetty")
    CANDIDATE_LOC = CANDIDATE.get("location", "Hof, Germany")
    CANDIDATE_SEN = CANDIDATE.get("seniority", "Master's Student")
    CANDIDATE_EDU = CANDIDATE.get("education", "M.Sc Software Engineering, Hof University")
    CANDIDATE_EXP = CANDIDATE.get("experience_summary", "6+ years frontend experience")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>TecDAX Jobs Report V3 — {timestamp}</title>
<style>
  :root {{
    --bg: #0f172a; --sidebar: #1e293b; --accent: #6366f1; --accent2: #22d3ee;
    --text: #1e293b; --muted: #64748b; --border: #e2e8f0;
    --green: #22c55e; --orange: #f59e0b; --red: #ef4444; --blue: #3b82f6;
    --purple: #7c3aed;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
         background: var(--bg); color: var(--text); display: flex; min-height: 100vh; }}
  .sidebar {{ width: 260px; background: var(--sidebar); color: #e2e8f0; padding: 32px 20px;
              position: fixed; top: 0; left: 0; height: 100vh; overflow-y: auto;
              display: flex; flex-direction: column; gap: 20px; }}
  .sidebar h2 {{ font-size: 18px; color: var(--accent2); font-weight: 700; }}
  .sidebar p {{ font-size: 12px; color: #94a3b8; line-height: 1.5; }}
  .nav-item {{ display: block; padding: 9px 14px; border-radius: 8px; color: #cbd5e1;
               text-decoration: none; font-size: 13px; transition: background .2s; }}
  .nav-item:hover {{ background: #334155; color: #fff; }}
  .stat-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
  .stat-box {{ background: #0f172a; border-radius: 10px; padding: 12px; text-align: center; }}
  .stat-box .num {{ font-size: 26px; font-weight: 800; color: var(--accent2); }}
  .stat-box .lbl {{ font-size: 10px; color: #64748b; margin-top: 2px; text-transform: uppercase; }}
  .legend {{ background: #0f172a; border-radius: 10px; padding: 12px; }}
  .legend p {{ font-size: 11px; color: #94a3b8; margin-bottom: 6px; font-weight: 700; text-transform: uppercase; }}
  .legend-item {{ display: flex; align-items: center; gap: 8px; font-size: 11px; color: #cbd5e1; margin-bottom: 4px; }}
  .legend-dot {{ width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }}
  .main {{ margin-left: 260px; flex: 1; padding: 40px; background: #f8fafc; min-height: 100vh; }}
  h1 {{ font-size: 28px; font-weight: 800; margin-bottom: 4px; color: var(--bg); }}
  .subtitle {{ color: var(--muted); margin-bottom: 32px; font-size: 14px; }}
  section {{ margin-bottom: 52px; }}
  section > h2 {{ font-size: 20px; font-weight: 700; margin-bottom: 16px;
                  border-left: 4px solid var(--accent); padding-left: 12px; color: var(--bg); }}
  .cv-card {{ background: var(--bg); color: #e2e8f0; border-radius: 16px; padding: 28px;
              display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
  .cv-card h3 {{ color: var(--accent2); font-size: 22px; grid-column: 1/-1; }}
  .cv-section label {{ font-size: 11px; text-transform: uppercase; letter-spacing: .08em;
                       color: #64748b; display: block; margin-bottom: 4px; }}
  .cv-section p {{ font-size: 14px; color: #e2e8f0; line-height: 1.6; }}
  .tag-list {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }}
  .tag {{ background: #1e3a5f; color: #93c5fd; font-size: 12px; padding: 3px 10px; border-radius: 20px; }}
  .table-wrap {{ overflow-x: auto; border-radius: 12px; box-shadow: 0 1px 4px rgba(0,0,0,.08); }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; font-size: 13px; }}
  th {{ background: var(--bg); color: #e2e8f0; padding: 11px 14px; text-align: left;
        font-weight: 600; font-size: 11px; text-transform: uppercase; letter-spacing: .05em; }}
  td {{ padding: 11px 14px; border-bottom: 1px solid var(--border); vertical-align: top; }}
  tr:last-child td {{ border-bottom: none; }}
  tr:hover td {{ background: #f1f5f9; }}
  td a {{ color: var(--accent); text-decoration: none; word-break: break-all; }}
  .status-badge {{ padding: 3px 10px; border-radius: 20px; font-size: 11px; font-weight: 600; white-space: nowrap; }}
  .status-success {{ background: #dcfce7; color: #166534; }}
  .status-blocked {{ background: #fee2e2; color: #991b1b; }}
  .status-partial {{ background: #fef9c3; color: #713f12; }}
  .status-no-listings {{ background: #f3f4f6; color: #374151; }}
  .status-robotstxt-restricted {{ background: #dbeafe; color: #1e3a8a; }}
  .status-unknown {{ background: #f3f4f6; color: #374151; }}
  .cards-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 20px; }}
  .job-card {{ background: #fff; border-radius: 14px; padding: 22px;
               box-shadow: 0 2px 8px rgba(0,0,0,.07); transition: transform .2s, box-shadow .2s;
               border: 1px solid var(--border); }}
  .job-card:hover {{ transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,.12); }}
  .job-card-header {{ display: flex; justify-content: space-between; align-items: flex-start;
                      gap: 12px; margin-bottom: 10px; }}
  .company-name {{ font-size: 11px; color: var(--muted); font-weight: 600;
                   text-transform: uppercase; letter-spacing: .05em; }}
  .job-title {{ font-size: 15px; font-weight: 700; color: var(--bg); margin-top: 4px; line-height: 1.3; }}
  .score-badge {{ width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center;
                  justify-content: center; color: #fff; font-weight: 800; font-size: 14px; flex-shrink: 0; }}
  .job-meta {{ display: flex; flex-wrap: wrap; gap: 10px; font-size: 12px;
               color: var(--muted); margin-bottom: 10px; }}
  .progress-bar-wrap {{ background: #e2e8f0; border-radius: 99px; height: 5px;
                        margin-bottom: 12px; overflow: hidden; }}
  .progress-bar {{ height: 100%; border-radius: 99px; }}
  .skills-wrap {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 10px; }}
  .skill-tag {{ background: #ede9fe; color: #4c1d95; font-size: 11px;
                padding: 2px 8px; border-radius: 20px; font-weight: 600; }}
  .snippet {{ font-size: 12px; color: var(--muted); line-height: 1.5; margin-bottom: 10px; }}
  .why-match {{ font-size: 12px; color: #166534; margin-bottom: 6px; }}
  .breakdown {{ display: flex; flex-wrap: wrap; gap: 6px; font-size: 10px;
                color: #64748b; margin-bottom: 10px; background:#f8fafc;
                padding: 6px 10px; border-radius: 6px; }}
  .breakdown span {{ white-space: nowrap; }}
  .breakdown .mult {{ font-weight: 700; color: var(--accent); }}
  .apply-btn {{ display: inline-block; background: var(--accent); color: #fff;
                padding: 8px 16px; border-radius: 8px; font-size: 12px; font-weight: 600;
                text-decoration: none; transition: background .2s; }}
  .apply-btn:hover {{ background: #4f46e5; }}
  .badge {{ padding: 2px 8px; border-radius: 12px; font-size: 10px; font-weight: 700; }}
  .badge-mandatory {{ background: #fef08a; color: #713f12; }}
  .badge-werkstudent {{ background: #bbf7d0; color: #14532d; }}
  .badge-internship {{ background: #bfdbfe; color: #1e3a8a; }}
  .badge-thesis {{ background: #e9d5ff; color: #581c87; }}
  .badge-junior {{ background: #f3f4f6; color: #374151; }}
  .clf-badge {{ padding: 2px 8px; border-radius: 12px; font-size: 10px; font-weight: 700; }}
  .clf-strong-fit {{ background: #dcfce7; color: #166534; }}
  .clf-possible-fit {{ background: #fef9c3; color: #713f12; }}
  .clf-reject {{ background: #fee2e2; color: #991b1b; }}
  .tier-block {{ margin-bottom: 32px; }}
  .tier-header {{ padding: 12px 16px; margin-bottom: 16px; background: #fff;
                  border-radius: 8px; display: flex; align-items: center;
                  justify-content: space-between; box-shadow: 0 1px 4px rgba(0,0,0,.06); }}
  .tier-header h3 {{ font-size: 16px; font-weight: 700; }}
  .tier-count {{ font-size: 12px; color: var(--muted); background: #f1f5f9;
                 padding: 3px 10px; border-radius: 20px; }}
  .search-bar {{ display: grid; grid-template-columns: minmax(200px, 1fr) 160px 220px; gap: 10px; margin-bottom: 14px; }}
  .search-bar input, .search-bar select {{
    padding: 10px 14px; border: 1px solid var(--border); border-radius: 8px;
    font-size: 13px; outline: none; background: #fff; }}
  .search-bar input:focus, .search-bar select:focus {{
    border-color: var(--accent); box-shadow: 0 0 0 3px rgba(99,102,241,.15); }}
  .mini-link {{ color: var(--accent); font-size: 11px; font-weight: 600; text-decoration: none; }}
  .rej-section {{ background: #fff; border-radius: 12px; padding: 20px;
                  margin-bottom: 20px; box-shadow: 0 1px 4px rgba(0,0,0,.06); }}
  .rej-section h4 {{ font-size: 14px; font-weight: 700; margin-bottom: 10px; color: var(--bg); }}
  @media (max-width: 768px) {{
    .sidebar {{ display: none; }}
    .main {{ margin-left: 0; padding: 20px; }}
    .cv-card {{ grid-template-columns: 1fr; }}
    .cards-grid {{ grid-template-columns: 1fr; }}
    .search-bar {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>

<nav class="sidebar">
  <div>
    <h2>TecDAX Jobs V3</h2>
    <p>Generated {timestamp}</p>
  </div>
  <div class="stat-grid">
    <div class="stat-box"><div class="num">{total_companies}</div><div class="lbl">Companies</div></div>
    <div class="stat-box"><div class="num">{successful}</div><div class="lbl">Scraped</div></div>
    <div class="stat-box"><div class="num">{total_raw}</div><div class="lbl">Raw Jobs</div></div>
    <div class="stat-box"><div class="num">{total_matches}</div><div class="lbl">Matches</div></div>
  </div>
  <div>
    <a class="nav-item" href="#cv">CV Profile</a>
    <a class="nav-item" href="#status">Scraping Status</a>
    <a class="nav-item" href="#shortlist">Priority Shortlist</a>
    <a class="nav-item" href="#matched">All Matched ({total_matches})</a>
    <a class="nav-item" href="#rejected">Rejected Summary</a>
    <a class="nav-item" href="#all">All Jobs ({total_scored})</a>
  </div>
  <div class="legend">
    <p>Score Key</p>
    <div class="legend-item"><div class="legend-dot" style="background:#7c3aed"></div> 110+ Exceptional</div>
    <div class="legend-item"><div class="legend-dot" style="background:#22c55e"></div> 80–109 Very Good</div>
    <div class="legend-item"><div class="legend-dot" style="background:#3b82f6"></div> 60–79 Good</div>
    <div class="legend-item"><div class="legend-dot" style="background:#f59e0b"></div> 45–59 Acceptable</div>
  </div>
  <div>
    <p>Candidate: <strong style="color:#e2e8f0">{esc(CANDIDATE_NAME)}</strong></p>
    <p>{esc(CANDIDATE_LOC)}</p>
    <p style="margin-top:4px">{esc(CANDIDATE_SEN)}</p>
  </div>
</nav>

<main class="main">
  <h1>TecDAX Career Portal Report <span style="font-size:14px;color:#6366f1;vertical-align:middle">V3</span></h1>
  <p class="subtitle">Automated job scrape &amp; CV match · Score threshold ≥45 · Max score 190 (100 base × 1.5 type × 1.25 location) · {timestamp}</p>

  <!-- §1 CV Summary -->
  <section id="cv">
    <h2>§1 — Candidate Profile</h2>
    <div class="cv-card">
      <h3>{esc(CANDIDATE_NAME)}</h3>
      <div class="cv-section">
        <label>Location</label>
        <p>{esc(CANDIDATE_LOC)}</p>
      </div>
      <div class="cv-section">
        <label>Status &amp; Open To</label>
        <p>{esc(CANDIDATE_SEN)}</p>
      </div>
      <div class="cv-section">
        <label>Education</label>
        <p>{esc(CANDIDATE_EDU)}</p>
      </div>
      <div class="cv-section">
        <label>Experience</label>
        <p>{esc(CANDIDATE_EXP)}</p>
      </div>
      <div class="cv-section" style="grid-column:1/-1">
        <label>Technical Skills</label>
        <div class="tag-list">
          {''.join(f'<span class="tag">{esc(s)}</span>' for s in [
            "React.js","TypeScript","JavaScript","Python","HTML/CSS","Node.js",
            "REST APIs","Git","Agile/Scrum","Recharts","Ollama/LLM","Generative AI",
            "n8n (ETL)","Cloud","IoT","NoSQL","Dashboard","Data Viz"
          ])}
        </div>
      </div>
      <div class="cv-section" style="grid-column:1/-1">
        <label>Target Roles</label>
        <div class="tag-list">
          {''.join(f'<span class="tag">{esc(r)}</span>' for r in CANDIDATE.get("target_roles", [
            "Werkstudent","Internship","Pflichtpraktikum","Thesis","Junior Frontend","Junior Software Engineer"
          ]))}
        </div>
      </div>
      <div class="cv-section">
        <label>Languages</label>
        <p>English (Fluent/C1) · German (A2–B1, improving) · Tulu (Native) · Kannada (Native)</p>
      </div>
      <div class="cv-section">
        <label>Relocation</label>
        <p>Yes — anywhere in Germany. Europe: acceptable. Outside Europe: not preferred.</p>
      </div>
    </div>
  </section>

  <!-- §2 Scraping Status -->
  <section id="status">
    <h2>§2 — Scraping Status</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Company</th><th>Portal URL</th><th>Status</th><th>Jobs Found</th><th>Notes</th></tr></thead>
        <tbody>{status_rows}</tbody>
      </table>
    </div>
  </section>

  <!-- §3 Priority Shortlist -->
  <section id="shortlist">
    <h2>§3 — Priority Shortlist</h2>
    {tier_section("Tier 1 — Germany · Internship / Werkstudent / Thesis (Software)", tier1, "#22c55e")}
    {tier_section("Tier 2 — Germany · Junior / Other Software", tier2, "#f59e0b")}
    {tier_section("Tier 3 — Europe (non-Germany) · Internship / Junior Software", tier3, "#3b82f6")}
  </section>

  <!-- §4 All Matched Jobs -->
  <section id="matched">
    <h2>§4 — All Matched Jobs (score ≥ {THRESHOLD})</h2>
    <div class="cards-grid">{matched_cards_html}</div>
  </section>

  <!-- §5 Rejected Summary -->
  <section id="rejected">
    <h2>§5 — Rejected / Penalised Summary</h2>
    <div class="rej-section">
      <h4>🔴 Seniority ({len(rej_senior)} rejected)</h4>
      {rej_table(rej_senior)}
    </div>
    <div class="rej-section">
      <h4>🔴 Non-Software / Business Function ({len(rej_nonsw)} rejected)</h4>
      {rej_table(rej_nonsw)}
    </div>
    <div class="rej-section">
      <h4>🔴 Geography — Outside Europe ({len(rej_outside)} rejected)</h4>
      {rej_table(rej_outside)}
    </div>
    <div class="rej-section">
      <h4>🔴 Language Mismatch — Strong German Required ({len(rej_lang)} rejected)</h4>
      {rej_table(rej_lang)}
    </div>
    <div class="rej-section">
      <h4>⚫ Weak Relevance / Noise / Duplicate ({len(rej_other)} rejected)</h4>
      {rej_table(rej_other, max_rows=30)}
    </div>
  </section>

  <!-- §6 All Scraped Jobs -->
  <section id="all">
    <h2>§6 — All Scored Jobs ({total_scored})</h2>
    <div class="search-bar">
      <input type="text" id="searchInput" placeholder="Search company, title, location …" oninput="filterTable()">
      <select id="countryFilter" onchange="filterTable()"><option value="">All countries</option></select>
      <select id="languageFilter" onchange="filterTable()"><option value="">All language requirements</option></select>
    </div>
    <div class="table-wrap">
      <table id="allJobsTable">
        <thead><tr><th>Company</th><th>Title</th><th>Location</th><th>Country</th><th>Language</th><th>Classification</th><th>Score</th><th>Confidence</th><th>Link</th></tr></thead>
        <tbody id="allJobsTbody">{all_rows}</tbody>
      </table>
    </div>
  </section>
</main>

<script>
function populateFilters() {{
  const rows = Array.from(document.querySelectorAll('#allJobsTbody tr'));
  const cs = document.getElementById('countryFilter');
  const ls = document.getElementById('languageFilter');
  [...new Set(rows.map(r => r.dataset.country).filter(Boolean))].sort()
    .forEach(v => {{ const o = document.createElement('option'); o.value = v; o.textContent = v; cs.appendChild(o); }});
  [...new Set(rows.map(r => r.dataset.language).filter(Boolean))].sort()
    .forEach(v => {{ const o = document.createElement('option'); o.value = v; o.textContent = v; ls.appendChild(o); }});
}}
function filterTable() {{
  const q = document.getElementById('searchInput').value.toLowerCase();
  const country = document.getElementById('countryFilter').value;
  const language = document.getElementById('languageFilter').value;
  document.querySelectorAll('#allJobsTbody tr').forEach(row => {{
    const ok = row.dataset.search.includes(q)
      && (!country || row.dataset.country === country)
      && (!language || row.dataset.language === language);
    row.style.display = ok ? '' : 'none';
  }});
}}
populateFilters();
</script>
</body>
</html>"""


# ─── Main ─────────────────────────────────────────────────────────────────────
def main():
    global CANDIDATE

    print("=" * 60)
    print("TecDAX Job Scraper V3 — Starting")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)

    print("\n[Step 1] Reading CV …")
    CANDIDATE = load_candidate_from_cv()
    print(f"  Candidate: {CANDIDATE['name']}")

    print(f"\n[Step 2] Scraping {len(COMPANIES)} companies …")
    company_results = []
    for i, company in enumerate(COMPANIES, 1):
        print(f"\n[{i}/{len(COMPANIES)}] {company['name']}", flush=True)
        result = scrape_company(company)
        company_results.append(result)
        time.sleep(2)

    raw_total = sum(len(c["jobs"]) for c in company_results)
    print(f"\n  Raw jobs extracted: {raw_total}")

    print("\n[Step 3] Pre-filtering, deduplicating, and scoring …")
    all_jobs, rejected_jobs = score_all(company_results)

    matched = [j for j in all_jobs if j["score"] >= 45]
    print(f"\n  Total scored: {len(all_jobs)}")
    print(f"  Pre-filter rejected: {len(rejected_jobs)}")
    print(f"  Matched (≥45): {len(matched)}")

    if matched:
        print("\n  Top 10 matches:")
        for j in matched[:10]:
            print(f"    {j['score']:>3} | {j['company']:<25} | {j['title'][:50]}")

    print("\n[Step 4] Generating HTML report …")
    report_html = generate_html(company_results, all_jobs, rejected_jobs)
    report_path = "/Users/adityashetty/Desktop/Playground/techDAX-scrapper/tecdax_jobs_report.html"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_html)
    print(f"  Report saved → {report_path}")

    print("\n" + "=" * 60)
    print(f"Done!  {len(matched)} matched jobs across {len(COMPANIES)} companies.")
    print("=" * 60)


if __name__ == "__main__":
    main()
