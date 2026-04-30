# TecDAX Job Scraper

Python-based TecDAX career portal scraper and CV matcher for finding high-fit software internships, Werkstudent roles, thesis opportunities, and related junior roles in Germany.

## What It Does

- reads a candidate CV from a local PDF
- scrapes career portals of TecDAX companies
- filters for student-focused and software-relevant roles
- scores jobs against the candidate profile
- generates a ranked HTML report

## Current Repo Contents

- `scraper.py` - main scraping and matching pipeline
- `techdac_prompt.md` - prompt used to guide the agent workflow
- `tecdax_jobs_report.html` - generated example report output

## Target Roles

- Werkstudent / Working Student
- Internship / Praktikum / Pflichtpraktikum
- Thesis roles
- Junior software roles as fallback

## Focus Areas

- Software Engineering
- Frontend Development
- Full-Stack Development
- Web Development
- React / TypeScript / JavaScript
- Python / APIs / Automation / AI-related roles

## Output

The scraper generates:

- a company-by-company scraping status summary
- a ranked shortlist of best-fit roles
- a full matched jobs table
- a searchable scraped-jobs report in HTML

## Notes

- Germany is the primary target market
- Europe is treated as a secondary preference
- precision is preferred over broad recall
- the report quality depends on portal accessibility and page structure
