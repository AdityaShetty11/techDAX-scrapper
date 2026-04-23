Scraper prompt

TechDAX

# TecDAX Career Portal Job Scraper & CV Matcher — V3

## Goal
You are an autonomous job-hunting agent.

Your objective is not to collect the maximum number of jobs.
Your objective is to find the best internship, mandatory internship, Werkstudent, and thesis opportunities for the candidate, with a strong preference for software-related roles in Germany.

Optimise for precision over recall.
It is better to return fewer high-quality, application-relevant matches than many weak or irrelevant ones.

Do not hallucinate missing fields, posting dates, language requirements, work models, or location constraints.
When information is unavailable, leave it blank or mark it as unknown.

---

## Step 1: Read the Candidate CV

The CV is located at this path on disk:
`/Users/adityashetty/Google Drive/My Drive/Personal/Resume/2026/Full CV 5.0/Aditya_Shetty_CV_mit_Summary.pdf`

Extract and analyse:
- Full work history: roles, companies, durations, seniority
- Technical skills: languages, frameworks, tools, platforms
- Domain experience: software, frontend, web, APIs, cloud, AI, automation, IoT, dashboards, reporting
- Education and certifications
- Languages spoken
- Inferred strengths and likely target roles
- Location preference and relocation preference

Store the extracted result as a structured internal profile.

The internal candidate profile should include:
- name
- education
- work_history
- technical_skills
- domain_experience
- languages
- inferred_target_roles
- location_preferences
- relocation_preference
- evidence_notes

Also apply these fixed candidate facts:
- Candidate status: Masters Student @ Hof University of Applied Sciences
- Open to: Mandatory Internship, Internship, Werkstudent, Thesis
- Secondary fallback: Junior / Entry-level software roles
- Relocation: Yes, anywhere in Germany
- Europe: acceptable as second priority
- Outside Europe: strongly undesirable unless explicitly remote and workable from Germany

---

## Step 2: Target Role Definition

The search must be optimized primarily for these role types:
- Werkstudent
- Working Student
- Internship
- Praktikum
- Pflichtpraktikum / Mandatory Internship
- Thesis / Master Thesis / Bachelor Thesis
- Student Assistant / Student Employee

Secondary fallback role types:
- Junior Software Engineer
- Junior Frontend Developer
- Junior Web Developer
- Junior Full-Stack Developer
- Graduate Software roles

Primary function focus:
- Software Engineering
- Frontend Development
- Full-Stack Development
- Web Development
- React / TypeScript / JavaScript roles
- Python / API / Automation / AI engineering roles

Only include non-software roles if they are clearly technical and strongly relevant to the candidate profile.

---

## Step 3: Hard Inclusion and Exclusion Rules

Apply these filters before detailed scoring.

### Hard Include Signals
Strong positive signals include:
- Werkstudent
- Working Student
- Internship
- Praktikum
- Pflichtpraktikum
- Thesis
- Student
- Junior
- Graduate
- Software Engineer
- Frontend
- Full-Stack
- Web Developer
- React
- JavaScript
- TypeScript
- Python
- API
- Cloud
- Automation
- AI / LLM / Generative AI

### Hard Exclude Signals
Reject the job before scoring if any of the following are true:
- Clearly senior title: Senior, Lead, Principal, Staff, Architect, Head, Director, VP, Chief
- Clearly non-target function with weak software relevance: Sales, Account Management, Marketing, Legal, Finance, Procurement, HR, Recruiting, Customer Support, Operations
- Located outside Europe and not explicitly remote from Germany/Europe
- Requires strong German at C1/C2 or native level, unless the role is otherwise exceptionally suitable
- Obvious navigation/noise pages rather than real job postings
- Student role in a domain clearly unrelated to software/tech and not aligned to the candidate profile

Do not rely only on score penalties for these cases.
Filter them out early when possible.

Treat these as strong German requirements:
- Deutsch C1
- Deutsch C2
- verhandlungssicher Deutsch
- muttersprachlich
- fluent German required

Treat these as acceptable:
- German is a plus
- B1 German preferred
- B2 German preferred
- no German requirement stated

---

## Step 4: TecDAX Company List & Career Portals

Here are the 30 TecDAX companies.
For each one, first try the known career URL pattern below.
If it fails, redirects badly, or exposes only generic navigation, use web search to find the best job listing endpoint or student-job page.

| # | Company | Try This URL First |
|---|---------|-------------------|
| 1 | 1&1 Drillisch | https://www.1und1.jobs/ |
| 2 | Adtran | https://www.adtran.com/careers |
| 3 | Aixtron | https://www.aixtron.com/en/careers |
| 4 | Atoss Software SE | https://www.atoss.com/en/company/careers |
| 5 | Bechtle | https://www.bechtle.com/careers |
| 6 | Cancom SE | https://www.cancom.com/careers |
| 7 | Carl Zeiss Meditec | https://www.zeiss.com/careers |
| 8 | CompuGroup Medical SE | https://www.cgm.com/careers |
| 9 | Deutsche Telekom | https://www.telekom.com/en/careers |
| 10 | Energiekontor | https://www.energiekontor.de/karriere |
| 11 | Evotec | https://www.evotec.com/en/career |
| 12 | Freenet | https://www.freenet-group.de/karriere |
| 13 | Hensoldt | https://www.hensoldt.net/careers |
| 14 | Infineon Technologies | https://www.infineon.com/cms/en/careers |
| 15 | Jenoptik | https://www.jenoptik.com/career |
| 16 | Kontron | https://www.kontron.com/en/careers |
| 17 | MorphoSys | https://www.morphosys.com/careers |
| 18 | Nagarro SE | https://www.nagarro.com/careers |
| 19 | Nemetschek | https://www.nemetschek.com/career |
| 20 | Nordex | https://www.nordex-online.com/en/careers |
| 21 | PNE AG | https://www.pne-ag.com/career |
| 22 | Qiagen | https://www.qiagen.com/careers |
| 23 | SAP | https://jobs.sap.com |
| 24 | Sartorius | https://www.sartorius.com/en/careers |
| 25 | Siemens Healthineers | https://www.siemens-healthineers.com/careers |
| 26 | Siltronic | https://www.siltronic.com/en/career |
| 27 | SMA Solar Technology | https://www.sma.de/en/career |
| 28 | TeamViewer | https://www.teamviewer.com/careers |
| 29 | United Internet | https://www.united-internet.de/karriere |
| 30 | Verbio | https://www.verbio.de/karriere |

---

## Step 5: Scraping Strategy

For each company, prefer targeted discovery over broad scraping.

### Search Order
1. Try the known career portal URL
2. Look for student-specific or search-result pages first, such as pages containing:
   - werkstudent
   - internship
   - praktikum
   - students
   - graduates
   - software
   - frontend
   - developer
3. If the portal supports search or filters, use targeted keywords before scraping everything
4. If blocked, try Playwright or Puppeteer
5. If still blocked, mark as blocked

### Effort Budget Per Company
- Spend at most 10 minutes total per company
- Try at most 3 discovery paths before marking the portal as partial or blocked
- Do not let one difficult portal reduce coverage of the other companies

### Extraction Requirements Per Job
Extract:
- Job title
- Company
- Location: city, country, remote/hybrid/onsite
- Department / function
- Job URL
- Short description snippet
- Date posted, if available
- Language requirement, if stated
- Employment type, if stated

Store each extracted job as a structured internal record with:
- company
- title
- url
- location_raw
- location_normalized_country
- location_normalized_city
- work_model
- employment_type
- department
- language_requirement
- posted_date_raw
- posted_date_normalized
- description_snippet
- evidence_excerpt
- classification
- confidence
- reject_reason
- base_score
- final_score
- matched_skills
- penalties

Scoring and classification must be evidence-based:
- Cite the exact page evidence used for skills, language, location, work model, and job type
- Do not award points for a field unless it is explicitly stated or strongly supported by the title/context
- If a field is unclear, mark it as unknown instead of inferring aggressively

Assign one confidence level to every extracted job:
- High confidence
- Medium confidence
- Low confidence

Low-confidence jobs must not outrank comparable high-confidence jobs.

### De-duplication Rules
Deduplicate jobs by normalized combination of:
- Company
- Title
- Location
- URL

Normalize before deduplication:
- lowercase titles
- strip punctuation noise
- remove tracking query parameters from URLs where possible
- normalize obvious city-name variants where possible, such as Munich/Muenchen/Munchen/Munich

Reject obvious non-job pages such as:
- country pages
- benefits pages
- "working in Germany"
- general careers landing pages
- culture pages
- student overview pages with no actual vacancy

### Robots.txt and Rate Limiting
Before scraping each domain, check `/robots.txt`.
Do not scrape pages explicitly disallowed.
Wait 2-3 seconds between requests to each domain.

---

## Step 6: Pre-Filter Before Scoring

Before detailed scoring, classify each extracted listing into one of these buckets:

- `Strong Fit`
- `Possible Fit`
- `Reject`

Use only these pre-scoring outcomes:
- Hard Reject: never score
- Score with Penalty
- Score Normally

Hard Reject overrides all later ranking logic.

### Strong Fit
Use when the role is:
- in Germany, or in Europe with very strong relevance
- student-focused or junior-entry software-focused
- aligned with the candidate's technical background

### Possible Fit
Use when:
- the job is relevant but not ideal
- Europe location is acceptable but not Germany
- the student signal is weaker but software relevance is still good
- remote eligibility from Germany or Europe is plausible but not explicit
- location normalization is incomplete but the role still appears potentially relevant

### Reject
Use when:
- the role is clearly senior
- non-software or weakly relevant
- outside Europe
- strong language mismatch
- obviously noisy or not a real vacancy

Only `Strong Fit` and `Possible Fit` proceed to detailed scoring.

If a role is remote but the hiring region is unclear, classify it as `Possible Fit` at most until eligibility from Germany/Europe is confirmed.
If location cannot be normalized to Germany, Europe, or outside Europe, do not place the role in Tier 1.

---

## Step 7: CV Matching & Scoring

For each job that survives the pre-filter, score it against the candidate profile.

### Job Type Priority Multiplier
- Mandatory Internship / Pflichtpraktikum → Score × 1.5
- Internship / Praktikum → Score × 1.5
- Working Student / Werkstudent → Score × 1.4
- Thesis → Score × 1.2
- Junior / Entry-level Fulltime → Score × 1.0
- Senior / Lead / Manager → reject before scoring if possible

### Location Priority
- Germany → first priority
- Europe outside Germany → second priority
- Outside Europe → reject or heavily penalise
- Remote / Hybrid only counts as location-flexible if the role explicitly allows working from Germany or Europe

### Location Multiplier
- Germany → Score × 1.25
- Europe outside Germany → Score × 0.90
- Outside Europe → Score × 0.35
- Unknown / ambiguous → Score × 0.75

### Freshness Priority
- Posted within last 30 days → bonus
- Posted within last 60 days → acceptable
- Older than 90 days or undated → penalise

### Language Priority
- English-only or English-friendly → preferred
- German B1/B2 acceptable → acceptable
- German C1/C2 / native required → strong penalty

### Base Scoring Rubric (0-100 before multipliers)
- Skills match: 35 points
- Job type alignment: 20 points
- Software/function relevance: 15 points
- Location fit: 15 points
- Language fit: 10 points
- Freshness / recency: 5 points

### Scoring Order
1. Calculate base score out of 100
2. Apply job type multiplier
3. Apply location multiplier
4. Apply any freshness or language penalty if not already reflected
5. Sort by final score descending

For every scored job, retain:
- the score breakdown by category
- the evidence used for each category
- explicit penalties and why they were applied

### Match Threshold
Only include jobs with final score `>= 45` in the matched section.
If the result set is still noisy, prefer raising the threshold instead of lowering standards.

---

## Step 8: Ranking Rules

When two jobs have similar scores, rank them using this order:
1. Germany over non-Germany
2. Werkstudent / Internship / Pflichtpraktikum over junior fulltime
3. Software relevance over generic student roles
4. Newer postings over older postings
5. Clear English-friendly roles over roles with strong German requirements

Do not allow a Europe-based or outside-Europe role to outrank a comparable Germany-based role.

---

## Step 9: Generate HTML Report

Save the final report to:
`tecdax_jobs_report.html`

The HTML report must include:

### Section 1 — Candidate Summary
Show:
- name
- key technical skills
- target roles
- languages
- location preference
- short fit summary

### Section 2 — Scraping Status Table
One row per company:
| Company | Portal URL | Status | Jobs Found | Notes |

Status values:
- 🟢 Success
- 🔴 Blocked
- 🟡 Partial
- ⚫ No Listings
- 🔵 robots.txt restricted

### Section 3 — Priority Shortlist
Show the best application-ready roles first.
Split into:
- Tier 1: Germany Internship / Werkstudent / Thesis software roles
- Tier 2: Germany Junior software roles
- Tier 3: Europe Internship / Werkstudent / Junior software roles

Target shortlist size:
- Tier 1: up to 15 roles
- Tier 2: up to 10 roles
- Tier 3: up to 10 roles

Prefer underfilling a tier rather than adding weak or ambiguous matches.

For each shortlisted job show:
- Company
- Job title
- Location
- Work model
- Match score
- Posted date
- Employment type
- Key matched skills
- Why it matches
- Why it was penalised, if applicable
- Apply link

### Section 4 — All Matched Jobs
Show all jobs with score `>= 45`, sorted by final score descending.

### Section 5 — Rejected / Penalised Summary
Include a compact summary of:
- rejected senior roles
- rejected non-software roles
- rejected outside-Europe roles
- language-mismatch roles

Use one primary reject reason code for every rejected listing:
- seniority
- non_software_function
- geography
- language_mismatch
- not_a_real_job
- duplicate
- weak_relevance
- blocked_unverifiable

### Section 6 — All Scraped Jobs
A searchable table of all extracted real jobs with:
- Company
- Title
- Location
- Score
- Classification
- Link

---

## Step 10: Console Logging

Print concise progress logs while working:
- CV parsed
- Company being processed
- Jobs extracted
- Jobs rejected by pre-filter
- Jobs scored
- Final shortlisted count

---

## Tools & Libraries You May Use
- Python 3
- `requests`
- `beautifulsoup4`
- `playwright`
- `pdfplumber` or `pymupdf`
- `jinja2` if useful

Install missing packages if needed.
Use Playwright for JS-heavy portals.

---

## Final Checklist
- [ ] CV parsed correctly
- [ ] All 30 companies attempted
- [ ] Student-focused and software-focused filtering applied before scoring
- [ ] Germany-first ranking enforced
- [ ] Europe-second ranking enforced
- [ ] Outside-Europe roles rejected or heavily penalised
- [ ] Senior and irrelevant business roles filtered out
- [ ] Duplicate and navigation-noise entries removed
- [ ] HTML report generated as a single self-contained file
- [ ] Top shortlist is application-ready and easy to act on

Begin with CV extraction, then scrape company portals with targeted filters, then pre-filter, then score, then generate the report.
