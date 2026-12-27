# WorkBridge Job Portal — Assignment 3 (Data Modeling)

MongoDB document data model for **Assignment 3: Data Modeling — How to Think in Documents** (Topic #11: **Job portal**).

- **Course:** Advanced Databases (NoSQL)
- **Instructor:** Sakhipov Aivar
- **Student:** Nurassyl Beisenbek
- **Group:** BDA-2508

## Repository Structure

```text
.
├── A3_Beisenbek_Nurassyl_BDA-2508.pdf   # Final PDF report (1 title page + 9 content pages = 10 pages total)
├── README.md                            # Project overview
├── data/
│   └── samples/                         # Valid RFC 8259 MongoDB Extended JSON v2 samples
│       ├── companies.json
│       ├── vacancies.json
│       ├── candidates.json
│       └── applications.json
└── docs/
    └── a3/
        ├── erd.svg / erd.png / erd.drawio   # Conceptual Entity–Relationship Diagram (5 entities)
        ├── crd.svg / crd.png / crd.drawio   # MongoDB Collection Relationship Diagram (4 collections)
        ├── build_report.py                  # Generator script embedding SVGs + JSON samples
        └── report.html                      # Compiled HTML report source
```

## Model Summary

- **5 conceptual ERD entities → 4 MongoDB collections:** `companies`, `vacancies`, `candidates`, `applications` (`Interview` is embedded inside `applications.interviews[]`, capped at 10 rounds).
- **M:N relationship (`Candidate` saves `Vacancy`):** bounded `savedVacancyIds[]` array on `candidates` (hard cap ≤ 100 ObjectIds).
- **Design patterns applied:**
  1. **Extended Reference** (`vacancies.company`, `applications.vacancy`, `applications.candidate`) to serve ~375 peak reads/s with zero `$lookup`.
  2. **Computed** (`vacancies.stats.applicationsCount`, `companies.openVacanciesCount`) to replace repeated `countDocuments()` scans.
- **Unbounded collection:** `applications` (300k → 1.35M docs in Year 1), with all internal arrays strictly bounded (`max doc < 22 KB ≪ 16 MB`).

## Regenerate PDF & Validate JSON

```bash
for f in data/samples/*.json; do python3 -m json.tool "$f" > /dev/null && echo "OK: $f"; done
python3 docs/a3/build_report.py
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="A3_Beisenbek_Nurassyl_BDA-2508.pdf" \
  "file://$(pwd)/docs/a3/report.html"
```
